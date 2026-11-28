# -*- coding: utf-8 -*-
"""Which fourfold types at m=44 resist the one-step two-surface splitting?"""
import os, runpy, sys
from collections import Counter
from math import factorial
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mod = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "h2-split.py"))
surface_set, split_ok, orbit_size = mod["surface_set"], mod["split_ok"], mod["orbit_size"]
scan = mod["scan"]

m = 44
S = surface_set(m)
r = scan(m, 4, store=True)
bad = [a for a in r["stable"] if not split_ok(a, S, m)]
print("stable types:", r["nstab"], " unsplit:", len(bad))
for a in bad:
    print("   ", a, " level=%d" % len(set(a)), " orbit=%d" % orbit_size(a))
print("unsplit dims:", sum(orbit_size(a) for a in bad), "of", r["dim_q"])
print("SPLIT_GAP_OK" if bad else "NO_GAP")