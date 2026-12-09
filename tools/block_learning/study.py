"""Local CEH menu and private evidence register. All dates use Asia/Taipei."""
import argparse
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
import json
import os
from pathlib import Path
import sqlite3
from zoneinfo import ZoneInfo

from bank import (DIAGNOSTIC, HERE, PACK, ROOT, TOPICS, WEIGHTS, diagnostic, domain,
                  practice, read_form, stem_key, table)

PRIVATE = ROOT / ".local/block-learning"
STAGES = (1, 3, 7, 14, 21)
TODAY = datetime.now(ZoneInfo("Asia/Taipei")).date()
HISTORY = ROOT / ".local/block-learning/imports.tsv"
GOALS = {f"{m}.{i:02d}": s for m, r in TOPICS.items()
         for i, s in enumerate(r["blueprint_objectives_zh"].split("｜"), 1)}


def catalog():
    import re
    return {uid: name for p in (PACK / "01-Blocks").glob("M*.md")
            for uid, name in re.findall(r"^### (M\d\d-R?\d\d)｜(.+)$", p.read_text(), re.M)}


def connect(path):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=15)
    db.row_factory = sqlite3.Row
    db.executescript("""
        CREATE TABLE IF NOT EXISTS attempts (
          q TEXT PRIMARY KEY, unit TEXT NOT NULL, day TEXT NOT NULL, choice TEXT NOT NULL,
          confidence TEXT NOT NULL, quality TEXT NOT NULL, reason TEXT NOT NULL,
          correct INTEGER NOT NULL, objective TEXT NOT NULL, parent TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS variations (q TEXT PRIMARY KEY, data TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS bookmark (id INTEGER PRIMARY KEY CHECK (id=1), unit TEXT, place TEXT);
        CREATE TABLE IF NOT EXISTS source_seen (q TEXT PRIMARY KEY, stem_group TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS excluded (q TEXT PRIMARY KEY, reason TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS baseline (slot INTEGER PRIMARY KEY, q TEXT UNIQUE NOT NULL);
        CREATE TABLE IF NOT EXISTS menus (day TEXT PRIMARY KEY, body TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS timebook (day TEXT PRIMARY KEY, used INTEGER NOT NULL,
          course INTEGER NOT NULL);
    """)
    return db


def state(db, today, history=()):
    events = defaultdict(list)
    for row in db.execute("SELECT * FROM attempts WHERE quality != 'hold' ORDER BY day, rowid"):
        events[row["unit"]].append(row)
    result = {}
    for row in history:
        result[row["unit"]] = (row["state"], date.fromisoformat(row["day"]), None)
    for unit, rows in events.items():
        status, due, first = "未診斷", today, None
        stage = 0
        provisional = None
        for r in rows:
            day = date.fromisoformat(r["day"])
            if not r["correct"] or r["quality"] in ("guess", "help", "unexplained"):
                status, due, first, stage = "待加強", day + timedelta(days=1), None, 0
                provisional = None
            elif r["quality"] in ("partial", "seen"):
                status, due, first, stage = "學習中", day + timedelta(days=2), None, 0
                provisional = None
            elif first is None:
                status, first, stage = "學習中", day, 0
                due = day + timedelta(days=1)
            else:
                provisional = provisional or day
                status = "穩定掌握" if (day - provisional).days >= 7 else "暫時掌握"
                if day >= due:
                    stage = min(stage + 1, len(STAGES) - 1)
                due = max(day + timedelta(days=1), first + timedelta(days=STAGES[stage]))
                if stage == len(STAGES) - 1 and day >= first + timedelta(days=21):
                    due = day + timedelta(days=21)
        result[unit] = status, due, first
    return result


def open_errors(db):
    return list(db.execute("""
        SELECT a.q, a.unit, COUNT(b.q) AS retests FROM attempts a LEFT JOIN attempts b
        ON b.parent=a.q AND b.quality='reasoned' AND b.correct=1
        WHERE a.correct=0 AND a.quality!='hold'
        GROUP BY a.q HAVING COUNT(b.q)<3 ORDER BY a.day,a.rowid"""))


def remaining(db, day, course=False):
    monday = day - timedelta(days=day.weekday())
    week = db.execute("SELECT COALESCE(SUM(used),0) FROM timebook WHERE day BETWEEN ? AND ?",
                      (monday.isoformat(), (monday + timedelta(days=6)).isoformat())).fetchone()[0]
    row = db.execute("SELECT used,course FROM timebook WHERE day=?", (day.isoformat(),)).fetchone()
    return max(0, min(240-week, 25-(row["used"] if row else 0) if course or (row and row["course"]) else 240))


