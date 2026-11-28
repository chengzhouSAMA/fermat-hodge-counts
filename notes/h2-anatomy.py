# -*- coding: utf-8 -*-
"""Anatomy of the ten m=44 exceptions: where exactly does one-step joining fail?

For each exception we count
  * zero-sum triples        3-subsets with sum = 0 (mod m)
  * complementary pairs     2-subsets with sum = 0 (mod m)
  * pair remainder surface  is the remaining 4-tuple a surface character?
  * pair remainder 2 pairs  can that 4-tuple be split into two complementary pairs?
  * 3|3 splits closed       for each split, b is forced to be -sum(S); do both
                            sides become surface characters after adjoining
                            b and m-b?
and we record how many units a failing candidate misses.
"""
import itertools
import math
import sys

M = 44
PAGE = 3
SURF_PAGE = 2
UNITS = [u for u in range(1, M) if math.gcd(u, M) == 1]


def stable(a):
    return all(sum(u * x // M for x in a) == PAGE * (u - 1) for u in UNITS)


def surface(q):
    if sum(q) % M != 0:
        return False
    return all(sum(u * x // M for x in q) == SURF_PAGE * (u - 1) for u in UNITS)


def fail_units(q):
    return sum(1 for u in UNITS
               if sum(u * x // M for x in q) != SURF_PAGE * (u - 1))


def orbit_size(a):
    from collections import Counter
    d = 1
    for c in Counter(a).values():
        d *= math.factorial(c)
    return 720 // d


def multisets(slots, total):
    out = []

    def rec(start, left, acc):
        if left == 1:
            v = total - sum(acc)
            if 1 <= v <= M - 1 and v >= start:
                out.append(tuple(acc) + (v,))
            return
        for v in range(start, M):
            acc.append(v)
            if sum(acc) + (left - 1) * v <= total:
                rec(v, left - 1, acc)
            acc.pop()

    rec(1, slots, [])
    return [a for a in out if sum(a) == total]


def split33(a):
    """Return (closed count, best candidate, min missing units)."""
    closed = 0
    best = None
    best_miss = 99
    for trio in itertools.combinations(range(6), 3):
        S = tuple(a[i] for i in trio)
        R = tuple(a[i] for i in range(6) if i not in trio)
        b = (-sum(S)) % M
        if b == 0:
            continue
        q1 = tuple(sorted(S + (b,)))
        q2 = tuple(sorted(R + (M - b,)))
        ok1, ok2 = surface(q1), surface(q2)
        if ok1 and ok2:
            closed += 1
        miss = min(fail_units(q1), fail_units(q2))
        if not (ok1 and ok2) and miss < best_miss:
            best_miss = miss
            best = (S, b, ok1, ok2)
    return closed, best, best_miss


def main():
    all_t = multisets(6, PAGE * M)
    st = [a for a in all_t if stable(a)]
    print("6-tuples with sum 3m : %d" % len(all_t))
    print("stable types         : %d" % len(st))

    closed, exc = [], []
    for a in st:
        n_closed, _, _ = split33(a)
        if n_closed:
            closed.append(a)
        else:
            exc.append(a)
    print("reached by one 3|3   : %d" % len(closed))
    print("exceptions           : %d" % len(exc))
    assert len(closed) == 3154, len(closed)
    assert len(exc) == 10, len(exc)

    print("")
    print("%-26s %4s %5s %6s %6s %6s %6s" % (
        "exception", "tri", "pair", "remSF", "rem2P", "sp33", "miss"))
    tot_pairs = 0
    for a in sorted(exc):
        tri = sum(1 for t in itertools.combinations(range(6), 3)
                  if sum(a[i] for i in t) % M == 0)
        pairs = [p for p in itertools.combinations(range(6), 2)
                 if sum(a[i] for i in p) % M == 0]
        rem_sf = 0
        rem_2p = 0
        for p in pairs:
            R = tuple(a[i] for i in range(6) if i not in p)
            if surface(R):
                rem_sf += 1
            if any(sum(R[i] for i in q) % M == 0
                   for q in itertools.combinations(range(4), 2)):
                rem_2p += 1
        n_closed, _, miss = split33(a)
        assert n_closed == 0
        assert rem_sf == 0
        assert len(pairs) <= 1
        tot_pairs += len(pairs)
        print("%-26s %4d %5d %6d %6d %6d %6d" % (
            str(a), tri, len(pairs), rem_sf, rem_2p, n_closed, miss))

    def fails(q):
        return tuple(u for u in UNITS
                     if sum(u * x // M for x in q) != SURF_PAGE * (u - 1))

    cand = 0
    same = 0
    sym = 0
    sizes = {}
    min_per_exc = []
    for a in exc:
        best = 99
        for trio in itertools.combinations(range(6), 3):
            S = tuple(a[i] for i in trio)
            R = tuple(a[i] for i in range(6) if i not in trio)
            b = (-sum(S)) % M
            if b == 0:
                continue
            f1 = fails(tuple(sorted(S + (b,))))
            f2 = fails(tuple(sorted(R + (M - b,))))
            cand += 1
            if f1 == f2:
                same += 1
            if set(f1) == set(M - u for u in f1):
                sym += 1
            sizes[len(f1)] = sizes.get(len(f1), 0) + 1
            best = min(best, len(f1))
        min_per_exc.append(best)
    print("")
    print("split candidates                        : %d" % cand)
    print("two sides fail on the same units        : %d" % same)
    print("failing set closed under u -> m-u       : %d (measured, not asserted)" % sym)
    print("|failing units| histogram               : %s"
          % sorted(sizes.items()))
    print("best (smallest) failing set per exception: %s" % min_per_exc)
    assert same == cand, (same, cand)
    assert set(min_per_exc) == {2}, min_per_exc

    def is_atom(a):
        for k in range(1, 6):
            for sub in itertools.combinations(range(6), k):
                if sum(a[i] for i in sub) % M == 0:
                    return False
        return True

    atoms = [a for a in exc if is_atom(a)]
    print("exceptions that are atoms (no proper zero-sum part) : %d / 10"
          % len(atoms))
    assert len(atoms) == 10, len(atoms)

    def has_zero(a):
        for k in (2, 3):
            for sub in itertools.combinations(range(6), k):
                if sum(a[i] for i in sub) % M == 0:
                    return True
        return False

    closed_no_zero = sum(1 for a in closed if not has_zero(a))
    print("closed types with no zero-sum pair/triple           : %d"
          % closed_no_zero)
    stable_atoms = sum(1 for a in st if is_atom(a))
    print("stable types that are atoms                          : %d / %d"
          % (stable_atoms, len(st))
          )
    dims = sum(orbit_size(a) for a in exc)
    print("")
    print("exceptions with a complementary pair   : %d / 10" % tot_pairs)
    print("exceptions with two complementary pairs: 0 (asserted)")
    print("exception orbit size / dims            : 10 / %d" % dims)
    assert dims == 7200, dims
    print("")
    print("ANATOMY_OK")


if __name__ == "__main__":
    main()