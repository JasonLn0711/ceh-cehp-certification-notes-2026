"""CEH profile only. Publish aggregate counts, never card text or answers."""
import json
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from aqt import gui_hooks, mw
from aqt.qt import QTimer

TAIPEI = ZoneInfo("Asia/Taipei")


def snapshot(col):
    now = datetime.now(TAIPEI)
    midnight = int(now.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()*1000)
    if not col.decks.id_for_name("CEH"):
        raise ValueError("CEH deck missing")
    ids = set(col.find_cards("deck:CEH"))
    reviews = [cid for cid in col.db.list(
        "select cid from revlog where id >= ? and id < ? and ease between 1 and 4 and type in (0,1,2,3)",
        midnight, midnight+86400000) if cid in ids]
    return dict(at=now.isoformat(timespec="seconds"), fsrs=bool(col.get_config("fsrs")),
                due=len(col.find_cards("deck:CEH is:due")),
                new=len(col.find_cards("deck:CEH is:new -is:suspended -is:buried")),
                cards=len(set(reviews)), answers=len(reviews))


def release(col, folder, day):
    plan = json.loads((folder / "tasks.json").read_text())
    # The three scheduled recalls replace automatic card releases for this exam.
    if plan["batch_id"] == "ceh-20270127-v2":
        return
    tasks = plan["tasks"]
    dates = {t["tags"][0]: t["planned_for"] for t in tasks if "tags" in t}
    released = set(col.get_config("ceh_released", []))
    deck = col.decks.id_for_name("CEH")
    if not deck:
        raise ValueError("CEH deck missing")
    for line in (folder / "cards.tsv").read_text().splitlines():
        lesson, front, back = line.split("\t")
        if lesson in released or dates[lesson] > day:
            continue
        if not col.find_notes(f"tag:CEH0127::{lesson}"):
            note = col.new_note(col.models.by_name("Basic"))
            note.fields = [front, back + "<br><small>CEH · " + lesson + "</small>"]
            note.tags = ["CEH0127::" + lesson]
            col.add_note(note, deck)
        released.add(lesson)
        col.set_config("ceh_released", sorted(released))


def publish():
    if not mw.col or mw.pm.name != "CEH":
        return
    out = Path(mw.pm.base) / "ceh-counts.json"
    try:
        release(mw.col, Path(__file__).parent, datetime.now(TAIPEI).date().isoformat())
        tmp = out.with_suffix(".tmp")
        tmp.write_text(json.dumps(snapshot(mw.col)))
        tmp.replace(out)
    except Exception as exc:
        print("CEH snapshot unavailable", type(exc).__name__)


if mw is not None:
    timer = QTimer(mw)
    timer.setInterval(15000)
    timer.timeout.connect(publish)

    def start():
        publish()
        timer.start()

    gui_hooks.profile_did_open.append(start)
    gui_hooks.profile_will_close.append(timer.stop)
