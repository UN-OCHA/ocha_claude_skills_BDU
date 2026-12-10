#!/usr/bin/env python3
"""Tests for the final-PDF standard: finish_pdf.py and print_pdf.py.

    python3 tests/test_finish_pdf.py

Checks the saved PDFs themselves, as a reader would find them (Dec 2026):
  - a Word-style PDF with blank metadata, finished with the “finish this PDF” values, gets title,
    author OCHA, subject, keywords (OCHA first) and language, in the document info AND the XMP,
    plus the BDU opening view; its pages, page content, fonts, link and tags stay exactly as they were;
  - finishing again without values keeps everything (nothing is wiped);
  - without values it still sets the opening view and author, and stops naming what is missing;
  - a bad language tag and --show leave the file byte for byte as it was;
  - a PDF with an unused font object (Word, Acrobat incremental saves) still finishes;
  - a password-protected PDF keeps its protection; an /OpenAction dictionary doesn't break --show;
  - an HTML page printed with print_pdf.py takes its properties from <title>, <meta> and <html lang>.
Needs pikepdf; the last check also needs Google Chrome. Exits non-zero on any failure.

Colleagues have different pikepdf versions. After changing finish_pdf.py, run these tests (and
export_ai/tests/test_map_labels.py) with pikepdf 9.11 in a throwaway venv as well as the current one:
9.x lacks some calls 10.x has (.values() crashed Joel’s export on 9 Dec 2026).
"""
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tempfile

SCRIPTS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SCRIPTS)
import pikepdf  # noqa: E402
from pikepdf import Array, Dictionary, Name  # noqa: E402
from finish_pdf import finish, fingerprint, properties  # noqa: E402

FINISH = os.path.join(SCRIPTS, "finish_pdf.py")
WANT = dict(title="Disability Inclusion Invitation",
            subject="International Day of Persons with Disabilities: invitation to the OCHA event",
            keywords="OCHA, disability inclusion, invitation", lang="en-US")


def word_style_pdf(path):
    """Like Word for Mac's “Save as PDF”: blank title and author, a font, a link, tags."""
    pdf = pikepdf.new()
    font = pdf.make_indirect(Dictionary(Type=Name.Font, Subtype=Name.Type1, BaseFont=Name.Helvetica))
    pdf.add_blank_page(page_size=(595, 842))
    page = pdf.pages[0]
    page.obj.Resources = Dictionary(Font=Dictionary(F1=font))
    page.obj.Contents = pdf.make_stream(b"/P <</MCID 0>> BDC BT /F1 24 Tf 72 760 Td "
                                        b"(Disability Inclusion Invitation) Tj ET EMC")
    page.obj.Annots = Array([pdf.make_indirect(Dictionary(
        Type=Name.Annot, Subtype=Name.Link, Rect=Array([72, 700, 300, 720]),
        A=Dictionary(S=Name.URI, URI=pikepdf.String("https://www.unocha.org"))))])
    tree = pdf.make_indirect(Dictionary(Type=Name.StructTreeRoot))
    elem = pdf.make_indirect(Dictionary(Type=Name.StructElem, S=Name.P, P=tree, Pg=page.obj, K=0))
    tree.K = Array([elem])
    pdf.Root.StructTreeRoot = tree
    pdf.Root.MarkInfo = Dictionary(Marked=True)
    pdf.docinfo[Name.Producer] = "Microsoft® Word for Mac"
    pdf.docinfo[Name.Title] = ""
    pdf.save(path)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def run(*args):
    return subprocess.run([sys.executable, FINISH, *args], capture_output=True, text=True)


