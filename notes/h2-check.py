# -*- coding: utf-8 -*-
"""Recompute every number the H2 ledger quotes.

Loop protocol: after any change to the ledger, run this file; if a number moved,
the ledger is stale and must be edited before committing.
"""
import os, runpy, sys
from collections import Counter
from math import factorial

HERE = os.path.dirname(os.path.abspath(__file__))
h = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
scan = h["scan"]

def orbit_size(a):
    d = 1
    for v in Counter(a).values():
        d *= factorial(v)
    return factorial(len(a)) // d

def curve_bound(n):
    """A product of p Fermat curves carries characters supported on at most 3p
    coordinates, hence level <= 3p."""
    return 3 * (n // 2)

def main():
    cases = [(4, 5), (4, 7), (4, 44), (6, 5), (6, 44)]
    print("n  m   stable   dim_Q        level<=3p: types/dim   share")
    for n, m in cases:
        r = scan(m, n, store=True)
        cnt = Counter()
        dim = Counter()
        for a in r["stable"]:
            lv = len(set(a))
            cnt[lv] += 1
            dim[lv] += orbit_size(a)
        assert sum(dim.values()) == r["dim_q"], (n, m)
        b = curve_bound(n)
        okdim = sum(v for lv, v in dim.items() if lv <= b)
        okt = sum(v for lv, v in cnt.items() if lv <= b)
        print("%d  %-4d %-7d %-11d %d/%d  %d/%d  %.6f%%" % (
            n, m, r["nstab"], r["dim_q"], okt, r["nstab"], okdim, r["dim_q"],
            100.0 * okdim / r["dim_q"]))
        print("      levels:", " ".join("%d:%d" % (lv, cnt[lv]) for lv in sorted(cnt)))
    print("H2_NUMBERS_OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())