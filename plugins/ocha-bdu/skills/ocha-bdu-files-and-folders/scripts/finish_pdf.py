#!/usr/bin/env python3
"""Finish a final PDF to the BDU standard: opening view, properties and language.

    python3 finish_pdf.py export/<name>.pdf [--title "…"] [--subject "…"] [--keywords "a, b"] [--lang en-US]
    python3 finish_pdf.py export/<name>.pdf --show        # what the PDF has now; changes nothing

The BDU standard (SKILL.md §5) for every final PDF BDU delivers, from any software:
  Opening view (Javier, 2 Dec 2026)
  - navigation tab: Page Only (no sidebar)          Root /PageMode /UseNone
  - page layout: Single Page                        Root /PageLayout /SinglePage
  - magnification: Fit Page, opens on page 1       Root /OpenAction [page 1 /Fit]
  - no window options, except: show the document title in the window bar
                                                    ViewerPreferences /DisplayDocTitle true
  Properties and language (Joel's proposal, Javier, 8 Dec 2026), in the document info AND the XMP
  metadata, so every reader shows them:
  - Title: a readable product name, never the file name          Info /Title,    dc:title
  - Author: OCHA                                                  Info /Author,   dc:creator
  - Subject: the product's full title                             Info /Subject,  dc:description
  - Keywords: OCHA plus 2–3 topic words                           Info /Keywords, pdf:Keywords, dc:subject
  - Language: the main language of the text (en-US, fr-FR, ar)    Root /Lang,     dc:language

Every tool that writes a final PDF runs this at the end: print_pdf.py, export_ai.py --pdf and the
ocha-bdu-utilities compress tool. A PDF from Word, PowerPoint, InDesign or Canva gets it through
the “finish this PDF” step (SKILL.md §5). Values not given are kept from the PDF; Author is always
set. Acrobat honours the opening view; Preview and Chrome ignore it.

The file is saved over in place, and only once a re-read shows that nothing else changed (pages,
page content, fonts, links, tags). Needs pikepdf (python3 -m pip install --user pikepdf).
"""
import argparse
import hashlib
import os
import re
import sys
import tempfile
from html.parser import HTMLParser

import pikepdf
from pikepdf import Array, Dictionary, Name, String

AUTHOR = "OCHA"
# Titles that are not a real document title: tool defaults, and file names.
PLACEHOLDER = re.compile(r"^(untitled\b.*|about:blank|document\d*|microsoft word.*|powerpoint presentation"
                         r"|presentation\d*|copy of untitled.*)$", re.I)
FILE_LIKE = re.compile(r"\.(html?|pdf|svg|ai|indd|docx?|pptx?)$", re.I)
# A language tag as PDF readers and screen readers expect it (BCP 47): en, en-US, fr-FR, ar, zh-Hans.
LANG = re.compile(r"^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$")
# The document-info keys of the properties that come from the product's wording (Author is fixed).
INFO = {"title": Name.Title, "subject": Name.Subject, "keywords": Name.Keywords}
# Window options a PDF can carry; the BDU view has none of them (only the title is shown).
WINDOW_OPTIONS = ("/HideToolbar", "/HideMenubar", "/HideWindowUI", "/FitWindow", "/CenterWindow",
                  "/NonFullScreenPageMode")
ADVICE = ("Set them from the product’s own wording, never invented: --title, --subject, --keywords, --lang "
          "(from HTML: the page’s <title>, <html lang>, <meta name=\"subject\"> and <meta name=\"keywords\">)")


def title_problem(title, *paths):
    """Why `title` is not a proper document title, or None if it is. `paths`: files (the PDF, its
    source) whose name the title must not merely copy (a tool's default)."""
    t = (title or "").strip()
    if not t:
        return "the PDF has no title"
    if PLACEHOLDER.match(t):
        return f"the title “{t}” is a placeholder"
    # Underscores never appear in a real title; an extension or the file's own name is a file name.
    names = {os.path.splitext(os.path.basename(p))[0] for p in paths if isinstance(p, (str, os.PathLike))}
    if FILE_LIKE.search(t) or "_" in t or t in names:
        return f"the title “{t}” is a file name, not a title"
    return None


def keyword_list(keywords):
    """`keywords` ("a, b" or a list) as a list that starts with OCHA, without repeats."""
    if isinstance(keywords, str):
        keywords = re.split(r"[;,]", keywords)
    out = [AUTHOR]
    for k in keywords or []:
        k = k.strip()
        if k and k.lower() not in (o.lower() for o in out):
            out.append(k)
    return out


def lang_problem(lang):
    """Why `lang` is not a usable document language, or None if it is."""
    if not lang:
        return "it has no document language"
    if not LANG.match(lang):
        return f"its language “{lang}” is not a language tag like en-US, fr-FR or ar"
    return None


