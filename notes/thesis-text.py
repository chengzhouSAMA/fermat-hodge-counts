"""Fetch the USM thesis once and either dump its text or grep it.

Replaces the earlier pair of one-off scripts (fetch-x5-number.py,
extract-thesis-text.py): both downloaded the same 1.3 MB PDF, so one tool with
two modes is enough.

  python thesis-text.py dump                 # write notes/.thesis-full.txt
  python thesis-text.py grep "Teorema 2.1.4" # print matching lines with context

Why this thesis: it states Shioda's Hodge-character theorem verbatim
(Teorema 2.1.4, p.53) and prints an actual dimension for X_5^4 (p.58) — the
external check recorded in notes/x5-thesis-quote.txt.
"""
import io
import os
import re
import sys
import urllib.request

URL = (
    "https://cris.usm.cl/server/api/core/bitstreams/"
    "c78c8fca-3359-4ea3-8667-8e15de8e865a/content"
)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".thesis-full.txt")
CTX = 400

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def fetch_text() -> str:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
    from pypdf import PdfReader

    reader = PdfReader(io.BytesIO(data))
    pages = []
    for i, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ""
        except Exception as exc:  # keep scanning; a few pages fail to decode
            pages.append(f"\n=== page {i} (extract failed: {exc}) ===")
            continue
        pages.append(f"\n=== page {i} ===")
        pages.append(re.sub(r"[ \t]+", " ", text))
    print(f"downloaded {len(data)} bytes, {len(reader.pages)} pages", file=sys.stderr)
    return "\n".join(pages)


def main(argv) -> int:
    mode = argv[0] if argv else "dump"
    body = fetch_text()
    with io.open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    print(f"chars={len(body)} -> {OUT}", file=sys.stderr)
    if mode != "grep":
        return 0
    if len(argv) < 2:
        print("usage: thesis-text.py grep PATTERN", file=sys.stderr)
        return 2
    flat = body
    hits = 0
    for m in re.finditer(re.escape(argv[1]), flat):
        a, b = max(0, m.start() - CTX), min(len(flat), m.end() + CTX)
        print(f"\n--- hit {hits + 1} ---\n{flat[a:b]}")
        hits += 1
    print(f"\nhits={hits}", file=sys.stderr)
    return 0 if hits else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
