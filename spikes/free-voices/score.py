"""Summarise test_voices.py output. Usage: score.py <out dir>"""
import collections, json, sys
from pathlib import Path
from textdiff import cer, norm
D = {p.stem: json.loads(p.read_text("utf-8")) for p in sorted(Path(sys.argv[1]).glob("*.json"))}
for d in D.values():
    for r in d["rows"]: r["err"] = {k: cer(r["text"], h) for k, h in r["heard"].items()}
def best(r): return min(e[0] for e in r["err"].values())          # misheard by both
print("character error %: (zipformer / sensevoice); lines at least one recogniser got exactly right")
for v, d in D.items():
    out = [f"voice {v} speed-ratio {d['rtf']:.2f}"]
    for k in ("line", "sound", "slow"):
        R = [r for r in d["rows"] if r["kind"] == k]; n = sum(r["err"]["zipformer"][1] for r in R)
        out.append(f"{k} " + "/".join(f"{100*sum(r['err'][x][0] for r in R)/n:.1f}" for x in ("zipformer", "sensevoice"))
                   + f" exact {sum(best(r) == 0 for r in R)}/{len(R)}")
    P = [r for r in d["rows"] if r["kind"] == "pair"]
    w = lambda r: norm(r["text"])[4:-3]
    out.append(f"pairs heard {sum(any(w(r) + '입니' in norm(h) for h in r['heard'].values()) for r in P)}/{len(P)}")
    out.append(f"clipping {sum(r['peak'] >= .999 for r in d['rows'])}")
    print(" | ".join(out))
miss, heard = collections.Counter(), collections.defaultdict(collections.Counter)
for v, d in D.items():
    for r in d["rows"]:
        if best(r):
            miss[r["kind"], r["text"]] += 1
            heard[r["text"]].update(norm(h) for h in r["heard"].values())
print("\nmisheard by both recognisers, in how many voices")
for (k, t), n in miss.most_common(45): print(n, k, t, "->", ", ".join(f"{a}×{b}" for a, b in heard[t].most_common(3)))
