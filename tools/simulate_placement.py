"""Simulate the pattern check of the placement test on invented learners. Usage: simulate_placement.py [learners]

Shows what the rules in docs/PLACEMENT_PLAN.md do if answers behave as assumed:
a known pattern is missed 10% of the time, an unknown one is produced by luck 5%.
It says nothing about real learners.
"""
import random, re, statistics as st, sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
SLIP, LUCK, N = .10, .05, int(sys.argv[1]) if len(sys.argv) > 1 else 2000

def table(path, cols):
    for l in (ROOT / path).read_text("utf-8").splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == cols: yield c

needs = {c[0]: [] if c[3] == "-" else [x.strip() for x in c[3].split(",")]
         for c in table("docs/CURRICULUM_MAP.md", 6) if re.fullmatch(r"g\d\d", c[0])}
units = [[x for x in c[2].replace(" ", "").split(",") if x[0] == "g"]
         for c in table("docs/UNIT_PLAN.md", 4) if re.fullmatch(r"u\d\d", c[0])]
LATER = {"g38", "g39", "g40"}                                 # asked in sitting 3
units = [u for u in ([g for g in u if g not in LATER] for u in units) if u]
band1 = [g for u in units for g in u]

def before(g, seen=None):
    seen = set() if seen is None else seen
    for n in needs.get(g, []):
        if n in needs and n not in seen: seen.add(n); before(n, seen)
    return seen

def learner(kind):
    if kind == "new": return set()
    if kind == "finished": return set(band1)
    if kind == "patchy": return {g for g in band1 if random.random() < .5}
    reach = random.randint(2, 10)                             # studied to here, with holes and stray later items
    return {g for i, u in enumerate(units) for g in u if random.random() < (.85 if i < reach else .1)}

class Run:
    def __init__(s, knows): s.knows, s.items, s.res = knows, 0, {}
    def ask(s, g):
        s.items += 1
        return random.random() < (1 - SLIP if g in s.knows else LUCK)
    def test(s, g, confirm):
        if g in s.res and s.res[g] != "likely": return s.res[g] == "yes"
        a = s.ask(g)
        if confirm == "wrong": ok = a or s.ask(g)             # one more chance after a miss
        elif confirm == "both":                               # best of three
            b = s.ask(g); ok = a if a == b else s.ask(g)
        else: ok = a
        s.res[g] = "yes" if ok else "no"
        return ok

def full(knows, confirm):
    r = Run(knows)
    for g in band1: r.test(g, confirm)
    return r

def locate(r, confirm):
    """Find a starting unit without asking about history: halve the range with one pattern per unit."""
    lo, hi = 0, len(units) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if r.test(units[mid][0], confirm): lo = mid
        else: hi = mid - 1
    return lo

def adaptive(knows, start, confirm, fails=2, floor=False):
    r = Run(knows)
    if start is None: start = locate(r, confirm)
    unit = lambda i: sum([r.test(g, confirm) for g in units[i]]) / len(units[i])
    i, misses = start, 0
    while i < len(units) and misses < fails:                  # climb until this many units in a row fail
        misses = 0 if unit(i) >= .5 else misses + 1; i += 1
    empty = 0
    for i in range(start - 1, -1, -1):                        # then go down, skipping what passes imply
        implied = set().union(*[before(g) for g, v in r.res.items() if v == "yes"] or [set()])
        got = []
        for g in reversed(units[i]):
            if g in implied and g not in r.res: r.res[g] = "likely"
            else: got.append(r.test(g, confirm))
        empty = empty + 1 if got and not any(got) else 0
        if floor and empty == 2: break
    return r

print(f"{len(band1)} patterns, {N} learners per row")
print(f"{'method':<34}{'learner':<10}{'questions (90th pct)':<22}{'gap called known':<18}{'gap only likely':<17}{'known called gap':<18}not reached")
for name, f in (("everything, one question", lambda k: full(k, None)), ("everything, retry misses", lambda k: full(k, "wrong")),
                ("everything, best of three", lambda k: full(k, "both")),
                ("fixed start at unit 5", lambda k: adaptive(k, 4, "wrong")),
                ("finds own start, stop after 2", lambda k: adaptive(k, None, "wrong", 2, True)),
                ("finds own start, stop after 1", lambda k: adaptive(k, None, "wrong", 1, True))):
    for kind in ("new", "studied", "patchy", "finished"):
        random.seed(1); q, fp, lk, fn, nr, gaps, known = [], 0, 0, 0, 0, 0, 0
        for _ in range(N):
            k = learner(kind); r = f(k); q.append(r.items)
            for g in band1:
                v = r.res.get(g)
                gaps += g not in k; known += g in k
                fp += v == "yes" and g not in k; lk += v == "likely" and g not in k; fn += v == "no" and g in k; nr += v is None
        pct = lambda a, b: f"{100*a/b:.0f}%" if b else "-"
        print(f"{name:<34}{kind:<10}{f'{st.mean(q):.0f} ({sorted(q)[int(.9*N)]})':<22}{pct(fp, gaps):<18}{pct(lk, gaps):<17}{pct(fn, known):<18}{pct(nr, N*len(band1))}")

print("\nWords: 95% margin when n words are sampled from a level (known share 70%)")
for size, lv in ((735, 1), (1100, 2)):
    print(f"level {lv}:", ", ".join(f"{n} words ±{196*(.21/n*(size-n)/(size-1))**.5:.0f} points" for n in (10, 20, 30, 40, 60)))