def check_lang(lang):
    """Raise ValueError if `lang` is given but is not a language tag (before anything is saved)."""
    if lang and lang_problem(lang):
        raise ValueError(lang_problem(lang))


def problems(props, *paths):
    """What the PDF's properties still lack against the standard (an empty list: nothing)."""
    found = [title_problem(props["title"], *paths), lang_problem(props["lang"])]
    if not props["subject"]:
        found.append("it has no subject (the product’s full title)")
    if len(props["keywords"]) < 2:
        found.append("its keywords have no topic words besides OCHA")
    return [p for p in found if p]


def reachable(pdf):
    """Every object a reader can reach from the document catalog. Not pdf.objects: that also lists
    unused objects (common in Word and Acrobat files saved incrementally), which a save drops."""
    containers = (Dictionary, pikepdf.Stream, Array)
    seen, stack = set(), [pdf.Root]
    while stack:
        obj = stack.pop()
        if obj.is_indirect:
            if obj.objgen in seen:
                continue
            seen.add(obj.objgen)
        if isinstance(obj, Array):
            children = obj
        else:
            yield obj
            # keys() + [k], not .values(): pikepdf 9.x has no .values() on dictionaries or streams,
            # and colleagues may have any version (crashed for Joel on 9.11, 9 Dec 2026). Tested on 9.11 and 10.18.
            children = [obj[k] for k in obj.keys()]
        stack.extend(v for v in children if isinstance(v, containers))


def fingerprint(pdf):
    """Everything finish() must leave as it was: pages and their content, fonts, links, tags."""
    def page_bytes(page):
        c = page.obj.get(Name.Contents)
        h = hashlib.sha256()
        for part in (c if isinstance(c, Array) else ([c] if c is not None else [])):
            h.update(part.read_bytes())   # decoded: a save may compress a stream that wasn't
        return h.hexdigest()

    def links(page):
        return [(str(a.get(Name.Subtype, "")), str(a.get(Name.A, Dictionary()).get(Name.URI, "")))
                for a in page.obj.get(Name.Annots, Array())]

    fonts, struct = [], 0
    for obj in reachable(pdf):
        if obj.get(Name.Type) == Name.Font:
            fonts.append(str(obj.get(Name.BaseFont, "")))
        elif Name.S in obj and Name.P in obj:     # a structure element: a tag
            struct += 1
    root = pdf.Root
    return dict(pages=[(page_bytes(p), [float(v) for v in p.mediabox], links(p)) for p in pdf.pages],
                fonts=sorted(fonts), tags=struct, tagged=Name.StructTreeRoot in root,
                marked=bool(root.get(Name.MarkInfo, Dictionary()).get(Name.Marked, False)),
                outlines=Name.Outlines in root)


def finish(src, title=None, dest=None, subject=None, keywords=None, lang=None, html=None, name=None):
    """Give the PDF the BDU opening view, properties and language, and save it to `dest` (default:
    in place). `src` is a path or a file object (e.g. Chrome's bytes in a BytesIO). Each value comes
    from the argument, else from `html` (the page it was printed from, see html_properties()), else
    is kept from the PDF. `name`: another file (e.g. the original of a compressed copy) whose name
    the title must not copy. Returns what is still missing (see problems(), ADVICE): [] when complete.
    Raises ValueError for a bad language tag, and RuntimeError if anything else in the PDF would
    change; either way `dest` is left untouched."""
    check_lang(lang)
    if dest is None:
        if not isinstance(src, (str, os.PathLike)):
            raise ValueError("finish(): give `dest` when `src` is a file object")
        dest = src
    head = html_properties(html) if html else {}
    given = dict(title=title, subject=subject, keywords=keywords, lang=lang)
    # Save beside the destination and swap in only after the check below: never half a file.
    fd, tmp = tempfile.mkstemp(suffix=".pdf", dir=os.path.dirname(os.path.abspath(dest)))
    os.close(fd)
    try:
        with pikepdf.open(src) as pdf:
            before = fingerprint(pdf)
            info, root = pdf.docinfo, pdf.Root
            props = {k: given[k] or head.get(k) or str(info.get(n, "")).strip() for k, n in INFO.items()}
            props["keywords"] = keyword_list(props["keywords"])
            props["lang"] = given["lang"] or head.get("lang") or str(root.get(Name.Lang, "")).strip()
            words = ", ".join(props["keywords"])
            for k, n in INFO.items():
                if props[k]:
                    info[n] = words if k == "keywords" else props[k]
            info[Name.Author] = AUTHOR
            # The XMP copy, which Acrobat and others may read instead of the document info.
            with pdf.open_metadata(set_pikepdf_as_editor=False, update_docinfo=False) as meta:
                if props["title"]:
                    meta["dc:title"] = props["title"]
                if props["subject"]:
                    meta["dc:description"] = props["subject"]
                meta["dc:creator"] = [AUTHOR]
                meta["pdf:Keywords"] = words
                meta["dc:subject"] = set(props["keywords"])
                if props["lang"]:
                    meta["dc:language"] = {props["lang"]}
            if props["lang"]:
                root.Lang = String(props["lang"])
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
            # encryption=True keeps a protected PDF's password and restrictions; the default drops them.
            pdf.save(tmp, encryption=pdf.is_encrypted)
        with pikepdf.open(tmp) as saved:
            changed = [k for k, v in fingerprint(saved).items() if v != before[k]]
        if changed:
            raise RuntimeError(f"finish_pdf: saving would change the PDF’s {', '.join(changed)}; "
                               f"{dest} was left as it was")
        os.replace(tmp, dest)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    return problems(props, dest, name, html)


