---
name: ocha-bdu-animation
description: >
  Motion craft for OCHA animated graphics and data films: smooth entrances and exits,
  transitions between scenes, timing and easing, counting numbers, animated charts and
  legends, seamless loops, and frame-accurate rendering to video. Use whenever the user
  asks to "animate" something, make a "motion graphic", an "animated chart" or "data
  animation", a "looping video for screens", an "explainer" or "top donors / funding"
  film, to "make this move", "add transitions", "fix the easing", "it looks jumpy / not
  smooth", "the exit looks odd", or to render an HTML/CSS animation to MP4. Also the ICON MORPH:
  OCHA icons that come apart into one another in a loop ("morph the icons", "icons morphing",
  "like the 2018 funding update video", "animated icon loop"). Also the named
  animation style CUT-OUT — "cut-out", "the cut-out style", "paper cut-out", "stop-motion
  paper", "like the SG Awards Dataviz animation", an animated explainer with a voiceover —
  with its whole process (script, style inspiration, storyboard, voice, build, review rounds,
  sound effects, music, export) and a starter kit. Voice, music, sound effects and the review
  tool are shared with `ocha-bdu-video`. Otherwise it covers HOW things move, not how they look:
  take colours, type and logos from `ocha-bdu-visual-identity`, chart rules from `ocha-bdu-dataviz`,
  and video branding, subtitles and packaging from `ocha-bdu-video`.
---

# OCHA Animation

> **No invented copy.** Never put a slogan, tagline, headline or any other line in a design that isn’t in the brief or the source material. A strong idea may be suggested to the BDU designer in the chat, marked as yours, but never added by default. Full rule: `ocha-bdu-editorial-style` → Non-negotiables.

How OCHA animated graphics should **move**. The look comes from the other OCHA skills, except in a
**named style** (below), which is a whole look, process and kit. Otherwise this skill is about
smoothness, sequencing, transitions and getting a frame-perfect file out.

Every rule here was learned the hard way on a real 75-second data film and corrected more
than once. Follow them by default.

**These are defaults, not laws.** The designer on the job can change any rule here, case by
case, when their judgement says the piece needs it. Say which rule is being set aside and why, so
the choice is deliberate and the next person can see it. A rule that keeps being broken is a sign
it should change: tell ochavisual@un.org.

- `references/motion-rules.md` — every rule with the reason behind it, and a timing and
  easing table. **Read it before building any motion.**
- `references/review-workflow.md` — how to show work for approval and what to check before
  and after a render.
- `references/engine.md` — how to build an animation that renders frame-accurately.
- `scripts/motion.js` — drop-in helpers: reversible entrances and exits, counters, the marker
  highlight, the wipe-cover calculation.
- `scripts/check_film.mjs` — the automatic checks run before anything is shown (§5): text on
  text, text past the edge, type too small, the loop seam, long stills.
- `scripts/render_frames.mjs` + `scripts/encode.sh` — capture every frame with headless
  Chrome (several at once: an 80 s film in about a minute, frames identical to a one-Chrome render),
  then encode with ffmpeg (full BT.709 colour tags; it warns if a tag goes missing).
- `references/cutout-style.md`, `references/cutout-process.md`, `templates/cutout/`,
  `scripts/new_cutout_film.py` — the cut-out style (below).
- `references/icon-morph.md`, `templates/icon_morph/` — the icon morph (below).
- Music with a beat: `ocha-bdu-video` → `scripts/audio/beats.py` gives every beat and bar start in seconds,
  so scene changes and big moves can land on them.

---

## Icon morph

A loop of OCHA icons where each one comes apart into its real elements and the next builds up, the
main shape changing through clean geometric shapes, each change set off like a button press. Starter
with 14 aid icons already split: `templates/icon_morph/`. Method, rules (anchors, order, the press,
timing) and checks: `references/icon-morph.md`. Assembled, every icon stays identical to the OCHA original.

