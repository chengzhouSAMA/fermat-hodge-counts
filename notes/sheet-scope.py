"""Off-middle-sheet stability: the half-unit shortcut is invalid there.

scan(m, n, p) tests only units u <= m/2 at the leaf.  On the middle sheet
(page = p+1 = n/2+1) the test at m-u is equivalent: the residue sums of
u*a and (m-u)*a add up to N*m, and page*(u-1) + page*(m-u-1) = page*(m-2)
matches that.  Off the middle sheet the equivalence breaks, so the leaf flag
can be a false positive.

Prediction: types flagged at k != 4 die under the full unit group.
"""
import runpy
from math import gcd
import os
HERE = os.path.dirname(os.path.abspath(__file__))

D = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
m, n = 44, 6
units = [u for u in range(1, m) if gcd(u, m) == 1]

for p in (1, 2, 3):
    page = p + 1
    r = D["scan"](m, n, p=p, store=True)
    bad = [t for t in r["stable"]
           if not all(sum((u * x) // m for x in t) == page * (u - 1) for u in units)]
    print(f"page={page}: leaf-stable {len(r['stable']):>6,}   "
          f"die under full group {len(bad):>6,}   survive {len(r['stable']) - len(bad):,}")