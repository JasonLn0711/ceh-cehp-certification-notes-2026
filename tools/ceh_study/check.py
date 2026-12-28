"""Exercise the real Anki scheduler and StudyTracker importer with temporary data."""
from pathlib import Path
from tempfile import TemporaryDirectory
import tracker
import addon
from types import SimpleNamespace
from setup_local import Collection, setup, release, snapshot, HERE

with TemporaryDirectory() as tmp:
    base = Path(tmp)
    tracker.BASE = base
    tracker.server.DATA_DIR = base / "tracker"
    tracker.server.BACKUP_DIR = base / "backups"
    tracker.init()
    tracker.init()
    uid = tracker.server.accounts()["users"][0]["id"]
    tasks = tracker.server.load_profile(uid)["tasks"]
    assert len(tasks) == 27
    assert sum("2027-01-18" <= t["planned_for"] <= "2027-01-24" for t in tasks) == 10
    setup(base / "anki")
    col = Collection(str(base / "anki/CEH/collection.anki2"))
    try:
        for _ in range(2):
            release(col, HERE, "2027-01-26")
        assert len(col.find_cards("deck:CEH")) == 25
        assert snapshot(col)["fsrs"]
        card = col.sched.getCard()
        col.sched.answerCard(card, 3)
        stats = snapshot(col)
        addon.mw = SimpleNamespace(col=col, pm=SimpleNamespace(name="CEH", base=base/"anki"))
        addon.publish()
        assert tracker.counts()["answers"] == 1
        assert tracker.counts()["new"] == 24
        print(stats)
        assert stats["cards"] == stats["answers"] == 1
    finally:
        col.close()
