"""Icon morph builder (ocha-bdu-animation, templates/icon_morph).

OCHA Humanitarian Icons taken apart by hand into their real elements. One main shape per icon (a plain
geometric shape) changes into the next icon's; every other element is a part with its own movement,
played by icon_morph.js. Worked example: the 14 aid icons of OCHA's 2026 Year in Review (BDU, Dec 2026).

    python3 icon_morph.py            -> demo.html (open it to watch the loop)
    from icon_morph import icon_morph_html, SCRIPT   (use in your own build)

To add or change an icon, see references/icon-morph.md (how to split an icon, and the checks).
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
AID = HERE / "icons"
SCRIPT = (HERE / "icon_morph.js").read_text()
NUM = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
ARGS = dict(M=2, L=2, H=1, V=1, C=6, S=4, Q=4, T=2, A=7, Z=0)


def subpaths(d):
    """Split a path into subpaths, each starting with an absolute M, with its bounding box."""
    toks = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|" + NUM.pattern, d)
    out, cur, x, y, sx, sy, i, cmd = [], None, 0.0, 0.0, 0.0, 0.0, 0, None
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
        up, rel = cmd.upper(), cmd.islower()
        if up == "Z":
            cur["d"] += "Z"; x, y = sx, sy
            continue
        n = ARGS[up]
        a = [float(t) for t in toks[i:i + n]]; i += n
        if up == "M":
            x, y = (x + a[0], y + a[1]) if rel else (a[0], a[1])
            sx, sy = x, y
            cur = {"d": f"M{x:.4f} {y:.4f}", "pts": [(x, y)]}
            out.append(cur)
            cmd = "l" if rel else "L"   # implicit pairs after M are line-tos
            continue
        cur["d"] += cmd + " ".join(f"{v:g}" for v in a)
        bx, by = (x, y) if rel else (0.0, 0.0)
        if up == "H":
            x = bx + a[0] if rel else a[0]
        elif up == "V":
            y = by + a[0] if rel else a[0]
        elif up == "A":
            x, y = bx + a[5], by + a[6]
            cur["pts"].append((x - a[0], y - a[1])); cur["pts"].append((x + a[0], y + a[1]))
        else:
            for k in range(0, n - 2, 2):
                cur["pts"].append((bx + a[k], by + a[k + 1]))
            x, y = bx + a[n - 2], by + a[n - 1]
        cur["pts"].append((x, y))
    for s in out:
        xs, ys = [p[0] for p in s["pts"]], [p[1] for p in s["pts"]]
        s["box"] = (min(xs), min(ys), max(xs), max(ys))
    return out


def raw(name, i=0):
    return re.findall(r'<path[^>]*\sd="([^"]+)"', (AID / f"{name}.svg").read_text())[i]

def R(x, y, w, h, r=0): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
def C(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}"/>'
def D(d): return f'<path d="{d}"/>'
def rr(x, y, w, h, r):  # rounded rect as a path (for bodies)
    return f"M{x+r},{y}H{x+w-r}A{r},{r},0,0,1,{x+w},{y+r}V{y+h-r}A{r},{r},0,0,1,{x+w-r},{y+h}H{x+r}A{r},{r},0,0,1,{x},{y+h-r}V{y+r}A{r},{r},0,0,1,{x+r},{y}Z"
def core(x, y, w, h, radii=(0, 0, 0, 0), angle=0, taper=0, centre=None):
    """The icon's main shape as a plain geometric shape: a rounded rectangle (corner radii top-left,
    top-right, bottom-right, bottom-left), optionally turned or narrowed at the top. A circle is a square
    whose radii are half its side. Every in-between of two of these is again one of these."""
    cx, cy = centre or (x + w / 2, y + h / 2)
    return " ".join(f"{v:g}" for v in (cx, cy, w, h, angle, taper, *radii))
def W(s): return f'<g class="w">{s}</g>'     # knocked-out (paper-coloured) detail
_clip = [0]
def clip(pts, s):
    _clip[0] += 1
    i = f"im-clip-{_clip[0]}"
    return f'<clipPath id="{i}"><polygon points="{pts}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def part(m, ox, oy, s, step=1):
    """step: turns after the previous part (0 = together with it, 2+ = waits for it to land)."""
    return f'<g data-m="{m}" data-o="{ox} {oy}" data-s="{step}">{s}</g>'
def dome(cx, cy, r): return D(f"M{cx-r},17V{cy}A{r},{r},0,0,1,{cx+r},{cy}V17Z")
def stroke(d): return f'<path d="{d}" fill="none" stroke="var(--im-paper)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'

leaf_l = lambda y: D(f"M9,{y}H9.2A4.8,4.8,0,0,1,14,{y+4.8}V{y+7}h-.2A4.8,4.8,0,0,1,9,{y+2.2}Z")
leaf_r = lambda y: D(f"M23,{y}H22.8A4.8,4.8,0,0,0,18,{y+4.8}V{y+7}h.2A4.8,4.8,0,0,0,23,{y+2.2}Z")
net = subpaths(raw("Mosquito-net", 2))
def mid(s): b = s["box"]; return (b[0]+b[2])/2, (b[1]+b[3])/2
limb1, limb2, mbody = raw("Mosquito-net", 0), raw("Mosquito-net", 1), raw("Mosquito-net", 3)
hand_r, hand_l = raw("Protection", 0), raw("Protection", 1)

# Nutrition read as a mother holding her child. MOTHER: her whole body as one solid shape (the gap between
# her arm and her body filled in). ARM_GAP: that gap, cut back in white. Together they give the original outline.
MOTHER = "M29.6,19.8c-0.4-0.5-1-0.8-1.6-0.8H10.2c-0.7,0-1.4,0.4-1.8,1.1L0.2,36.6C-0.2,37.4,0,38.4,0.6,39c0,0,12.2,9,17.4,9c0.9,0,1.7-0.4,2.2-1.1c0.4-0.5,0.7-1.2,0.8-1.9L24.5,43C28,43,36,38,36,33C36,28.9,31.3,22.1,29.6,19.8Z"
ARM_GAP = "M21,45c0-1,0-3-3-4c-4.2-1.6-7.1-2.4-8.2-3c-0.6-0.3-1-0.8-0.7-1.4c1.2-2.4,1.8-4.9,1.9-7.6c0-2,1-3,2-3s2,1,2,3c0,3.4,5,7.4,6.6,8.6c0.3,0.2,0.4,0.6,0.4,0.9c0,1.5-0.2,4.5,2.5,4.5Z"

# Order on screen. name, viewBox w, h, main shape, parts in the order they arrive. Movements (icon_morph.js):
# pop / grow = grows from its point; x / y = grows along one axis; up = rises from its base;
# drop = falls into place; drip = drips down; swing / swing- = turns in round a joint
ICONS = [
 ("Non-food-items-2", 48, 35, core(16, 0, 32, 35, (.5,) * 4), [
    part("pop", 27, 35, W(R(-1, 8, 30, 30, 2.5)) + R(0, 10, 27, 25, .5)),   # grows from its bottom right corner
    part("x", 13.5, 17, W(R(8, 15, 11, 4, 2))),
    part("y", 38.5, 29, stroke("M38.5,27.5V16")),
    part("y", 38.5, 14, stroke("M34.5,19.5L38.5,15.5L42.5,19.5"), 2)]),
 ("Food", 48, 33, core(0, 20, 48, 13, (0, 0, 13, 13)), [
    part("y", 24, 17, dome(24, 7, 7)), part("y", 14.5, 17, dome(14.5, 10.5, 6.5)), part("y", 33.5, 17, dome(33.5, 10.5, 6.5), 0),
    part("y", 8, 17, dome(8, 17, 7)), part("y", 40, 17, dome(40, 17, 7), 0)]),
 ("Rice", 48, 29, core(0, 14.99988, 48, 14, (1, 1, 13, 13)), [
    part("drop", x + 1, y + 1.5, R(x - 1.5, y, 5, 3, 1.5))
    for y, xs in ((10, (19.5, 33.5, 5.5, 26.5, 12.5, 40.5)), (5, (26.5, 12.5, 33.5, 19.5)), (0, (19.5, 26.5))) for x in xs]),
 ("Flour", 32, 48, core(0, 7, 32, 41, (4,) * 4), [
    part("drop", 16, 2.5, R(2, 0, 28, 5, 2.5)),
    part("y", 16, 45, W(D("M18,43a2,2,0,0,1-4,0V41.5a.5.5,0,0,1,.5-.5h3a.5.5,0,0,1,.5.5Z"))),
    part("pop", 14, 39, W(leaf_l(32))), part("pop", 18, 39, W(leaf_r(32)), 0),
    part("pop", 14, 31, W(leaf_l(24))), part("pop", 18, 31, W(leaf_r(24)), 0),
    part("pop", 14, 23, W(leaf_l(16))), part("pop", 18, 23, W(leaf_r(16)), 0),
    part("y", 16, 17, W(R(14, 10, 4, 7, 2)))]),
 ("Blanket", 24, 48, core(0, 8, 24, 32, (1,) * 4), [
    part("x", 12, 4.5, R(0, 3, 24, 3, 1)), part("x", 12, 43.5, R(0, 42, 24, 3, 1), 0)]
    + [p for x in (0, 7, 14, 21) for p in (part("y", x + 1.5, 5, R(x, 0, 3, 5, 1.5), 1 if x else 3), part("y", x + 1.5, 43, R(x, 43, 3, 5, 1.5), 0))]),
 ("Tarpaulin", 48, 48, core(0, 20, 48, 28, (2,) * 4), [
    part("grow", 48, 48, W(D("M36,49V40a4,4,0,0,1,4-4h9V49Z")) + D(raw("Tarpaulin", 3))),
    part("pop", 5.5, 25.5, W(C(5.5, 25.5, 2.5))),
    part("drop", 21.5, 6, D(raw("Tarpaulin", 2))), part("drop", 34.5, 6, D(raw("Tarpaulin", 1)))]),
 ("Tent", 48, 40, core(0, 16.8973, 48, 23.1001, taper=1 - 41.9604 / 48), [
    part("up", 24, 17.5, D("M44.9802,16.8973a2.0947,2.0947,0,0,0-.77-1.3599L25.3.4574a2.0762,2.0762,0,0,0-2.6,0L3.79,15.5375a2.0947,2.0947,0,0,0-.77,1.3599L2.94,17.5H45.06Z")),
    part("x", 24, 40, W(D("M24,40.5V27.3676a.3625.3625,0,0,1,.68-.1802L31.28,40.5Z")))]),
 ("Kitchen-set", 48, 48, core(23, 29, 24, 19, (.9, .9, 5.375, 5.375)), [
    part("drop", 35, 25, R(22, 23, 26, 4, 2)), part("y", 35, 23.5, D("M32,24V23a3,3,0,0,1,6,0V24Z"), 3),
    part("pop", 11.5, 11.5, C(11.5, 11.5, 11.5)),
    part("x", 21, 11.5, R(20.5, 10, 13, 3) + D("M33,9H45.5a2.5,2.5,0,0,1,0,5H33a1,1,0,0,1-1-1V10A1,1,0,0,1,33,9Z")),
    part("pop", 11.5, 11.5, W(C(11.5, 11.5, 8.5))), part("pop", 11.5, 11.5, C(11.5, 11.5, 6.5)),
    part("x", 9.5, 46.5, R(0, 45, 19, 3, 1.5)),
    part("y", 9, 43, D("M2.8955,30.0205A.8955.8955,0,0,0,2,30.916V37.625A5.375,5.375,0,0,0,7.375,43h3.25A5.375,5.375,0,0,0,16,37.625V30.916a.8955.8955,0,0,0-.8955-.8955Z")),
    part("x", 15, 35, D("M15,33h2a2,2,0,0,1,0,4H15Z"), 2)]),
 ("Mosquito-net", 48, 48, core(0, 0, 25 * 2 ** .5 + 3, 3, (1.5,) * 4, -45, centre=(34, 34)),
    [part("grow", 34, 34, D(net[0]["d"]))] + [part("pop", *mid(c), W(D(c["d"]))) for c in net[1:]] + [
    part("grow", 25, 25, D(mbody)),
    part("swing", 18.5, 26, clip("-2,20 16.2,20 16.2,22 12.8,28.4 -2,33.5", D(limb1))),
    part("swing-", 26, 18.5, clip("20,-2 20,16.2 22,16.2 28.4,12.8 33.5,-2", D(limb2)), 0),
    part("swing", 18.5, 26, clip("15.5,22 22,22 22,30 0,48 0,32.1 12.42,27.95", D(limb1))),
    part("swing-", 26, 18.5, clip("22,15.5 22,22 30,22 48,0 32.1,0 27.95,12.42", D(limb2)), 0)]),
 ("Medical-supply", 48, 41, core(0, 9, 48, 32, (2,) * 4), [
    part("up", 24, 10, D("M13,10V2a2,2,0,0,1,2-2H33a2,2,0,0,1,2,2V10H30V5H18V10Z")),
    part("y", 13.5, 25.5, W(R(11, 18, 5, 15, 2.5))), part("x", 13.5, 25.5, W(R(6, 23, 15, 5, 2.5)))]),
 ("Water-sanitation-and-hygiene", 48, 48, core(5, 8, 29.142, 8), [
    part("pop", 34.142, 12, D("M34,8H34.142A11.858,11.858,0,0,1,46,19.858V22.5H38V19.858A3.858,3.858,0,0,0,34.142,16H34Z")),
    part("x", 0, 12, R(0, 1, 7, 22, 2)), part("y", 21.5, 8.5, R(19, 2, 5, 7)),
    part("x", 21.5, 1.5, R(13, 0, 17, 3, 1.5), 2), part("y", 42, 22, R(36, 22, 12, 5, 1)),
    part("drip", 42, 31, D(raw("Water-sanitation-and-hygiene", 0)))]),
 ("Education", 34, 42, core(0, 0, 34, 42, (0, .97, .97, 0)), [
    part("y", 4.5, 3, W(R(3, 3, 3, 36, .5))), part("y", 26, 0, W(D("M23,-.5H29V8L26,7L23,8Z"))),
    part("x", 11, 15.5, W(R(11, 14, 16, 3, 1.5))), part("x", 11, 21.5, W(R(11, 20, 16, 3, 1.5)))]),
 ("Protection", 48, 48, core(15, 0, 18, 18, (9,) * 4), [
    part("up", 16.5, 48, clip("11,37.8 22,37.8 22,49 11,49", D(hand_l))), part("up", 31.5, 48, clip("26,37.8 37,37.8 37,49 26,49", D(hand_r)), 0),
    part("grow", 16.5, 38.5, clip("-1,23.5 5.9,23.5 5.9,18 22,18 22,38.4 -1,38.4", D(hand_l)), 3),
    part("grow", 31.5, 38.5, clip("49,23.5 42.1,23.5 42.1,18 26,18 26,38.4 49,38.4", D(hand_r)), 0),
    part("up", 3, 24.5, clip("-1,4 6.05,4 6.05,24.1 -1,24.1", D(hand_l)), 5), part("up", 45, 24.5, clip("49,4 41.95,4 41.95,24.1 49,24.1", D(hand_r)), 0)]),
 ("Nutrition", 36, 48, core(12, 0, 14, 14, (7,) * 4), [
    part("up", 19, 48, D(MOTHER)),
    part("pop", 22.75, 44, W(D(ARM_GAP)), 3),
    part("pop", 24, 30, W(C(24, 30, 4)), 2)])
]

def icon_morph_html():
    out = []
    for i, (name, w, h, body, parts) in enumerate(ICONS):
        hidden = "" if i == 0 else ' visibility="hidden"'   # only the first icon shows before the script runs
        s = 48 / max(w, h)
        tx, ty = (48 - w * s) / 2, (48 - h * s) / 2
        out.append(f'<g class="im-set" data-core="{body}" data-fit="{s:.5f} {tx:.4f} {ty:.4f}" '
                   f'transform="translate({tx:.4f} {ty:.4f}) scale({s:.5f})"{hidden}>{"".join(parts)}</g>')
    # Without the script (or before it runs) the first icon shows complete: its main shape drawn here.
    name, w, h, core0, _ = ICONS[0]
    cx, cy, cw, ch, _a, _t, r = [float(v) for v in core0.split()[:7]]
    s = 48 / max(w, h)
    x0, y0 = (48 - w * s) / 2 + (cx - cw / 2) * s, (48 - h * s) / 2 + (cy - ch / 2) * s
    body0 = f'<path class="im-body" d="{rr(round(x0, 3), round(y0, 3), round(cw * s, 3), round(ch * s, 3), round(r * s, 3))}"/>'
    svg = f'<svg class="im-icon" viewBox="0 0 48 48" aria-hidden="true" focusable="false">{body0}{"".join(out)}</svg>'
    return f'<div data-icon-morph class="icon-morph" aria-hidden="true">{svg}</div>'


DEMO = """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: #fff; }
.icon-morph { --im-paper: #FFFFFF; position: relative; width: 240px; height: 240px; }
.icon-morph .im-icon { width: 100%; height: 100%; fill: #009EDB; overflow: visible; }
.icon-morph .im-icon .w { fill: var(--im-paper); }
</style></head><body>{{BLOCK}}<script>{{SCRIPT}}</script></body></html>"""


if __name__ == "__main__":
    (HERE / "demo.html").write_text(DEMO.replace("{{BLOCK}}", icon_morph_html()).replace("{{SCRIPT}}", SCRIPT))
    print("parts:", sum(len(i[4]) + 1 for i in ICONS), "-> demo.html")