---

## Named styles

### Cut-out

**The look also has a home in `ocha-bdu-graphic-styles`**, with BDU’s other named styles (Newsprint) and how to use it for
static graphics. This section keeps how a cut-out film is made and moves.

Paper cut-outs in one continuous world: flat OCHA shapes and icons cut from paper, with a hand-cut
edge and a hard shadow, moving in stop-motion, while the voiceover’s words land on paper labels as
they are spoken. **The reference is the SG Awards 2026 Dataviz animation:**
[watch it](https://www.dropbox.com/scl/fi/a7a1kd3fhx60f35xyecl2/sg_awards_2026_film_1920x1080.mp4?rlkey=xm4o8g38esx4a94jsmyvms8aq&dl=0).
When someone asks for “cut-out” or “like the SG Awards Dataviz animation”, this is it.

- **The look and the shaking:** `references/cutout-style.md` — read it before building one.
- **The whole process**, script, style inspiration and storyboard through voice, review rounds, sound,
  music and export: `references/cutout-process.md`.
- **Start from the kit, never from scratch:**
  `python3 scripts/new_cutout_film.py "<job folder>" --title "<Film title>"` copies the film’s engine,
  its tools and a 9-second demo into the job’s `tools/`, with the shared audio and review tools
  from `ocha-bdu-video`. `templates/cutout/README.md` lists every file and command.

## Voice, music, sound effects and review — shared with `ocha-bdu-video`

Every animation with sound, and every job with review rounds, follows the shared guides in the
`ocha-bdu-video` skill (beside this one):

- **`references/sound-voice-music.md`** — voice with ElevenLabs on its free credits (ask the person to
  create a free account if they have none); music from Flippermusic (the login and password are on our
  Trello); sound effects from the BDU library in Dropbox (`Design/Resources/SFX`: BoomBox with a
  searchable index, older collections); the mix as three layers at constant levels, the voice on top.
- **`references/review-tool.md`** — the review tool: comments on exact frames, answered version by
  version.
- Tools: `scripts/audio/mix.py`, `scripts/audio/voice_clarity.py`, `scripts/review/` (a cut-out job gets
  its own copies from `new_cutout_film.py`).

---

## 1 · The foundation: the page is a pure function of time

Build the animation as an HTML page with one function, `render(t)`, that sets **every**
animated property from the time `t` alone — no state carried between frames, no CSS
transitions, no `setTimeout` choreography. Then:

- `?t=12.5` freezes any instant, so stills for approval are exact frames of the film;
- the renderer seeks each frame and screenshots it, so the video can never drop or duplicate
  a frame, whatever the machine;
- the same input always produces the same file.

Details and the page contract are in `references/engine.md`.

## 2 · Motion rules (the short version)

1. **An exit is its entrance played backwards.** A scale-in leaves by scaling down, a rise by
   sinking, a wipe by un-wiping, a line that draws on draws off, a count counts back down.
   Never a generic fade-out.
2. **Text rises in, line by line.** Each line fades up on its own beat, about 0.12 s apart.
   No typewriter for reading text, no mask or wipe reveals on text or icons. (One exception: in
   the cut-out style the voiceover’s words land one by one as they are spoken — captions timed to
   the voice, not a typewriter.)
3. **Icons scale from their own anchor**, usually bottom centre, and the element's box must
   hug the icon — a full-width box makes it grow from empty space.
4. **Transform, don't replace.** A number that changes meaning slides into its new place and
   counts to its new value. A chart that carries across two phases is drawn once and changes
   in place.
5. **A chart arrives with its number.** The bar grows while the figure counts; a legend rises
   with the graphic it explains.
6. **Follow-ups arrive on a real moment**, for example when the bar is visibly half filled.
   Use an in-out ease for fills so the midpoint means something.
7. **Secondary text comes in early and fast** (sources, footers), so it never competes with
   the story.
8. **Nothing is left behind a transition.** Outgoing content is fully gone at the instant a
   wipe covers the frame. Calculate that instant from the wipe's own easing; never hand-set it.
9. **Loops are seamless.** The last frame equals the first. Persistent chrome (rules, labels)
   retracts in the reverse order it drew.
10. **One thing at a time.** Two elements arriving together compete; stagger them.

Durations, easings and distances: `references/motion-rules.md` §Timing.

## 3 · Legible on screens of unknown quality

Films run on meeting-room screens, projectors and laptops nobody has calibrated.

- **Contrast well above the minimum.** Aim for 7:1 for text greys, never under 4.5:1. Darken
  thin separator lines and "empty" states (unlit dots, empty bars) so they survive a washed-out
  projector.
- **Avoid orphans** in titles and on-screen text: `ocha-bdu-visual-identity` §5b.
- **Numbers in tabular figures** (`font-variant-numeric: tabular-nums`), so a counting value
  doesn't jitter sideways.
- **Marker highlights sit on the text, not on the box.** Measure the baseline and set the
  band's bottom edge 7% of the font size below it — flush reads stiff, a percentage of the
  element box drifts with line-height. `alignMarkers()` in `scripts/motion.js`.
- **Marks beside figures are superscripts**: ticks and alerts sit with their top level with
  the top of the figure.
- **Render at 1920×1080 by default. Offer 4K (3840×2160) only if the user finds HD not sharp
  enough** on their screens — it quadruples render time and file size.

## 4 · Other formats: rebuild, never crop

A film needed in 9:16 or 1:1 as well as 16:9 gets a **layout per format on the same timeline**: the
same `render(t)` clock, the scenes rearranged for the frame. Never crop or letterbox the 16:9
render. (Footage is different: cropping a filmed reel is right, see `ocha-bdu-video`.)

- **Vertical (9:16):** bigger type, fewer elements per scene, one idea per screen; stack what sat
  side by side. On a 1080×1920 frame keep text out of the top ~250 px and the bottom ~400 px,
  where the apps put their names, captions and buttons.
- **Square (1:1):** tighter holds; trim secondary elements rather than shrinking them.
- **Wide (16:9):** the most room for spatial context: maps, comparisons side by side.
- Run the checks (§5) on **every** format: a layout that passes in 16:9 often overlaps in 9:16.

## 5 · Workflow

1. **Script and storyboard as stills** before any motion — one frame per scene, approved.
2. **Build the motion**, following §2.
3. **Check it yourself before showing anything.** Run `scripts/check_film.mjs` and fix what it
   finds; then look at the contact sheet as a critic, against the list in
   `references/review-workflow.md`, and fix the worst problems. Only then show it.
4. **Show stills for approval before any full render** — key frames, and frames just before,
   during and after every scene handover. Put them on one contact sheet.
5. **Check the data** if the film shows live figures: every statement still true, rankings
   unchanged since approval.
6. **Render**, then **verify frames pulled from the encoded file**, not from the page.

The checklist for each step: `references/review-workflow.md`.

---

## Project Owner
Javier Cueto, Head of Brand and Design Unit

## Maintained by
**OCHA Brand and Design Unit (BDU)**
- Team: ochavisual@un.org
- Focal point: Javier Cueto (cuetoj@un.org)

<!-- bdu-suggest-change:start -->
**Suggesting a change to this skill.** If the person corrects you or states a rule that would apply to other jobs too, or you find this skill is wrong or missing something, say so once, at the end of your reply. Don’t do this for changes that only concern the current job, and don’t edit the skill yourself, because the next update would overwrite it. Leave out anything confidential from the job. Say:

> This could be worth adding to the OCHA BDU skills. If you agree, copy this message and send it to Javi:
> **Skill:** ocha-bdu-animation
> **Proposed rule:** [the rule, in one or two sentences]
> **Why:** [what happened, with one example]
<!-- bdu-suggest-change:end -->