def main():
    stage = tempfile.mkdtemp(prefix="test_finish_pdf_")
    failures = []

    def expect(ok, what):
        print(("  ok    " if ok else "  FAIL  ") + what)
        if not ok:
            failures.append(what)

    try:
        # 1. A Word-style PDF, finished with the values Claude proposed and the person confirmed.
        doc = os.path.join(stage, "invitation_disability_inclusion.pdf")
        word_style_pdf(doc)
        with pikepdf.open(doc) as pdf:
            before = fingerprint(pdf)
        r = run(doc, "--title", WANT["title"], "--subject", WANT["subject"],
                "--keywords", "disability inclusion; invitation, ocha, Invitation", "--lang", "en-US")
        expect(r.returncode == 0, f"finish_pdf succeeds on a Word-style PDF ({(r.stderr or r.stdout).strip()})")
        p = properties(doc)
        for k in ("title", "subject", "keywords", "lang"):
            expect(p[k] == WANT[k], f"{k} is “{WANT[k]}” (found “{p[k]}”)")
        expect(p["author"] == "OCHA", f"author is OCHA (found “{p['author']}”)")
        x = p["xmp"]
        expect(x["title"] == WANT["title"] and x["description"] == WANT["subject"]
               and x["creator"] == ["OCHA"] and x["keywords"] == WANT["keywords"]
               and x["subject"] == sorted(["OCHA", "disability inclusion", "invitation"])
               and x["language"] == ["en-US"], f"the XMP metadata says the same ({x})")
        expect(p["page_mode"] == "/UseNone" and p["page_layout"] == "/SinglePage" and p["open_action"]
               and p["display_doc_title"] and not p["window_options"], "the BDU opening view is set")
        with pikepdf.open(doc) as pdf:
            after = fingerprint(pdf)
        for k in before:
            expect(after[k] == before[k], f"{k} unchanged")
        expect(after["tags"] == 1 and after["tagged"] and after["pages"][0][2][0][1] == "https://www.unocha.org",
               "the tag and the link are still there")

        # 2. Finishing again without values keeps them.
        r = run(doc)
        expect(r.returncode == 0, "finishing again without values passes")
        q = properties(doc)
        expect(all(q[k] == p[k] for k in ("title", "subject", "keywords", "lang", "author")),
               "finishing again keeps every property")

        # 3. Without values: opening view and author set, then it stops and names what is missing.
        blank = os.path.join(stage, "blank.pdf")
        word_style_pdf(blank)
        r = run(blank)
        expect(r.returncode != 0 and all(w in r.stderr for w in ("no title", "no subject", "keywords",
                                                                  "no document language")),
               f"a blank PDF is reported as incomplete ({r.stderr.strip()})")
        b = properties(blank)
        expect(b["author"] == "OCHA" and b["open_action"], "…but still gets the opening view and author")

        # 4. A bad language tag, and --show, leave the file as it was.
        h = sha(doc)
        r = run(doc, "--lang", "English")
        expect(r.returncode != 0 and sha(doc) == h, "a bad language tag is refused, file untouched")
        r = run(doc, "--show")
        expect(r.returncode == 0 and "Disability Inclusion Invitation" in r.stdout and sha(doc) == h,
               "--show prints the properties and changes nothing")

        # 5. Unused objects, protection, an /OpenAction dictionary, a file object without dest.
        loose = os.path.join(stage, "loose.pdf")
        word_style_pdf(loose)
        with pikepdf.open(loose, allow_overwriting_input=True) as pdf:
            pdf.make_indirect(Dictionary(Type=Name.Font, Subtype=Name.Type1, BaseFont=Name.Courier))
            pdf.Root.OpenAction = Dictionary(S=Name.GoTo, D=Array([pdf.pages[0].obj, Name.Fit]))
            pdf.save(loose, encryption=pikepdf.Encryption(owner="owner-test", user="",
                                                          allow=pikepdf.Permissions(modify_other=False)))
        r = run(loose, "--show")
        expect(r.returncode == 0 and "open_action: False" in r.stdout,
               f"--show reads a PDF whose /OpenAction is a dictionary ({r.stderr.strip()[-120:]})")
        r = run(loose, *sum(([f"--{k}", v] for k, v in WANT.items()), []))
        expect(r.returncode == 0, f"a PDF with an unused font object finishes ({r.stderr.strip()})")
        with pikepdf.open(loose) as pdf:
            expect(pdf.is_encrypted and not pdf.allow.modify_other, "a protected PDF stays protected")
        expect(properties(loose)["title"] == WANT["title"], "…and gets its properties")
        try:
            finish(io.BytesIO(open(doc, "rb").read()), "A title")
            expect(False, "finish() with a file object and no dest is refused")
        except ValueError:
            expect(True, "finish() with a file object and no dest is refused")
        expect(sorted(os.listdir(stage)) == ["blank.pdf", "invitation_disability_inclusion.pdf", "loose.pdf"],
               "no temporary files left beside the PDFs")

        # 6. HTML → PDF: the page's own head gives the properties.
        html = os.path.join(stage, "page.html")
        with open(html, "w", encoding="utf-8") as f:
            f.write('<!doctype html><html lang="fr-FR"><head><meta charset="utf-8">'
                    '<title>Invitation inclusion du handicap</title>'
                    '<meta name="subject" content="Journée internationale des personnes handicapées : invitation">'
                    '<meta name="keywords" content="handicap, invitation">'
                    '<style>@page{size:A5}</style></head><body><h1>Invitation</h1></body></html>')
        out = os.path.join(stage, "page.pdf")
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "print_pdf.py"), html, "-o", out,
                            "--lang", "French"], capture_output=True, text=True)
        expect(r.returncode != 0 and not os.path.exists(out), "print_pdf refuses a bad language tag up front")
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "print_pdf.py"), html, "-o", out],
                           capture_output=True, text=True)
        expect(r.returncode == 0, f"print_pdf succeeds ({(r.stderr or r.stdout).strip()})")
        if os.path.exists(out):
            v = properties(out)
            expect(v["title"] == "Invitation inclusion du handicap" and v["lang"] == "fr-FR"
                   and v["subject"].startswith("Journée internationale") and v["keywords"] == "OCHA, handicap, invitation"
                   and v["author"] == "OCHA" and v["xmp"]["language"] == ["fr-FR"],
                   f"print_pdf takes the properties from the page ({v})")
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    print("PASS" if not failures else f"FAILED: {len(failures)} check(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
