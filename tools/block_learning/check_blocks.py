"""Offline regression checks. Synthetic answers and minutes live in a temporary directory."""
from argparse import Namespace
from datetime import date, timedelta
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from bank import HERE, PACK, ROOT, WEIGHTS, diagnostic, practice, read_form, stem_key, table
from build import FOLDER, SOURCE, generate, read_source, source_groups, verify
from mock_review import review
from study import catalog, connect, open_errors, prepare_baseline, remaining, save_answer, select, state

DAY = date(2026,12,8)
ITEMS = practice()


def reply(db,q,day,quality="reasoned",wrong=False):
    key = ITEMS[q]["answer"]
    choice = next(k for k in "ABCD" if k!=key) if wrong else key
    return save_answer(db,ITEMS,Namespace(q=q,choice=choice,confidence="medium",quality=quality,
                       reason="synthetic distinguishing criterion",objective="",parent=""),day)


def cli(db,*args):
    output = subprocess.run([sys.executable,str(HERE/"study.py"),"--db",str(db),*args],
                            check=True,text=True,capture_output=True)
    return output.stdout


def check():
    units = catalog()
    pages = generate(SOURCE)
    verify(pages)
    assert len(units)==149 and len(pages)==23
    archive = Path.home()/"Downloads"/(FOLDER+".zip")
    with TemporaryDirectory() as tmp, ZipFile(archive) as z:
        z.extractall(tmp)
        assert z.testzip() is None
        assert {p.relative_to(Path(tmp)/FOLDER).as_posix() for p in (Path(tmp)/FOLDER).rglob("*.md")}==set(pages)
        for name, txt in pages.items():
            assert txt==(PACK/name).read_text()==(Path(tmp)/FOLDER/name).read_text()
        rows, h, _, _, _, _ = read_source(SOURCE)
        assert sum(sum(s and k=="複習" for _,k,s in events) for events in h.values())==98
        assert sum(1 for r in table(HERE/"kairos-2026-12-08.tsv","\t") if r["status"]=="正文已核")==45
        groups = source_groups()
        assert all(g in rows for g in groups.values())
        import re
        for row in rows.values():
            pairs=re.findall(r"(M\d+-R?\d+) (\d+)%", row[4])
            assert pairs and all(u in units for u,_ in pairs) and sum(int(n) for _,n in pairs)==100
        form_stems={i["stem"] for i in ITEMS.values()}
        archive_stems={stem_key(r["source_stem"]) for r in table(ROOT/"notes/2026-11-09-ceh-v13-mock-exams/items.csv")}
        assert not form_stems & archive_stems
        for form in ("mock-a","mock-b"):
            base=dict(read_form(form))
            stems={r["stem"] for r in base.values()}
            assert len(stems)==125 and not stems & (form_stems|archive_stems)
            form_stems |= stems
            data=dict(form=form,start="2026-12-08T09:00:00+08:00",end="2026-12-08T13:00:00+08:00",
                      continuous=True,closed_book=True,unseen=True,key_reviewed=True,sole_week_session=True,
                      non_course_day=True,answers={q:v["answer"] for q,v in base.items()})
            r=review(data)
            assert r["eligible"] and r["correct"]==125 and tuple(r["domains"])==WEIGHTS
            assert not review(dict(data,continuous=False))["eligible"]
        dbfile=Path(tmp)/"synthetic.sqlite3"
        first=cli(dbfile,"menu")
        assert first==cli(dbfile,"menu") and len(re.findall(r"^### CEH26-",first,re.M))==18
        assert "**Answer:" not in first and "MOCK" not in first
        q=diagnostic(ITEMS)[0]
        cli(dbfile,"exclude",q,"synthetic prior exposure")
        revised=cli(dbfile,"menu")
        assert q not in revised and len(re.findall(r"^### CEH26-",revised,re.M))==18
        assert revised==cli(dbfile,"menu")
        q=re.findall(r"^### (CEH26-.*)$",revised,re.M)[0]
        cli(dbfile,"answer",q,"A","low","guess")
        assert q not in cli(dbfile,"resume") and "待加強" in cli(dbfile,"status")
        aliases=next((q,g) for q,g in groups.items() if q!=g)
        cli(dbfile,"source-seen",*aliases)
        assert "1/803" in cli(dbfile,"status")
        cli(dbfile,"time","240")
        assert "用完" in cli(dbfile,"menu")
        db=connect(Path(tmp)/"states.db")
        prepare_baseline(db,ITEMS)
        ids=diagnostic(ITEMS)
        first=ids[0]
        reply(db,first,DAY,"hold")
        prepare_baseline(db,ITEMS)
        assert first not in [r[0] for r in db.execute("SELECT q FROM baseline")]
        assert ITEMS[first]["unit"] not in state(db,DAY)
        for row in db.execute("SELECT q FROM baseline"):
            reply(db,row[0],DAY,"reasoned")
        assert not any(q in ids for q in select(db,ITEMS,units,DAY+timedelta(days=1),75,[])["practice"])
        unit="M17-R02"
        candidates=[q for q,v in ITEMS.items() if v["unit"]==unit and q not in ids]
        # A shortened return session resumes outstanding IDs from the original unit.
        open_ids=[q for q in ITEMS if ITEMS[q]["unit"]=="M17-R02" and q not in ids]
        unfinished={"title":"M17", "units":["M17-R02"], "practice":open_ids[:5], "review":[], "missing":[], "note":""}
        db.execute("INSERT INTO menus VALUES(?,?)",(DAY.isoformat(),json.dumps(unfinished)))
        later=select(db,ITEMS,units,DAY+timedelta(days=7),8,[])
        assert later["practice"]==open_ids[:2]
        # No unsubmitted learner response or mastery follows from menu creation.
        assert len(list(db.execute("SELECT q FROM attempts")))==37
        db.execute("DELETE FROM menus")
        db.execute("INSERT INTO bookmark VALUES(1,'M17-R02','憑證輪替')")
        resumed=select(db,ITEMS,units,DAY+timedelta(days=14),30,[])
        assert resumed["units"][0]=="M17-R02" and "憑證輪替" in resumed["note"]
        db2=connect(Path(tmp)/"mastery.db")
        reply(db2,candidates[0],DAY,wrong=True)
        for i in range(1,4):
            reply(db2,candidates[i],DAY+timedelta(days=i))
        assert not open_errors(db2) and state(db2,DAY+timedelta(days=3))[unit][0]=="暫時掌握"
        reply(db2,candidates[4],DAY+timedelta(days=9))
        assert state(db2,DAY+timedelta(days=9))[unit][0]=="穩定掌握"
        reply(db2,candidates[5],DAY+timedelta(days=10),"guess")
        assert state(db2,DAY+timedelta(days=10))[unit][:2]==("待加強", DAY+timedelta(days=11))
        db2.execute("INSERT INTO timebook VALUES(?,230,0)",(DAY.isoformat(),))
        assert remaining(db2,DAY+timedelta(days=1),True)==10
        assert remaining(db2,DAY+timedelta(days=7),True)==25
        db.close()
        db2.close()
    print("PASS: archive read-back, source allocations, deduplication, diagnostic coverage, mock isolation, "
          "same-day retry, exposed replacement, resume, held item, mastery/retests, course-day and ISO-week limits")


if __name__=="__main__":
    check()