def prepare_baseline(db, items):
    seen = {r[0] for r in db.execute("SELECT q FROM excluded")}
    seen.update(r[0] for r in db.execute("SELECT q FROM attempts WHERE quality IN ('hold','seen') OR q NOT IN (SELECT q FROM baseline)"))
    prior = [r[0] for r in db.execute("SELECT q FROM baseline ORDER BY slot")]
    if not prior:
        db.executemany("INSERT INTO baseline VALUES(?,?)", enumerate(diagnostic(items, seen), 1))
    else:
        for i, q in enumerate(prior, 1):
            if q not in seen:
                continue
            options = [k for k, v in items.items() if v["module"] == items[q]["module"]
                       and k not in prior and k not in seen]
            if not options:
                raise ValueError("診斷題不足，請加入同章未見變式")
            replacement = min(options, key=lambda k: (items[k]["unit"] != items[q]["unit"], k))
            db.execute("UPDATE baseline SET q=? WHERE slot=?", (replacement, i))
            prior[i-1] = replacement


def budget_stages(minutes):
    portions = [5, 10, 20, 20, 10, 10]
    scaled = [p * minutes // 75 for p in portions]
    order = sorted(range(6), key=lambda i: -(portions[i] * minutes % 75))
    for i in order[:minutes - sum(scaled)]:
        scaled[i] += 1
    return "、".join(f"{label} {n} 分" for label, n in zip(
        ("概念圖", "前測", "精讀", "閉卷練習", "跨章複習", "訂正"), scaled) if n)


def select(db, items, units, today, minutes, history):
    answered = {r[0] for r in db.execute("SELECT q FROM attempts")}
    excluded = {r[0] for r in db.execute("SELECT q FROM excluded")}
    available = set(items) - answered - excluded
    n = max(1, min(22, minutes // 4))
    pending_diag = [r[0] for r in db.execute("SELECT q FROM baseline ORDER BY slot") if r[0] in available]
    if pending_diag:
        return dict(title="跨領域起始診斷", units=[], practice=pending_diag[:n], review=[], missing=[],
                    note=f"全卷尚有 {len(pending_diag)} 題。請先閉卷、記錄信心；這一段交卷後再查解析。")
    progress = state(db, today, history)
    # Earlier partial sessions may have been shortened by a later course-day cap.
    for row in db.execute("SELECT body FROM menus WHERE day<? ORDER BY day", (today.isoformat(),)):
        old = json.loads(row[0])
        pending = [q for q in old["practice"] + old["review"] if q in available]
        if pending and old["units"]:
            chosen = set(pending[:n])
            return dict(old, practice=[q for q in old["practice"] if q in chosen],
                        review=[q for q in old["review"] if q in chosen], note="接續上次尚未完成的段落。")
    errors = open_errors(db)
    unknown = ("未診斷", date.max, None)
    debt = {r["unit"] for r in errors}
    counts = Counter(domain(r["unit"][:3]) for r in db.execute("SELECT unit FROM attempts WHERE quality!='hold'"))
    def rank(uid):
        status, due, _ = progress.get(uid, unknown)
        d = domain(uid[:3])
        if due <= today:
            priority = 0 if uid in debt or status == "待加強" else 1
        else:
            priority = 2 if status == "未診斷" else 3
        return priority, due, -WEIGHTS[d-1], counts[d], uid
    eligible = [u for u in units if u not in progress or progress[u][1] <= today]
    bookmark = db.execute("SELECT unit,place FROM bookmark").fetchone()
    if not eligible and not bookmark:
        return dict(title="已完成目前到期的複習", units=[], practice=[], review=[], missing=[], note="下次由最早到期單元接續。")
    first = bookmark["unit"] if bookmark else min(eligible, key=rank)
    pre = TOPICS[first[:3]]["prerequisite"]
    if not bookmark and pre in progress and progress[pre][0] == "待加強" and progress[pre][1] <= today:
        first = pre
    module = first[:3]
    group = [first] + sorted((u for u in eligible if u.startswith(module) and u != first), key=rank)[:min(2, minutes//30)]
    review = sorted((u for u in progress if not u.startswith(module) and progress[u][1] <= today), key=rank)
    pool = defaultdict(list)
    for q in sorted(available):
        pool[items[q]["unit"]].append(q)
    def take(targets, limit):
        candidates = [pool[u][:] for u in targets]
        return [g[i] for i in range(max((len(g) for g in candidates), default=0))
                for g in candidates if i < len(g)][:limit]
    mixed = take(review, n//5)
    ids = take(group, n-len(mixed))
    return dict(title=f"{module}｜{units[first]}", units=group, practice=ids, review=mixed,
                missing=[u for u in group if not pool[u]], note=((bookmark["place"]+"。") if bookmark else "")+budget_stages(minutes))


def render(menu, items, units, today, minutes):
    note = menu["note"]
    if minutes < menu.get("minutes",minutes):
        limit = max(1, minutes//4)
        review = menu["review"][:limit//5]
        practice = menu["practice"][:limit-len(review)]
        menu = dict(menu, practice=practice, review=review)
        note = "先完成以下題位，其餘保留在原菜單。"
        if menu["units"]:
            note += budget_stages(minutes)
    out = [f"# {menu['title']}", f"{today}（Asia/Taipei）｜可用 {minutes} 分鐘", note]
    def questions(heading, ids):
        if ids:
            out.append("## " + heading)
            out.extend(f"### {q}\n\n{items[q]['body']}" for q in ids)
    if menu["units"]:
        first = menu["practice"][:min(len(menu["units"]), 3)]
        questions("閉卷前測", first)
        out.append("## 核心觀念精讀")
        for u in menu["units"]:
            out.append(f"[{u}｜{units[u]}]({PACK}/01-Blocks/{u[:3]}.md#{u.lower()})")
        questions("同主題閉卷練習", menu["practice"][len(first):])
    else:
        questions("本次閉卷題", menu["practice"])
    questions("跨章到期複習", menu["review"])
    out.append("交卷後對照解析，寫下錯答或猜對時漏看的條件。回報實際分鐘、續讀位置及需要回訪的單元。")
    for u in menu["missing"]:
        out.append(f"{u} 的新題需補充。先讀該節、完成換例檢核，再由教學者依範本登錄新變式。")
    return "\n\n".join(out)


def save_answer(db, items, args, today):
    q = args.q
    x = items[q]
    if db.execute("SELECT 1 FROM excluded WHERE q=?", (q,)).fetchone():
        raise ValueError("此題已排除，請使用替換題")
    if args.quality == "reasoned" and not args.reason.strip():
        raise ValueError("請先記錄判準及至少一個干擾項的排除理由")
    if not args.objective:
        args.objective = next((r["objective"] for r in table(HERE/"misconceptions.tsv","\t")
                               if q=="CEH26-"+r["id"]), "")
    if args.objective and (args.objective not in GOALS or not args.objective.startswith(x["module"] + ".")):
        raise ValueError("請選擇同章且有作答證據的考綱細項")
    old = db.execute("SELECT * FROM attempts WHERE q=?", (q,)).fetchone()
    parent = args.parent
    baseline_slot = db.execute("SELECT slot FROM baseline WHERE q=?", (q,)).fetchone()
    if parent and baseline_slot:
        raise ValueError("診斷首答與錯題複測分開登錄")
    if not parent and not old and not baseline_slot:
        parent = next((r["q"] for r in open_errors(db) if r["unit"] == x["unit"]), "")
    if parent and not old and not any(r["q"] == parent and r["unit"] == x["unit"] for r in open_errors(db)):
        raise ValueError("複測須連回同單元仍待訂正的原錯題")
    row = (q, x["unit"], today.isoformat(), args.choice, args.confidence, args.quality, args.reason,
           int(args.choice == x["answer"]), args.objective, old["parent"] if old and not parent else parent)
    if old:
        if tuple(old)[3:] != row[3:]:
            raise ValueError("已有首答紀錄，複測請改用另一個題幹")
    else:
        db.execute("INSERT INTO attempts VALUES(?,?,?,?,?,?,?,?,?,?)", row)
    return x["key"] if args.quality != "hold" else "待核題已保留，暫停計分。"


def report(db, items, units, today, history):
    rows = list(db.execute("SELECT * FROM attempts WHERE quality!='hold'"))
    progress = state(db, today, history)
    counts = Counter(progress.get(u, ("未診斷",))[0] for u in units)
    print("微單元", dict(counts))
    seen = db.execute("SELECT COUNT(DISTINCT stem_group) FROM source_seen").fetchone()[0]
    print(f"來源題幹群熟悉度 {seen}/803（本人確認曝光）")
    covered = {r["objective"] for r in rows if r["objective"] and r["quality"] not in ("help","guess","seen")}
    covered.update(r["objective"] for r in history if r.get("objective") in GOALS)
    print(f"考綱細項 {len(covered)}/{len(GOALS)}；已記正式原題與變式 {len(rows)} 筆")
    for d in range(1,10):
        clean = [r for r in rows if domain(r["unit"][:3]) == d and r["quality"] in ("reasoned","partial","unexplained")
                 and not r["parent"]]
        print(f"D{d} 未見閉卷首答 {sum(r['correct'] for r in clean)}/{len(clean)}" +
              ("　樣本不足 10" if len(clean)<10 else ""))
    for u, (status, due, _) in sorted(progress.items(), key=lambda p: p[1][1]):
        print(u, status, "回訪", due)
    for r in open_errors(db):
        print(r["q"], "已通過不同變式", r["retests"], "/3")


def cli():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db",type=Path,default=PRIVATE/"learning.sqlite3")
    sub = ap.add_subparsers(dest="action",required=True)
    menu = sub.add_parser("menu")
    menu.add_argument("--mode", type=int, choices=(30,75,120), default=75)
    menu.add_argument("--course-day", action="store_true")
    sub.add_parser("resume")
    sub.add_parser("status")
    time = sub.add_parser("time")
    time.add_argument("minutes", type=int, help="當日 CEH＋CEHP 合計已用分鐘")
    time.add_argument("--course-day", action="store_true")
    time.add_argument("--on", type=date.fromisoformat, default=TODAY, help="回補指定日期的實際用時")
    avoid = sub.add_parser("exclude")
    avoid.add_argument("q")
    avoid.add_argument("reason")
    exposure = sub.add_parser("source-seen")
    exposure.add_argument("ids", nargs="+")
    mark = sub.add_parser("bookmark")
    mark.add_argument("unit")
    mark.add_argument("place")
    sub.add_parser("finish-reading")
    new = sub.add_parser("variation")
    new.add_argument("file",type=Path)
    ans = sub.add_parser("answer")
    ans.add_argument("q")
    ans.add_argument("choice",choices=list("ABCD"))
    ans.add_argument("confidence",choices=("low","medium","high"))
    ans.add_argument("quality",choices=("guess","help","unexplained","partial","reasoned","seen","hold"))
    ans.add_argument("--reason",default="")
    ans.add_argument("--objective",default="")
    ans.add_argument("--parent",default="")
    args = ap.parse_args()
    os.umask(0o077)
    items = practice()
    units = catalog()
    history = table(HISTORY,"\t") if args.db == PRIVATE/"learning.sqlite3" and HISTORY.exists() else []
    db = connect(args.db)
    today = TODAY
    try:
        db.execute("BEGIN IMMEDIATE")
        items.update({r["q"]:json.loads(r["data"]) for r in db.execute("SELECT * FROM variations")})
        if args.action == "variation":
            register_variation(db, items, units, args.file)
        elif args.action == "bookmark":
            if args.unit not in units or not args.place.strip():
                raise ValueError("請填微單元與續讀位置")
            db.execute("INSERT OR REPLACE INTO bookmark VALUES(1,?,?)",(args.unit,args.place))
        elif args.action == "finish-reading":
            db.execute("DELETE FROM bookmark WHERE id=1")
        elif args.action == "source-seen":
            from build import source_groups
            groups = source_groups()
            for q in args.ids:
                db.execute("INSERT OR IGNORE INTO source_seen VALUES(?,?)", (q,groups[q]))
        elif args.action == "exclude":
            if args.q not in items or db.execute("SELECT 1 FROM attempts WHERE q=?", (args.q,)).fetchone():
                raise ValueError("請指定尚未作答的章節題或自備變式")
            db.execute("INSERT OR IGNORE INTO excluded VALUES(?,?)", (args.q,args.reason))
        elif args.action == "time":
            if args.on > today:
                raise ValueError("只能登錄已發生的用時")
            if args.minutes < 0:
                raise ValueError("分鐘應為非負整數")
            db.execute("""INSERT INTO timebook VALUES(?,?,?) ON CONFLICT(day) DO UPDATE
                       SET used=excluded.used, course=max(course,excluded.course)""",
                       (args.on.isoformat(),args.minutes,int(args.course_day)))
            print("本週與今日上限內可用",remaining(db,today),"分鐘")
        elif args.action == "answer":
            if args.q not in items:
                raise ValueError("未知題號；兩份保留模考請另外施測")
            if not db.execute("SELECT 1 FROM baseline LIMIT 1").fetchone():
                prepare_baseline(db,items)
            print(save_answer(db,items,args,today))
            x = items[args.q]
            print("教材", x["unit"], units[x["unit"]], "｜英文關鍵詞", x["keyword"])
            if args.quality != "hold":
                if args.choice != x["answer"]:
                    print("本次混淆的選項", args.choice, "；請比對此選項與正解各自的適用條件。")
                seen = {r[0] for r in db.execute("SELECT q FROM attempts UNION SELECT q FROM excluded UNION SELECT q FROM baseline")}
                transfer = next((q for q,v in items.items() if v["unit"]==x["unit"] and q not in seen), None)
                print("換例檢核", transfer or "請教學者補充同單元未見變式")
        elif args.action == "status":
            report(db, items, units, today, history)
        else:
            prior_slots = dict(db.execute("SELECT q,slot FROM baseline"))
            prepare_baseline(db,items)
            slots = dict(db.execute("SELECT slot,q FROM baseline"))
            course = getattr(args,"course_day",False)
            if course:
                db.execute("""INSERT INTO timebook VALUES(?,0,1) ON CONFLICT(day)
                            DO UPDATE SET course=1""",(today.isoformat(),))
            cap = remaining(db,today)
            saved = db.execute("SELECT body FROM menus WHERE day=?",(today.isoformat(),)).fetchone()
            if cap <= 0:
                print("今日容量已用完，保留續讀位置。")
            else:
                if saved:
                    plan = json.loads(saved[0])
                    excluded = {r[0] for r in db.execute("SELECT q FROM excluded UNION SELECT q FROM attempts WHERE quality='hold'")}
                    for field in ("practice","review"):
                        plan[field] = [slots[prior_slots[q]] if q in prior_slots else q for q in plan[field]]
                        plan[field] = [q for q in plan[field] if q not in excluded]
                    db.execute("UPDATE menus SET body=? WHERE day=?",(json.dumps(plan,ensure_ascii=False),today.isoformat()))
                else:
                    minutes = min(getattr(args,"mode",75),cap)
                    plan = select(db,items,units,today,minutes,history)
                    plan["minutes"] = minutes
                    db.execute("INSERT INTO menus VALUES(?,?)",(today.isoformat(),json.dumps(plan,ensure_ascii=False)))
                if args.action == "resume":
                    done = {r[0] for r in db.execute("SELECT q FROM attempts UNION SELECT q FROM excluded")}
                    plan = dict(plan, **{g:[q for q in plan[g] if q not in done] for g in ("practice","review")})
                    mark = db.execute("SELECT unit,place FROM bookmark").fetchone()
                    if mark:
                        plan["note"] = f"從 {mark['unit']} 的「{mark['place']}」續讀。" + plan["note"]
                print(render(plan,items,units,today,min(plan["minutes"],cap)))
        db.commit()
    finally:
        db.close()


def register_variation(db, items, units, path):
    data = json.loads(path.read_text())
    qid, unit = data["id"], data["unit"]
    import re
    if not re.fullmatch(r"V-[A-Za-z0-9-]{1,64}", qid) or unit not in units:
        raise ValueError("變式 ID 或微單元錯誤")
    options = data["options"]
    letter = data["answer"]
    if set(options) != set("ABCD") or len(set(options.values())) != 4 or letter not in options:
        raise ValueError("需要四個不同選項與有效答案")
    if set(data["distractors"]) != set("ABCD") - {letter}:
        raise ValueError("需解釋每個干擾項")
    for s in [data["stem"], data["explanation"], data["source"], *options.values(), *data["distractors"].values()]:
        if not isinstance(s,str) or not s.strip():
            raise ValueError("題文、判準、查核來源與解析皆須填寫")
    stem = stem_key(data["stem"])
    if not stem or qid in items or any(v["stem"] == stem for v in items.values()):
        raise ValueError("題號或題幹已使用")
    reserved = {v["stem"] for f in ("mock-a","mock-b") for _,v in read_form(f)}
    archived = {stem_key(r["source_stem"]) for r in table(ROOT/"notes/2026-11-09-ceh-v13-mock-exams/items.csv")}
    if stem in reserved or stem in archived:
        raise ValueError("題幹與保留模考或來源題庫重疊")
    item = dict(unit=unit,module=unit[:3],stem=stem,keyword=options[letter],answer=letter,
                body=data["stem"]+"\n\n"+"\n".join(f"{k}. {options[k]}" for k in "ABCD"),
                key=f"{letter}. {options[letter]}\n\n{data['explanation']}\n"+
                    "\n".join(f"{k}. {v}" for k,v in data["distractors"].items())+"\n"+data["source"])
    db.execute("INSERT INTO variations VALUES(?,?)",(qid,json.dumps(item,ensure_ascii=False)))


if __name__ == "__main__":
    try:
        cli()
    except (ValueError, KeyError, OSError, sqlite3.Error) as exc:
        raise SystemExit(str(exc))
