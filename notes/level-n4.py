# -*- coding: utf-8 -*-
"""Level distribution of stable types for X^4_m (level = number of distinct entries).

A stable type of level 1 or 2 is the shadow of a construction that uses at most
two Fermat curves; higher level needs a genuinely higher-dimensional source.
"""
import os, runpy, sys
from collections import Counter
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))
h = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
scan = h["scan"]

def orbit_size(a):
    c = Counter(a)
    d = 1
    for v in c.values():
        d *= factorial(v)
    return factorial(len(a)) // d

def main(levels):
    for m in levels:
        r = scan(m, 4, store=True)
        buck = Counter()
        dims = Counter()
        for a in r["stable"]:
            lv = len(set(a))
            buck[lv] += 1
            dims[lv] += orbit_size(a)
        tot = sum(dims.values())
        assert tot == r["dim_q"], (m, tot, r["dim_q"])
        row = " ".join("%d:%d/%d" % (lv, buck[lv], dims[lv]) for lv in sorted(buck))
        print("m=%d stable=%d dim_q=%d | %s" % (m, r["nstab"], r["dim_q"], row))
        small = sum(v for lv, v in dims.items() if lv <= 2)
        print("   level<=2 covers %d of %d = %.6f%%" % (small, tot, 100.0 * small / tot))
    print("LEVEL_OK")
    return 0

if __name__ == "__main__":
    args = [int(x) for x in sys.argv[1:]] or [5, 7, 44]
    sys.exit(main(args))