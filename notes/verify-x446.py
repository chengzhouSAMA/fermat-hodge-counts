# -*- coding: utf-8 -*-
"""Re-run the X_44^6 count and assert the published numbers."""
import runpy, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))
h = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
r = h["scan"](44, 6)
checks = [("dim_q", r["dim_q"], 822935947),
          ("nstab", r["nstab"], 29610),
          ("dim_c", r["dim_c"], 130333031003),
          ("ntypes", r["ntypes"], 5557206)]
bad = [(k, a, b) for k, a, b in checks if a != b]
for k, a, b in checks:
    print(("PASS " if a == b else "FAIL %-6s got %d want %d" % (k, a, b)) if a != b else "PASS %-6s %d" % (k, a))
sys.exit(0 if not bad else 1)