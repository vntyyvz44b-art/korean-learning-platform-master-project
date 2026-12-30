"""Write trial/questions.json from the placement questions. Needs: pyyaml"""
import json, re
from pathlib import Path
import yaml

ROOT = Path(__file__).parent.parent
GLOSS = dict(p.split("=") for p in """책=book|의자=chair|물=water|우유=milk|커피=coffee|동생=younger brother or sister|싫어하다=to dislike|언니=older sister (of a woman)
키=height|크다=big, tall|작다=small, short|누가=who (doing it)|친구=friend|오다=to come|제일=most|비싸다=expensive|가방=bag|오늘=today|일요일=Sunday|시간=time
가다=to go|먹다=to eat|공부하다=to study|만나다=to meet|읽다=to read|마시다=to drink|빵=bread|영화=film|보다=to watch, see|음악=music|좋아하다=to like (something)
좋다=to be good, liked|고양이=cat|집=home, house|월요일=Monday|학교=school|도서관=library|식당=restaurant|운동하다=to exercise|시=o'clock|분=minute|사과=apple
개=counter for things|명=counter for people|여기=here|앉다=to sit|비빔밥=bibimbap|잔=counter for cups, glasses|그릇=counter for bowls|덥다=hot (weather)|듣다=to listen
바쁘다=busy|모르다=to not know|춥다=cold (weather)|걷다=to walk|빠르다=fast|한국=Korea|내일=tomorrow|주말=weekend|사다=to buy|금요일=Friday|버스=bus|지하철=subway
선물=present|주다=to give|전화하다=to phone|방=room|수영하다=to swim|한국어=Korean language|하다=to do|저녁=evening, dinner|텔레비전=television|깨끗하다=clean|옷=clothes
예쁘다=pretty|어렵다=difficult|재미있다=fun, interesting|늦다=to be late|배=stomach|아프다=to hurt, be ill|병원=hospital, clinic|비=rain|우산=umbrella|쓰다=to use (an umbrella)
택시=taxi|타다=to ride, take|가게=shop|같이=together|점심=lunch|잘=well|맛있다=delicious|손=hand|씻다=to wash""".replace("\n", "|").split("|"))

def rows(path, cols):
    for l in (ROOT / path).read_text("utf-8").splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == cols: yield c

bank = yaml.safe_load((ROOT / "content/placement/patterns.yaml").read_text("utf-8"))
tested = {q["id"][:3] for q in bank["questions"]}
concepts = {c[0]: c for c in rows("docs/CURRICULUM_MAP.md", 6) if re.fullmatch(r"g\d\d", c[0])}
units = [{"id": c[0], "title": c[1], "concepts": [x for x in c[2].replace(" ", "").split(",") if x in tested]}
         for c in rows("docs/UNIT_PLAN.md", 4) if re.fullmatch(r"u\d\d", c[0])]
missing = {w for q in bank["questions"] for w in q["words"]} - GLOSS.keys()
assert not missing, missing
out = {"macros": bank["macros"], "units": [u for u in units if u["concepts"]],
       "needs": {g: [n.strip() for n in concepts[g][3].split(",") if n.strip() in tested] for g in sorted(tested)},
       "names": {g: concepts[g][1] for g in sorted(tested)}, "purpose": {g: concepts[g][4] for g in sorted(tested)},
       "questions": [{k: q[k] for k in ("id", "type", "ask", "line", "answer", "right", "near", "wrong", "shows") if k in q}
                     | {"words": [[w, GLOSS[w]] for w in q["words"]]} for q in bank["questions"]]}
(ROOT / "trial/questions.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
# Known judgements for tools/test_trial.mjs; not part of the page
json.dump({q["id"]: q["tests"] | {"never_wrong": bank["never_wrong"].get(q["id"], [])} for q in bank["questions"]},
          open(ROOT / "trial/test-answers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(out["questions"]), "questions,", len(out["units"]), "units")
