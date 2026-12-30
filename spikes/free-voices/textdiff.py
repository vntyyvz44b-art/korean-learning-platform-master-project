"""Compare what was asked for with what a recogniser heard."""
import re
import numpy as np

def norm(s):
    s = re.sub(r"[\s,.]", "", s)                       # recognisers may write numbers as digits
    for a, b in (("12000", "만이천"), ("만2천", "만이천"), ("16", "십육"), ("1200", "천이백")): s = s.replace(a, b)
    return re.sub(r"[^가-힣0-9]", "", s)

def cer(ref, hyp):
    r, h = norm(ref), norm(hyp); d = np.arange(len(h) + 1)
    for i, a in enumerate(r, 1):
        p, d = d, np.zeros(len(h) + 1, int); d[0] = i
        for j, b in enumerate(h, 1): d[j] = min(p[j] + 1, d[j-1] + 1, p[j-1] + (a != b))
    return d[-1], len(r)
