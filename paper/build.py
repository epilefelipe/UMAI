#!/usr/bin/env python3
"""Build paper/umai-paper.pdf from paper/umai-paper.md.

Pipeline: Markdown -> HTML (python-markdown) -> PDF (LibreOffice headless).
Requires: python `markdown`, and `soffice` (LibreOffice) on PATH.
"""
import base64
import re
import subprocess
import sys
from pathlib import Path

import markdown

BASE = Path(__file__).resolve().parent
SRC = BASE / "umai-paper.md"
HTML = BASE / "umai-paper.html"
PDF = BASE / "umai-paper.pdf"

CSS = """
@page { size: A4; margin: 20mm 18mm 20mm 18mm; }
body { font-family: "Liberation Serif", "Times New Roman", serif; font-size: 10.8pt;
       line-height: 1.42; color: #111; max-width: 100%; }
h1 ~ p { margin: 0 0 2pt 0; }
h1 { font-size: 19pt; line-height: 1.2; margin: 0 0 6pt 0; }
h2 { font-size: 13pt; margin: 16pt 0 5pt 0; page-break-after: avoid; }
h3 { font-size: 11.2pt; margin: 11pt 0 4pt 0; page-break-after: avoid; }
p { margin: 0 0 7pt 0; text-align: justify; }
h1 ~ p { margin: 0 0 7pt 0; }
table { border-collapse: collapse; margin: 8pt 0; font-size: 9.5pt; page-break-inside: avoid; }
th, td { border: 1px solid #999; padding: 3pt 4pt; text-align: left; vertical-align: top; font-size: 9pt; }
th { background: #eee; }
code { font-family: "Liberation Mono", monospace; font-size: 9pt; }
pre { background: #f4f4f4; border: 1px solid #ddd; padding: 6pt; white-space: pre-wrap;
      page-break-inside: avoid; font-size: 8.6pt; }
blockquote { border-left: 3px solid #bbb; margin: 0 0 7pt 0; padding-left: 8pt; color: #333; }
strong { font-weight: bold; }
"""


def main():
    body = markdown.markdown(
        SRC.read_text(encoding="utf-8"),
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
    )
    # Embed local images as data URIs so LibreOffice renders them in the PDF
    def _inline(m):
        f = BASE / m.group(2)
        if not f.exists():
            return m.group(0)
        data = base64.b64encode(f.read_bytes()).decode("ascii")
        return f'<img width="600" alt="{m.group(1)}" src="data:image/png;base64,{data}"'

    body = re.sub(r'<img alt="([^"]*)" src="([^"]+\.png)"', _inline, body)
    body = body.replace("<table>", '<table border="1" cellspacing="0" cellpadding="3" width="100%">')
    html = (
        "<!doctype html><html><head><meta charset=\"utf-8\">"
        "<title>UMAI: A Standard Unit for Measuring Comprehension Debt, the Gap Between AI Progress and Human Understanding</title>"
        f"<style>{CSS}</style></head><body>{body}</body></html>"
    )
    HTML.write_text(html, encoding="utf-8")

    cmd = [
        "soffice",
        "--headless",
        "-env:UserInstallation=file:///tmp/opencode/lo_profile",
        "--convert-to",
        "pdf",
        "--outdir",
        str(BASE),
        str(HTML),
    ]
    try:
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except FileNotFoundError:
        sys.exit("soffice (LibreOffice) not found; install it or convert the HTML manually.")

    if not PDF.exists():
        sys.exit("PDF was not produced")
    print(f"Built {PDF.relative_to(BASE.parent)} ({PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
