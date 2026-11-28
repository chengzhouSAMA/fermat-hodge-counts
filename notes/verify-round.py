# -*- coding: utf-8 -*-
"""Round gate: run the joining-gap scripts and check their printed markers."""
import io, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHECKS = [
    ("h2-split.py", "H2_SPLIT_OK"),
    ("h2-gap.py", "GAP_OK"),
    ("h2-gap.py", "T11_OK"),
    ("h2-lift.py", "LIFT_OK"),
    ("h2-lift.py", "closed by lifting: 0/14"),
    ("h2-orbit.py", "ORBIT_OK"),
    ("h2-orbit.py", "PULLBACK_OK"),
    ("h2-orbit.py", "SPLIT_OK"),
    ("h2-orbit.py", "LIFT_OK"),
    ("h2-check.py", "H2_NUMBERS_OK"),
    ("h2-anatomy.py", "ANATOMY_OK"),
    ("h2-anatomy33.py", "ANATOMY33_OK"),
    ("h2-verify33.py", "VERIFY33_OK"),
    ("h2-census.py", "CENSUS_OK"),
    # h2-criterion.py is a slow lane (scans m=3..72); run it by hand:
    #   python notes/h2-criterion.py  -> CRITERION_OK
    ("h2-defect.py", "DEFECT_OK"),
    ("h2-witness.py", "WITNESS_OK"),
    ("verify-docs.py", "DOCS_OK"),
]

ok = True
for script, marker in CHECKS:
    r = subprocess.run([sys.executable, script], cwd=HERE, capture_output=True, text=True, encoding="utf-8", errors="replace")
    got = marker in (r.stdout or "")
    if r.returncode != 0 or not got:
        ok = False
        print("FAIL %s: rc=%d marker=%r" % (script, r.returncode, marker))
        tail = (r.stderr or r.stdout or "")[-400:]
        print("   tail:", tail.replace("\n", " | "))
    else:
        print("ok   %s -> %s" % (script, marker))

for rel, needle in [("README.zh.md", "例外轨道"), ("README.zh.md", "h2-gap.py"),
                    ("README.md", "## The exceptional orbit"),
                    ("notes/h2-ledger.md", "7,200 / 1,843,141"),
                    ("notes/h2-orbit-44.md", "h2-orbit.py"),
                    ("notes/h2-orbit-44.md", "1, 23"),
                    ("notes/h2-orbit-44.md", "解剖"),
                    ("notes/h2-residue.md", "残余量"),
                    ("notes/h2-residue.md", "全空间"), ("notes/h2-census.md", "例外度"),
                    ("notes/h2-witness.md", "覆盖数")]:
    text = io.open(os.path.join(ROOT, rel), encoding="utf-8").read()
    if needle not in text:
        ok = False
        print("FAIL doc %s missing %r" % (rel, needle))
    else:
        print("ok   doc %s has %r" % (rel, needle))

print("ROUND_OK" if ok else "ROUND_FAIL")
sys.exit(0 if ok else 1)