"""Build 23 portable Markdown files from the private source ZIP, then verify the archive."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from urllib.parse import unquote
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from bank import (BLUEPRINT, DOMAIN_NAMES, FORM_URL, HERE, PACK, ROOT, TOPICS, WEIGHTS,
                  diagnostic, domain, practice, read_form, stem_key, table)

SOURCE = ROOT / ".local/source/2026-12-08-block-learning/study-pack.zip"
DIGEST = "1939a5522964ad045246d29309b2b4b04ea08bda1e5b44a5576201db6b75c014"
INDEX, RULES, JOURNAL = "00-學習入口.md", "02-適應式排程.md", "03-學習紀錄範本.md"
FOLDER = "CEH-v13-Block-Learning"
ID = r"(?:EC|P[123])-Q\d{3}"


def source_groups():
    base = ROOT / "notes/2026-11-09-ceh-v13-mock-exams"
    prefixes = dict(BANK="EC", MOCK01="P1", MOCK02="P2", MOCK03="P3")
    ids = {r["id"]: f"{prefixes[r['source_set']]}-Q{int(r['source_number']):03d}"
           for r in table(base / "items.csv") if r["entry_kind"] == "numbered"}
    group = {q: q for q in ids.values()}
    for row in table(base / "duplicates.csv"):
        if row["id"] in ids and row["related_id"] in ids:
            a, b = sorted([ids[row["id"]], ids[row["related_id"]]])
            group[b] = a
    if len(group) != 916 or len(set(group.values())) != 803 or "P2-Q110" in group:
        raise ValueError("來源題幹群不符")
    return group


def read_source(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("來源快照不同，請先核對版本與對照")
    with ZipFile(path) as z:
        def member(prefix):
            return z.read(next(n for n in z.namelist() if n.startswith(prefix))).decode()
        rows = {}
        for line in member("03-題庫/01").splitlines():
            if re.match(r"^\| " + ID + r" \|", line):
                q, file, number, page, main, parts, selected = [x.strip() for x in line.strip("|").split("|")]
                if q in rows:
                    raise ValueError(q)
                rows[q] = (main.split("／")[0], file, number, page, parts, selected)
        history = defaultdict(list)
        for n in range(1, 61):
            menu = member(f"02-每日菜單/{n:02d}-")
            day = re.search(r"Day\d+-[AB]", menu)[0]
            for label in ("首讀", "複習"):
                line = re.search(r"^- " + label + "：(.*)", menu, re.M)
                for q in re.findall(ID, line[1] if line else ""):
                    history[q].append((day, label, n <= 27))
        course = member("04-教學教材/01")
        chapters = {m: title for m, title in re.findall(r"^## (M\d+) (.+)", course, re.M)}
        units = dict(re.findall(r"^- `(M\d+-R?\d+)`：(.+?)。附件", course, re.M))
        indexed = {uid for section in course.split("**網站索引**")[1:]
                   for uid in re.findall(r"`(?:CEH )?(M\d+-\d+)`", section.split("**附件單元**")[0], re.M)}
        notes = {l.split("|")[1].strip()[:3]: [x.strip() for x in l.split("|")[2:4]]
                 for l in member("04-教學教材/02").splitlines() if l.startswith("| M")}
    delivered = {q for q, h in history.items() if any(kind == "首讀" and sent for _, kind, sent in h)}
    fourteen = Counter(rows[q][0] for q, h in history.items() if any(d == "Day14-A" for d, _, _ in h))
    if len(delivered) != 519 or fourteen != {"M04": 2, "M05": 2, "M09": 6, "M13": 2, "M17": 12}:
        raise ValueError("歷史交付對照不同")
    if set(rows) != set(source_groups()) or len(units) != 149 or set(rows) != set(history):
        raise ValueError("來源索引不完整")
    return rows, history, chapters, units, indexed, notes


def form_link(qid, key=False):
    form = qid.split("-")[1].lower()
    return f"{FORM_URL}/{form}{'-key' if key else ''}.md#{qid.lower()}"


def feedback(qid, items):
    item = items[qid]
    misconception = next(r["misconception"] for r in table(HERE / "misconceptions.tsv","\t") if "CEH26-"+r["id"]==qid)
    other = next((q for q, x in items.items() if q != qid and x["unit"] == item["unit"]
                  and q not in diagnostic(items)), None)
    transfer = f"[{other}]({form_link(other)})" if other else "請教學者換用同單元、不同情境的未見題。"
    return (item["key"].replace("Coverage:", "來源題庫分類：") +
            f"\n\n課程對照 **{item['unit']}**。英文關鍵詞 **{item['keyword']}**。"
            f"\n\n容易混淆的地方　{misconception}"
            f"\n\n換例檢核：{transfer}（已看過就另換）。")


def generate(source):
    rows, history, chapters, units, indexed, notes = read_source(source)
    groups, items = source_groups(), practice()
    diag = diagnostic(items)
    route = json.loads((ROOT / "study-plan/core-route-2026-10-27.json").read_text())["units"]
    extra = {r["unit"]: r for r in table(HERE / "supplements.tsv", "\t")}
    web = {r["unit"]: r for r in table(HERE / "kairos-2026-12-08.tsv", "\t")}
    if set(web) != indexed or len(web) != 84:
        raise ValueError("Kairos 網站索引對照有誤")
    pages = {k: (PACK / k).read_text() for k in [RULES, JOURNAL]}
    index = ["# CEH v13｜區塊式學習入口",
             f"[開始診斷](#baseline) · [繼續上次學習]({JOURNAL}) · [依主題查找](#blocks)",
             "第一次使用請先打開一份私人紀錄。作答前保留選項、信心與理由，交卷後再讀解析。"
             "中途離開時記住下一題；熟悉的題幹請註記曝光並換題。",
             f"[選題與容量]({RULES}) · [Kairos 課程](https://learn.cs-kairos.com/courses/ceh/v13/) · [官方考綱]({BLUEPRINT})",
             '<a id="blocks"></a>\n## 依主題查找',
             "| Block | 考試領域 | 來源 ID | 曾交付首讀 ID |\n|---|---|---:|---:|"]
    for module, config in TOPICS.items():
        block = f"01-Blocks/{module}.md"
        d = domain(module)
        local = {q: row for q, row in rows.items() if row[0] == module}
        sent = sum(any(s and k == "首讀" for _, k, s in history[q]) for q in local)
        index.append(f"| [{module} {chapters[module]}]({block}) | D{d} {DOMAIN_NAMES[d-1]} | {len(local)} | {sent} |")
        pre = config["prerequisite"]
        prelink = "直接從本章開始" if pre == "—" else f"[{pre} {units[pre]}]({pre[:3]}.md#{pre.lower()})"
        text = [f"# {module}｜{chapters[module]}", f"[學習入口](../{INDEX}) · [私人紀錄範本](../{JOURNAL})",
                f"D{d} {DOMAIN_NAMES[d-1]}在知識考試占 {WEIGHTS[d-1]}/125 題。本章先備：{prelink}。",
                "## 開始閱讀", notes[module][0], "**自我檢核**　" + notes[module][1], "## 微單元與練習"]
        for uid, title in units.items():
            if uid[:3] != module:
                continue
            text.append(f'<a id="{uid.lower()}"></a>\n### {uid}｜{title}')
            linked = [q for q, it in items.items() if it["unit"] == uid]
            if uid in indexed:
                status = web[uid]["status"]
                url = web[uid]["url"]
                text.append(f"[Kairos 課次]({url})（{status}，2026-12-08）。")
            if uid in extra:
                text.extend(["附件補充精讀　" + extra[uid]["reading"], "換例檢核　" + extra[uid]["check"]])
            elif linked:
                text.append("附件補充精讀　" + items[linked[0]]["explanation"])
            else:
                raise ValueError(f"{uid} 缺補充教材")
            related = [f"[{q}]({row[0]}.md#source-{q.lower()})" for q,row in rows.items()
                       if row[0] != module and uid in re.findall(r"M\d+-R?\d+",row[4])]
            if related:
                text.append("其他 Block 的相關來源題位　" + "、".join(related))
            if linked:
                text.append("獨立章節練習　" + "、".join(f"[{q[-4:]}]({form_link(q)})" for q in linked))
        text.extend(["## 既有 161 單元閱讀路線對照",
                     "以下列出同章的相關閱讀範圍；微單元與既有課次各保留原編號。"])
        for unit, target in zip([u for u in route if u["module"] == module],
                                config["route_to_attachment"].split(), strict=True):
            related = ", ".join(module + "-" + x for x in target.split(","))
            if not all(uid in units for uid in related.split(", ")):
                raise ValueError(related)
            text.append(f"- {unit['unit_id']} {unit['title']} → {related}")
        text.extend(["## 考綱細項", f"按[官方考綱]({BLUEPRINT})原順序。每項有可追溯的本人作答後，在私人紀錄填入細項與證據。"])
        for i, name in enumerate(config["blueprint_objectives_zh"].split("｜"), 1):
            text.append(f"- {module}.{i:02d}　{name}")
        text.extend(["## 來源題庫與歷史交付",
                     "同群以代表 ID 查找；不同來源各保留自己的選項與標答。✓ 表示 12/08 前已交付，○ 表示當時預排。"
                     "「選編」可由原 Study Pack 的 03-題庫查閱。百分比是附件的概念分配。",
                     "|來源 ID|原檔、題號、頁|微單元與比重|題幹群|歷史菜單|選編|\n|---|---|---|---|---|---|"])
        for q, (_, file, n, page, parts, selected) in local.items():
            places = "、".join(f"{day} {kind}{'✓' if delivered else '○'}" for day, kind, delivered in history[q])
            text.append(f'| <a id="source-{q.lower()}"></a>{q} | {file} #{n}，{page} | {parts} | {groups[q]} | {places} | {selected} |')
        text.append("## 診斷解析（交卷後開啟）")
        for q in diag:
            if items[q]["module"] == module:
                text.extend([f'<a id="{q.lower()}"></a>\n### {q}', feedback(q, items)])
        pages[block] = markdown(text)
    index.extend(["**合計**　20 Blocks、149 個附件微單元、916 個來源 ID、803 個題幹群。"
                  "截至 12/08 已交付 27 份舊菜單，涵蓋 519 個首讀 ID。", '<a id="baseline"></a>\n## 開始 36 題跨領域診斷',
                  "每次只看要回答的題目。可分次閉卷完成，記下題號、A–D、信心、猜測／提示與一句理由。"
                  "已看過同題時，從同模組尚未曝光且尚未排入本卷的章節題替換，記下替換關係。"
                  "本卷共 36 題可直接離線作答；兩份各 125 題的保留模考另行開卷。"])
    for i, q in enumerate(diag, 1):
        index.append(f"### {i:02d} · {q}\n\n{items[q]['body']}")
    index.extend(["## 批改與續讀", "先固定首答，再開啟相應解析。"])
    for q in diag:
        index.append(f"- [{q} 解析](01-Blocks/{items[q]['module']}.md#{q.lower()})")
    pages[INDEX] = markdown(index)
    return pages


def markdown(parts):
    # Keep adjacent table rows and bullet lists in the same Markdown block.
    output = ""
    previous = ""
    for part in parts:
        kind = part[0] if part.startswith(("|", "- ")) else ""
        output += ("\n" if kind and kind == previous else "\n\n") + part
        previous = kind
    return output.strip() + "\n"


def verify(pages):
    if len(pages) != 23:
        raise ValueError("應有 23 份 Markdown")
    for name, content in pages.items():
        for target in re.findall(r"\[[^\]\n]+\]\(([^ )]+)\)", content):
            if target.startswith(("https://", "http://")):
                continue
            path, _, fragment = unquote(target).partition("#")
            import posixpath
            key = posixpath.normpath(posixpath.join(posixpath.dirname(name), path)) if path else name
            if key not in pages or (fragment and f'id="{fragment}"' not in pages[key]):
                raise ValueError(f"{name} → {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path, default=Path.home() / "Downloads" / (FOLDER + ".zip"))
    args = parser.parse_args()
    pages = generate(args.source)
    verify(pages)
    for name, content in pages.items():
        path = PACK / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_text() != content:
            path.write_text(content)
    with TemporaryDirectory(dir=args.output.parent) as tmp:
        zip_path = Path(tmp) / "pack.zip"
        with ZipFile(zip_path, "w") as archive:
            for name, body in sorted(pages.items()):
                info = ZipInfo(f"{FOLDER}/{name}")
                archive.writestr(info, body.encode(), compress_type=ZIP_DEFLATED)
        with ZipFile(zip_path) as archive:
            if archive.testzip() or len(archive.namelist()) != len(pages):
                raise ValueError("ZIP verification")
            archive.extractall(tmp)
        for name, body in pages.items():
            if (Path(tmp) / FOLDER / name).read_text() != body:
                raise ValueError(name)
        zip_path.replace(args.output)
    print(args.output, sha256(args.output.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
