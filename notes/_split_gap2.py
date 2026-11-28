# -*- coding: utf-8 -*-
"""Try the (P1)-type route on the ten resisting types: split 2+4 with the
2-block a B^0 character (a, m-a) and the 4-block a surface Hodge character."""
import os, runpy, sys
from math import factorial
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__))
mod = runpy.run_path(os.path.join(D, "h2-split.py"))
surface_set, split_ok, orbit_size, scan = mod["surface_set"], mod["split_ok"], mod["orbit_size"], mod["scan"]

m = 44
S = surface_set(m)
r = scan(m, 4, store=True)
bad = [a for a in r["stable"] if not split_ok(a, S, m)]

def part24(a):
    """all ways to split multiset a into a 2-multiset and a 4-multiset"""
    from itertools import combinations
    idx = range(6)
    out = set()
    for c in combinations(idx, 2):
        left = tuple(sorted(a[i] for i in c))
        right = tuple(sorted(a[i] for i in idx if i not in c))
        out.add((left, right))
    return out

def closed_by_p1(a):
    for left, right in part24(a):
        # B^0 character: (x, m-x) with x in 1..m-1  (all of them are Hodge)
        # the 2-block must be exactly such a pair
        if left[0] + left[1] != m:
            continue
        if right in S:
            return True
    return False

still = [a for a in bad if not closed_by_p1(a)]
print("resisting after 3+3:", len(bad), " after 2+4 (B^0 + surface):", len(still))
for a in still:
    print("   ", a)
print("P1_ROUTE_OK" if still else "P1_CLOSES_ALL")