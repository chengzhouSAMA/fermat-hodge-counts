"""Recompute the numbers quoted in conditional-proof.md; check wording and encoding."""
import io, runpy, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))

hn = runpy.run_path(os.path.join(HERE, "hodge-number.py"))
res = hn["scan"](44, 6)
doc = io.open(os.path.join(HERE, "conditional-proof.md"), encoding="utf-8").read()

total = 2 * 32224114 + 2 * 5536791413 + 2 * 62084926672 + 130333031003

checks = [
    ("dim_Q 822,935,947", res["dim_q"] == 822935947 and "822,935,947" in doc),
    ("stable types 29,610", res["nstab"] == 29610 and "29,610" in doc),
    ("dim_C 130,333,031,003", res["dim_c"] == 130333031003 and "130,333,031,003" in doc),
    ("diamond total 265,640,915,401", total == 265640915401 and "265,640,915,401" in doc),
    ("H1 H2 H3 present", all(k in doc for k in ("H1", "H2", "H3"))),
    ("H2 marked unverified", "未核" in doc),
    ("labelled conditional", "条件" in doc and "不是霍奇猜想的证明" in doc),
    ("no mojibake", "\ufffd" not in doc),
]
bad = [n for n, ok in checks if not ok]
print("dim_q =", res["dim_q"], "| nstab =", res["nstab"], "| dim_c =", res["dim_c"])
for n, ok in checks:
    print(("  PASS  " if ok else "  FAIL  ") + n)
print("CONDITIONAL_DOC", "OK" if not bad else "FAIL")
sys.exit(0 if not bad else 1)