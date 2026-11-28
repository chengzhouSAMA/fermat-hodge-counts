# -*- coding: utf-8 -*-
"""Exceptions of the one-step 3+3 joining: features, rule search, hold-out, defect profile."""
import os, runpy, itertools
from math import factorial
HERE = os.path.dirname(os.path.abspath(__file__))
cn = runpy.run_path(os.path.join(HERE, "h2-census.py"))
units, page_ok, multisets, PAIRS, orbit_size = cn["units"], cn["page_ok"], cn["multisets"], cn["PAIRS"], cn["orbit_size"]

def ok4(q, u, m):
    return sum((u * x) // m for x in q) == 2 * (u - 1)

def profile_m(m):
    us = units(m); surf = set()
    for s in (1, 2, 3):
        for q in multisets(s * m, 4, m - 1):
            if page_ok(q, m, 2, us): surf.add(q)
    stable = 0; exc = []
    for a in multisets(3 * m, 6, m - 1):
        if not page_ok(a, m, 3, us): continue
        stable += 1
        closed = False; valid = 0; best = None
        for idx in PAIRS:
            S = tuple(a[i] for i in idx)
            T = tuple(a[i] for i in range(6) if i not in idx)
            s = sum(S)
            if not (m < s < 2 * m): continue
            valid += 1
            b = 2 * m - s
            q1 = tuple(sorted(S + (b,))); q2 = tuple(sorted(T + (s - m,)))
            f1 = frozenset(u for u in us if not ok4(q1, u, m))
            f2 = frozenset(u for u in us if not ok4(q2, u, m))
            assert f1 == f2, (m, a, S)
            if not f1: closed = True; best = 0; break
            if best is None or len(f1) < best: best = len(f1)
        if not closed: exc.append((a, valid, best))
    return stable, exc, len(surf)

def primes_upto(n):
    return [k for k in range(2, n + 1) if all(k % d for d in range(2, int(k ** .5) + 1))]
PR = primes_upto(80)

def feats(m):
    f = {}
    for t in (25, 30, 32): f["ge%d" % t] = m >= t
    f["comp"] = m > 1 and m not in PR
    f["pp"] = any(m == p ** k for p in PR for k in range(2, 7))
    f["sqfree"] = all(m % (p * p) for p in PR)
    f["even"] = m % 2 == 0
    for d in (3, 5, 7, 11, 13): f["d%d" % d] = m % d == 0
    f["is2p"] = any(m == 2 * p for p in PR)
    f["is3p"] = any(m == 3 * p for p in PR)
    f["is4p"] = any(m == 4 * p for p in PR)
    f["om2"] = sum(1 for p in PR if m % p == 0) >= 2
    return f

data = {}
for m in range(3, 73):
    st, exc, ns = profile_m(m)
    data[m] = (st, exc, ns)
    print("m=%2d stable=%5d exc=%3d dims=%6d" % (m, st, len(exc), sum(orbit_size(a) for a, _, _ in exc)))
EXC = sorted(m for m in data if data[m][1])
print("EXC =", EXC, "count:", len(EXC))
FIT = list(range(25, 67)); HOLD = [67, 68, 69, 70, 71, 72]

def apply_rule(m, lits):
    f = feats(m)
    return all(f[k] == v for k, v in lits)

names = sorted(feats(30).keys()); cands = []
for k in (1, 2, 3):
    for combo in itertools.combinations(names, k):
        for signs in itertools.product((True, False), repeat=k):
            lits = tuple(zip(combo, signs))
            err = sum(1 for m in FIT if apply_rule(m, lits) != (m in EXC))
            cands.append((err, len(lits), lits))
cands.sort()
print("top rules on fit 25..66 (err, holdout hits/6):")
for err, _, lits in cands[:10]:
    txt = " AND ".join(("" if v else "NOT ") + k for k, v in lits)
    hits = sum(1 for m in HOLD if apply_rule(m, lits) == (m in EXC))
    print("  err=%2d hold=%d/6  %s" % (err, hits, txt))
zero = [c for c in cands if c[0] == 0]
print("zero-error rules:", len(zero))
for err, _, lits in zero[:5]:
    txt = " AND ".join(("" if v else "NOT ") + k for k, v in lits)
    print("  RULE", txt, "| fit 0 err | holdout:", [(m, apply_rule(m, lits) == (m in EXC)) for m in HOLD])

tot = 0; zerob = 0; vh = {}; mh = {}
for m in EXC:
    for a, valid, best in data[m][1]:
        tot += 1; vh[valid] = vh.get(valid, 0) + 1
        if valid == 0: zerob += 1; continue
        mh[best] = mh.get(best, 0) + 1
print("exc types:", tot, "valid hist:", sorted(vh.items()), "zero-balanced:", zerob)
print("minfail hist:", sorted(mh.items()))
print("largest exc set:", max((len(data[m][1]), m) for m in EXC))
print("CRITERION_OK")