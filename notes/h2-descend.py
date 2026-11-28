# -*- coding: utf-8 -*-
"""H2.6(c): does doubling the level preserve stability?

Map a 6-tuple a (sum 3m, entries in [2m-1]) to 2a mod 2m.  Each entry 2a_i lies in
[2, 2m-2], and sum(2a) = 6m = 3*(2m), so 2a is a legitimate (2,2)-type at level 2m.

Claim: the units of Z/2m are exactly the odd residues, and for odd u
    floor(u * 2a_i / (2m)) = floor(u * a_i / m),
so the stability test at 2m on 2a is literally the same test as at m on a.
Hence: a stable at m  <=>  2a stable at 2m.

This file checks the claim on small levels and reports how many stable types at
2m are NOT lifts (the genuinely new classes at the doubled level).
"""
import os, runpy, sys
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
h = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
scan = h["scan"]

PAGE = 3  # (2,2)-page for n=4

def stable_set(m, n=4):
    r = scan(m, n, store=True)
    return set(tuple(a) for a in r["stable"]), r

def test(m):
    n = 4
    M = 2 * m
    A, ra = stable_set(m, n)
    B, rb = stable_set(M, n)
    lift = {}
    for a in sorted(A):
        b = tuple(sorted((2 * x) % M for x in a))
        if 0 in b or b not in B:
            print("FAIL lift m=%d a=%s -> %s not stable at %d" % (m, a, b, M))
            return False
        lift[a] = b
    if len(set(lift.values())) != len(lift):
        print("FAIL lift not injective at m=%d" % m); return False
    even = [b for b in B if all(x % 2 == 0 for x in b)]
    if len(even) != len(lift):
        print("FAIL even-entry count %d != lifted %d at 2m=%d" % (len(even), len(lift), M))
        return False
    if set(even) != set(lift.values()):
        print("FAIL even-entry set differs from lift image at 2m=%d" % M); return False
    new = len(B) - len(lift)
    print("m=%2d -> %2d : stable %4d -> %5d, lifted %4d, new at %d: %5d (%.2f%%)  [all-even among stable: %d]"
          % (m, M, ra["nstab"], rb["nstab"], len(lift), M, new, 100.0 * new / rb["nstab"], len(even)))
    print("            dim_Q %d -> %d, lifted dims %d, new dims %d"
          % (ra["dim_q"], rb["dim_q"],
             sum(_orbit(a) for a in lift), rb["dim_q"] - sum(_orbit(a) for a in lift)))
    return True

def _orbit(a):
    from collections import Counter
    from math import factorial
    d = 1
    for v in Counter(a).values():
        d *= factorial(v)
    return factorial(len(a)) // d

def check_floor_identity(m):
    M = 2 * m
    for u in range(1, M):
        if gcd(u, M) != 1:
            continue
        for a in range(1, m):
            if (u * 2 * a) // M != (u * a) // m:
                print("FAIL floor identity m=%d u=%d a=%d" % (m, u, a)); return False
    return True

def main():
    ok = True
    for m in [3, 4, 5, 6, 7, 10, 21]:
        if not check_floor_identity(m):
            return 1
        if not test(m):
            return 1
    print("floor identity holds for every tested (m,u,a): odd u is exactly what Z/2m offers")
    print("DESCEND_OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())