#!/usr/bin/env python3
"""Regression test for map labels in the editable .ai, and for the final PDF's opening view.

    python3 tests/test_map_labels.py

Exports tests/map_labels.html with export_ai.py (--pdf too), then opens the .ai in Illustrator
and checks what a designer would find there (INSARAG Annual Overview 2026, Dec 2026):
  - each map label is in the .ai once, as live text: no imported copy left inside the map's
    clipping group, no loose letters;
  - each map label's live text is in the "Map labels" layer, above the map, even though
    “Italy” and “Chile” are also chips in the Training list; the chips stay in "Training";
  - the picture of the .ai matches the PDF (no solid pixel differences);
  - the final PDF opens with the BDU view (Page Only, Single Page, Fit Page, page 1, title).
Needs what export_ai.py needs, plus pikepdf, Pillow and numpy. Exits non-zero on any failure.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

TESTS = os.path.dirname(os.path.abspath(__file__))
EXPORT_AI = os.path.dirname(TESTS)
sys.path.insert(0, EXPORT_AI)
sys.path.insert(0, os.path.dirname(EXPORT_AI))
from export_ai import run_jsx  # noqa: E402
from finish_pdf import opening_view  # noqa: E402

MAP_RIGHT = 100 / 25.4 * 72   # pt: the map column ends at 98mm, the Training chips start at 104mm
LABELS = {"Italy": 2, "Chile": 2, "Colombia": 1}   # 2 = map label + Training chip

INSPECT = r"""
var doc = app.open(new File(ARGS.ai)), R = { frames: [], layers: [] };
try {
  var page = doc.artboards[0].artboardRect;
  for (var l = 0; l < doc.layers.length; l++) R.layers.push(doc.layers[l].name);
  for (var i = 0; i < doc.textFrames.length; i++) {
    var t = doc.textFrames[i], p = t.parent, clipped = false;
    while (p.typename == "GroupItem") { if (p.clipped) clipped = true; p = p.parent; }
    var b = t.geometricBounds;
    R.frames.push({ text: t.contents, layer: t.layer.name, clipped: clipped,
                    on_map: (b[0] + b[2]) / 2 < page[0] + ARGS.map_right });
  }
} finally { doc.close(SaveOptions.DONOTSAVECHANGES); }
writeResult(R);
"""


def main():
    stage = tempfile.mkdtemp(prefix="test_map_labels_")
    failures = []

    def expect(ok, what):
        print(("  ok    " if ok else "  FAIL  ") + what)
        if not ok:
            failures.append(what)

    try:
        ai, pdf = os.path.join(stage, "map_labels.ai"), os.path.join(stage, "map_labels.pdf")
        r = subprocess.run([sys.executable, os.path.join(EXPORT_AI, "export_ai.py"),
                            os.path.join(TESTS, "map_labels.html"), "-o", ai, "--pdf", pdf],
                           capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip())
        if r.returncode:
            sys.exit("FAIL: export_ai stopped:\n" + r.stderr)
        diff = re.search(r"solid pixel differences: (\S+)", r.stdout)
        expect(diff and diff.group(1) == "0", "the .ai looks like the PDF (no solid pixel differences)")

        # run_jsx returns the script's stdout when given code; the result is in its file.
        lib = open(os.path.join(EXPORT_AI, "jsx", "lib.jsx"), encoding="utf-8").read()
        run_jsx(stage, "inspect", dict(ai=ai, map_right=MAP_RIGHT), code=lib + "\n" + INSPECT)
        got = json.load(open(os.path.join(stage, "inspect_result.json"), encoding="utf-8"))
        frames = got["frames"]
        expect(not any(f["clipped"] for f in frames), "no text left inside a clipping group")
        expect(not any(len(f["text"].strip()) == 1 for f in frames), "no loose single letters")
        for word, n in LABELS.items():
            same = [f for f in frames if f["text"] == word]
            expect(len(same) == n, f"“{word}” is in the .ai {n} time(s) (found {len(same)})")
            for f in same:
                want = "Map labels" if f["on_map"] else "Training"
                expect(f["layer"] == want, f"“{word}” ({'map label' if f['on_map'] else 'chip'}) "
                                           f"is in layer {want} (found {f['layer']})")
        layers = got["layers"]
        expect("Map labels" in layers and "Map" in layers
               and layers.index("Map labels") < layers.index("Map"), "the Map labels layer is above Map")

        v = opening_view(pdf)
        expect(v["page_mode"] == "/UseNone", "PDF opens with no sidebar (Page Only)")
        expect(v["page_layout"] == "/SinglePage", "PDF page layout is Single Page")
        expect(v["open_action"], "PDF opens on page 1 at Fit Page")
        expect(v["display_doc_title"] and not v["window_options"], "PDF shows its title, no other window options")
        expect(v["title"] == "Map labels test page", f"PDF title is the page’s <title> (found “{v['title']}”)")
    finally:
        shutil.rmtree(stage, ignore_errors=True)
    print("PASS" if not failures else f"FAILED: {len(failures)} check(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
