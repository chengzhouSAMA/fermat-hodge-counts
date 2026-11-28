# -*- coding: utf-8 -*-
"""Single-witness hypothesis, its refutation, and the covering-number repair.

Hypothesis: every unreachable stable 6-tuple has ONE unit u where all balanced
3+3 splits fail.  Result: refuted on all 1,738 exception types (fit and holdout
subsets separately).  Repair: tau(a) = least number of units whose failure sets
cover all balanced splits; tau = 1 is exactly the hypothesis.
"""
import itertools
from math import gcd

EXC = [25, 32, 33, 35, 36, 39, 40, 42, 44, 45, 48, 50, 52,
       54, 55, 56, 60, 62, 64, 65, 66, 68, 70, 72]
PAIRS = [(0,) + c for c in itertools.combinations(range(1, 6), 2)]


def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def ok_page(q, m, page, us):
    for u in us:
        if sum((u * x) // m for x in q) != page * (u - 1):
            return False
    return True


def multisets(total, slots, lo, hi):
    out = []

    def rec(start, left, rem, acc):
        if left == 1:
            if start <= rem <= hi:
                out.append(tuple(acc + [rem]))
            return
        top = min(hi, rem - (left - 1) * lo)
        for v in range(start, top + 1):
            rec(v, left - 1, rem - v, acc + [v])

    rec(lo, slots, total, [])
    return out


def splits(a, m):
    res = []
    for idx in PAIRS:
        T = tuple(a[i] for i in idx)
        R = tuple(a[i] for i in range(6) if i not in idx)
        b = (-sum(T)) % m
        if b == 0:
            continue
        res.append((tuple(sorted(T + (b,))), tuple(sorted(R + (m - b,)))))
    return res


def cover_number(masks, full):
    dist = {0: 0}
    frontier = {0}
    k = 0
    while frontier:
        k += 1
        nxt = set()
        for base in frontier:
            for mk in masks:
                nm = base | mk
                if nm not in dist:
                    dist[nm] = k
                    nxt.add(nm)
        if full in dist:
            return dist[full]
        frontier = nxt
    return None


def analyse(m):
    us = units(m)
    out = []
    for a in multisets(3 * m, 6, 1, m - 1):
        if not ok_page(a, m, 3, us):
            continue
        sp = splits(a, m)
        if any(ok_page(q1, m, 2, us) and ok_page(q2, m, 2, us) for q1, q2 in sp):
            continue
        nb = len(sp)
        full = (1 << nb) - 1
        masks = []
        best_local = 0
        for u in us:
            mask = 0
            for si, (q1, q2) in enumerate(sp):
                if sum((u * x) // m for x in q1) != 2 * (u - 1):
                    mask |= (1 << si)
            masks.append(mask)
            good = nb - bin(mask).count("1")
            if good > best_local:
                best_local = good
        out.append((cover_number(masks, full), best_local, nb))
    return out


def main():
    fit_hist = {}
    hold_hist = {}
    total = 0
    tau_all = {}
    worst_local = None
    rows = []
    for m in EXC:
        res = analyse(m)
        total += len(res)
        hist = {}
        for tau, best_local, nb in res:
            hist[tau] = hist.get(tau, 0) + 1
            tau_all[tau] = tau_all.get(tau, 0) + 1
            tgt = fit_hist if m <= 60 else hold_hist
            tgt[tau] = tgt.get(tau, 0) + 1
            if worst_local is None or best_local < worst_local:
                worst_local = best_local
        rows.append((m, len(res), sorted(hist.items()), min(r[0] for r in res)))
    print("m\texceptions\ttau hist\tmin tau")
    for m, n, hist, lo in rows:
        print("%d\t%d\t%s\t%d" % (m, n, hist, lo))
    print("TOTAL exception types: %d" % total)
    print("tau histogram (all):    %s" % sorted(tau_all.items()))
    print("tau histogram (fit<=60):%s" % sorted(fit_hist.items()))
    print("tau histogram (hold>=62):%s" % sorted(hold_hist.items()))
    print("types with tau=1 (single witness): %d" % tau_all.get(1, 0))
    print("worst 'locally good splits at some unit': %d" % worst_local)
    assert total == 1738, total
    assert tau_all.get(1, 0) == 0
    assert min(fit_hist) >= 2 and min(hold_hist) >= 2
    assert worst_local >= 1
    print("WITNESS_OK")


if __name__ == "__main__":
    main()