"""Check unit plan and unit files. Needs: pip install pyyaml kiwipiepy==0.26.0

Evidence: `attested` text must appear word for word in the cited dictionary entry;
`adapted` must cite an entry and state the change; each frame of a `composed` line
must occur in at least 3 different dictionary examples. `pending` is never shown.
Placement answers: every word form must be supported by dictionary examples or, for
polite and noun forms, by their parts. Passing means "supported by evidence", not "confirmed natural by a Korean speaker".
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

def check_line(where, x, allowed, max_level=2):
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
        if min(levels.get(k, 9) for k in (w, joined, joined + "다")) > max_level and w not in allowed and x.get("use") != "recognise-only":
            problems.append(f"{where}: word above level {max_level} not declared: {w}")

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

# Placement questions
words = collections.Counter()
for text in all_text:
    ws = [w.strip(".,!?\"'~… ") for w in text.replace("/", " ").split()]
    words.update(set(ws))
KINDS = ("right", "near", "wrong", "unsure")
starts = collections.Counter(w[:n] for w in words for n in range(2, len(w) + 1))
final = lambda w: (ord(w[-1]) - 0xAC00) % 28 > 0

def supported(w):
    """The dictionary's examples are mostly plain style, so judge polite and noun forms by their parts."""
    if words[w] >= MIN_HITS or (w[-1] == "요" and starts[w[:-1]] >= MIN_HITS): return True   # 더워요 by 더워-
    if w.endswith("으러") and starts[w[:-1]] >= MIN_HITS: return True                          # 읽으러 by 읽으-
    if (m := re.fullmatch(r"(.+?)(해요|했어요)", w)) and m[1] in levels and starts[m[1] + "했"] + starts[m[1] + "하"] >= MIN_HITS: return True
    if (m := re.fullmatch(r"(.+?)(으|)세요", w)) and (starts[m[1] + (m[2] or "시")] >= MIN_HITS or not m[2] and not final(m[1]) and starts[m[1]] >= MIN_HITS and (m[1] + "다" in levels or m[1].removesuffix("하") in levels)): return True   # 씻으세요 by 씻으-, 만드세요 by 만드시-
    if (m := re.fullmatch(r"(.+?[았었였했갔왔])어요", w)) and starts[m[1]] >= MIN_HITS: return True          # 길었어요 by 길었-
    if (m := re.fullmatch(r"(.+?)(하기|한|해야)", w)) and m[1] in levels and starts[m[1] + "하"] >= MIN_HITS: return True   # regular 하다 verbs
    m = re.fullmatch(r"(.+?)(이에요|예요|하고|보다)", w)
    return bool(m and m[1] in levels and (m[2] in ("하고", "보다") or final(m[1]) == (m[2] == "이에요")))

def judge(q, answer, macros):
    """right, near, wrong or unsure. `right` is tried first, so a mistake pattern cannot override it."""
    a = norm(answer)
    fill = lambda p: re.sub(r"\{(\w+)\}", lambda m: macros[m[1]], p)
    for kind in ("right", "near"):
        if kind in q and re.fullmatch(fill(q[kind]), a): return kind
    match = re.fullmatch if q.get("type") == "fill" else re.search
    return "wrong" if any(match(p, a) for p in q["wrong"]) else "unsure"

bank = yaml.safe_load((ROOT / "content/placement/patterns.yaml").read_text("utf-8"))
with open(ROOT / "content/placement/blueprint.csv", encoding="utf-8") as f:
    need = {r["concept"] for r in csv.DictReader(f) if r["sitting"] == "2"}
CAUSES = {"particle", "conjugation", "spelling", "word choice", "word order", "missing word", "register", "tense/aspect"}
per, seen_ids, tested = collections.Counter(), set(), collections.Counter()
taught_text = {norm(x["ko"]) for p in (ROOT / "content/units").glob("*.yaml")
               for u in [yaml.safe_load(p.read_text("utf-8"))] for x in u["dialogue"] + u["more_examples"]}
for q in bank["questions"]:
    where = f"placement {q['id']}"
    per[q["id"][:3]] += 1
    if q["id"] in seen_ids: problems.append(f"{where}: repeated id")
    seen_ids.add(q["id"])
    if norm(q["answer"]) in taught_text: problems.append(f"{where}: answer already appears in a lesson")
    if set(q["wrong"].values()) - CAUSES: problems.append(f"{where}: unknown error cause")
    # A mistake pattern that also fits a correct answer would condemn any correct variant not listed under "right"
    if q.get("type") != "fill":
        for a in [q["answer"], *q["tests"]["right"], *q["tests"].get("near", []), *bank["never_wrong"].get(q["id"], [])]:
            for p in q["wrong"]:
                if re.search(p, norm(a)): problems.append(f"{where}: mistake pattern {p!r} also fits {a}")
    for g, p in q.get("shows", {}).items():
        for a in [q["answer"], *q["tests"]["right"]]:
            if not re.search(p, norm(a)): problems.append(f"{where}: 'shows {g}' does not fit {a}")
    if q.get("type") == "fill" and q["line"].replace("___", q["tests"]["right"][0]) != q["answer"]:
        problems.append(f"{where}: gap and answer do not fit")
    if q.get("type") != "fill" and judge(q, q["answer"], bank["macros"]) != "right":
        problems.append(f"{where}: own answer not accepted")
    check_line(where, {"ko": q["answer"], "status": "composed", "frames": ["."]}, set(q.get("extra", [])), 1)
    stats["composed"] -= 1
    ws = [w.strip(".,!?") for w in q["answer"].split()]
    for w in ws:
        if not supported(w): problems.append(f"{where}: no support for '{w}'")
    for kind, examples in q["tests"].items():
        for a in examples:
            tested[kind] += 1
            got = judge(q, a, bank["macros"])
            if got != kind: problems.append(f"{where}: '{a}' judged {got}, expected {kind}")
    if not all(q["tests"].get(k) for k in ("right", "wrong", "unsure")): problems.append(f"{where}: missing test answers")
