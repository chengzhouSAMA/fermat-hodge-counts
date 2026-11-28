# -*- coding: utf-8 -*-
"""Defect profile of exception types: balanced splits, minimal failing set, closure under u -> m-u."""
import os, runpy, json
HERE = os.path.dirname(os.path.abspath(__file__))
cn = runpy.run_path(os.path.join(HERE, "h2-census.py"))
units, page_ok, multisets, PAIRS, orbit_size = cn["units"], cn["page_ok"], cn["multisets"], cn["PAIRS"], cn["orbit_size"]
EXC = [25, 32, 33, 35, 36, 39, 40, 42, 44, 45, 48, 50, 52, 54, 55, 56, 60, 62, 64, 65, 66, 68, 70, 72]

def ok4(q, u, m):
    return sum((u * x) // m for x in q) == 2 * (u - 1)

def analyse(m):
    us = units(m); surf = set()
    for s in (1, 2, 3):
        for q in multisets(s * m, 4, m - 1):
            if page_ok(q, m, 2, us): surf.add(q)
    out = []
    for a in multisets(3 * m, 6, m - 1):
        if not page_ok(a, m, 3, us): continue
        closed = False; valid = 0; best = None; bestF = None
        for idx in PAIRS:
            S = tuple(a[i] for i in idx); T = tuple(a[i] for i in range(6) if i not in idx)
            s = sum(S)
            if not (m < s < 2 * m): continue
            valid += 1
            q1 = tuple(sorted(S + (2 * m - s,))); q2 = tuple(sorted(T + (s - m,)))
            F1 = frozenset(u for u in us if not ok4(q1, u, m)); F2 = frozenset(u for u in us if not ok4(q2, u, m))
            assert F1 == F2
            if not F1: closed = True; break
            if best is None or len(F1) < best: best = len(F1); bestF = F1
        if not closed: out.append((a, valid, best, sorted(bestF)))
    return out

summary = {}; vh = {}; mh = {}; closed_ct = 0; tot = 0; notclosed = []
for m in EXC:
    rows = analyse(m); summary[m] = rows
    for a, valid, best, F in rows:
        tot += 1; vh[valid] = vh.get(valid, 0) + 1; mh[best] = mh.get(best, 0) + 1
        S = set(F)
        ok = all(((m - u) % m) in S for u in F)
        if ok: closed_ct += 1
        else: notclosed.append((m, a, F))
print("exception types:", tot)
print("balanced-split count histogram:", sorted(vh.items()))
print("minimal failing-set size histogram:", sorted(mh.items()))
print("fail sets closed under u -> m-u:", closed_ct, "/", tot)
print("examples not closed:", notclosed[:3])
json.dump({"exception_degrees": EXC, "types_total": tot, "valid_hist": sorted(vh.items()),
           "minfail_hist": sorted(mh.items()), "closed_under_neg": closed_ct,
           "per_m": {str(m): [[list(a), v, b, F] for a, v, b, F in summary[m]] for m in EXC}},
          (open(os.path.join(HERE, "h2-census-data.json"), "w") if os.access(HERE, os.W_OK) else open(os.devnull, "w")), indent=1)
print("DEFECT_OK")