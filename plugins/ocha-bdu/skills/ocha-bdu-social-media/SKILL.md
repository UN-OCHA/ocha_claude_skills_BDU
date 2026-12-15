---
name: ocha-bdu-social-media
description: >
  Produce OCHA social media graphics in Canva for the BDU: carousels, impact stories, static cards,
  video-ready slide sets. Covers the whole job: reading the brief and copy from the Trello card, getting
  photos (through ocha-bdu-photo), duplicating the right Canva template and filing it per the Canva
  SOP, building the slides to the BDU grid and type rules, making them video-ready, and handing the
  social media team a Canva link. Use whenever someone asks to "make a carousel", "create the social
  media graphics", "impact story", "social cards", "Instagram/LinkedIn/X post", "do the Canva for this
  Trello card", "use the carousel template", or shares a Trello card from the Socials Work Plan board, a
  MediaValet link or a Canva template link. Also use when asked to turn a post into a new Canva template.
---

# OCHA social media graphics (Canva)

> **No invented copy.** Never put a slogan, tagline, headline or any other line in a design that isn’t in the brief or the source material. A strong idea may be suggested to the BDU designer in the chat, marked as yours, but never added by default. Full rule: `ocha-bdu-editorial-style` → Non-negotiables.

The deliverable is **only the Canva design link**. The social media team reviews it, edits text if
needed and downloads the final JPEG themselves. BDU does not export PNG/JPEG unless asked (if ever
needed: JPEG, it is photo-based), so the job folder never needs an `export/` of finals.

Brand basics come from `ocha-bdu-visual-identity`, copy rules from `ocha-bdu-editorial-style`, photos (MediaValet,
enhancement, credits) from `ocha-bdu-photo`, job folders and file names from `ocha-bdu-files-and-folders`.

---

## 0. Before starting — check the tools, and tell the person what is missing

Check these **before** any work and tell the BDU colleague plainly if something is missing. Do not start
a job that will stall halfway.

1. **Canva connector** — required. If the Canva tools are not available, say:
   *“This needs the Canva connector. In the Claude app go to **Settings → Connectors → Canva → Connect**,
   and sign in with the BDU team’s shared Canva account, where the templates live (ask the BDU team if you
   don’t have it). Then start a new conversation.”*
   - **Canva can appear twice in Connectors.** Use the one with the Canva logo: that’s the claude.ai
     connector. The plain “C” entry asking to “Authenticate” comes with the Canva plugin (its
     `canva:` skills). Ignore it; it isn’t needed.
   - **If Canva calls start failing partway through a session** (tools rejected, only plain text comes
     back), turn the Canva connector off and on in the session’s connector settings, or start a new
     session. Don’t work around it.
2. **Claude in Chrome** — needed for the steps the connector cannot do (fonts, guides, transitions,
   animations; see §4). If it is not connected, ask them to install/enable the Claude in Chrome extension
   and sign in to the same Canva account in Chrome.
3. **Trello — or the pasted brief.** The brief and cleared copy live on the Trello card. Before anything
   else, ask for one of the two:
   - **Connect Trello:** in the Claude app, **Settings → Connectors → Trello → Connect**, signed in with an
     account that can see the BDU workspace (Socials Work Plan board); then share the card link.
   - **Or paste the brief** into the chat: the cleared copy per slide, the photo link(s) per slide, and
     any credits or notes from the comments.
   Don’t start building from a card you can’t read, and don’t guess copy.
4. **MediaValet** — photos come through the `ocha-bdu-photo` skill, which checks its one-time setup (the
   colleague asks Javier Cueto for the MediaValet keys) and falls back to the web app if needed.

Then tell the person, once, that **some Canva steps can’t be done through the connector and will be done
in their Chrome** (§4), so they’re not surprised when Chrome moves.

**Using Chrome for these steps is expected and approved** (Javier, 21 Nov 2026): the connector can’t do
them, so this skill is the standing approval. Don’t stop to ask before each Chrome step, and don’t offer a
connector-only workaround or leave those steps for the person to do by hand. Say it once at the start,
then carry on. Stop only if Chrome isn’t connected or Canva isn’t signed in there.

