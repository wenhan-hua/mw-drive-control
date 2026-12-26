"""Render this project to print-ready PDFs.

Two paths, because the project has two kinds of document:

  index.html  -> Chrome headless --print-to-pdf  (keeps the two charts)
  docs/*.md   -> styled HTML -> Chrome headless --print-to-pdf

Both are then stamped with a footer rule, document name and page numbers via
PyMuPDF. Output goes to pdf/<name>.pdf.

The markdown path and its stylesheet follow the same recipe as the LD
protection-circuit project's scripts/make_pdf.py, so the two projects' printed
docs look like they come from the same lab.

Usage:
  python scripts/make_pdf.py                 # index.html + the three review docs
  python scripts/make_pdf.py docs/foo.md     # just that one

Needs: markdown, pymupdf. If this project has no .venv, it will run under any
interpreter that has them -- for example the LD project's:
  "../LD protection circuit/.venv/bin/python" scripts/make_pdf.py
"""
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import markdown
import fitz

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pdf"

INK, BLUE, ORANGE, MUTED, RULE = "#0b0b0b", "#2a78d6", "#eb6834", "#52514e", "#dddcd8"

CSS = f"""
@page {{ size: A4; margin: 16mm 15mm 18mm 15mm; }}
* {{ box-sizing: border-box; }}
body {{
  font-family: -apple-system, "Helvetica Neue", Arial, sans-serif;
  font-size: 9.6pt; line-height: 1.52; color: {INK};
  margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact;
}}
h1 {{
  font-size: 19pt; margin: 0 0 2mm; letter-spacing: -0.3pt;
  padding-bottom: 2.5mm; border-bottom: 2.4pt solid {BLUE};
}}
h2 {{
  font-size: 12.6pt; color: {BLUE}; margin: 8mm 0 2.5mm;
  padding-bottom: 1.2mm; border-bottom: 0.6pt solid {RULE};
  break-after: avoid; break-inside: avoid;
}}
h3 {{ font-size: 10.6pt; margin: 5mm 0 1.8mm; break-after: avoid; }}
h4 {{ font-size: 9.9pt; margin: 4mm 0 1.5mm; color: {MUTED}; break-after: avoid; }}
h1+p, h2+p, h3+p, h2+table, h3+table, h2+ul, h3+ul {{ margin-top: 0; }}
p, ul, ol {{ margin: 0 0 2.6mm; }}
ul, ol {{ padding-left: 5.5mm; }}
li {{ margin-bottom: 1.1mm; }}
li > ul, li > ol {{ margin-top: 1.1mm; }}
strong {{ font-weight: 650; }}
code {{
  font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 8.5pt;
  background: #f2f1ee; padding: 0.4mm 1.1mm; border-radius: 1.2mm;
}}
pre {{
  background: #f7f6f3; border: 0.5pt solid {RULE}; border-radius: 1.5mm;
  padding: 2.5mm 3mm; break-inside: avoid;
}}
pre code {{ background: none; padding: 0; font-size: 8.3pt; line-height: 1.42; }}
hr {{ border: none; border-top: 0.6pt solid {RULE}; margin: 6mm 0; }}
a {{ color: {BLUE}; text-decoration: none; }}

table {{
  border-collapse: collapse; width: 100%; margin: 0 0 3.2mm;
  font-size: 8.7pt; break-inside: auto;
}}
thead {{ display: table-header-group; }}
tr {{ break-inside: avoid; }}
th {{
  background: #eef1f5; color: {INK}; font-weight: 650; text-align: left;
  border: 0.5pt solid #c9ccd1; padding: 1.5mm 2mm; line-height: 1.32;
}}
td {{ border: 0.5pt solid {RULE}; padding: 1.5mm 2mm; vertical-align: top; line-height: 1.38; }}
tbody tr:nth-child(even) td {{ background: #faf9f7; }}

blockquote {{
  margin: 3mm 0; padding: 2.4mm 3mm 2.4mm 3.5mm;
  border-left: 2.2pt solid {BLUE}; background: #f4f8fd;
  border-radius: 0 1.5mm 1.5mm 0; break-inside: avoid;
}}
blockquote p {{ margin: 0 0 1.5mm; }}
blockquote p:last-child {{ margin-bottom: 0; }}
blockquote.warn {{ border-left-color: {ORANGE}; background: #fdf3ee; }}
"""

