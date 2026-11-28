# -*- coding: utf-8 -*-
"""How many Fermat curves does a curve-product construction need?

A product of k Fermat curves carries characters of level at most 3k.  So the
fraction of dim_Q covered by k curves is the fraction with level <= 3k.
Prints the full level distribution and the cumulative coverage.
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

def table(n, m):
    r = scan(m, n, store=True)
    cnt, dim = Counter(), Counter()
    for a in r["stable"]:
        lv = len(set(a))
        cnt[lv] += 1
        dim[lv] += orbit_size(a)
    assert sum(dim.values()) == r["dim_q"], (n, m)
    print("n=%d m=%d  stable=%d  dim_Q=%d  max_level=%d" % (
        n, m, r["nstab"], r["dim_q"], max(cnt)))
    for lv in sorted(cnt):
        print("   level %2d : %8d types  %15d dims  %8.4f%%" % (
            lv, cnt[lv], dim[lv], 100.0 * dim[lv] / r["dim_q"]))
    p = n // 2
    for k in range(1, p + 1):
        cut = 3 * k
        cov = sum(v for lv, v in dim.items() if lv <= cut)
        print("   %d curve(s): level <= %2d -> %15d / %d = %.4f%%" % (
            k, cut, cov, r["dim_q"], 100.0 * cov / r["dim_q"]))
    return r

def main():
    for n, m in [(4, 44), (6, 44)]:
        table(n, m)
        print()
    print("H2_CURVES_OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())