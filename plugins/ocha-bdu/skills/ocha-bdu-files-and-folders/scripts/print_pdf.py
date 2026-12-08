#!/usr/bin/env python3
"""Print an HTML page to a final PDF, finished to the BDU standard.

    python3 print_pdf.py tools/index.html -o export/<name>.pdf [--title "…"] [--subject "…"] [--keywords "…"] [--lang …]

Prints with the Chrome already on the Mac or PC (backgrounds on, page size from the page's
@page rule, as many pages as the page has), then runs finish_pdf.py on the result: the BDU
opening view (Page Only, Single Page, Fit Page, page 1, title in the window bar), properties
(title, author OCHA, subject, keywords) and language. They come from the page itself: <title>,
<meta name="subject">, <meta name="keywords"> and <html lang>; the options override them.

Use this, not Chrome's own print dialog or a bare `--print-to-pdf`, for every final PDF made
from HTML: those leave the opening view and most properties unset. A job's own build script calls this script
(or finish_pdf.finish() on its own PDF) as its last step.

Needs Google Chrome and pikepdf (python3 -m pip install --user pikepdf).
"""
import argparse
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "export_ai"))
from chrome import Chrome  # noqa: E402
from finish_pdf import ADVICE, check_lang, finish  # noqa: E402


def print_pdf(src, out, title=None, subject=None, keywords=None, lang=None):
    """Print `src` (an HTML file) to `out` and finish it. Returns what the PDF still lacks ([]: nothing)."""
    with Chrome() as chrome:
        data = chrome.print_html(src)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    return finish(io.BytesIO(data), title, out, subject=subject, keywords=keywords, lang=lang, html=src)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("input")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--title", help="document title (default: the page’s <title>)")
    ap.add_argument("--subject", help="the product’s full title (default: <meta name=\"subject\">)")
    ap.add_argument("--keywords", help="2–3 topic words; OCHA is added (default: <meta name=\"keywords\">)")
    ap.add_argument("--lang", help="main language, e.g. en-US (default: the page’s <html lang>)")
    a = ap.parse_args()
    try:
        check_lang(a.lang)
    except ValueError as e:
        sys.exit(f"print_pdf: {e}")
    if not os.path.isfile(a.input) or not os.path.getsize(a.input):
        sys.exit(f"print_pdf: {a.input} is missing or 0 bytes (a Dropbox online-only file?)")
    missing = print_pdf(a.input, a.output, a.title, a.subject, a.keywords, a.lang)
    print(f"PDF: {os.path.abspath(a.output)}")
    if missing:
        sys.exit(f"print_pdf: {'; '.join(missing)}. {ADVICE}.")


if __name__ == "__main__":
    main()
