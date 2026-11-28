"""Hodge numbers of Fermat varieties X_m^n for even n = 2p, by type enumeration.

Conventions (same as the rest of notes/, calibrated against USM thesis p.58 at
m = 5, n = 4:  dim H^{2,2}_prim = 20+180+180+20 = 400):

  * X_m^n has N = n + 2 coordinates, exponents a_i in [1, m-1];
  * the (p,p) sheet of the primitive cohomology is hit by exponents with
        sum a_i = (p+1) * m ,      p = n/2,
    and dim_C H^{p,p}_prim is the number of ordered such tuples;
  * a class is rational iff its whole Galois orbit (units u mod m) stays on
    that sheet, i.e. iff for every unit u
        sum_i floor(u * a_i / m) = (p+1) * (u - 1);
  * hence dim_Q = sum of S_N orbit sizes N!/prod(n_i!) over the S_N-types
    (multisets) that pass that test.

Only units u <= m/2 are tested at the leaf; u = 1 is trivial, and for a
representative whose residue sum is exactly (p+1)m the test for m-u is the
same test (the residue sums of (m-u)a and u a add up to N*m).

`exact()` and `scan()` count completely differently: exact() is a DP over
multiplicities with no enumeration at all, scan() walks the sorted N-tuples.
They must agree on the number of types and on dim_C.

usage:  python hodge-number.py n4 | exact6 | n6small | n6    [--store]
"""
from math import gcd, factorial
import sys
import time

FACT = [factorial(i) for i in range(13)]

N4 = {3: (20, 20), 4: (141, 141), 5: (580, 400), 6: (1751, 1751),
      7: (4332, 1860), 8: (9331, 5881), 10: (32661, 19881), 12: (88913, 52991)}


def exact(m, n, p=None):
    """(number of S_N types, dim_C) with no enumeration at all."""
    N = n + 2
    page = (p + 1) if p is not None else (n // 2 + 1)
    S = page * m
    types = [[0] * (S + 1) for _ in range(N + 1)]
    order = [[0] * (S + 1) for _ in range(N + 1)]
    types[0][0] = 1
    order[0][0] = 1
    for v in range(1, m):                       # one value at a time
        nt = [row[:] for row in types]
        no = [row[:] for row in order]
        for c in range(1, N + 1):
            step = c * v
            for k in range(0, N - c + 1):
                # ordered: choose which c of the N-k free slots carry v
                binom = FACT[N - k] // (FACT[c] * FACT[N - k - c])
                for s in range(0, S - step + 1):
                    t = types[k][s]
                    o = order[k][s]
                    if t:
                        nt[k + c][s + step] += t
                    if o:
                        no[k + c][s + step] += o * binom
        types, order = nt, no
    return types[N][S], order[N][S]


def scan(m, n, store=False, verbose=False, p=None):
    N = n + 2
    page = (p + 1) if p is not None else (n // 2 + 1)
    S = page * m
    us = [u for u in range(2, m // 2 + 1) if gcd(u, m) == 1]
    tg = [page * (u - 1) for u in us]
    tab = [[(u * v) // m for v in range(m)] for u in us]

    ntypes = 0
    dim_c = 0
    dim_q = 0
    nstab = 0
    stable = [] if store else None
    fN = FACT[N]

    def leaf(a):
        nonlocal ntypes, dim_c, dim_q, nstab
        ntypes += 1
        size = fN
        run = 1
        prev = a[0]
        for i in range(1, N):
            x = a[i]
            if x == prev:
                run += 1
            else:
                size //= FACT[run]
                run = 1
                prev = x
        size //= FACT[run]
        dim_c += size
        ok = True
        for j in range(len(us)):
            t = tab[j]
            s = 0
            for x in a:
                s += t[x]
            if s != tg[j]:
                ok = False
                break
        if ok:
            nstab += 1
            dim_q += size
            if stable is not None:
                stable.append(a)
        if verbose and ntypes % 2000000 == 0:
            print(f"    ..{ntypes:,} types, dim_q so far {dim_q:,}", flush=True)

    def rec(start, k, rem, prefix):
        if k == 1:
            if start <= rem < m:
                leaf(prefix + (rem,))
            return
        for v in range(start, m):
            rest = rem - v
            if rest < v * (k - 1):
                break
            if rest > (m - 1) * (k - 1):
                continue
            rec(v, k - 1, rest, prefix + (v,))

    t0 = time.time()
    if S >= N:                      # nothing to do otherwise
        rec(1, N, S, ())
    dt = time.time() - t0
    return dict(m=m, n=n, ntypes=ntypes, dim_c=dim_c, dim_q=dim_q,
                nstab=nstab, secs=dt, stable=stable)


def report(m, n, verbose=False, p=None):
    et, ec = exact(m, n, p=p)
    r = scan(m, n, store=True, verbose=verbose, p=p)
    ok = (r["ntypes"] == et) and (r["dim_c"] == ec)
    print(f"X_{m}^{n}: types {r['ntypes']:,} (exact {et:,})   "
          f"dim_C {r['dim_c']:,} (exact {ec:,})   "
          f"stable types {r['nstab']:,}   dim_Q {r['dim_q']:,}   "
          f"{r['secs']:.1f}s   {'PASS' if ok else 'FAIL'}")
    assert ok, r
    return r


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "n4"
    if cmd == "n4":                       # regression against the old eight rows
        for m in sorted(N4):
            dc, dq = N4[m]
            r = report(m, 4)
            assert (r["dim_c"], r["dim_q"]) == (dc, dq), (m, r)
        print("n = 4 regression: all eight rows match")
    elif cmd == "exact6":                 # no enumeration, just the counts
        for m in (3, 4, 5, 6, 7, 8, 10, 12, 44):
            et, ec = exact(m, 6)
            print(f"X_{m}^6: types {et:,}   dim_C H^(3,3)_prim {ec:,}")
    elif cmd == "n6small":
        for m in (3, 4, 5, 6, 7, 8, 10, 12):
            report(m, 6)
    elif cmd == "n6":
        report(44, 6, verbose=True)
    elif cmd == "diamond6":
        for pp in (1, 2, 3):
            r = report(44, 6, verbose=True, p=pp)
            print(f"  p={pp}: dim_C {r['dim_c']:,}   dim_Q {r['dim_q']:,}")
        r4 = report(44, 6, verbose=True, p=4)
        print(f"  p=4: dim_C {r4['dim_c']:,}   dim_Q {r4['dim_q']:,}  (Hodge symmetry check)")
    else:
        raise SystemExit(f"unknown command {cmd!r}")


if __name__ == "__main__":
    main()