HTML = """<!DOCTYPE html><html><head><meta charset="utf-8">
<style>{css}</style></head><body>{body}</body></html>"""


def chrome_pdf(url: str, pdf_path: Path, tmpdir: str):
    subprocess.run(
        [CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
         f"--user-data-dir={tmpdir}/cd", "--no-pdf-header-footer",
         "--virtual-time-budget=6000", f"--print-to-pdf={pdf_path}", url],
        check=True, capture_output=True, timeout=180,
    )


def from_markdown(md_path: Path) -> Path:
    body = markdown.markdown(
        md_path.read_text(),
        extensions=["tables", "fenced_code", "attr_list", "sane_lists"],
    )
    # tag warning callouts so they get the orange treatment
    body = re.sub(r"<blockquote>\s*<p>(⚠️|🔴)", r'<blockquote class="warn"><p>\1', body)
    OUT.mkdir(exist_ok=True)
    pdf_path = OUT / (md_path.stem + ".pdf")
    with tempfile.TemporaryDirectory() as td:
        html_file = Path(td) / "doc.html"
        html_file.write_text(HTML.format(css=CSS, body=body))
        chrome_pdf(html_file.as_uri(), pdf_path, td)
    stamp(pdf_path, md_path.name)
    return pdf_path


def from_page(html_path: Path, out_name: str) -> Path:
    """Print index.html itself, so the two charts survive into the PDF.

    ?print=1 makes the page force its light theme and expand the collapsed
    data tables before Chrome snapshots it.
    """
    OUT.mkdir(exist_ok=True)
    pdf_path = OUT / (out_name + ".pdf")
    with tempfile.TemporaryDirectory() as td:
        chrome_pdf(html_path.as_uri() + "?print=1", pdf_path, td)
    stamp(pdf_path, html_path.name)
    return pdf_path


def stamp(pdf_path: Path, name: str):
    """Add a footer rule, document name and page numbers."""
    doc = fitz.open(pdf_path)
    n = doc.page_count
    left = f"mw-drive-control  ·  {name}  ·  {date.today().isoformat()}"
    for i, page in enumerate(doc, 1):
        w, h = page.rect.width, page.rect.height
        y = h - 30
        page.draw_line(fitz.Point(42, y), fitz.Point(w - 42, y),
                       color=(0.86, 0.86, 0.85), width=0.5)
        page.insert_text((42, y + 11), left, fontsize=7.2,
                         fontname="helv", color=(0.42, 0.42, 0.40))
        label = f"{i} / {n}"
        tw = fitz.get_text_length(label, fontname="helv", fontsize=7.2)
        page.insert_text((w - 42 - tw, y + 11), label, fontsize=7.2,
                         fontname="helv", color=(0.42, 0.42, 0.40))
    doc.save(str(pdf_path), incremental=True, encryption=fitz.PDF_ENCRYPT_KEEP)
    doc.close()


DEFAULTS = ["visual-summary.html", "index.html", "docs/horn-geometry.md",
            "docs/drive-chain.md", "docs/open-questions.md"]

if __name__ == "__main__":
    for t in sys.argv[1:] or DEFAULTS:
        src = ROOT / t
        name = {"index.html": "review-summary",
                "visual-summary.html": "visual-summary"}.get(t, src.stem)
        p = from_page(src, name) if src.suffix == ".html" else from_markdown(src)
        d = fitz.open(p)
        print(f"{p.relative_to(ROOT)}  —  {d.page_count} pages, "
              f"{p.stat().st_size // 1024} KB")
        d.close()