## What the Canva connector can and cannot do

| Can (connector) | Cannot (needs Chrome, see §4) |
|---|---|
| List/search folders, copy, move, rename designs | Change font family or set weights other than normal/bold |
| Replace text, resize/position elements, line height, size, alignment | Add or clear guides |
| Replace photos, crop/reframe media, opacity, layer order | Page transitions and page timing |
| Upload photos and other images | Remove or change animations |
| Insert images (e.g. gradients), speaker notes, delete elements | Delete a design (Move to Bin) |
| Export, comment, autofill Brand Templates | Rename a folder |

Text added through the connector always comes out in Canva’s default font, so it can’t be used to work
around the font limit. Using the Canva desktop app instead of Chrome does not change any of this.

---

## 1. Brief and copy

- Read the Trello card (description, checklist, comments, attachments) — or the brief the person pasted
  (§0). The **card description is the cleared copy**; comments often hold the edits already folded in. Never reword cleared copy, and never
  change figures — flag doubts instead.
- **The latest cleared draft wins** (Javier, 20 Nov 2026). When the comments hold several versions of the
  copy (a suggestion, then “finally the cleared draft”), use the latest one marked as cleared and check
  each comment’s time. An earlier suggestion is not the copy, even if it came from a senior colleague.
- Note per slide: copy and photo link. Check the copy against `ocha-bdu-editorial-style` and **flag**
  (don’t fix) anything off.
- **Long copy: propose the split, get an OK** (Javier, 29 Oct 2026). Slides have a big line (96/104 px)
  and smaller text (40 px), but cards often give one long sentence per slide. Which words go big is an
  editorial choice: propose the split per slide, with words and order unchanged, and wait for a yes.
  Never shrink the type to make copy fit.
- **Propose where the job lives — in Canva and in Dropbox — and get a yes before creating anything**
  (Javier, 19 Oct 2026). Don’t rely on a stored list of folders; they change. Scan them fresh each job:
  - **Canva:** list the folder tree of the shared account (`list-folder-items` from `root`, two levels deep,
    folders only) and look where similar recent posts live (`search-designs` for the country or topic).
  - **Dropbox:** follow `ocha-bdu-files-and-folders` (`Projects/<year>/<office>/<job_name>/`) and list the
    sibling jobs in that office folder (e.g. `Projects/2026/FOD/CB/PE/SM/`) to match how they are named.
  - Then show **one proposal** in a single question: the Canva file name + folder, and the Dropbox job
    folder path, each with a one-line reason (“other CBPF donor posts are here”). Offer the next-best
    alternative if two fit. Create, rename and move only after the person confirms.
- Then create the job folder per `ocha-bdu-files-and-folders` (`source/`, `info/`, `README.md`, `CLAUDE.md`).

## 2. Photos — use `ocha-bdu-photo`

Get, enhance and credit the photos with the **`ocha-bdu-photo`** skill:

- download the **originals** of each slide’s MediaValet link into `source/photos_mediavalet/`, with
  `credits.json`;
- **ask** whether to apply the BDU photo enhancement (the default) and, if yes, use the files in
  `source/photos_enhanced/`;
- write the credits in the OCHA format from `ocha-bdu-photo` (“Photo: UNOCHA/First Last”) and tell the
  requester when the MediaValet record differs;
- **check each photo against its slide before building** (Javier, 29 Oct 2026). Compare each caption
  (place, country, date, what it shows) with its slide’s copy. The file name’s country code and date are a
  fast first signal (`BAN_032018_…` on a Sudan card). Flag every mismatch to the requester before any Canva
  work; never swap a photo on your own.
- **Choosing photos:** look first at the photo sources listed on the Trello card, then MediaValet. Show
  the candidates cropped to the slide format with the gradient on, so the choice is made on the real
  result.
