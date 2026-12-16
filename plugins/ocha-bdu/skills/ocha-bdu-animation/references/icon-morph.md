# Icon morph: one OCHA icon comes apart into the next

A loop of OCHA Humanitarian Icons where each icon comes apart into its elements and the next one builds
up, like BDU’s 2018 “Humanitarian Funding Update” video. First used beside the hero figure of OCHA’s 2026
Year in Review (Exposure, December 2026). Starter: `templates/icon_morph/` (14 aid icons already split,
103 parts). Every rule below came from a round of feedback on that job.

## How it works

- **One shared 48 × 48 SVG.** Each icon is a group of parts; one icon shows at a time.
- **One main shape per icon truly morphs** into the next icon’s main shape (the box becomes the bowl, the
  bowl the flour bag, the book the head between the hands).
- **Every other element is a part with its own movement:** pop / grow (from a point), x / y (along one
  axis), up (rises from its base), drop (falls into place), drip, swing (turns in round a joint).
- **The page is a pure function of time** (`render(t)`), like every BDU animation: deterministic, any
  moment can be drawn for checks (`root.morphRender(t)`), paused when off screen.

## Rules

**Splitting the icons**
- **Split each icon into its real elements,** the way a designer would draw it: lid, pot, handle, knob;
  roof, walls, door. Redraw only what is hidden or fused (the back box behind the front one, separate food
  mounds), never to change the drawing.
- **Assembled, every icon must be identical to the original OCHA icon.** Check it in pixels (render both,
  compare). OCHA icons are never invented or altered; this only takes them apart.
- **Read the icon for what it shows.** Nutrition is a mother holding her child: her body builds as one
  solid shape first, then the negative shapes cut in (the gap of her arm, the child’s head).

**The main shape**
- **The in-between shapes are always geometric:** rounded rectangles (each corner its own radius), circles
  (a square with half-side radii), a rectangle narrowed at the top. The player blends their numbers
  (centre, size, angle, taper, corner radii), so every in-between is clean. Blending outlines point by
  point makes blobs: rejected.
- What isn’t geometric (a rim, a tap’s bend, a border) builds on as a part once the shape has settled.

**The parts**
- **Each part grows from its own natural anchor, inside its own shape,** usually where it meets its
  neighbour (the small front box from its bottom right corner). An anchor outside the shape makes it fly
  in from empty space and disappear oddly.
- Mirrored parts move together (both hands, both leaves of a pair); details wait for what holds them (the
  lid’s knob after the lid, fingers after the wrist).
- Last in, first out.

**Order**
- Put icons that share a shape next to each other, so something carries across: protection → nutrition
  keeps the head and changes the body.

**The press (anticipation)**
- Each change is a button press: the whole icon is pressed in (shrinks 6%, turns 1.5°, 0.2 s), and
  letting go starts the change at once: it comes apart while springing back past straight (about half a
  degree the other way) and past full size, then settles (0.7 s) as the next icon assembles.
- No pause between press and release, no turning while the icon is built, and parts never turn on their
  own (it reads as shaking). Bigger tilts (6–8°) looked cartoonish.

**Timing (defaults in `icon_morph.js`)**
- 3 s per icon. Main shape change 0.38 s, dipping 20% in size mid-change. Parts in over 0.5 s each,
  staggered across 0.5 s. Parts out in 0.18 s, staggered across 0.12 s.

**Colour and context**
- Icons in OCHA blue; knocked-out details are painted in `--im-paper` (white). On a non-white background,
  set `--im-paper` to that background.
- Reduced motion, or no script: the first icon shows complete and still.
- Inside an embed (Exposure and the like): scope every class, keep `clipPath` ids unique, no `<title>`.

## Checks before showing it

1. Every icon assembled vs the original: 0 differing pixels.
2. A frames sheet through every handover (just before, during, after), looked at as a critic.
3. Nothing touches neighbouring text at phone, tablet and desktop widths through the whole loop.
4. It plays by itself, pauses off screen, and stays still with reduced motion.

## Adding or changing an icon

1. Copy the OCHA SVG into `icons/` (`ocha-bdu-humanitarian-icons`).
2. Pick its main shape (`core(x, y, w, h, radii, angle, taper)`), ideally one that blends well with its
   neighbours in the order.
3. List the other elements as `part(movement, anchor x, anchor y, shape, step)` in the order they arrive
   (`step`: 0 = with the previous part, 2+ = waits for it). Knocked-out details go in `W(...)`.
4. Run `python3 icon_morph.py`, open `demo.html`, then run the checks above.
