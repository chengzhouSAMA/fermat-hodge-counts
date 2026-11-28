"""Cross-checks for hodge-number.py that do not use the type/orbit bookkeeping.

1) ordered_count: brute-force over ORDERED exponent tuples (with sum pruning),
   applying the sheet test directly.  Independent of multiset enumeration and
   of the 1/prod(n_i!) weighting, so it validates dim_Q for the sixfolds where
   no published anchor exists.
2) closure check: the Galois-stable type set must be invariant under
   a -> u*a mod m, because stability is a Galois-invariant property.

usage: python ordered-check.py
"""
import runpy
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
from math import gcd

D = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
scan = D["scan"]


def ordered_count(m, n):
    N = n + 2
    page = n // 2 + 1
    S = page * m
    us = [u for u in range(2, m // 2 + 1) if gcd(u, m) == 1]
    tg = [page * (u - 1) for u in us]
    tab = [[(u * v) // m for v in range(m)] for u in us]
    cnt = 0

    def rec(k, rem, acc):
        nonlocal cnt
        if k == 1:
            if 1 <= rem < m:
                for j in range(len(us)):
                    if acc[j] + tab[j][rem] != tg[j]:
                        return
                cnt += 1
            return
        hi = min(m - 1, rem - (k - 1))
        for v in range(1, hi + 1):
            na = [acc[j] + tab[j][v] for j in range(len(us))]
            for j in range(len(us)):
                if na[j] > tg[j]:
                    break
            else:
                rec(k - 1, rem - v, na)
        return

    rec(N, S, [0] * len(us))
    return cnt


def closure_ok(m, n, stable):
    units = [u for u in range(1, m) if gcd(u, m) == 1]
    S = set(stable)
    for a in stable:
        for u in units:
            img = tuple(sorted(((u * x - 1) % m) + 1 for x in a))
            assert img in S, (a, u, img)
    return True


def main():
    print("ordered-tuple brute force vs type enumeration (n = 6)")
    for m in (5, 6, 7, 8):
        r = scan(m, 6, store=True)
        oc = ordered_count(m, 6)
        closure_ok(m, 6, r["stable"])
        ok = (oc == r["dim_q"])
        print(f"X_{m}^6: ordered count {oc:,}   types-route {r['dim_q']:,}   "
              f"closed under units: yes   {'PASS' if ok else 'FAIL'}")
        assert ok, (m, oc, r["dim_q"])
    print("all ordered-tuple cross-checks pass")


if __name__ == "__main__":
    main()
