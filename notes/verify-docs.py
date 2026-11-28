"""Minimal doc verification for the Hodge package (UTF-8 safe, run with python).

Checks that the four documents exist, carry no U+FFFD (mojibake), and still
contain the numbers and errata markers they are supposed to carry.  Exit code 1
on any miss so it can be used as a gate.
"""
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = {
    r"notes\h2-witness.md": ["1,738", "覆盖数", "9", "WITNESS_OK", "h2-witness.py"],
    r"notes\h2-census.md": [
        "例外度", "25", "66", "1738" if False else "1,738", "零平衡分裂", "留出",
        "h2-census.py", "h2-criterion.py", "h2-defect.py",
    ],
    "README.zh.md": ["例外轨道", "h2-gap.py", "CM 阿贝尔簇那一半", "1,843,142", "1,843,141", "sheet-stable.py", "400", "x5-thesis-quote.txt", "Teorema 2.1.4", "类型级外部核对"],
    "README.md": [
        "1,843,141", "822,935,947", "265,640,915,401", "Teorema 2.1.4",
        "README.zh.md", "DeepSeek V4.1 Flash", "The CM case", "DSH V41 Pro",
        "The exceptional orbit", "h2-gap.py",
    ],
    r"notes\h2-shioda-notes.md": [
        "Theorem 2.2", "joining lines", "Math. Ann.", "245",
        "Compositio Math.", "1980", "二手", "P1",
    ],
    r"notes\h2-ledger.md": [
        "H2.1", "H2.4", "H2.7", "100%", "例外轨道", "2,880",
        "1,843,141", "822,935,947", "3p", "已否证",
    ],
    r"notes\h2-orbit-44.md": [
        "7,200", "gcd", "X_{11}", "X_{4}", "1, 23", "23",
        "h2-orbit.py", "0/10", "稳定类型", "不可达",
        "h2-anatomy.py", "解剖", "190", "200",
    ],
    r"notes\cm-theorem-2026.md": [
        "2608.18134", "2026-10-06", "H2", "H3", "1,843,141",
        "does not assert that the mathematical statement is false",
    ],
    r"notes\hodge-classes-count-2026-11-22.md": [
        "1,843,142", "400", "1,751", "Kang", "X_44^6", "20 + 180 + 180 + 20", "Teorema 2.1.4", "|B_m^4|",
    ],
    r"notes\proof-attempt-2026-11-22.md": ["勘误", "1,843,142", "X_44^6"],
    r"notes\galois-multiplicity-2026-11-22.md": ["已被同日自查推翻", "1,843,142", "勘误"],
    r"notes\x5-thesis-quote.txt": [
        "20 + 180 + 180 + 20 = 400", "B_m^n", "orbit size", "Teorema 2.1.4", "dim_Q Hdg^{2,2}_prim(X_m^4) = |B_m^4|",
    ],
    r"notes\h2-residue.md": [
        "2m", "残余量", "990", "2,880", "7,200", "h2-anatomy33.py",
     "h2-verify33.py", "77,701",],
}

ok = True
for rel, needles in DOCS.items():
    path = ROOT + "\\" + rel
    try:
        with io.open(path, encoding="utf-8") as f:
            text = f.read()
    except OSError as exc:
        ok = False
        print(f"MISSING FILE {rel}: {exc}")
        continue
    if "\ufffd" in text:
        ok = False
        print(f"MOJIBAKE {rel}")
    for n in needles:
        if n not in text:
            ok = False
            print(f"MISSING {rel}: {n!r}")
    print(f"{rel}: {len(text)} chars, {len(needles)} needles ok")

print("DOCS_OK" if ok else "DOCS_FAIL")
sys.exit(0 if ok else 1)