- **The photo shows what the slide’s figure says** (Javier, 20 Nov 2026). “1.2 million people received
  aid” needs aid arriving on screen (a distribution), not just a person. A slightly older photo that shows
  the figure’s meaning beats a recent one that doesn’t; mention its date when you propose it.
- **Wide group photo on a 3:4 slide: crop to one clear subject** (Javier’s edit, Burkina Faso 87M,
  20 Nov 2026): the person who meets the camera, framed tightly, rather than squeezing the whole group in.

## 3. Canva: template → copy → name → file → build

Follow the BDU Canva SOP: **make a copy of the template, rename it, move it to the right folder, then design.**

- Templates live in the Canva folder **Templates_DONT_CHANGE** (find it with a folder search). Never edit a
  template itself.
- **Carousel template:** `Generic_Carousel` (design `DAHYcodbDIk`, since 19 Oct 2026; page variants added
  27 Oct 2026 from the Sudan El Fasher carousel and 4 Nov 2026 from the Insurance AA carousel) in `Templates_DONT_CHANGE/Carousel`. **One template, several
  page variants** — pick one cover, the content slides you need and one closing slide; delete the rest.
  13 pages, 1080×1440:

  | Page | Variant | Use it for |
  |---|---|---|
  | 1 | Cover A | Blue kicker + big headline at the bottom, OCHA logo |
  | 2 | Cover B | Country label (theme colour) + lead line + big headline at the top, OCHA logo |
  | 3–7 | Statements | Headline + supporting text, text at the top or the bottom. Text low with the subject above suits photos without open sky |
  | 8 | Statement A | Big headline, then smaller supporting text in a narrow column |
  | 9 | Statement B | Small lead-in line, then the big statement |
  | 10 | Section label | Label pill (“THE CHALLENGE”, “THE SOLUTION”), then one sentence across two sizes |
  | 11 | Quotes | Label pill, up to three short quotes with a small attribution under each |
  | 12 | Closing A | Centred call to action |
  | 13 | Closing B | Heading + short list of asks with thin separator lines |

  Page 1 speaker notes hold the rules. Backup of the 7-page version: `OLD_Generic_Carousel_before_variants_20261027`
  (`DAHZM6FCuoM`) in `Templates_DONT_CHANGE/_Archived templates`. On 29 Oct 2026 the text gradient was moved
  above the photo on pages 5, 6, 8 and 10, and every page set to 4 s; backup of the version before:
  `OLD_Generic_Carousel_before_layer_fix_20261029` (`DAHZaEJMZu8`), same folder. Backup of the 11-page
  version: `OLD_Generic_Carousel_11_pages_20261104` (`DAHZ9ksjiSs`), same folder.
- **More slides than the template has:** duplicate the closest existing slide (statement with text at
  the top, or at the bottom) — never build a slide from a blank page, it would miss the gradients, grid
  positions and fonts. Duplicate in the Canva editor (Chrome): page thumbnail → **⋯ → Duplicate page**,
  then drag it into place; the connector cannot duplicate a page. Then swap photo and text through
  the connector, and add the photographer to the single credit pill on the last slide. After adding slides, check in Chrome that the new pages also have **Dissolve 0.5 s**, **4 s**
  timing and **no animation** (re-apply “Apply between all pages” / “Apply to all pages” if not), and keep
  the cover first and the call to action last. Guides apply to every page automatically.
- **Name:** `YYYYMM_Country_Title` (e.g. `202610_Chad_UNICEF-SAKHAL impact story`).
- **Folder:** the one the person confirmed in §1 (by subject, e.g. pooled-fund posts → Donor
  Visibility → **CBPF**). Move the copy there only after that confirmation.
- After copying through the connector, **re-add the guides in Chrome** — connector copies drop them (§4).