by_id = {q["id"]: q for q in bank["questions"]}
for i, examples in bank["never_wrong"].items():
    if i not in by_id: problems.append(f"placement {i}: no such question"); continue
    for a in examples:
        tested["natural alternatives"] += 1
        if judge(by_id[i], a, bank["macros"]) == "wrong": problems.append(f"placement {i}: natural answer judged wrong: {a}")
for c in need | set(per):
    if per[c] != 2 or c not in need: problems.append(f"placement: {c} has {per[c]} questions, needs 2 in sitting 2")

# Short practice: same rules as placement, plus hints, "other" answers and sentences kept unseen for reviews
practice_bank = yaml.safe_load((ROOT / "content/practice/patterns.yaml").read_text("utf-8"))
hints = practice_bank["hints"] | practice_bank["more_hints"]
gloss = dict(p.split("=") for p in practice_bank["glossary"].split("|"))
macros, used_hints, answers = practice_bank["macros"], set(), {norm(q["answer"]): q["id"] for q in bank["questions"] if q.get("type") != "fill"}
practice = collections.Counter()
for h, x in hints.items():
    if x["cause"] not in CAUSES: problems.append(f"practice hint {h}: unknown cause")
def judge_practice(q, a):
    k = judge(q, a, macros)
    if k in ("right", "near"): return k
    return "other" if "other" in q and judge({"right": q["other"], "wrong": {}}, a, macros) == "right" else k
for L in practice_bank["lessons"]:
    for i, x in enumerate(L["examples"], 1): check_line(f"practice {L['id']} example {i}", x | {"status": "attested"}, {"데"})
    for c in L["choose"]:
        practice["choose"] += 1
        if len(set(c["options"])) != len(c["options"]): problems.append(f"{c['id']}: repeated option")
        if c["id"] in seen_ids: problems.append(f"{c['id']}: repeated id")
        seen_ids.add(c["id"])
    for stage in ("forms", "make", "later"):
        for q in L[stage]:
            where = f"practice {q['id']}"; practice[stage] += 1
            if q["id"] in seen_ids or not q["id"].startswith(L["id"]): problems.append(f"{where}: bad or repeated id")
            seen_ids.add(q["id"])
            used_hints |= set(q["wrong"].values())
            for h in set(q["wrong"].values()) - set(hints): problems.append(f"{where}: no hint {h}")
            for w in set(q.get("words", [])) - set(gloss): problems.append(f"{where}: no meaning for {w}")
            t = {"right": [q["answer"]] + q["tests"].get("right", []), **{k: q["tests"].get(k, []) for k in ("near", "other", "wrong")}}
            if not t["wrong"]: problems.append(f"{where}: no wrong test answer")
            for kind, xs in t.items():
                for a in xs:
                    practice["answers tested"] += 1
                    if (got := judge_practice(q, a)) != kind: problems.append(f"{where}: '{a}' judged {got}, expected {kind}")
                    if kind != "wrong" and q.get("type") != "fill":
                        for p in q["wrong"]:
                            if re.search(p, norm(a)): problems.append(f"{where}: mistake pattern {p!r} also fits {a}")
            if q.get("type") == "fill": continue
            if stage != "forms":
                if norm(q["answer"]) in answers: problems.append(f"{where}: answer already used in {answers[norm(q['answer'])]}")
                answers[norm(q["answer"])] = q["id"]
                check_line(where, {"ko": q["answer"], "status": "composed", "frames": ["."]}, {"냉면", "한국어", "열두"}, 2); stats["composed"] -= 1
            for w in q["answer"].split():
                if not supported(w.strip(".,!?")) and not (w.rstrip(".?") in ("돼요",)): problems.append(f"{where}: no support for '{w}'")
for h in set(hints) - used_hints: problems.append(f"practice: hint {h} is never used")
print("practice:", dict(practice))

print(dict(+stats))
print("placement questions:", len(bank["questions"]), "answers tested:", dict(tested))
print(f"{len(problems)} problems")
print("\n".join(problems))
sys.exit(bool(problems))
