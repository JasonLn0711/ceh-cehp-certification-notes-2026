"""Run once with the Python from uv tool aqt 26.11, before opening Anki."""
import os
import shutil
from pathlib import Path
from anki.collection import Collection
from aqt.profiles import ProfileManager
from addon import release, snapshot, TAIPEI, datetime

HERE = Path(__file__).resolve().parent
BASE = Path.home() / ".local/share/ceh-study/anki"


def setup(base):
    os.umask(0o077)
    base.mkdir(parents=True, exist_ok=False)
    pm = ProfileManager(base)
    pm.setupMeta()
    pm.create("CEH")
    pm.load("CEH")
    pm.meta["defaultLang"] = "en_US"
    pm.save()
    folder = base / "addons21/ceh_study"
    folder.mkdir(parents=True)
    for name in ["addon.py", "cards.tsv", "tasks.json"]:
        shutil.copyfile(HERE / name, folder / ("__init__.py" if name == "addon.py" else name))
    col = Collection(pm.collectionPath())
    try:
        col.decks.select(col.decks.id("CEH"))
        col.set_config("fsrs", True)
        release(col, folder, datetime.now(TAIPEI).date().isoformat())
        print(snapshot(col))
    finally:
        col.close()
        pm.db.close()


if __name__ == "__main__":
    setup(BASE)
