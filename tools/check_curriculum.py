"""Check the foundation graph in docs/CURRICULUM_MAP.md. Exits 1 on any problem."""
import re, sys
from pathlib import Path

text = (Path(__file__).parent.parent / "docs/CURRICULUM_MAP.md").read_text("utf-8")
nodes, problems = {}, []
for line in text.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 5 and re.fullmatch(r"[a-z]\d{2}", cells[0]):
        if cells[0] in nodes:
            problems.append(f"duplicate id {cells[0]}")
        needs = [] if cells[3] == "-" else [n.strip() for n in cells[3].split(",")]
        nodes[cells[0]] = (int(cells[2]), needs)
if not nodes:
    problems.append("no concepts found")

for cid, (band, needs) in nodes.items():
    for n in needs:
        if n not in nodes:
            problems.append(f"{cid} needs unknown {n}")
        elif nodes[n][0] > band:
            problems.append(f"{cid} (band {band}) needs {n} from later band {nodes[n][0]}")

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

print(f"{len(nodes)} concepts, {len(problems)} problems")
print("\n".join(problems))
sys.exit(bool(problems))
