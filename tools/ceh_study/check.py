"""Check the CEH calendar, StudyTracker re-import and Anki in temporary profiles."""
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import json

import addon
import tracker
from setup_local import Collection, setup, release, snapshot, HERE

with TemporaryDirectory() as tmp:
    base = Path(tmp)
    tracker.BASE = base
    tracker.server.DATA_DIR = base / "tracker"
    tracker.server.BACKUP_DIR = base / "backups"
    tracker.init()
    uid = tracker.server.accounts()["users"][0]["id"]
    tasks = tracker.server.load_profile(uid)["tasks"]
    tracker.init()
    assert tracker.server.load_profile(uid)["tasks"] == tasks
    assert len(tasks) == len({t["external_id"] for t in tasks}) == 120
    events = defaultdict(dict)
    minutes = Counter()
    first = Counter()
    start = date(2026, 12, 28)
    for task in tasks:
        phase, lesson = task["title"].split("｜")[0].split()
        day = date.fromisoformat(task["planned_for"])
        assert start <= day <= date(2027, 1, 26)
        assert task["status"] == "todo" and not task["completed_at"]
        assert task["planned_minutes"] == (30 if phase == "首讀" else 3)
        events[lesson][phase] = day
        minutes[(day - start).days // 7] += task["planned_minutes"]
        if phase == "首讀":
            first[(day - start).days] += 1
    assert set(events) == {f"L{i:02}" for i in range(1, 31)}
    assert events["L16"]["首讀"] == start
    for phases in events.values():
        for label, days in zip(("第一次複習", "第二次複習", "第三次複習"), (1, 4, 9)):
            assert phases[label] == phases["首讀"] + timedelta(days=days)
    assert [first[i] for i in range(21)] == [1, 2, 2, 2, 1, 1, 1] * 3
    assert [minutes[i] for i in range(5)] == [342, 384, 390, 48, 6]

    setup(base / "anki")
    col = Collection(str(base / "anki/CEH/collection.anki2"))
    try:
        assert not col.find_cards("deck:CEH") and snapshot(col)["fsrs"]
        # Keep the original L16 card and its history without releasing another batch.
        (base / "cards.tsv").write_bytes((HERE / "cards.tsv").read_bytes())
        (base / "tasks.json").write_text(json.dumps({
            "batch_id": "ceh-20270127-v1",
            "tasks": [t for t in json.loads((HERE / "tasks.json").read_text())["tasks"] if "首讀" in t["tags"]],
        }))
        release(col, base, "2026-12-28")
        assert len(col.find_cards("deck:CEH")) == 1
        for _ in range(2):
            release(col, HERE, "2027-01-26")
        assert len(col.find_cards("deck:CEH")) == 1
        col.sched.answerCard(col.sched.getCard(), 3)
        addon.mw = SimpleNamespace(col=col, pm=SimpleNamespace(name="CEH", base=base/"anki"))
        addon.publish()
        stats = tracker.counts()
        assert stats["cards"] == stats["answers"] == 1 and stats["new"] == 0
        print("30 first reads, 90 recalls, weekly minutes", dict(minutes), "Anki preserved")
    finally:
        col.close()
