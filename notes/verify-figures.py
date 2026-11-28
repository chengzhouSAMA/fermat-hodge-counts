# -*- coding: utf-8 -*-
"""Check the figures and the README references.

Structural only: the PNG signature and IHDR give real dimensions, so a blank or
truncated file is caught here rather than by eye.
"""
import io, os, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FIGDIR = os.path.join(ROOT, "docs", "figures")
FIGS = ["split-coverage.png", "primitive-dimensions.png", "hodge-numbers-x44-6.png"]
READMES = ["README.md", "README.zh.md"]
MIN_BYTES = 20000
MIN_PX = 900


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


ok = True
for name in FIGS:
    path = os.path.join(FIGDIR, name)
    if not os.path.exists(path):
        ok = False
        print("MISSING %s" % name)
        continue
    size = os.path.getsize(path)
    dims = png_size(path)
    if dims is None:
        ok = False
        print("NOT PNG %s" % name)
        continue
    w, h = dims
    good = size >= MIN_BYTES and w >= MIN_PX and h >= 400
    print("%-28s %7d bytes  %4dx%-4d  %s" % (name, size, w, h, "ok" if good else "FAIL"))
    ok = ok and good

master = io.open(os.path.join(HERE, "make-figures.py"), encoding="utf-8").read()
for name in FIGS:
    if name not in master:
        ok = False
        print("FAIL make-figures.py does not produce %s" % name)

for rel in READMES:
    text = io.open(os.path.join(ROOT, rel), encoding="utf-8").read()
    if "\ufffd" in text:
        ok = False
        print("MOJIBAKE %s" % rel)
    for name in FIGS:
        ref = "docs/figures/" + name
        if ref not in text:
            ok = False
            print("FAIL %s has no reference to %s" % (rel, name))
    print("%s: %d chars, %d figure references" % (
        rel, len(text), sum(text.count("docs/figures/" + n) for n in FIGS)))

print("FIGURES_OK" if ok else "FIGURES_FAIL")
sys.exit(0 if ok else 1)