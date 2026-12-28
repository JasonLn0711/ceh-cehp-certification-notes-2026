"""Run the local StudyTracker server with a CEH-only Today panel."""
import json
import os
import secrets
import sys
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
BASE = Path.home() / ".local/share/ceh-study"
os.umask(0o077)
os.environ["STUDYTRACKER_DATA_DIR"] = str(BASE / "tracker")
sys.path.insert(0, str(HERE.parents[2] / "study_tracker"))
import server


def init():
    BASE.mkdir(parents=True, exist_ok=True)
    if not server.accounts()["users"]:
        password = secrets.token_urlsafe(24)
        with (BASE / "first-login.txt").open("x") as f:
            f.write("ceh\n" + password + "\n")
        server.create_user(dict(username="ceh", display_name="CEH", password=password), first=True)
    user = next(u for u in server.accounts()["users"] if u["username"] == "ceh")
    state = server.load_profile(user["id"])
    result = server.add_agent_tasks(state, json.loads((HERE / "tasks.json").read_text()))
    if not result.get("already_imported"):
        server.save_profile(user["id"], state)
    print(result)


def counts():
    try:
        data = json.loads((BASE / "anki/ceh-counts.json").read_text())
        at = datetime.fromisoformat(data["at"])
        now = datetime.now(ZoneInfo("Asia/Taipei"))
        if at.date() == now.date() and timedelta() <= now - at < timedelta(seconds=50):
            return data
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None


class Handler(server.Handler):
    def do_GET(self):
        if self.path == "/ceh.js":
            return self.raw_response(200, (HERE / "panel.js").read_bytes(), "text/javascript; charset=utf-8")
        if self.path == "/api/ceh":
            if (self.get_user() or {}).get("username") != "ceh":
                return self.json_response(403, {})
            return self.json_response(200, counts())
        super().do_GET()

    def raw_response(self, status, data, mime, headers=None):
        if mime.startswith("text/html"):
            data = data.replace(b"</body>", b'<script src="/ceh.js"></script></body>')
        super().raw_response(status, data, mime, headers)


if __name__ == "__main__":
    init()
    server.Handler = Handler
    server.run_server(open_browser=False)
