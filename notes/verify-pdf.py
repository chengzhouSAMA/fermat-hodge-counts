# -*- coding: utf-8 -*-
"""Structural checks for the four rendered PDFs.

The HTML sources are build artefacts and are not committed; when they are absent
the table and formula counts are taken from the Markdown sources instead, so the
check runs on a fresh clone with no build step.
"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = [("paper-zh", b"SimSun", 4), ("paper-en", b"TimesNewRomanPSMT", 4),
        ("report-zh", b"SimSun", 5), ("report-en", b"TimesNewRomanPSMT", 5)]
SEP = re.compile(r"^\|[\s:|-]+\|$")
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))
    if not ok:
        fails.append(name)


for doc, want_font, want_tables in DOCS:
    pdf = os.path.join(ROOT, doc + ".pdf")
    md = os.path.join(ROOT, doc + ".md")
    html = os.path.join(ROOT, doc + ".html")
    check(doc + " pdf exists", os.path.exists(pdf))
    check(doc + " md exists", os.path.exists(md))
    if not (os.path.exists(pdf) and os.path.exists(md)):
        continue
    data = io.open(pdf, "rb").read()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
    check(doc + " pdf header", data.startswith(b"%PDF"))
    check(doc + " page count", 4 <= pages <= 20, "pages=%d" % pages)
    check(doc + " size", len(data) > 200000, "bytes=%d" % len(data))
    check(doc + " embedded font", want_font in data)
    check(doc + " vector math (no raster)", data.count(b"/Subtype /Image") == 0)
    m = io.open(md, encoding="utf-8").read()
    check(doc + " md math", m.count("$") >= 200, "dollars=%d" % m.count("$"))
    if os.path.exists(html):
        h = io.open(html, encoding="utf-8").read()
        check(doc + " html math", h.count("$") >= 200, "dollars=%d" % h.count("$"))
        check(doc + " html tables", h.count("<table>") == want_tables,
              "tables=%d want=%d" % (h.count("<table>"), want_tables))
        check(doc + " no mojibake", "\ufffd" not in h)
    else:
        seps = [l for l in m.split("\n") if SEP.match(l.strip())]
        check(doc + " md tables", len(seps) == want_tables,
              "tables=%d want=%d" % (len(seps), want_tables))
        check(doc + " no mojibake", "\ufffd" not in m)

print("PDF", "OK" if not fails else "FAIL " + ",".join(fails))
sys.exit(0 if not fails else 1)