**If no template fits:** this is a new type of content — follow §7 first. Build from the closest existing
design (copy it first). When the post is final, the decision to turn it into a template is Javier’s (§7);
only when he says yes: copy the final design into
`Templates_DONT_CHANGE/<type folder>`, name it `Generic_<Type>`, make the country pill and credits generic
(“Country”, “Photos: Org/First Last, Org/First Last”), add the rules to page 1 speaker notes, and check guides, transitions
and timing in Chrome.

**Uploading photos:** `create-upload-url` → POST the raw bytes (`Content-Type: application/octet-stream`)
→ use the returned `mediaId` with `update_fill`. The template’s photo frames are bigger than the page and
sit off-centre: first set the frame to top 0, left 0, 1080×1440 (`position_element`, `resize_element`), then
`update_fill`, then `crop_media` (portrait 1080×1620 at top −180 keeps the bottom; landscape 2160×1440, left
offset chosen to keep the subject). **Swapping a photo resets its crop** — re-apply the crop
afterwards.

**Saving:** when the person asks for an edit, **apply it and save (commit) in the same step**, then show
the result. Don’t ask “save?” separately. Connector edits are invisible in Canva until saved, and an open
edit expires after about an hour and is lost. Never leave an edit open while waiting for feedback.

**Previews:** the connector returns low-res page previews after each edit. Look at them every time; check
precise alignment by measuring the preview pixels, not by eye.

## 4. Steps done in Chrome (connector can’t)

Full click-by-click instructions: `references/chrome-only-steps.md`. Summary — every carousel needs:

- **Guides:** 12 columns, 24 px gap, 72 px margin; 1 row with 72 px margin.
- **Video-ready:** Dissolve **0.5 s** between all pages, **4 s** per page, **no animations** on any page
  or element (carousels are sometimes posted as video).
- **Inter** at the right weights (§5), for everything: credits, footnotes and quote attributions too.
- **Animation panel trap:** the Animate panel covers the first page thumbnails. Close the panel before
  clicking a thumbnail, or the click lands on “Apply to all pages” and animates every page.

Before Chrome: close any open connector edit on that design. Never type with the canvas focused
(Canva’s “T” shortcut creates a text box).

## 5. Design rules (BDU, Oct 2026)

**Vertical spacing** (Javier, 19 Oct 2026) — measured on the visible letters, not the text boxes:
- Two text guides at **140** and **1271** (added by hand in the template). Headlines and supporting text
  stay between them; the 72 px margins are the hard limit for credits, logo and footnotes only.
- Top-aligned slides: headline capitals start on 140. Bottom-aligned slides: the last line's baseline sits on 1271.
- **56 px** from a headline baseline to the top of the text below (or text baseline to headline capitals);
  **40 px** from the blue kicker to the cover headline.
- Photo credit baseline on the **1368** margin (credit box top 1352).
- Inter offsets for placing boxes: Black 96 lh 1.0 → capitals start 21 px below the box top, baseline 24 px
  above the box bottom (104: 23 / 26). 40 px lh 1.35 → letters start 8 px down, baseline 10 px up.
  Inter Regular 16 lh 1.4 (credit) → box about 19 px high, capitals start 4 px down, baseline 3 px above the
  box bottom. Check by exporting PNG and measuring.

**Grid** (1080×1440): 72 px margins all round; 12 columns of 56 px with 24 px gutters — column starts
72, 152, 232 … 952; a span of *n* columns is `80n − 24` px wide. Every position and gap on a **4 px scale**.
Place elements by what is *visible*: the kicker’s blue background sits inside a padded frame (in the
template: kicker text box at left 80, so the blue edge lands on the 72 px margin).

**Type — Inter for everything** (Javier, 14 Dec 2026): titles, text, labels, quote attributions, footnotes
and photo credits. No Roboto Condensed on social media; designs made before this date stay as they are.
Rounded sizes only.

