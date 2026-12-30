"""Check the foundation graph in docs/CURRICULUM_MAP.md. Exits 1 on any problem.

Checks unknown or duplicate ids, loops, band order, and that every level 1-2 item
of the national standard is covered in the matching band.
"""
import csv, re, sys
from pathlib import Path

root = Path(__file__).parent.parent
text = (root / "docs/CURRICULUM_MAP.md").read_text("utf-8")
with open(root / "data/reference/standard_grammar.csv", encoding="utf-8") as f:
    standard = {r["no"]: (int(r["level"]), r["form"]) for r in csv.DictReader(f)}
nodes, problems, covered = {}, [], {}
for line in text.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 6 and re.fullmatch(r"[a-z]\d{2}", cells[0]):
        if cells[0] in nodes:
            problems.append(f"duplicate id {cells[0]}")
        needs = [] if cells[3] == "-" else [n.strip() for n in cells[3].split(",")]
        nodes[cells[0]] = (int(cells[2]), needs)
        if cells[5] != "-":
            for n in cells[5].split(","):
                covered.setdefault(n.strip(), []).append(int(cells[2]))
if not nodes:
    problems.append("no concepts found")

for cid, (band, needs) in nodes.items():
    for n in needs:
        if n not in nodes:
            problems.append(f"{cid} needs unknown {n}")
        elif nodes[n][0] > band:
            problems.append(f"{cid} (band {band}) needs {n} from later band {nodes[n][0]}")

for no, (level, form) in standard.items():
    if level <= 2 and level not in covered.get(no, []):
        problems.append(f"standard item {no} {form} (level {level}) not covered in band {level}")
for no in covered.keys() - standard.keys():
    problems.append(f"unknown standard item {no}")

with open(root / "content/placement/blueprint.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
asked = [r["concept"] for r in rows]
problems += [f"placement: {c} missing" for c in nodes if c not in asked]
problems += [f"placement: {c} unknown or repeated" for c in set(asked) if c not in nodes or asked.count(c) > 1]
problems += [f"placement: {r['concept']} incomplete" for r in rows if r["sitting"] not in "23456" or not all(r.values())]

done, active = set(), set()
def visit(c, path):
    if c in active:
        problems.append("loop: " + " > ".join(path + [c]))
    elif c in nodes and c not in done:
        active.add(c)
        for n in nodes[c][1]:
            visit(n, path + [c])
        active.discard(c)
        done.add(c)
for c in nodes:
    visit(c, [])

n_std = sum(level <= 2 for level, _ in standard.values())
print(f"{len(nodes)} concepts, {n_std} standard items required, {len(problems)} problems")
print("\n".join(problems))
sys.exit(bool(problems))