def properties(path):
    """The PDF's properties and opening view, as a reader will show them (for checks and tests)."""
    with pikepdf.open(path) as pdf:
        root, info = pdf.Root, pdf.docinfo
        prefs = root.get(Name.ViewerPreferences, Dictionary())
        oa = root.get(Name.OpenAction)
        first = pdf.pages[0].obj.objgen
        meta = pdf.open_metadata()
        return dict(
            title=str(info.get(Name.Title, "")), author=str(info.get(Name.Author, "")),
            subject=str(info.get(Name.Subject, "")), keywords=str(info.get(Name.Keywords, "")),
            lang=str(root.get(Name.Lang, "")),
            xmp=dict(title=meta.get("dc:title", ""), creator=list(meta.get("dc:creator", [])),
                     description=meta.get("dc:description", ""), keywords=meta.get("pdf:Keywords", ""),
                     subject=sorted(meta.get("dc:subject", [])), language=sorted(meta.get("dc:language", []))),
            page_mode=str(root.get(Name.PageMode, "")),
            page_layout=str(root.get(Name.PageLayout, "")),
            open_action=(isinstance(oa, Array) and len(oa) == 2 and oa[0].objgen == first and str(oa[1]) == "/Fit"),
            display_doc_title=bool(prefs.get(Name.DisplayDocTitle, False)),
            window_options=sorted(k for k in WINDOW_OPTIONS if k in prefs))


class _Head(HTMLParser):
    """<title>, <html lang>, <meta name="subject"> and <meta name="keywords"> from an HTML page."""
    def __init__(self):
        super().__init__()
        self.found, self._in_title = {}, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        name = (a.get("name") or "").lower()
        if tag == "html" and a.get("lang"):
            self.found["lang"] = a["lang"].strip()
        elif tag == "title":
            self._in_title = True
        elif tag == "meta" and name in ("subject", "keywords") and a.get("content"):
            self.found.setdefault(name, a["content"].strip())

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.found["title"] = " ".join((self.found.get("title", "") + " " + data).split())


def html_properties(path):
    """The properties an HTML page gives its PDF: title, lang, subject, keywords (Chrome copies
    only the title, and the lang only into a tagged PDF). Empty for anything that isn't HTML."""
    if not re.search(r"\.html?$", str(path), re.I):
        return {}
    head = _Head()
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    end = re.search(r"</head\s*>", text, re.I)   # the head is enough; the body may hold MBs of images
    head.feed(text[:end.end()] if end else text)
    return head.found


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pdf")
    ap.add_argument("--title", help="readable product name (otherwise the PDF’s own title is kept)")
    ap.add_argument("--subject", help="the product’s full title")
    ap.add_argument("--keywords", help="2–3 topic words, comma-separated; OCHA is added first")
    ap.add_argument("--lang", help="main language of the text: en-US, fr-FR, es-ES, ar…")
    ap.add_argument("--show", action="store_true", help="print what the PDF has now; change nothing")
    a = ap.parse_args()
    if not os.path.isfile(a.pdf) or not os.path.getsize(a.pdf):
        sys.exit(f"finish_pdf: {a.pdf} is missing or 0 bytes (a Dropbox online-only file?)")
    if a.show:
        for k, v in properties(a.pdf).items():
            print(f"{k}: {v}")
        return
    try:
        missing = finish(a.pdf, a.title, subject=a.subject, keywords=a.keywords, lang=a.lang)
    except (ValueError, RuntimeError) as e:
        sys.exit(f"finish_pdf: {e}")
    print(f"Finished (opening view, properties, language): {a.pdf}")
    if missing:
        sys.exit(f"finish_pdf: {'; '.join(missing)}. {ADVICE}.")


if __name__ == "__main__":
    main()
