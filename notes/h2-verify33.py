# -*- coding: utf-8 -*-
"""Independent verification of the residue criterion and the m=33/m=44 anatomy.

Deliberately shares no code path with notes/h2-anatomy33.py:

  * tuples are produced with itertools.combinations_with_replacement /
    itertools.product (the other script uses a hand written recursion);
  * stability is decided at the definition level -- weight(u*a) == page for
    every unit u -- instead of the floor criterion
    sum(floor(u*a_i/m)) == page*(u-1) used by every other script;
  * the 3|3 splits are indexed by itertools.combinations(range(6), 3).

The floor criterion is then cross checked against the definition on the full
space of ordered 4-tuples with sum = 0 (mod m), which no other script tests.

Exit 0 prints VERIFY33_OK.
"""
import itertools
import math
import time
from math import gcd

PAGE4 = 2
PAGE6 = 3
TARGETS = {33: (990, 4, 2880), 44: (3164, 10, 7200)}


def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def residue(b, m, u):
    return sum((u * x) % m for x in b)


def weight(b, m, u):
    r = residue(b, m, u)
    assert r % m == 0, (b, u, r)
    return r // m


def stable_def(b, m, page, us):
    for u in us:
        if weight(b, m, u) != page:
            return False
    return True


def orbit_size(a):
    counts = {}
    for x in a:
        counts[x] = counts.get(x, 0) + 1
    denom = 1
    for v in counts.values():
        denom *= math.factorial(v)
    return math.factorial(len(a)) // denom


def surfaces(m, us):
    out = set()
    for q in itertools.combinations_with_replacement(range(1, m), 4):
        if sum(q) % m:
            continue
        if stable_def(q, m, PAGE4, us):
            out.add(q)
    return out


def stable_six(m, us):
    target = PAGE6 * m
    out = []
    for a in itertools.combinations_with_replacement(range(1, m), 6):
        if sum(a) != target:
            continue
        if stable_def(a, m, PAGE6, us):
            out.append(a)
    return out


def splits(a, m):
    """One representative of each 3|3 index split, with forced b = -sum(S)."""
    out = []
    for comb in itertools.combinations(range(6), 3):
        if 0 not in comb:
            continue
        rest = tuple(i for i in range(6) if i not in comb)
        S = tuple(a[i] for i in comb)
        T = tuple(a[i] for i in rest)
        b = (-sum(S)) % m
        if b == 0:
            continue
        q1 = tuple(sorted(S + (b,)))
        q2 = tuple(sorted(T + (m - b,)))
        out.append((b, q1, q2))
    return out


def fail_set(q, m, us):
    return [u for u in us if weight(q, m, u) != PAGE4]


def full_space(m, us):
    """Floor criterion vs definition level weight, over every ordered 4-tuple."""
    checked = 0
    for q in itertools.product(range(1, m), repeat=4):
        if sum(q) % m:
            continue
        checked += 1
        ok_def = True
        ok_floor = True
        for u in us:
            r = residue(q, m, u)
            assert r % m == 0, (q, u, r)
            assert 0 <= r <= 4 * (m - 1), (q, u, r)
            assert r in (0, m, 2 * m, 3 * m, 4 * m), (q, u, r)
            if r // m != PAGE4:
                ok_def = False
            if sum((u * x) // m for x in q) != PAGE4 * (u - 1):
                ok_floor = False
        assert ok_def == ok_floor, (m, q)
    return checked


def main():
    t0 = time.time()
    for m in (33, 44):
        want = TARGETS[m]
        us = units(m)
        surf = surfaces(m, us)
        six = stable_six(m, us)
        dims = sum(orbit_size(a) for a in six)
        reach = 0
        exceptions = []
        for a in six:
            hit = False
            for _b, q1, q2 in splits(a, m):
                if q1 in surf and q2 in surf:
                    hit = True
                    break
            if hit:
                reach += 1
            else:
                exceptions.append(a)
        edims = sum(orbit_size(a) for a in exceptions)
        print("m=%d units=%d surfaces=%d stable6=%d dims=%d reachable=%d exceptions=%d exc_dims=%d"
              % (m, len(us), len(surf), len(six), dims, reach, len(exceptions), edims))
        assert len(six) == want[0], (m, len(six))
        assert len(exceptions) == want[1], (m, len(exceptions))
        assert edims == want[2], (m, edims)

        cand = 0
        same = 0
        mins = []
        for a in exceptions:
            best = None
            for _b, q1, q2 in splits(a, m):
                f1 = fail_set(q1, m, us)
                f2 = fail_set(q2, m, us)
                for u in us:
                    r1 = residue(q1, m, u)
                    r2 = residue(q2, m, u)
                    assert r1 + r2 == 4 * m, (a, u, r1, r2)
                cand += 2
                if f1 == f2:
                    same += 2
                k = min(len(f1), len(f2))
                best = k if best is None else min(best, k)
            mins.append(best)
        print("    candidates=%d same_fail=%d/%d min_fail_per_exception=%s"
              % (cand, same, cand, mins))
        assert cand == 20 * len(exceptions), (m, cand)
        assert same == cand, (m, same)
        assert all(x == 2 for x in mins), (m, mins)
        print("    conserved R_u(q1)+R_u(q2)==4m on all %d candidates" % cand)

        checked = full_space(m, us)
        print("    full-space 4-tuples with sum=0 (mod %d): %d checked" % (m, checked))
    print("elapsed %.1f s" % (time.time() - t0))
    print("VERIFY33_OK")


if __name__ == "__main__":
    main()