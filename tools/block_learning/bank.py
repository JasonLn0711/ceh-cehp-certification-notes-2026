"""Read the existing keyed original forms and the editorial topic crosswalk."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PACK = ROOT / "study-plan/block-learning"
FORMS = ROOT / "assessments/practice-bank"
sys.path.insert(0, str(FORMS))
from check import DOMAIN, sections

WEIGHTS = (7, 21, 19, 30, 18, 6, 12, 6, 6)
DIAGNOSTIC = (2, 6, 5, 9, 5, 2, 3, 2, 2)
DOMAIN_NAMES = "倫理與資安概論 偵察技術 系統安全 網路與邊界安全 Web應用安全 無線安全 行動平台與IoT／OT 雲端安全 密碼學".split()
BLUEPRINT = "https://cert.eccouncil.org/wp-content/uploads/2024/04/CEH-Exam-Blueprint-v5.pdf"
FORM_URL = "https://github.com/JasonLn0711/ceh-cehp-certification-notes-2026/blob/67bfb7ae016fb2eec0b2643c45df751e057749dc/assessments/practice-bank"


def table(path, delimiter=","):
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter=delimiter))


TOPICS = {r["module"]: r for r in table(HERE / "topics.tsv", "\t")}


def domain(module):
    return DOMAIN[int(module[1:]) - 1]


def stem_key(stem):
    return re.sub(r"\W+", " ", stem.casefold()).strip()


def read_form(name):
    questions = sections((FORMS / (name + ".md")).read_text())
    keys = dict(sections((FORMS / (name + "-key.md")).read_text()))
    for qid, body in questions:
        key = keys[qid].strip()
        letter, keyword = re.search(r"\*\*Answer: ([A-D]) — (.+)\*\*", key).groups()
        module = re.search(r"Coverage: (M\d+);", key)[1]
        text = body.strip().split("\nChoice:")[0].strip()
        yield qid, dict(module=module, body=text, stem=stem_key(text.split("\n\n")[0]),
                        key=key, answer=letter, keyword=keyword, explanation=key.split("\n\n")[1])


def practice():
    items = {}
    for m, row in TOPICS.items():
        for (qid, item), suffix in zip(read_form(m.lower()), row["practice_to_attachment"].split(), strict=True):
            items[qid] = dict(item, unit=f"{m}-{suffix}")
    return items


def diagnostic(items, excluded=()):
    per_module = []
    blocked = set(excluded)
    for module, row in TOPICS.items():
        chosen = []
        for n in row["diagnostic"].split():
            preferred = f"CEH26-{module}-Q{int(n):03d}"
            unit = items[preferred]["unit"]
            options = [q for q in items if items[q]["module"] == module and q not in blocked]
            if not options:
                raise ValueError(f"{module} 需要另備未曝光的診斷題")
            qid = min(options, key=lambda q: (q != preferred, items[q]["unit"] != unit, q))
            chosen.append(qid)
            blocked.add(qid)
        per_module.append(chosen)
    ids = [group[i] for i in range(max(map(len, per_module))) for group in per_module if i < len(group)]
    counts = Counter(domain(items[q]["module"]) for q in ids)
    if tuple(counts[d] for d in range(1, 10)) != DIAGNOSTIC:
        raise ValueError("診斷題配比與考綱設定不同")
    return ids
