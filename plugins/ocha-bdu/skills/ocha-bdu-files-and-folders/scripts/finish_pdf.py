#!/usr/bin/env python3
"""Give a final PDF the BDU opening view, and check it has a proper title.

    python3 finish_pdf.py export/<name>.pdf [--title "Document title"]

The BDU standard (SKILL.md §5, Javier, 2 Dec 2026) for every final PDF BDU delivers:
  - navigation tab: Page Only (no sidebar)          Root /PageMode /UseNone
  - page layout: Single Page                        Root /PageLayout /SinglePage
  - magnification: Fit Page, opens on page 1       Root /OpenAction [page 1 /Fit]
  - no window options, except: show the document title in the window bar
                                                    ViewerPreferences /DisplayDocTitle true
  - a proper title in the document properties (the window bar shows it, not the file name).

Chrome's PDFs only carry the title (from the page's <title>), so every tool that writes a
final PDF runs this at the end: print_pdf.py, export_ai.py --pdf, and the ocha-bdu-utilities
compress tool. Acrobat honours these settings; Preview and Chrome ignore them.

The file is changed in place. Needs pikepdf (python3 -m pip install --user pikepdf).
"""
import argparse
import os
import re
import sys

import pikepdf
from pikepdf import Array, Dictionary, Name

# Titles that are not a real document title: tool defaults, and file names.
PLACEHOLDER = re.compile(r"^(untitled\b.*|about:blank|document\d*|microsoft word.*|copy of untitled.*)$", re.I)
FILE_LIKE = re.compile(r"\.(html?|pdf|svg|ai|indd|docx?|pptx?)$", re.I)
# Window options a PDF can carry; the BDU view has none of them (only the title is shown).
WINDOW_OPTIONS = ("/HideToolbar", "/HideMenubar", "/HideWindowUI", "/FitWindow", "/CenterWindow",
                  "/NonFullScreenPageMode")
ADVICE = "Give the page a real <title>, or pass --title \"…\" with the document’s own name"


def title_problem(title, path=None):
    """Why `title` is not a proper document title, or None if it is. `path`: the PDF's file,
    whose name the title must not merely copy (a tool's default)."""
    t = (title or "").strip()
    if not t:
        return "the PDF has no title"
    if PLACEHOLDER.match(t):
        return f"the title “{t}” is a placeholder"
    # Underscores never appear in a real title; an extension or the file's own name is a file name.
    if FILE_LIKE.search(t) or "_" in t or (isinstance(path, str) and t == os.path.splitext(os.path.basename(path))[0]):
        return f"the title “{t}” is a file name, not a title"
    return None


def finish(src, title=None, dest=None):
    """Give the PDF the BDU opening view (and `title`, if given) and save it to `dest`
    (default: in place). `src` is a path or a file object (e.g. Chrome's bytes in a BytesIO).
    Returns None, or why the title is not proper (see ADVICE)."""
    dest = dest or src
    with pikepdf.open(src, allow_overwriting_input=dest is src) as pdf:
        if title:
            pdf.docinfo[Name.Title] = title
            # Keep the XMP title in step when the file has XMP: Acrobat may read either one.
            if Name.Metadata in pdf.Root:
                with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
                    meta["dc:title"] = title
        root = pdf.Root
        root.PageMode = Name.UseNone
        root.PageLayout = Name.SinglePage
        root.OpenAction = Array([pdf.pages[0].obj, Name.Fit])
        prefs = root.get(Name.ViewerPreferences)
        if not isinstance(prefs, Dictionary):
            prefs = Dictionary()
        for key in WINDOW_OPTIONS:   # other preferences (e.g. print scaling) are kept
            if key in prefs:
                del prefs[key]
        prefs.DisplayDocTitle = True
        root.ViewerPreferences = prefs
        problem = title_problem(str(pdf.docinfo.get(Name.Title, "")), dest)
        pdf.save(dest)
    return problem


def opening_view(path):
    """What a viewer will open the PDF with (for checks and tests)."""
    with pikepdf.open(path) as pdf:
        root, prefs = pdf.Root, pdf.Root.get(Name.ViewerPreferences, Dictionary())
        oa = root.get(Name.OpenAction)
        first = pdf.pages[0].obj.objgen
        return dict(page_mode=str(root.get(Name.PageMode, "")),
                    page_layout=str(root.get(Name.PageLayout, "")),
                    open_action=(oa is not None and len(oa) == 2 and oa[0].objgen == first
                                 and str(oa[1]) == "/Fit"),
                    display_doc_title=bool(prefs.get(Name.DisplayDocTitle, False)),
                    window_options=sorted(k for k in WINDOW_OPTIONS if k in prefs),
                    title=str(pdf.docinfo.get(Name.Title, "")))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--title", help="set this document title (otherwise the PDF's own title is kept)")
    a = ap.parse_args()
    if not os.path.isfile(a.pdf) or not os.path.getsize(a.pdf):
        sys.exit(f"finish_pdf: {a.pdf} is missing or 0 bytes (a Dropbox online-only file?)")
    problem = finish(a.pdf, a.title)
    print(f"Opening view set: {a.pdf}")
    if problem:
        sys.exit(f"finish_pdf: {problem}. {ADVICE}.")


if __name__ == "__main__":
    main()
