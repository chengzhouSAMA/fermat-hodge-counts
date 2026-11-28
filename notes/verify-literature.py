# -*- coding: utf-8 -*-
"""Self-check for the 2026-11 literature layer (notes/literature-2026-11.md + README edits)."""
import io, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))

fails = []


def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + extra) if extra else ""))
    if not cond:
        fails.append(name)


lit = io.open(os.path.join(HERE, "literature-2026-11.md"), encoding="utf-8", newline="").read()
readme = io.open(os.path.join(HERE, os.pardir, "README.zh.md"), encoding="utf-8", newline="").read()
tsv = io.open(os.path.join(HERE, "jumagulov-table11.tsv"), encoding="utf-8", newline="").read().splitlines()

check("lit no U+FFFD", "\ufffd" not in lit)
check("readme no U+FFFD", "\ufffd" not in readme)
for aid in ["2608.18134", "2611.29763", "2101.04739", "1711.02628"]:
    check("lit cites " + aid, aid in lit)
check("tsv rows", len(tsv) == 90, "lines=%d" % len(tsv))
check("tsv header", tsv[0].split("\t")[:3] == ["m", "orb", "D"], tsv[0])
check("tsv m=21 orb=64", any(r.startswith("21\t64\t") for r in tsv))
check("tsv m=81 orb=504", any(r.startswith("81\t504\t") for r in tsv))

check("lit has nine-level table", lit.count("| 吻合 |") == 9, "rows=%d" % lit.count("| 吻合 |"))
check("readme has census bullet", "文献级外部核对（新增，9 个 level）" in readme)
check("readme retracts Kang", "查无此文，已撤回" in readme)
check("readme no live Kang claim", "已由 Kang 定理证明" not in readme)
check("readme marks even-degree unverified", "状态**未核实**" in readme)
check("readme points to note", "notes/literature-2026-11.md" in readme)

print("LITERATURE_DOCS", "OK" if not fails else "FAIL " + ",".join(fails))
sys.exit(0 if not fails else 1)