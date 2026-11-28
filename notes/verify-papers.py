# -*- coding: utf-8 -*-
"""Structural checks for the two manuscripts (paper-zh.md, paper-en.md)."""
import io, re, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))

fails = []


def check(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + ((" | " + extra) if extra else ""))
    if not cond:
        fails.append(name)


zh = io.open(os.path.join(HERE, os.pardir, "paper-zh.md"), encoding="utf-8", newline="").read()
en = io.open(os.path.join(HERE, os.pardir, "paper-en.md"), encoding="utf-8", newline="").read()

for tag, s in (("zh", zh), ("en", en)):
    check(tag + " no U+FFFD", "\ufffd" not in s)
    check(tag + " has abstract", "## Abstract" in s or "## 摘要" in s)
    check(tag + " has references", "## References" in s or "## 参考文献" in s)
    check(tag + " 1,843,141", "1,843,141" in s)
    check(tag + " 822,935,947", "822,935,947" in s)
    check(tag + " 130,333,031,003", "130,333,031,003" in s)
    check(tag + " 265,640,915,401", "265,640,915,401" in s)
    check(tag + " 29,610", "29,610" in s)
    check(tag + " 80,874,529", "80,874,529" in s)
    check(tag + " Lean exit 0", "exit 0" in s)
    check(tag + " nine levels", "407" in s and "561" in s and "504" in s)

check("zh proposition", "命题 1" in zh)
check("zh lemma", "引理 2" in zh)
check("en proposition", "Proposition 1" in en)
check("en lemma", "Lemma 2" in en)
check("zh disclaims proof", "**不**证明霍奇猜想" in zh)
check("en disclaims proof", "do **not** prove" in en)
check("zh retracts Kang", "查无此文" in zh)
check("en retracts Kang", "no such reference could be found" in en)

# every markdown table row must have a consistent number of pipes per table block
def table_blocks(s):
    blocks, cur = [], []
    for line in s.replace("\r\n", "\n").split("\n"):
        if line.strip().startswith("|"):
            cur.append(line)
        else:
            if cur:
                blocks.append(cur)
                cur = []
    if cur:
        blocks.append(cur)
    return blocks


for tag, s in (("zh", zh), ("en", en)):
    blocks = table_blocks(s)
    check(tag + " table count", len(blocks) >= 4, "blocks=%d" % len(blocks))
    bad = []
    for i, b in enumerate(blocks):
        counts = {r.count("|") for r in b}
        if len(counts) != 1:
            bad.append((i, sorted(counts)))
    check(tag + " table pipe consistency", not bad, str(bad))

# the two numeric tables must carry the nine rows of counts
zh_rows = [r for r in zh.replace("\r\n", "\n").split("\n") if r.startswith("| 44 |")]
en_rows = [r for r in en.replace("\r\n", "\n").split("\n") if r.startswith("| 44 |")]
for tag, rows in (("zh", zh_rows), ("en", en_rows)):
    ok = (len(rows) == 2 and "1,843,141" in rows[0]
          and "130,333,031,003" in rows[1] and "822,935,947" in rows[1])
    check(tag + " m=44 rows", ok, "rows=%d" % len(rows))

print("PAPERS", "OK" if not fails else "FAIL " + ",".join(fails))
sys.exit(0 if not fails else 1)