| Role | Size | Font / weight | Line height |
|---|---|---|---|
| Cover headline | 104 | Inter Black, capitals | 1.0 |
| Statement headline (inside slides) | 96 | Inter Black, capitals | 1.0 |
| Kicker / country label | 32 | Inter Bold, capitals, on a colour pill (Canva text Background effect) | 1.2 |
| Intro line (completes the figure or headline) | 56 | Inter SemiBold | 1.2 |
| Supporting text, lead lines, list items | 40 | Inter SemiBold | 1.35 |
| Quote | 40 | Inter Black, italic, sentence case | 1.35 |
| Quote attribution | 32 name, 24 role, 20 place and date | Inter Bold (name), Inter Regular (role, place and date) | 1.4 |
| Photo credit (last slide only) | 16 | Inter Regular, not italic, on a pill | 1.4 |

- **Lettering fonts are allowed on social media** (Javier, 11 Nov 2026). On social, a big headline or a
  key figure can be treated as a graphic, as art, so a lettering font may replace Inter Black there.
  **“Lettering” means hand lettering**: fonts that look drawn by hand (brush, marker, pen, handwritten).
  Condensed or display sans and serifs (Big Shoulders, Anton, Archivo, Fraunces…) are NOT lettering and
  are not allowed in its place. Inter stays the font for supporting text, labels, chart text and credits.
  Keep it to one lettering font per post, used for the big line or the key figure only. It must stay
  legible at phone size (check figures and capitals especially), and it must be a font the people who
  edit the file have: in Canva for Canva jobs, installed or on Adobe Fonts for `.ai` jobs. Propose two or
  three with a preview on the real slide before using one.
- **Clearly different scales** (Javier, 27 Oct 2026; intro added 18 Nov 2026): 104/96 headlines, 56 intro,
  40 text, 32 labels, 16 credit — nothing in between (24 and 20 only inside a quote attribution). Snap any
  other size to the nearest of these.
- **One sentence across two sizes:** small text sets up the point, large text delivers it. The key point
  always goes in the large text. Both start on the same left edge. Headlines stay in capitals, including
  when the sentence continues from the small text — no mixed capitals and sentence case, no lowercase start.
- **No full stop at the end of headings** (Javier, 15 Dec 2026). Headlines, cover lines, kickers and
  closing headings end without a full stop, even when the source copy has one. Question and exclamation
  marks stay. Supporting text keeps its normal punctuation.
- **Title – intro – body** (Javier, 18 Nov 2026). Figure slides can use three levels: the figure as title
  (96, Inter Black), an intro line that completes it (56, SemiBold), set close under the title, then the
  body (40, SemiBold), 32 px below the intro. The intro carries the meaning of the figure (“18.3 MILLION /
  people face acute hunger”); the body gives context. Example: Yemen 87M carousel, `DAHbK5wRIC8`.
- **Country name standing out** (Javier, 19 Nov 2026): when the country name should stand out in a line
  like “BURKINA FASO / The humanitarian response…”, set it one weight heavier than the rest of the line
  (e.g. Heavy over SemiBold), same size.
- **Stick to the margins and the grid** for every element, checked by its visible edges (see Grid above).
- Big capitals set at line height 1.0 in Canva, always. 1.15 or 1.2 looks loose at this size and makes
  the slide look off (Javier, 17 Nov 2026). The canvas toolbar shows sizes ×0.75
  (96 px reads “72”); the connector uses px.
- **No drop shadows or other text effects** on headlines or text — legibility comes from the gradient.
  Designs copied from older posts often carry a Drop shadow: remove it in Chrome (Effects → Remove effect).
- **Key words highlighted** (when wanted): white text on an OCHA Blue box, never blue text on a photo
  (not enough contrast). Partial highlights need their own text box over a `#009EDB` rectangle
  (`insert_shape`, corner 4) — the connector can’t highlight part of a text box.
- **Left-aligned** text by default, credits included. Centred only for a heading-only cover or the closing
  call to action — and **not** when the photo’s subject is centred too (too symmetrical; left-align instead).
