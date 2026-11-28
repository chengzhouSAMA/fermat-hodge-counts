# -*- coding: utf-8 -*-
"""Structural checks for the four rendered PDFs and their HTML sources."""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = [("paper-zh", b"SimSun", 4), ("paper-en", b"TimesNewRomanPSMT", 4),
        ("report-zh", b"SimSun", 5), ("report-en", b"TimesNewRomanPSMT", 5)]
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))
    if not ok:
        fails.append(name)


for doc, want_font, want_tables in DOCS:
    pdf = os.path.join(ROOT, doc + ".pdf")
    html = os.path.join(ROOT, doc + ".html")
    check(doc + " pdf exists", os.path.exists(pdf))
    check(doc + " html exists", os.path.exists(html))
    if not (os.path.exists(pdf) and os.path.exists(html)):
        continue
    data = io.open(pdf, "rb").read()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
    check(doc + " pdf header", data.startswith(b"%PDF"))
    check(doc + " page count", 4 <= pages <= 20, "pages=%d" % pages)
    check(doc + " size", len(data) > 200000, "bytes=%d" % len(data))
    check(doc + " embedded font", want_font in data)
    check(doc + " vector math (no raster)", data.count(b"/Subtype /Image") == 0)
    h = io.open(html, encoding="utf-8").read()
    check(doc + " html math", h.count("$") >= 200, "dollars=%d" % h.count("$"))
    check(doc + " html tables", h.count("<table>") == want_tables,
          "tables=%d want=%d" % (h.count("<table>"), want_tables))
    check(doc + " no mojibake", "\ufffd" not in h)

print("PDF", "OK" if not fails else "FAIL " + ",".join(fails))
sys.exit(0 if not fails else 1)