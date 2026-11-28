# -*- coding: utf-8 -*-
"""Markdown -> printable HTML -> PDF (Edge headless), MathJax tex-svg bundled locally."""
import io, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MATHJAX = os.path.join(HERE, "assets", "tex-svg.js")
EDGES = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
         r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
         r"C:\Program Files\Google\Chrome\Application\chrome.exe"]

PH = re.compile(r"\x00M(\d+)\x00")


def protect(text):
    store = []

    def repl(m):
        store.append(m.group(0))
        return "\x00M%d\x00" % (len(store) - 1)

    text = re.sub(r"\$\$(.+?)\$\$", repl, text, flags=re.S)
    text = re.sub(r"\$([^\n$]+?)\$", repl, text)
    return text, store


def restore(html, store):
    def repl(m):
        raw = store[int(m.group(1))]
        return raw.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return PH.sub(repl, html)


def inline(s):
    parts = re.split(r"(\x00M\d+\x00)", s)
    out = []
    for p in parts:
        if p.startswith("\x00M") and p.endswith("\x00"):
            out.append(p)
            continue
        p = p.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        p = re.sub(r"`([^`]+)`", r"<code>\1</code>", p)
        p = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", p)
        p = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", p)
        out.append(p)
    return "".join(out)


def is_table_line(l):
    return l.strip().startswith("|") and l.strip().endswith("|")


def table_html(rows):
    def cells(r):
        return [c.strip() for c in r.strip().strip("|").split("|")]
    body = rows[:]
    head = body[0]
    rest = body[1:]
    if rest and re.match(r"^[\s:|-]+$", rest[0]):
        rest = rest[1:]
    h = "<table><thead><tr>" + "".join("<th>%s</th>" % inline(c) for c in cells(head)) + "</tr></thead><tbody>"
    for r in rest:
        h += "<tr>" + "".join("<td>%s</td>" % inline(c) for c in cells(r)) + "</tr>"
    return h + "</tbody></table>"


def convert(md):
    md = md.replace("\r\n", "\n")
    md, store = protect(md)
    lines = md.split("\n")
    out = []
    i = 0
    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if not s:
            i += 1
            continue
        if s.startswith("```"):
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append("<pre><code>" + "<br>".join(x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") for x in buf) + "</code></pre>")
            i = j + 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            n = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (n, inline(m.group(2)), n))
            i += 1
            continue
        if re.match(r"^-{3,}$", s):
            out.append("<hr>")
            i += 1
            continue
        if is_table_line(l):
            j = i
            rows = []
            while j < len(lines) and is_table_line(lines[j]):
                rows.append(lines[j])
                j += 1
            out.append(table_html(rows))
            i = j
            continue
        if re.match(r"^[-*]\s+", s):
            j = i
            items = []
            while j < len(lines) and re.match(r"^[-*]\s+", lines[j].strip()):
                items.append(re.sub(r"^[-*]\s+", "", lines[j].strip()))
                j += 1
            out.append("<ul>" + "".join("<li>%s</li>" % inline(x) for x in items) + "</ul>")
            i = j
            continue
        j = i
        buf = []
        while j < len(lines) and lines[j].strip() and not is_table_line(lines[j]) \
                and not re.match(r"^(#{1,3})\s+", lines[j].strip()) and not lines[j].strip().startswith("```"):
            buf.append(lines[j].strip())
            j += 1
        out.append("<p>" + inline(" ".join(buf)) + "</p>")
        i = j
    return restore("\n".join(out), store)


CSS = """
@page { size: A4; margin: 21mm 19mm 22mm 19mm; }
html { -webkit-print-color-adjust: exact; }
body { font-family: "Times New Roman", "Songti SC", "SimSun", serif; font-size: 10.6pt;
       line-height: 1.62; color: #111; margin: 0; }
h1 { font-size: 16.5pt; line-height: 1.32; margin: 0 0 8pt 0; font-weight: 700; }
h2 { font-size: 12.4pt; margin: 15pt 0 6pt 0; font-weight: 700; page-break-after: avoid; }
h3 { font-size: 11pt; margin: 11pt 0 5pt 0; page-break-after: avoid; }
p { margin: 0 0 6.5pt 0; text-align: justify; }
strong { font-weight: 700; }
hr { border: 0; border-top: 0.6pt solid #bbb; margin: 10pt 0; }
table { border-collapse: collapse; margin: 7pt 0 11pt 0; font-size: 8.9pt;
        page-break-inside: avoid; width: 100%; }
th, td { border: 0.5pt solid #9a9a9a; padding: 3pt 4.5pt; text-align: left; vertical-align: top; }
th { background: #f1f1f1; font-weight: 700; }
code { font-family: "Consolas", monospace; font-size: 8.9pt; }
pre { background: #f7f7f7; border-left: 2pt solid #ccc; padding: 5pt 7pt; font-size: 8.5pt;
      white-space: pre-wrap; page-break-inside: avoid; }
pre code { font-size: 8.5pt; }
ul { margin: 0 0 7pt 0; padding-left: 16pt; }
li { margin-bottom: 2.5pt; }
mjx-container { font-size: 100% !important; }
mjx-container[display="true"] { margin: 5pt 0 !important; }
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="%(lang)s"><head><meta charset="utf-8">
<title>%(title)s</title>
<script>
window.MathJax = { tex: { inlineMath: [['$','$']], displayMath: [['$$','$$']] },
                    svg: { fontCache: 'local' }, options: { enableMenu: false } };
</script>
<script src="%(mathjax)s"></script>
<style>%(css)s</style></head><body>
%(body)s
</body></html>
"""


def find_edge():
    for p in EDGES:
        if os.path.exists(p):
            return p
    raise SystemExit("no browser found")


def build(name, lang):
    md_path = os.path.join(ROOT, name + ".md")
    md = io.open(md_path, encoding="utf-8").read()
    title = next((l[2:].strip() for l in md.split("\n") if l.startswith("# ")), name)
    body = convert(md)
    html = TEMPLATE % {"lang": lang, "title": title, "mathjax": "file:///" + MATHJAX.replace("\\", "/"),
                       "css": CSS, "body": body}
    html_path = os.path.join(ROOT, name + ".html")
    io.open(html_path, "w", encoding="utf-8", newline="\n").write(html)
    pdf_path = os.path.join(ROOT, name + ".pdf")
    profile = os.path.join(tempfile.gettempdir(), "edgepdf_" + name)
    edge = find_edge()
    url = "file:///" + html_path.replace("\\", "/")
    cmd = [edge, "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
           "--allow-file-access-from-files", "--no-pdf-header-footer", "--print-to-pdf-no-header",
           "--virtual-time-budget=25000", "--user-data-dir=" + profile,
           "--print-to-pdf=" + pdf_path, url]
    r = subprocess.run(cmd, capture_output=True, timeout=240)
    ok = os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 40000
    pages = 0
    if ok:
        data = io.open(pdf_path, "rb").read()
        ok = data.startswith(b"%PDF")
        pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
    print("%s: html=%d bytes pdf=%s pages=%d size=%s" % (
        name, len(html), ok,
        pages, os.path.getsize(pdf_path) if os.path.exists(pdf_path) else 0))
    if not ok:
        print("STDERR:", r.stderr.decode("utf-8", "replace")[-800:])
        return 1
    return 0


if __name__ == "__main__":
    names = sys.argv[1:] or ["paper-zh", "paper-en", "report-zh", "report-en"]
    langs = {"zh": "zh-CN", "en": "en"}
    rc = 0
    for n in names:
        rc |= build(n, langs.get(n.rsplit("-", 1)[-1], "en"))
    sys.exit(rc)