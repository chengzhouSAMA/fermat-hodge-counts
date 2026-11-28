import runpy
from collections import Counter
from math import factorial
import os
HERE = os.path.dirname(os.path.abspath(__file__))

D = runpy.run_path(os.path.join(HERE, "hodge-number.py"))

def orbit(t):
    s = factorial(len(t))
    for v in Counter(t).values():
        s //= factorial(v)
    return s

for m, n in [(44, 6), (44, 4), (12, 6)]:
    r = D["scan"](m, n, store=True)
    types, dims = Counter(), Counter()
    for t in r["stable"]:
        L = len(set(t))
        types[L] += 1
        dims[L] += orbit(t)
    assert sum(dims.values()) == r["dim_q"], (m, n)
    print(f"m={m} n={n}: stable {r['nstab']:,}  dim_Q {r['dim_q']:,}")
    for L in sorted(types):
        print(f"   level {L}: {types[L]:>7,} types   {dims[L]:>14,} dims")
    for k in (2, 3):
        tot = sum(dims[L] for L in dims if L <= k)
        print(f"   dim from level<={k}: {tot:,}   residual {r['dim_q']-tot:,}")
    print()