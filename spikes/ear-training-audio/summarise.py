"""Summarise cut_*.json. Usage: summarise.py <data dir>"""
import glob, json, statistics as st, sys
A = sum((json.load(open(f)) for f in sorted(glob.glob(sys.argv[1] + "/cut_*.json"))), [])
print(len(A), "clips; opening word recognised exactly in", sum(a["ok"] for a in A))
for name, s in (("plain", "ㄱㄷㅂㅈ"), ("aspirated", "ㅋㅌㅍㅊ"), ("tense", "ㄲㄸㅃㅉ")):
    for g in ("FEMALE", "MALE"):
        B = [a for a in A if a["c"] in s and a["g"] == g and a["ok"] and a["snr"] > 25]
        F = [a["f0"] for a in B if a["f0"]]; L = [a["lag"] for a in B if a["lag"] is not None]
        print(name, g, len(B), "clips; median pitch", round(st.median(F)), "Hz; median delay before voicing", round(st.median(L)), "ms")
