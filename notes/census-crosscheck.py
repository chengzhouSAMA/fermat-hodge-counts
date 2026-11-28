"""Cross-check our X_m^4 orbit counts against Jumagulov's published census (arXiv:2608.18134v1, App. C, Table 11)."""
import runpy, sys, time

hn = runpy.run_path("hodge-number.py")
scan = hn["scan"]

# Table 11 column "orb" = number of Galois-orbit representatives = our stable multisets.
paper = {21: 64, 25: 39, 27: 68, 33: 104, 39: 140, 45: 245}
bad = []
for m in sorted(paper):
    t0 = time.time()
    r = scan(m, 4)
    ok = r["nstab"] == paper[m]
    print("m=%2d | ours nstab=%5d | paper orb=%5d | %s | dim_Q=%d | %.1fs"
          % (m, r["nstab"], paper[m], "OK" if ok else "MISMATCH", r["dim_q"], time.time() - t0))
    if not ok:
        bad.append(m)
print("CENSUS_XCHECK", "OK" if not bad else ("FAIL " + str(bad)))
sys.exit(0 if not bad else 1)