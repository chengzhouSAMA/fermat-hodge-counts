"""Post-hoc checks on the X_44^6 (3,3) run: full unit group and Galois closure.

scan(44, 6) tests only half the units at the leaf (u <= m/2).  This script
re-tests every survivor against ALL 20 units, and checks that the surviving
type set is closed under a -> u*a mod m.
"""
import runpy
from math import gcd
import os
HERE = os.path.dirname(os.path.abspath(__file__))

D = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
r = D["scan"](44, 6, store=True)
units = [u for u in range(1, 44) if gcd(u, 44) == 1]
S = set(r["stable"])
assert len(S) == r["nstab"]

for a in S:
    for u in units:
        assert sum((u * x) // 44 for x in a) == 4 * (u - 1), (a, u)
for a in S:
    for u in units:
        assert tuple(sorted(((u * x - 1) % 44) + 1 for x in a)) in S, (a, u)

print(f"X_44^6: stable types {r['nstab']:,}, all 20 units re-verified, "
      f"set closed under units")
print(f"        dim_C {r['dim_c']:,}   dim_Q {r['dim_q']:,}   [{r['secs']:.1f}s scan]")
