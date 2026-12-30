"""Write practice/lessons.json from content/practice/patterns.yaml. Needs: pyyaml"""
import json
from pathlib import Path
import yaml

ROOT = Path(__file__).parent.parent
src = yaml.safe_load((ROOT / "content/practice/patterns.yaml").read_text("utf-8"))
gloss = dict(p.split("=") for p in src["glossary"].split("|"))
tests, lessons = {}, []
for L in src["lessons"]:
    out = {k: L[k] for k in ("id", "title", "job", "form_ask", "rule", "watch", "choose")}
    out["examples"] = [{"ko": e["ko"], "en": e["en"]} for e in L["examples"]]
    for stage in ("forms", "make", "later"):
        out[stage] = []
        for q in L[stage]:
            tests[q["id"]] = {"right": [q["answer"]] + q["tests"].get("right", []), **{k: q["tests"].get(k, []) for k in ("near", "other", "wrong")}}
            out[stage].append({k: v for k, v in q.items() if k not in ("tests", "words")} | {"words": [[w, gloss[w]] for w in q.get("words", [])]})
    lessons.append(out)
hints = {k: v["text"] for k, v in (src["hints"] | src["more_hints"]).items()}
(ROOT / "practice/lessons.json").write_text(json.dumps({"macros": src["macros"], "hints": hints, "lessons": lessons}, ensure_ascii=False, indent=1), "utf-8")
(ROOT / "practice/test-answers.json").write_text(json.dumps(tests, ensure_ascii=False, indent=0), "utf-8")
print(len(lessons), "lessons,", len(tests), "typed questions")
