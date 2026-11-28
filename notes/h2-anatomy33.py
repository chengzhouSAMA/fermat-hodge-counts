# -*- coding: utf-8 -*-
"""Anatomy of the one-step joining failure at m=33, in the residue formulation.

For a 4-tuple q with sum(q) = 2m (a surface character candidate) define
    R_u(q) = sum_i (u*q_i mod m).
Then sum_i floor(u*q_i/m) = (u*sum(q) - R_u(q)) / m, so on the surface page the
stability condition "weight = 2(u-1)" is exactly R_u(q) = 2m for every unit u.
Since R_u is a multiple of m inside [0,4m), a failure is a jump by a whole
multiple of m, never a +-1 perturbation.
"""
import sys
from itertools import combinations, permutations
from math import gcd

def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]

def weight(q, u, m):
    return sum((u * x) // m for x in q)

def stable6(a, m, us):
    return all(weight(a, u, m) == 3 * (u - 1) for u in us)

def surface(q, m, us):
    return sum(q) % m == 0 and all(weight(q, u, m) == 2 * (u - 1) for u in us)

def residue(q, u, m):
    return sum((u * x) % m for x in q)

def multisets(k, target, m):
    out = []
    def rec(start, left, acc):
        if left == 0:
            if sum(acc) == target:
                out.append(tuple(acc))
            return
        for v in range(start, m):
            if sum(acc) + v * left > target:
                break
            acc.append(v)
            rec(v, left - 1, acc)
            acc.pop()
    rec(1, k, [])
    return out

def splits(a, m, us):
    res = []
    idx = list(range(len(a)))
    for S in combinations(idx, 3):
        rest = [i for i in idx if i not in S]
        b = (-sum(a[i] for i in S)) % m
        if b == 0:
            continue
        q1 = sorted([a[i] for i in S] + [b])
        q2 = sorted([a[i] for i in rest] + [m - b])
        f1 = [u for u in us if residue(q1, u, m) != 2 * m]
        f2 = [u for u in us if residue(q2, u, m) != 2 * m]
        res.append((tuple(q1), tuple(q2), f1, f2))
    return res

def orbit_size(a):
    return len(set(permutations(a)))

def anatomy(m):
    us = units(m)
    six = [a for a in multisets(6, 3 * m, m) if stable6(a, m, us)]
    exc = []
    for a in six:
        r = splits(a, m, us)
        if not any(not f1 and not f2 for _, _, f1, f2 in r):
            exc.append(a)
    return us, six, exc

def lemmas(m, us, exc):
    checks = 0
    allowed = {0, m, 2 * m, 3 * m, 4 * m}
    for a in exc:
        for q1, q2, f1, f2 in splits(a, m, us):
            for q in (q1, q2):
                for u in us:
                    R = residue(q, u, m)
                    assert R in allowed, ("residue outside {0,m,2m,3m,4m}", q, u, R)
                    assert (u * sum(q) - R) % m == 0
                    assert (u * sum(q) - R) // m == weight(q, u, m), ("bridge", q, u)
                    if sum(q) == 2 * m:
                        assert (R == 2 * m) == (weight(q, u, m) == 2 * (u - 1)), ("iff", q, u, R)
                    checks += 1
    return checks

def main():
    rows = []
    total = 0
    for m, want in ((33, 4), (44, 10)):
        us, six, exc = anatomy(m)
        assert len(exc) == want, (m, len(exc), want)
        dims = sum(orbit_size(a) for a in exc)
        print("[m=%d] stable types %d, exceptions %d, orbit dims %d, units %d"
              % (m, len(six), len(exc), dims, len(us)))
        for a in exc:
            r = splits(a, m, us)
            same = sum(1 for _, _, f1, f2 in r if f1 == f2)
            best = min(len(f1) for _, _, f1, f2 in r)
            sizes = sorted(set(len(f1) for _, _, f1, f2 in r))
            print("  %-28s cand %2d  same-fail %2d/%2d  min-fail %2d  sizes %s"
                  % (str(a), len(r), same, len(r), best, sizes))
            rows.append((m, a, len(r), same, best))
        total += lemmas(m, us, exc)
    print("residue-bridge assertions checked: %d" % total)
    for m in (33, 44):
        mine = [r for r in rows if r[0] == m]
        print("  m=%d: min-fail per exception %s" % (m, [r[4] for r in mine]))
    print("ANATOMY33_OK")

main()