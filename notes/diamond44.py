"""Middle Hodge diamond of X_44^6, two independent ways.

For X_m^n (n = 2p, d = m) the primitive cohomology has a basis omega_a,
a in [1,m-1]^(n+2), sum a = k*m, of Hodge type (k-1, n+1-k).  So the whole
middle diamond comes from counting tuples by k:

    h^(k-1, n+1-k)_prim = #{a : sum a = k*m}.

This script (a) gets those counts from the type enumeration in hodge-number.py,
(b) gets the TOTAL primitive dimension from a residue DP over Z/m, and
(c) checks the extreme term against Griffiths' closed form
    h^(0,n) = C(d-1, n+1).
"""
import os
import runpy
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))

D = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
m, n = 44, 6
N = n + 2

# (a) enumeration by weight: k = page - 1
counts = {}
for k in range(1, n // 2 + 2):              # k = 1 .. 4
    r = D["scan"](m, n, p=k - 1, store=False)
    counts[k] = r["dim_c"]
    print(f"k={k}: type ({k-1},{n+1-k})  count {r['dim_c']:,}  ({r['secs']:.1f}s)")

# symmetry k <-> n+2-k
for k in range(1, n // 2 + 2):
    kk = n + 2 - k
    if kk in counts:
        assert counts[k] == counts[kk], (k, kk)

# (b) residue DP: total primitive dimension
dp = [0] * m
dp[0] = 1
for _ in range(N):
    nd = [0] * m
    for r in range(m):
        c = dp[r]
        if c:
            for a in range(1, m):
                nd[(r + a) % m] += c
    dp = nd
total_dp = dp[0]

total_enum = 2 * counts[1] + 2 * counts[2] + 2 * counts[3] + counts[4]
print(f"total by DP over Z/{m}: {total_dp:,}")
print(f"total by enumeration  : {total_enum:,}")

# (c) Griffiths at the extremes
griffiths = comb(m - 1, n + 1)
print(f"h^(0,{n}) enumeration {counts[1]:,}   Griffiths C({m-1},{n+1}) = {griffiths:,}")

assert total_dp == total_enum, "diamond does not close"
assert counts[1] == griffiths, "extreme term disagrees with Griffiths"
print("PASS: diamond closes; extreme term matches Griffiths; Hodge symmetry holds")