- **Photo credit — one pill on the last slide by default** (Javier, 27 Oct 2026; replaces the 19 Oct
  “every slide” rule). If several photographers, the one pill lists them all: “Photos: UNOCHA/First Last,
  WFP/First Last”. When a job needs credits per slide (Javier, 29 Oct 2026), each slide gets its own photo’s
  credit in the same pill and position.
  **Credit placement** (Javier, 19 Nov 2026): a bottom corner, its bottom edge on the bottom margin (box top
  ≈1352). Often the corner opposite the text (bottom right, right-aligned, when the text is at the
  top), but not always.
  Build it as the credit text’s own **Background** effect (black, roundness 65, spread 50, transparency 50)
  so the pill resizes with the text — not a separate shape. Text box top 1352, left 80 (the pill edge then
  lands on the 72 margin). Text ends **≥ 48 px** above the pill.
- **OCHA logo on slide 1 only** (bottom, on the margin).
- **Country label** (Cover B): a pill in the post’s **theme colour**, picked by the designer:
  Generic `#009EDB` · Conflict `#ED1847` · Climate `#72BF44` · Food insecurity `#FFC800` · Gender `#A05FB4`.
  White text on blue, red and purple; **black** text on green and yellow (white fails contrast there).
  These are the brand-portal themes snapped to the `ocha-bdu-visual-identity` palette (the portal’s
  `#FF004B`/`#BD8CBF` are off-palette — see the Canva cleanup audit; `#64BDEA` is in the palette, a tint
  of the OCHA Blue ramp). Label box at left 80 so the
  pill edge lands on 72.
- **Section labels** (page 10, “THE CHALLENGE”, “THE SOLUTION”, “WHAT PARTNERS ARE SAYING”): the same pill as
  the country label.
- **Label colours have two allowed uses** (Javier, 27 Oct–4 Nov 2026): the theme colour above, or a colour by
  meaning (e.g. red for challenge, green for solution, blue for neutral). Colours are free, but there must
  always be enough contrast: never white on a light green or yellow.
- **Quote page** (page 11): big quotation marks in the background in a lighter tone (white, about 22 %
  opacity), with the quotes on top in italic. Keep the marks clear of the label: label on the 140 guide, marks
  below it, first quote overlapping the marks. Darken the photo enough for the text to read (a full-page dark
  layer, about 60 %). Up to three short quotes; 56 px between one attribution and the next quote.
- **Lists** (closing slide): thin separator lines (white, 2 px, 60 %) between items, not pills. Pills only
  for short items of one to three words. 88 px per row: line, then the item 20 px below it.
- **No orphans or split names.** Fix by choosing another text box width — never by changing the copy.
  When no width works, a manual line break is fine (it isn’t a copy change): Javier broke “clean water /
  and sanitation” by hand on the Burkina Faso 87M carousel (20 Nov 2026). Keep
  the left edge on the grid; the (invisible) right edge may sit between columns if that’s what keeps a name
  like “EL FASHER” together.

**Explainers — storyline** (Javier, 4 Nov 2026): question on the cover → how it works → the challenge → the
solution → what it means for people → what partners say → closing message.

**Photos and text placement**
- **Photos follow the story**, moving from threat to relief.
- **Every photo has a subject** — a person, or a telling object (a burnt car, an empty school). Never a
  merely decorative background (Javier, 27 Oct 2026).
- **Text never touches faces or the photo’s main action.** Put text over the most uniform part of the
  photo (sky, a wall, the ground): use the photo’s empty spaces. Decide per photo: text goes where there is
  room and the best contrast; there is no fixed position across the slides of a carousel (Javier, 20 Nov 2026).
  After placing text and gradient, check the credit still reads; it is never the reason to move the text. Many options are possible: move the text
  (top or bottom), move or scale the photo, or both — whichever keeps the story. Zooming out to show the
  whole scene often tells more, but not always (Javier, 19 Nov 2026). Reframe the photo so faces and busy
  areas sit away from the text — e.g. lower the photo when a 3-line headline would reach a head.
