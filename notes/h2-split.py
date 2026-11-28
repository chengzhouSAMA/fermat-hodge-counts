# -*- coding: utf-8 -*-
"""How far does a one-step splitting into two Fermat surfaces get?

Shioda's Theorem 2.2, in the case n=4, r=s=2, gives
    B^4_m  <-  (beta, gamma) in B^2_m x B^2_m  with  b_3 + c_3 = 0,
    beta # gamma = (b_0,b_1,b_2, c_0,c_1,c_2).
So a fourfold Hodge character splits into two surface Hodge characters whose
dropped fourth coordinates cancel.  This file measures, for each m, how many
stable fourfold types admit such a splitting.

Surface criterion (n=2, p=1, page=2): a 4-tuple x with entries in [1,m-1] and
sum = 0 mod m is a Hodge character iff sum_i floor(u*x_i/m) = 2(u-1) for every
unit u mod m.
"""
import os, runpy, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import factorial, gcd

HERE = os.path.dirname(os.path.abspath(__file__))
h = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
scan = h["scan"]

def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]

def is_hodge(x, m, page, us):
    s = sum(x)
    if s % m:
        return False
    for u in us:
        if sum((u * a) // m for a in x) != page * (u - 1):
            return False
    return True

def surface_set(m):
    us = units(m)
    out = set()
    for x in combinations_with_replacement(range(1, m), 4):
        if is_hodge(x, m, 2, us):
            out.add(x)
    return out

def orbit_size(a):
    d = 1
    for v in Counter(a).values():
        d *= factorial(v)
    return factorial(len(a)) // d

def split_ok(a, S, m):
    """Can the 6-multiset a be split into two 3-blocks, each completed to a
    surface character by fourth coordinates b3, c3 with b3 + c3 = 0 mod m?"""
    a = tuple(a)
    seen = set()
    for left in _multiset_halves(a):
        if left in seen:
            continue
        seen.add(left)
        right = _subtract(a, left)
        for b3 in range(1, m):
            c3 = m - b3
            if (tuple(sorted(left + (b3,))) in S and
                    tuple(sorted(right + (c3,))) in S):
                return True
    return False

def _multiset_halves(a):
    vals = sorted(set(a))
    out = []
    def rec(i, need, cur):
        if need == 0:
            out.append(tuple(sorted(cur)))
            return
        if i == len(vals):
            return
        v = vals[i]
        avail = a.count(v)
        for k in range(0, min(avail, need) + 1):
            rec(i + 1, need - k, cur + [v] * k)
    rec(0, 3, [])
    return out

def _subtract(a, part):
    rest = list(a)
    for v in part:
        rest.remove(v)
    return tuple(sorted(rest))

def main():
    print("m   surface chars   fourfold stable   split ok (types)   split ok (dim)   share")
    for m in [3, 4, 5, 7, 8, 10, 44]:
        S = surface_set(m)
        r = scan(m, 4, store=True)
        ok_t = ok_d = 0
        for a in r["stable"]:
            if split_ok(a, S, m):
                ok_t += 1
                ok_d += orbit_size(a)
        print("%-3d %-15d %-17d %-18d %-16d %.4f%%" % (
            m, len(S), r["nstab"], ok_t, ok_d, 100.0 * ok_d / r["dim_q"]))
        sdim = sum(orbit_size(x) for x in S)
        if sdim != scan(m, 2)["dim_q"]:
            print("FAIL surface dim %d != scan(m,2) %d at m=%d" % (sdim, scan(m, 2)["dim_q"], m))
            return 1
    print("H2_SPLIT_OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())