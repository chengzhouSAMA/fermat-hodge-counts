"""Corrected rational dimension: only sheet-stable monomials.

A monomial class w_a with a in [1,m-1]^6 and sum(a) = 3m spans part of
H^{2,2}_prim.  Galois sigma_j sends w_a to w_{j*a mod m}; the Hodge type of
the image is fixed by sheet(j*a) = sum(j*a mod m)/m  (sheet 3 <-> H^{2,2}).
A rational combination needs its whole Galois orbit inside H^{2,2}, so the
Q-rational part of H^{2,2}_prim is spanned by monomials whose entire orbit
stays in the (2,2) sheet:

    dim_Q Hdg^{2,2}_prim = #{ a in S : sheet(j*a) = 3 for all units j }

One monomial contributes one Q-dimension: a regular orbit of size phi(m)
contributes its phi(m) monomials, a fixed monomial contributes 1.

Cross-check: m=3 gives 20, plus 1 for Pi^2 -> 21 = rho(X_3^4); the Fermat
cubic fourfold has maximal Picard number 21 = h^{2,2}.
"""
import sys
from math import gcd


def units(m):
    return [j for j in range(1, m) if gcd(j, m) == 1]


def tuples(m, sheet=3):
    """Weight tuples a_i in [1,m-1] with sum = sheet*m."""
    m_1 = m - 1
    target = sheet * m
    out = []

    def rec(i, rem, acc):
        k = 6 - i
        if i == 5:
            if 1 <= rem <= m_1:
                out.append(tuple(acc + [rem]))
            return
        lo = max(1, rem - (k - 1) * m_1)
        hi = min(m_1, rem - (k - 1))
        for v in range(lo, hi + 1):
            rec(i + 1, rem - v, acc + [v])

    rec(0, target, [])
    return out


def sheet_stable(a, m, us):
    for j in us:
        if sum((j * x) % m for x in a) != 3 * m:
            return False
    return True


def brute(m):
    us = units(m)
    S = tuples(m, 3)
    kept = [a for a in S if sheet_stable(a, m, us)]
    return len(S), len(kept), len(us), kept


def big(m):
    """Count sheet-stable monomials for large m without materialising all tuples."""
    import numpy as np

    us = units(m)
    target = 3 * m
    m_1 = m - 1
    triples = {}
    for r in range(3, target + 1):
        p3, p4 = [], []
        for a3 in range(1, m_1 + 1):
            lo = max(1, r - a3 - m_1)
            hi = min(m_1, r - a3 - 1)
            if lo <= hi:
                p3.append(np.full(hi - lo + 1, a3, dtype=np.int16))
                p4.append(np.arange(lo, hi + 1, dtype=np.int16))
        if p3:
            p3 = np.concatenate(p3)
            p4 = np.concatenate(p4)
            triples[r] = (p3, p4, (r - p3 - p4).astype(np.int16))

    total = kept = 0
    for a0 in range(1, m_1 + 1):
        for a1 in range(1, m_1 + 1):
            r = target - a0 - a1
            a2_lo = max(1, r - 3 * m_1)
            a2_hi = min(m_1, r - 3)
            if a2_lo > a2_hi:
                continue
            cols = []
            for a2 in range(a2_lo, a2_hi + 1):
                t = triples.get(r - a2)
                if t is None:
                    continue
                n = t[0].size
                cols.append((np.full(n, a0, np.int16), np.full(n, a1, np.int16),
                             np.full(n, a2, np.int16), t[0], t[1], t[2]))
            if not cols:
                continue
            A = [np.concatenate(k) for k in zip(*cols)]
            total += int(A[0].size)
            mask = np.ones(A[0].size, dtype=bool)
            for j in us:
                s = sum(((j * A[i]) % m) for i in range(6))
                mask &= (s == target)
                if not mask.any():
                    break
            kept += int(mask.sum())
        print("  a0=%d done: kept=%d / seen=%d" % (a0, kept, total), flush=True)
    return total, kept, len(us)


def main():
    ms = [int(x) for x in sys.argv[1:]] or [3, 4, 5, 6]
    for m in ms:
        if m > 30:
            total, kept, nu = big(m)
        else:
            total, kept, nu, _ = brute(m)
        print("m=%d  sheet-3 monomials=%d  sheet-stable=%d  units=%d  dim_Q=1+%d=%d"
              % (m, total, kept, nu, kept, kept + 1), flush=True)


if __name__ == "__main__":
    main()