- **Keep text well clear of the mouth and face in portraits** (Javier, 19 Nov 2026): leave a visible gap,
  not just “not touching”. Move the photo up (scaling it slightly if needed) or the text down. Example:
  Burkina Faso 87M carousel `DAHbSHE5h1I`, slide 3; slide 5 shows text moved to the top over an empty wall.
- **Tight portraits** (a face fills the frame): text at the bottom only. Align the photo to the bottom of
  the page, keep the big line to 2 lines at most, and keep the small text below the chin. If it still
  touches the face, use another page variant or ask for another photo.
- **No room for text?** Reframe the photo, choose another layout, or extend a plain background (sky,
  ground, sea) under the exception in `ocha-bdu-photo` §3. Never extend or invent the subject.
- **Always a gradient behind text: readable first, subtle second** (Javier, 17 Nov 2026). Start with
  enough strength that the text reads clearly on a phone; gradients that were too light were the most
  common fix in reviews. Over people or busy colour, use two layers or raise the opacity (70 % is
  normal); over sky, wall or ground it can be lighter. The gradient runs to the very edge of the page,
  or past it: one that stops short leaves a visible band, above all behind the logo. Reuse the template’s own gradient layer on each
  page (Javier, 29 Oct 2026): keep it, move it or flip it. **The gradient (and the dark corner shade, if
  the page has one) always follows the text** — text at the top, gradient flipped to the top — and fits the
  page edges (Javier, 19 Nov 2026). Rotation 0 at top 405, left −206 for bottom
  text; rotation −180 at top −196, left −176 for top text. It must sit above the photo and below the text
  (`layer_element`). Over people or busy colour make it stronger (raise the opacity); over sky, wall or
  ground keep it subtle. Fallback for a page with no gradient layer: `assets/text_gradient_strong_1080x900.png`
  (80 %) or `assets/text_gradient_subtle_1080x900.png` (45 %), uploaded once per design, inserted at top
  540, 1080×900 for bottom text (flip for top text), then text and credit layers to the front.
  Pick the strong one over people or busy colour.
- Keep the gradient behind the OCHA logo subtle (≈30 % opacity).
- **A small label over a busy patch gets its own soft shade** (Javier, 20 Nov 2026). When a kicker or
  country label sits on bright, busy colour even with the gradient on, don’t darken the whole gradient:
  put `assets/text_cloud_soft_1600x640.png` (a soft black ellipse, no visible edge) behind just that label.
  Example: Burkina Faso 87M cover, about left −240, top 580, 1080×432, opacity 75 %, layered under the text.
- **Keep the subject out of the gradient** (Javier, 18 Nov 2026). When the text gradient darkens a person
  or the main subject, duplicate the photo, remove the background from the copy, and place it above the
  gradient and below the text. Lower its opacity (around 65–100 %) so it blends into the gradient instead
  of looking pasted on. Background removal is done in Chrome; layer order and opacity can be set with the
  connector. The connector shows the copy as the same photo, so check the layer order before deleting what
  looks like a duplicate. Example: Yemen 87M carousel, slides 5 and 7.
- **Always ask the designer about legibility** (Javier, 19 Oct 2026). After building or changing a slide,
  show the preview and ask, per slide: *“Is the text easy to read here, or should the dark gradient be
  darker or lighter?”* Don’t decide it alone from the thumbnail — previews are small and photos vary.
  Adjust only the slides they name (gradient opacity, or switch strong ↔ subtle), save, and show again.
- Resizing a gradient element crops it instead of squashing it — use `crop_media` to rescale.

## 5b. Data carousels: a library of resources (not rules)

From the Ebola funding carousel (Nov 2026, job `Projects/2026/FOD/CB/PE/SM/Ebola_funding_infographic`,
whose `tools/mockup_v2.py` builds every piece below). These are **options to pick from**, not a
standard: choose what fits the story, and propose it to Javier with a preview.

- **Built in HTML, not Canva,** when the slides are charts: figures read straight from the requester’s
  Excel, exported to PNG/JPEG at 2x and to one editable `.ai` (see `ocha-bdu-files-and-folders`).
