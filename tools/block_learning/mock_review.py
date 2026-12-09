"""Grade an administered closed-book form from a private response sheet."""
import argparse
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from bank import ROOT, WEIGHTS, domain, practice, read_form, stem_key, table


def review(data):
    form = data["form"]
    if form not in ("mock-a", "mock-b"):
        raise ValueError("試卷須為 mock-a 或 mock-b")
    if not all(isinstance(data.get(k),str) for k in ("start","end")):
        raise ValueError("請先填寫兩個含時區的實際起迄時間")
    start, end = [datetime.fromisoformat(data[k]) for k in ("start", "end")]
    if not start.tzinfo or not end.tzinfo or end <= start:
        raise ValueError("起迄需含時區，交卷時間需晚於開始")
    elapsed = (end-start).total_seconds()/60
    nominal = dict(read_form(form))
    substitutions = data.get("replacements", {})
    if not set(substitutions).issubset(nominal):
        raise ValueError("替換題位需屬於本卷")
    reserved = {v["stem"] for f in ("mock-a","mock-b") for _, v in read_form(f)}
    reserved.update(v["stem"] for v in practice().values())
    reserved.update(stem_key(r["source_stem"]) for r in table(ROOT/"notes/2026-11-09-ceh-v13-mock-exams/items.csv"))
    replacement_stems = set()
    for qid, sub in substitutions.items():
        key = sub["answer"]
        stem = stem_key(sub["stem"])
        options = sub["options"]
        if (not stem or stem in reserved or stem in replacement_stems or key not in list("ABCD")
                or sub["domain"] != domain(nominal[qid]["module"])
                or set(options) != set("ABCD") or len(set(options.values())) != 4
                or not all(isinstance(v,str) and v.strip() for v in options.values())
                or not (sub["source"].strip() and sub["rationale"].strip())
                or sub["independently_reviewed"] is not True or sub["unseen"] is not True):
            raise ValueError(f"{qid} 需已查核、獨立、同領域且未曝光的替換題")
        replacement_stems.add(stem)
        nominal[qid] = dict(nominal[qid],answer=key)
    answers = data["answers"]
    if set(answers) != set(nominal) or any(a not in [*'ABCD',None] for a in answers.values()):
        raise ValueError("必須列出全部 125 個題號；空答用 null")
    choices = Counter()
    mistakes = []
    for q, item in nominal.items():
        if item["answer"] == answers[q]:
            choices[domain(item["module"])] += 1
        else:
            mistakes.append(q)
    guards = ("continuous","closed_book","unseen","key_reviewed","sole_week_session","non_course_day")
    if any(type(data.get(k)) is not bool for k in guards):
        raise ValueError("需逐項填寫試卷與施測條件 true / false")
    eligible = all(data[k] for k in guards) and elapsed <= 240
    return dict(form=form, week=start.astimezone(ZoneInfo("Asia/Taipei")).strftime("%G-W%V"),
                replacement_stems=replacement_stems, eligible=eligible, correct=125-len(mistakes), minutes=elapsed,
                domains=[choices[d] for d in range(1,10)], corrections=mistakes)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sheets",nargs="*",type=Path)
    p.add_argument("--blank", choices=("mock-a","mock-b"))
    args = p.parse_args()
    if args.blank:
        sheet = {"form":args.blank, "start":None,"end":None,
                 **dict.fromkeys(("continuous","closed_book","unseen","key_reviewed","sole_week_session","non_course_day")),
                 "replacements":{}, "answers":{q:None for q,_ in read_form(args.blank)}}
        print(json.dumps(sheet,indent=2))
        return
    if not args.sheets:
        p.error("請提供私人作答檔或 --blank")
    reports = [review(json.loads(path.read_text())) for path in args.sheets]
    for r in reports:
        print(r["form"], f"{r['correct']}/125", f"{r['minutes']:g} 分鐘",
              "完整閉卷" if r["eligible"] else "練習紀錄", "領域答對",r["domains"],
              "待訂正",", ".join(r["corrections"]) or "無")
    if len(reports)==2 and {r['form'] for r in reports}=={'mock-a','mock-b'} and len({r['week'] for r in reports})==2:
        passed = reports[0]["replacement_stems"].isdisjoint(reports[1]["replacement_stems"]) and all(r["eligible"] and r["correct"]/125>=.85 for r in reports)
        for i,total in enumerate(WEIGHTS):
            hits=sum(r["domains"][i] for r in reports)
            passed &= hits/(2*total)>=.80 and 2*total>=10
            print(f"D{i+1} {hits}/{2*total}")
        print("兩卷分數門檻", "達標" if passed else "待補強",
              "；考綱細項覆蓋及錯題複測另查私人紀錄。")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError) as exc:
        raise SystemExit(str(exc))
