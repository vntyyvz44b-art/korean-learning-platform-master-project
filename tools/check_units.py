"""Check unit plan and unit files. Needs: pip install pyyaml kiwipiepy==0.26.0

Evidence: `attested` text must appear word for word in the cited dictionary entry;
`adapted` must cite an entry and state the change; each frame of a `composed` line
must occur in at least 3 different dictionary examples. `pending` is never shown.
Passing means "supported by evidence", not "confirmed natural by a Korean speaker".
"""
import collections, csv, gzip, re, sys
from pathlib import Path
import yaml
from kiwipiepy import Kiwi

ROOT = Path(__file__).parent.parent
MIN_HITS = 3
problems, stats = [], collections.Counter()

corpus = collections.defaultdict(list)
with gzip.open(ROOT / "data/reference/krdict/examples.tsv.gz", "rt", encoding="utf-8") as f:
    for line in f:
        entry, _, _, text = line.rstrip("\n").split("\t")
        corpus[entry].append(text)
all_text = [t for ts in corpus.values() for t in ts]

levels = {}
with open(ROOT / "data/reference/standard_vocabulary.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        for w in re.split(r"[/∙·‧・]", r["word"]):
            w = re.sub(r"\d+", "", w).strip()
            levels[w] = min(levels.get(w, 9), int(r["level"]))
kiwi = Kiwi()

def table(path, columns):
    for line in (ROOT / path).read_text("utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == columns:
            yield cells

concepts = {c[0]: (c[2], [] if c[3] == "-" else c[3].split(","))
            for c in table("docs/CURRICULUM_MAP.md", 6) if re.fullmatch(r"[a-z]\d{2}", c[0])}

# Unit plan
taught = {}
for unit, _, cs, _ in (c for c in table("docs/UNIT_PLAN.md", 4) if re.fullmatch(r"u\d{2}", c[0])):
    cs = [c.strip() for c in cs.split(",")]
    for c in cs:
        if c in taught:
            problems.append(f"{unit}: {c} already taught in {taught[c]}")
        taught[c] = unit
    for c in cs:
        for need in concepts.get(c, ("", []))[1]:
            need = need.strip()
            if concepts[need][0] != "0" and need not in taught:
                problems.append(f"{unit}: {c} needs {need}, not taught yet")
for c, (band, _) in concepts.items():
    if band == "1" and c not in taught:
        problems.append(f"band 1 concept {c} is in no unit")

def norm(s):
    return re.sub(r"[\s.,!?~…'\"]", "", s)

def check_line(where, x, allowed):
    stats[x["status"]] += 1
    ko, status = x["ko"], x["status"]
    if status == "pending":
        if not x.get("reason"):
            problems.append(f"{where}: pending without reason")
        return
    if status in ("attested", "adapted") and str(x.get("src")) not in corpus:
        problems.append(f"{where}: unknown source {x.get('src')}")
    elif status == "attested" and not any(ko.rstrip(".?!") in t for t in corpus[str(x["src"])]):
        problems.append(f"{where}: not word for word in {x['src']}: {ko}")
    elif status == "adapted" and not x.get("change"):
        problems.append(f"{where}: adapted without saying what changed")
    elif status == "composed":
        if not x.get("frames"):
            problems.append(f"{where}: composed without frames")
        for fr in x.get("frames", []):
            hits = sum(bool(re.search(fr, t)) for t in all_text)
            if hits < MIN_HITS:
                problems.append(f"{where}: frame '{fr}' has only {hits} example(s): {ko}")
    elif status not in ("attested", "adapted"):
        problems.append(f"{where}: unknown status {status}")
    toks = kiwi.tokenize(ko, normalize_coda=False)
    if norm(kiwi.join(toks)) != norm(ko):
        problems.append(f"{where}: spelling/conjugation check: {ko} -> {kiwi.join(toks)}")
    for i, t in enumerate(toks):
        tag = t.tag.split("-")[0]
        if tag not in ("NNG", "NNP", "NNB", "NP", "VV", "VA", "MAG", "MM"):
            continue
        w = t.form + ("다" if tag in ("VV", "VA") else "")
        joined = t.form + (toks[i + 1].form if i + 1 < len(toks) else "")  # 선생+님, 친절+하(다)
        if min(levels.get(k, 9) for k in (w, joined, joined + "다")) > 2 and w not in allowed and x.get("use") != "recognise-only":
            problems.append(f"{where}: word above level 2 not declared: {w}")

def check_answers(where, x):
    if "accept" not in x:
        return
    stats["answer patterns"] += 1
    fits = lambda s: bool(re.fullmatch(x["accept"], norm(s)))
    for s in x["ok"]:
        stats["answers tested"] += 1
        if not fits(s):
            problems.append(f"{where}: valid answer rejected: {s}")
    for s in x["bad"]:
        stats["answers tested"] += 1
        if fits(s):
            problems.append(f"{where}: wrong answer accepted: {s}")

for path in sorted((ROOT / "content/units").glob("*.yaml")):
    u = yaml.safe_load(path.read_text("utf-8"))
    allowed = set(u["extra_words"]) | set(u["names"])
    for c in u["concepts"]:
        if c not in concepts:
            problems.append(f"{u['id']}: unknown concept {c}")
        elif concepts[c][0] != "0" and taught.get(c, "u99") > u["id"]:
            problems.append(f"{u['id']}: uses {c} before {taught.get(c)}")
    for part in ("dialogue", "more_examples"):
        for i, x in enumerate(u[part], 1):
            check_line(f"{u['id']} {part} {i}", x, allowed)
    for x in u["exercises"] + u["retest"]:
        check_answers(x.get("id", u["id"] + " retest"), x)

print(dict(stats))
print(f"{len(problems)} problems")
print("\n".join(problems))
sys.exit(bool(problems))