- **Photo cover with the key figure as hero:** the big number in Inter Black, the photo full-bleed with a
  subtle black gradient behind the text (baked into the photo for the `.ai`), and dark gradient
  **pills, one per line,** behind the smaller text that sits over the photo.
- **Rhythm:** dark navy (`#002E6E`) slides alternating with white ones keep a long carousel lively.
- **Subtle background pattern** on the plain slides: a fine dot grid (white or navy, about 12–14 %).
- **A single rule under the big capital line** separates the headline from the chart.
- **A 24 px OCHA-blue bar** across the top of the inside slides.
- **Unit legend as a white pill** with a thin leader line to one highlighted mark (what one dot is worth).
- **Chart ideas for social:** see `ocha-bdu-dataviz` §4b.
- **Figures:** use the official dashboard’s figures, and put the “as of” date on the slide.

## 6. Hand-off

- **Changes to approve?** Offer the commentable review page, built on a working copy, from
  `ocha-bdu-files-and-folders` §4 (“Review rounds”).
- Check that no two slides repeat the same photo and heading.
- Share the **Canva link** of the post (not the template). Mention anything flagged for the requester
  (credits, fund names, copy questions).
- Update the job `README.md` (links) and `CLAUDE.md` (decisions, open points).
- If the post was a new type of content, make sure the briefing for Javier has gone out (§7).
- **Clean up the job folder once the design is approved** (Javier, 15 Oct 2026). Keep only what the job
  really needs later: `README.md`, `CLAUDE.md`, `info/photos_and_credits.md`, the original and enhanced
  photos actually used in the final design, and any script or asset the job made. Remove the rest —
  draft previews, mockup previews, photo-search contact sheets, rejected photo downloads, test files.
  List what will be removed and ask before deleting; move to `archive/` instead if the person prefers.
  The Canva design itself holds the final; no export is kept.

## 7. New types of content — tell the person, brief Javier

This skill is built from **carousels** (template `Generic_Carousel`). Requests for anything else — a
single static card, a quote card, a stat/data card, a story or reel cover, a banner, a different size or
platform, a new layout — are **a new type of content**.

1. **Say so at the start**, before building:
   *“This is a new type of content for the BDU social media skill — there’s no template for it yet. I can
   still make it, using the carousel rules as the reference (grid, Inter, spacing, gradients, credits). Please
   check with Javi (Javier Cueto, cuetoj@un.org) whether it’s worth adding to the skills — I’ll prepare a
   short briefing you can send him.”*
2. **Still help.** Use the carousel rules as the starting point and adapt only what the format forces
   (size, number of pages, text amount). Note every decision that differs from the carousel rules.
3. **Write the briefing for Javi in the chat** (ready to paste into an email or Teams; don’t save it as a
   file), once the content is clear — and update it when the post is final:

   > **Subject:** New social media content type for the BDU skill — <type>
   >
   > Hi Javi,
   >
   > I made a <type> for <office / requester> with Claude. It isn’t covered by the BDU social media skill
   > or a template yet. Is it worth adding?
   >
   > - **What it is:** <one line, e.g. single static card announcing a CBPF allocation>
   > - **Platforms and size:** <e.g. Instagram + LinkedIn, 1080×1350>
   > - **How often we expect to make it:** <one-off / monthly / every allocation …>
   > - **Based on:** <template or design it started from>
   > - **What differs from the carousel rules:** <list: size, grid changes, type sizes, layout, elements>
   > - **Canva link:** <link to the post>
   > - **Open questions:** <anything we weren’t sure about>
   >
   > If yes, the post could become a template (e.g. `Generic_<Type>` in Templates_DONT_CHANGE) and the
   > skill could learn its rules.

4. **Don’t create a template or change this skill** unless Javier says yes. If he does, the template
   steps are in §3.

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
> **Skill:** ocha-bdu-social-media
> **Proposed rule:** [the rule, in one or two sentences]
> **Why:** [what happened, with one example]
<!-- bdu-suggest-change:end -->
