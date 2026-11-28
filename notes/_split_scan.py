# -*- coding: utf-8 -*-
"""Scan several degrees for the one-step surface-splitting gap."""
import os, runpy, sys
D = os.path.dirname(os.path.abspath(__file__))
mod = runpy.run_path(os.path.join(D, "h2-split.py"))
surface_set, split_ok, orbit_size, scan = mod["surface_set"], mod["split_ok"], mod["orbit_size"], mod["scan"]

print("m   gcd(m,6)  stable  split-dim      gap-dim   share")
for m in [5, 6, 7, 9, 10, 12, 14, 16, 18, 21, 22, 24, 33]:
    from math import gcd
    S = surface_set(m)
    r = scan(m, 4, store=True)
    ok = sum(orbit_size(a) for a in r["stable"] if split_ok(a, S, m))
    print("%-3d %-9d %-7d %-14d %-9d %9.4f%%" % (
        m, gcd(m, 6), r["nstab"], ok, r["dim_q"] - ok, 100.0 * (r["dim_q"] - ok) / r["dim_q"]))
print("SCAN_OK")