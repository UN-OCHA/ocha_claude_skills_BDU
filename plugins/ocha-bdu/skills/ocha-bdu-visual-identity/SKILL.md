---
name: ocha-bdu-visual-identity
description: >
  Apply OCHA's visual identity — brand colours, typography, logo rules, and the
  OCHA Common Design System — to any product Javier or the BDU is making.
  Use this skill whenever the user asks about OCHA brand colours, OCHA Blue,
  colour ramps, the OCHA logo, Roboto/Crimson Pro/Arial font choices, design
  tokens, the `cd-*` component library, accessibility (WCAG) requirements for
  OCHA products, or when building/editing any OCHA-branded HTML, CSS, slide,
  document, poster, social media graphic, or web page. Trigger on phrases
  like "OCHA brand", "OCHA colours", "OCHA Blue", "brand guidelines", "design
  system", "use our brand", "OCHA logo", "clear space", "one OCHA", "save the date", "invitation", "partner logo", "donor logo",
  "co-branding", "font size", "leading", "line height", "spacing", "margins", "padding", "rule of 4",
  "4-point grid", or the logo of any UN agency, donor, NGO or cluster. For
  specifically humanitarian maps, use `ocha-bdu-mapping`. For specifically charts
  and infographics, use `ocha-bdu-dataviz`.
---

# OCHA Visual Identity

> **No invented copy.** Never put a slogan, tagline, headline or any other line in a design that isn’t in the brief or the source material. A strong idea may be suggested to the BDU designer in the chat, marked as yours, but never added by default. Full rule: `ocha-bdu-editorial-style` → Non-negotiables.

Authoritative source: **https://brand.unocha.org** and
**https://un-ocha.github.io/ocha-common-design-system-BDU/**

When editing an existing OCHA product, match the product's current tokens and
components before introducing anything new. Only introduce new colours / fonts
/ components when the existing ones genuinely can't do the job.

---

## 1. Brand colours

### Primary
The brand is **OCHA Blue** — use it predominantly. Most OCHA products work with
just blue, grey, black, and white. **Resist adding accent colours.**

| Role | Hex | RGB | CMYK | PMS |
|---|---|---|---|---|
| OCHA Blue (signature; same colour as the UN’s blue) | `#009EDB` | 0, 158, 219 | 80, 20, 0, 0 | 2925 |
| Black | `#000000` | 0, 0, 0 | 0, 0, 0, 100 | — |
| White | `#FFFFFF` | 255, 255, 255 | 0, 0, 0, 0 | — |

### Accessible text variants (WCAG AA / AAA on white)

`#009EDB` **fails WCAG AA for body text on white**, but passes for large text (3.04:1; 24px+, or 19px+
bold), so headlines and big bold text can use OCHA Blue. For body and small text on white use:

| Original | AA text variant | AAA text variant |
|---|---|---|
| Blue `#009EDB` | `#0077B8` | `#005392` |
| Green `#72BF44` | `#27833A` | — |
| Orange `#F58220` | `#CF3F0B` | — |
| Red `#ED1847` | `#EB0045` | `#AB1D37` |
| Purple `#A05FB4` | `#9A58AF` | `#733D96` |
| Grey | `#7C7067` | — |

### Accent colours (use sparingly; supplementary only)

| Colour | Hex | RGB | CMYK |
|---|---|---|---|
| Green | `#72BF44` | 114, 191, 68 | 60, 0, 100, 0 |
| Yellow | `#FFC800` | 255, 200, 0 | 0, 20, 100, 0 |
| Orange | `#F58220` | 245, 130, 32 | 0, 60, 100, 0 |
| Red | `#ED1847` | 237, 24, 71 | 0, 100, 70, 0 |
| Purple | `#A05FB4` | 160, 95, 180 | 40, 70, 0, 0 |
| Slate Grey | `#AEA29A` | 174, 162, 154 | 10, 15, 20, 30 |
| Neutral Grey | `#999999` | 153, 153, 153 | 0, 0, 0, 40 |

### Colour ramps (7 steps: darkest → accent → lightest)

Use these for maps, choropleths, and data visualization tints. The named
accent sits in the middle slot (step 4 or 5 depending on the ramp).

**OCHA Blue** `#002E6E` · `#004987` · `#0074B7` · `#009EDB` · `#64BDEA` · `#C5DFEF` · `#E3EDF6`
**Red** `#520000` · `#780B20` · `#A71F36` · `#ED1847` · `#F3859B` · `#F9C0C5` · `#F7DFDF`
**Green** `#003425` · `#004D35` · `#006747` · `#338C46` · `#72BF44` · `#CEE3A0` · `#E6EFD0`
**Orange** `#70200C` · `#90371C` · `#C15025` · `#F58220` · `#F9A870` · `#FEDCBD` · `#FFEAD5`
**Purple** `#3E125B` · `#5B2C86` · `#763F98` · `#A05FB4` · `#BD8CBF` · `#D5B4D6` · `#E4D7E8`
**Yellow** `#815017` · `#B16D03` · `#CF9220` · `#FFC800` · `#FFDE2F` · `#F8E66B` · `#FAF0BB`
**Slate Grey** `#1B1B1A` · `#493F38` · `#6E6259` · `#AEA29A` · `#C5BFBA` · `#DDDAD7` · `#EDEAE6`
**Neutral Grey** `#262626` · `#4D4D4D` · `#737373` · `#999999` · `#BFBFBF` · `#E6E6E6` · `#F2F2F2`

### Humanitarian product-family colours

| Family | Key | Primary |
|---|---|---|
| OCHA (general) | `ocha` | `#009EDB` OCHA Blue |
| HNRP (Humanitarian Needs & Response Plans) | `hnrp` | `#F58220` Orange |
| Flash Appeal | `flash` | `#ED1847` Red |
| GHO (Global Humanitarian Overview) | `gho` | `#FFC800` Yellow/Gold |

---

## 2. Typography

### Font tier system

**Roboto is the default for everyone; Arial where Roboto isn’t installed** (Javier, 27 October 2026).

| Use | Primary | Secondary | Why |
|---|---|---|---|
| **Default** (everyone) | **Roboto** (Thin → Black, with italics) | **Crimson Pro** (ExtraLight → Black, with italics) | Roboto for UI, body and headings. Crimson Pro for long-form print reading. |
| **Fallback** | **Arial** (Regular, Italic, Bold, Bold Italic, Black) | — | Only where Roboto isn’t installed. Ships with every OS. |
| **Infographics** (space-tight) | **Roboto Condensed** | — | Infographics, and long headlines where it keeps a title to fewer lines. Not for body text. |
| **Code / credits / captions** | **Roboto Mono** | — | — |
| **Display / headings (optional)** | **Roboto Slab** | — | Slab variant for headings when a distinct heading style is needed. |
| **Social media** | **Inter** for everything: titles, text, quote attributions, footnotes and photo credits | — | Replaces Montserrat and Raleway (Javier, 27 October 2026); credits moved from Roboto Condensed to Inter on 14 December 2026. Sizes and weights: `ocha-bdu-social-media` §5. |
| **Arabic** | **Almarai** (titles and display), **Noto Sans Arabic** (body and longer text) | — | Adobe USA/EU mis-renders Arabic — use the conversion tool referenced on brand.unocha.org. Both fonts are on Google Fonts (Noto Kufi Arabic and Dubai were dropped from the 2026 hierarchy). |
| **Chinese** | **Noto Sans CJK SC** | — | — |
| **Russian** | **Noto Sans** | — | — |

### Office templates: Word in Arial, PowerPoint in Roboto embedded (Javier, 14 December 2026)

- **Word** (the generic OCHA Word templates, the Situation Report): **Arial**, no embedded fonts.
  Word files are shared and edited online by many people. Word on the web and some Word versions
  ignore embedded fonts and swap in another one, and embedding makes every file heavy. Another
  Word template may need Roboto embedded: decide case by case.
- **PowerPoint**: **Roboto, embedded** in the file. Decks are rarely edited online together, so
  embedding keeps the brand font reliably.

### Do NOT use
- **Arial Narrow** — licensed with MS Office only, not universal.
- **Avenir / Avenir Next** — legacy primary, replaced by Roboto. Licensed.
- **Minion Pro** — legacy secondary, replaced by Crimson Pro. Licensed.
- **Crimson Text** — use **Crimson Pro** (more weights / styles).

### Type rules
- **Body text**: left-align, right-ragged. Never justified (hurts dyslexic readers).
- **Column width**: 40–80 characters (~12 words/line) for comfortable reading.
- **Numbers**: right-align. Always round in public-facing products — precise figures imply certainty we usually don't have. Where space is tight, use k / M / B (45k, 3.2M, $4.5B; no space). Where there’s room, write *3.2 million*, *$4.5 billion*, and figures below a million (*600,400*, never *600.4 thousand*). One style per product. Brand portal: “Write large numbers”, https://brand.unocha.org/r/MwbyPdwQ3Dp_BszHuQFHNRl01ysAiK3nwQKREvhXjI4.
- **Round type sizes.** Font sizes are whole numbers or halves: 13 or 13.5, never 13.234. Leading is a
  whole number: 13/16, not 13/15.6. After scaling a layout to another size, round every type size and
  leading again. In CSS, set `line-height` in px, or choose a multiplier that lands on a whole number
  (`line-height: 1.3` on 46px gives 59.8px).

### Spacing: the rule of 4

Every space is a multiple of 4: margins, padding, gutters, the gap between a heading and its text, the
space between elements. Use 4, 8, 12, 16, 20, 24, 32, 40, 48, 64 and so on, in px on screen and in pt in
print (work in pt, not mm, so the multiples hold). The design system already follows it: its gutters are
12, 24 and 40px.

**2 is allowed for the smallest gaps only**, such as an icon and its label or a tight label. Above 4, stay on
multiples of 4: no 6, 10 or 14.

Where a standard sets its own value, the standard wins: the logo’s clear space (½ the emblem), a partner’s
template, the A4 map baseline in `ocha-bdu-mapping`.

### Type scale (from the design system)

```
Display:   46px / 2.875rem   --cd-font-size--2xlarge
H1:        38px / 2.375rem   --cd-font-size--2xmedium
H2:        30px / 1.875rem   --cd-font-size--2xbase
H3:        26px / 1.625rem   --cd-font-size--large
H4:        22px / 1.375rem   --cd-font-size--medium
Body:      18px / 1.125rem   --cd-font-size--base
Reference: 16px / 1rem       --cd-font-size--ref
Small:     14px / 0.875rem   --cd-font-size--small
Tiny:      12px / 0.75rem    --cd-font-size--tiny
```

---

## 3. Logo

Two canonical SVG files ship with this skill under `references/` for quick use:
- `OCHA_logo_horizontal_blue.svg`
- `OCHA_logo_horizontal_white.svg`

### Where to find ALL logo files (2024 master set)

The complete, current logo package — every shape, colour, language, and format —
lives in Javier's Dropbox:

**Local path (canonical):**
`~/OCHA DMU Dropbox/<your-name>/Design/Logos/ocha_logo/2024/OCHA_logo_2024/`

This and every other Dropbox folder in this skill must be available offline on the user’s computer:
see “Files from the BDU Dropbox” in `ocha-bdu-files-and-folders`.

> **OCHA BDU internal content.** The Dropbox folders in this skill are in the OCHA BDU Dropbox, which only the OCHA Brand and Design Unit can open. For more information, contact ochavisual@un.org.

**Dropbox link (public):**
https://www.dropbox.com/scl/fo/p8ii3zn8ixo99mjqr18ny/AGdbTBJZFDBdmxjjWbjmTjU?rlkey=rsoq8co6pzh09tcnf7xlgpmnm&dl=0

Folder structure:

| Folder | Contents |
|---|---|
| `1_Print_CMYK/` | EPS files for print, per language (EN, ES, FR, RU, ZH, AR, Acronym, Multilanguage), blue-on-white |
| `2_Web_RGB/main/` | Core SVGs: `OCHA_logo_{horizontal,vertical}_{blue,white}.svg` |
| `2_Web_RGB/full_text/` | Spelled-out SVGs (with the full "United Nations Office…" descriptor), per language × horizontal/vertical × blue/white |
| `3_Other_uses_RGB/main/` | PNG raster versions of the core logos |
| `3_Other_uses_RGB/full_text/` | PNG rasters of the spelled-out logos (per language × horizontal/vertical × blue/white) |

Rule of thumb: **SVG for web/digital, EPS for print, PNG only when SVG isn't accepted.**
Use `2_Web_RGB/main/` for almost all digital work; match the language file to the product's language.
**Never use a spelled-out (`full_text/`) logo unless Javier or the requester asks for it**
(Javier, 11 Nov 2026). The default is always the `main/` logo.

### Variants (4 shapes × 2 colours = 8 files on brand.unocha.org)

1. **Horizontal** — default, for most products.
2. **Vertical** — for tall, narrow spaces.
3. **Spelled-out horizontal** — with "United Nations Office for the Coordination of Humanitarian Affairs". Only when someone asks for it (see the rule above). Only at medium/large sizes so the descriptor is readable.
4. **Spelled-out vertical** — same purpose, vertical format.

Each is available in **positive (blue)** and **negative (white)**. Blue on
light backgrounds, white on dark backgrounds. Never recolour.

### Clear space
Minimum clear space = **½ the diameter of the UN globe emblem** on all four
sides. Nothing (text, photo, other logo) may enter that zone.

### Minimum size

| Variant | Print | Screen |
|---|---|---|
| Horizontal | 20 mm wide | 57 px wide |
| Vertical | 10 mm wide | 28 px wide |

Below this requires approval from the Design and Multimedia Unit.

### NEVER
- Alter, distort, recolour, stretch, or add effects to the logo.
- Translate the word "OCHA" — always keep the acronym. Only the spelled-out descriptor is translated.
- Add office / country / regional names beneath or beside the logo. This is the **"One OCHA"** rule — the logo represents the whole organisation. If you need to identify a regional office or country office, put that text in the product's header/footer, separately from the logo.
- Place on busy or low-contrast backgrounds.

### Co-branding (OCHA logo next to partner logos)
1. Match **orientation** first (both horizontal or both vertical).
2. Match the **emblem size** (UN globe vs partner's equivalent emblem element).
3. If that makes one logo disproportionate, match **type size** instead.
4. Exception: one partner may be enlarged if it needs extra recognition.
5. **Align by visual weight, not the bounding box.** Many logos are unbalanced: the emblem carries
   the weight, and a long name beside it, above it or underneath reads as secondary. Space and
   centre such a logo on its dominant element, then check the result by eye. Equal box spacing
   makes it look detached.
6. For complex cases: contact **ochavisual@un.org**.

### Partner logos — where to find them

Every partner logo BDU holds is in one folder:

`~/OCHA DMU Dropbox/<your-name>/Design/Logos/`

The personal-folder part of that path differs per person. If it misses, search the BDU
Dropbox for the `Design/Logos` folder.

| Folder | What’s in it |
|---|---|
| `By_Country/` | Government donors, one folder per country, plus `EU/`, `ECHO/` and `regional_authorities/` |
| `UN_agency/` | UN agencies, funds and programmes |
| `UN_secretariat/` | UN Secretariat logos, with the UN logo system guidance |
| `Partners/` | NGOs and other organisations (IFRC, MapAction…) |
| `Private_sector/` | Companies |
| `clusters/` | Cluster logos |
| `ocha_family/`, `ocha_logo/` | OCHA-related logos; the current OCHA master set is `ocha_logo/2024/` (above) |

**Rules**

- **Check the partner’s own guidelines first** where the folder has them — for example
  `Partners/IFRC/`, `Partners/MapAction/`, `clusters/Health/`, `clusters/education/`,
  `clusters/shelter/` and `UN_secretariat/UN logo template/`. Their rules on colour, clear
  space and minimum size apply to their logo; the co-branding rules above decide how the
  logos sit together.
- **Never use anything in an `archive/` folder**, or
  `ocha_logo/DO_NOT_USE_UN_BRAND_OCHA_logo_draft/`.
- **Use partner logos exactly as supplied.** Don’t recolour, redraw, crop or stretch them.
  Prefer SVG or EPS; use PNG or JPG only when nothing else exists.
- **Keep them internal.** Point to the folder only — never publish a link to it or to a
  partner’s logo file. These are other organisations’ marks.
- **Never take a partner logo from the web.** Web copies are often outdated or wrong. If
  the logo isn’t in the folder, or the folder isn’t on the user’s machine, ask BDU
  (ochavisual@un.org).

### OCHA sub-brands (UNDAC, CERF, CBPF…)

Logos: `Design/Logos/ocha_family/` (one folder per sub-brand, same Dropbox rules as above).
Guidelines: brand.unocha.org has a page per sub-brand, e.g. UNDAC:
https://brand.unocha.org/document/474337#/-/undac

- **Fonts and colours are OCHA’s.** Within them, the layout is free.
  Exception: **CERF uses yellow as its complementary colour** (check its brand page for the value).
- **Short or spelled-out logo by audience.** Use the short logo (e.g. “UNDAC” without
  “United Nations Disaster Assessment and Coordination”) for audiences who already know the
  sub-brand: trainings, rosters, partners, donors. Keep the spelled-out version for the general
  public.
- **Add the OCHA logo alongside** the sub-brand logo, following the co-branding rules above.

### Event posters and roll-ups (defaults; adapt per situation)

- **Confirm the print size before designing.** Event materials are often roll-ups or large
  posters, not A4 (the UNDAC Induction Course has used roll-ups).
- **Design for where it will hang.** At the event itself the audience already knows the
  organisation: lead with the event name, put place and year right under the title (not in a
  footer), and cut explanatory text so the photo and title carry it.
- **The event title dominates.** Logos and partner credits come second.

**Save the dates and invitations.** The job is what, when, where and who invites. The date comes first
in the hierarchy: larger than the time and venue, which stay regular. Bold the hosts’ names in the
invitation line. Keep host logos together on the same side. Registration links, the concept note and
access requirements go in the email. For an event about accessibility or disability, make sure the
email includes them.

### UN emblem authorisation
- UN System entities (including OCHA) don't need written authorisation for official use — see **ST/AI/189/Add.21**.
- Non-UN entities (governments, IGOs, NGOs, private sector) must request authorisation from the Office of Legal Affairs: **gld@un.org**.
- Textbook reproduction: **permissions@un.org**.
- Suppliers may not use the UN name/emblem to advertise a contractual relationship with the UN.

---

## 4. OCHA Common Design System (`cd-*`)

A framework-agnostic HTML/CSS component library used by OCHA's Drupal sites
and by other OCHA digital products.

- **Live reference:** https://un-ocha.github.io/ocha-common-design-system-BDU/
- **Local repo (canonical):** `~/OCHA DMU Dropbox/<your-name>/Design/Visual_identity/OCHA_design_system/ocha-common-design-system-BDU/`
- **Full component rules reference:** `references/OCHA_DESIGN_SYSTEM_RULES.md` in this skill folder — inline it into `CLAUDE.md` (or `.github/copilot-instructions.md`) for any new OCHA web project.

### Principles
1. **Universal adaptability** — the system flexes to fit any OCHA mission.
2. **Impact driven** — practicality first; fast, clear solutions for urgent contexts.
3. **Inclusive** — WCAG 2.1 AA minimum, always.

### Core tokens
```css
--brand-primary:          #009EDB;  /* fills / backgrounds / brand moments */
--brand-primary--text:    #0077B8;  /* text on white (AA) */
--brand-primary--dark:    #004987;  /* hover / dark accents */
--brand-primary--light:   #64BDEA;  /* tints, focus rings */

--brand-highlight:        #ED1847;  /* CTAs */
--brand-success:          #27833A;
--brand-warning:          #CF3F0B;
--brand-error:            #EB0045;
--brand-info:             #0077B8;

--brand-default-text-color: #4D4D4D;
--brand-grey--text:       #737373;
--brand-grey:             #F2F2F2;  /* surface */
--brand-grey--border:     #BFBFBF;
```

### Components (use these — do not invent new ones)

`cd-alert`, `cd-article`, `cd-banner`, `cd-block-title`, `cd-bullet-list`,
`cd-button` (variants: default, `--outline`, `--small`, `--danger`, `--export`, `--light`),
`cd-byline`, `cd-caption`, `cd-card`, `cd-date`, `cd-disclosure` (accordion),
`cd-dropdown`, `cd-event`, `cd-facets`, `cd-figure-list` (key stats), `cd-filter`,
`cd-flow` (vertical rhythm utility), `cd-form`, `cd-grid`, `cd-hero`,
`cd-image-grid`, `cd-link-list`, `cd-menu`, `cd-page-title`, `cd-pagination`,
`cd-read-more`, `cd-search`, `cd-search--inline`, `cd-social-links`,
`cd-styled-list`, `cd-table`, `cd-tabs`, `cd-tag`, `cd-teaser`,
`cd-title-list`, `cd-toc`, `cd-user-menu`.

Full HTML snippets for each are in `references/OCHA_DESIGN_SYSTEM_RULES.md`.
When in doubt, open the component's page on the live reference site and copy
the HTML markup exactly.

### Layout

```
Max body width:    1400px   --cd-max-body-width
Max layout width:  1220px   --cd-max-width
Max content width: 820px    --cd-max-content-width

Mobile padding:    12px     --cd-container-padding
Tablet padding:    24px     --cd-container-padding-tablet
Desktop padding:   40px     --cd-container-padding-xlarge
```

### Breakpoints (mobile-first)
```
Small:  576px    --cd-bp--sm
Medium: 768px    --cd-bp--md
Large:  1024px   --cd-bp--lg
XL:     1200px   --cd-bp--xl
XXL:    1400px   --cd-bp--xxl
```

### Accessibility (mandatory)
- WCAG 2.1 AA minimum for every component.
- Use `--brand-*--text` variants for text on white.
- Every interactive element must be keyboard-navigable via Tab.
- Focus: `outline: 3px solid var(--brand-primary--light)`.
- Semantic HTML: `<button>` not `<div onclick>`, `<nav>` not `<div class="nav">`.
- Images need `alt`. Decorative images use `alt=""`.
- SVG icons: `aria-hidden="true" focusable="false"`.
- Support RTL: use `margin-inline-start` / `padding-inline-end` instead of left/right.

---

## 5. Hard rules — what NOT to do

- Do not use `#009EDB` for body text on white — fails WCAG AA. Use `#0077B8`.
- Do not hardcode hex values in HTML/CSS for OCHA products — use `--brand-*` tokens.
- Do not invent new `cd-*` component class names — reuse existing ones.
- Do not use Arial Narrow, Avenir, Minion Pro, or Crimson Text.
- Do not place the logo on busy backgrounds, below minimum size, or with office names attached.
- Do not add accent colours beyond the defined palette. Most products need only blue + grey + black.
- Do not use drop shadows, 3D, or decorative effects on OCHA branded products.

### 5b. Avoid the tells of AI-made design

AI tools produce a recognisable look. Keep it out of OCHA products. These are **defaults**: a
designer can break one on purpose, but only with a BDU designer’s sign-off, never by default.

**Any design** (screens, slides, reports, infographics, documents, social posts, video):
- **Contrast, not one hue everywhere.** Mostly neutrals, OCHA blue for structure, one accent
  used sparingly, all from the palette in section 1. Don’t stack tints of one hue (a pale-blue
  icon in a blue box in a blue card). Let background tones separate elements instead of borders.
- **No decorative icon tiles.** No icon or emoji in a small coloured rounded square just to
  decorate a card or slide. Icons earn their place on actions: Font Awesome on buttons and
  controls, Humanitarian Icons where they carry meaning. Informational elements often need no
  icon at all: drop it.
- **No emoji as design elements** (bullets, section markers, card art).
- **No coloured stripes on boxes.** Never a coloured line along any side of a rounded box (left,
  right, top or bottom), however it’s made: border, inset shadow or extra element. Set boxes apart
  with their background, a label or space.
- **No gradient text.**
- **Clear visual hierarchy.** The eye knows where to look first, second and third from size,
  weight and colour; secondary text is quieter than what it supports.
- **Avoid orphans.** Try not to leave one word alone on the last line of a heading, card line,
  caption, lower third or paragraph. Fix it with the box width or a line break, never by changing
  the copy. On screens: `text-wrap: balance` for headings and short text, `text-wrap: pretty` for
  paragraphs, then check a real screenshot at phone width. Not an absolute: long text, narrow
  columns or tight layouts can make it unavoidable. If in doubt, ask.

**Screens only** (websites, apps, dashboards, HTML pages):
- **No frosted glass** — no blurred see-through panels over gradients with thin light borders,
  on cards, badges or buttons. It also hurts readability.
- **No gradient buttons, no shadows** (as above), and none behind a button. A solid button with
  no extra border or shadow is enough.
- **No cards inside cards.** One level of container; quieten secondary text instead of boxing it.
- **No serif display face by habit**, in a hero or in a component. Roboto for UI and headings
  (section 2).
- **No floating chat or assistant button** pinned to a bottom corner.
- **Motion only with a purpose.** A hover that moves two things in different directions (card
  up, image zooms) reads as random. Slow, staggered entrance animations tire people, and an
  entrance that never plays when you scroll past it is a bug. See `ocha-bdu-web-motion`.

Source: Yuwen Lu, “Signs of vibe coded UI” (April 2026).

### 5c. Finding the direction

- **Challenge the brief when it is unclear.** Before designing, ask what the product is for, what
  its one message or goal is, who will read it and where (print, web, phone). One short round of
  questions, not a gate on quick jobs.
- **BDU designers may bring references or their own sketches** to set the direction. Use them as
  the starting point, and ask for them when a job’s direction is open.

### 5d. Before you deliver a design

- **See it first.** Never deliver a design you haven’t looked at as a real image. Measurements don’t
  count. If you can’t render it, say so plainly and ask the person to check it.
- **Check every version.** A template repeats text and shapes, but each photo is different. Look at
  each one separately.
- **One thing stands out.** Decide what the reader must take away and make only that the strongest
  element. If everything is bold, nothing stands out. Use bold for one level in a block and regular for
  the rest.
- **Nothing sits on a face.** Banners, labels and logos never cover a person’s face or head, or touch
  it. Zoom or move the photo in its frame until they clear it.
- **No fades over photos.** Don’t lay a white or dark fade over a photo to make room for text. Put a
  clean photo beside a plain panel.
- **Keep what the piece must do, cut the rest.** Ask how it will be sent. An image can’t be clicked, so
  no “click here”, links or instructions. Details go in the message that carries it.
- **Check the text against the supplied copy.** Flag anything added, removed or changed.
- **Reviewers see a clean design.** Editing instructions go in the speaker notes or the handover, not on
  the design. A missing logo is a plain box with its name.
- **Start from an OCHA template when one exists.** Don’t build the layout from scratch.

### 5e. How people read and use what we make

**Any design**
- **People remember 3 to 5 things.** Keep a piece to that. If there’s more, group it under a few labels.
- **The first and last things stick.** Put what matters at the start or the end, not in the middle.
- **Close together means related.** Leave clearly more space between groups than inside them.
- **Same look means same job.** Give things that do the same job the same style, every time.
- **People skip what looks like decoration or an ad.** Don’t style key information that way.
- **People trust what looks cared for.** Polish makes a design seem easier to use and more credible.

**Apps, tools and forms**
- **Fewer choices, faster decisions.** One main action per screen, with a sensible default.
- **People expect it to work like everything else they use.** Keep the standard patterns.
- **People don’t read instructions.** Explain things at the moment they’re needed.
- **Respond at once.** Show something within half a second, even if the result takes longer.
- **Tap targets at least 44px.** Anything people tap or click: buttons, icons, links in lists. A small
  icon gets a 44px hit area around it.
- **Show progress, and end well.** People remember the finish, so give a clear done message and a kind error.
- **Accept messy input.** The form should cope with extra spaces and different formats, not the user.

---

## 6. Setting up a new OCHA web project

For any new HTML/CSS/JS product:

1. Copy `references/OCHA_DESIGN_SYSTEM_RULES.md` into the project as `CLAUDE.md`
   (or `.github/copilot-instructions.md` for Copilot users). This bakes the
   design rules into AI tool context.
2. Use `cd-*` components and CSS custom properties from day one.
3. Link to the live reference for anything not covered:
   https://un-ocha.github.io/ocha-common-design-system-BDU/

---

## Saving and naming files

Where files go, how they are named, which export format to use, draft versions and the
end-of-job clean-up all follow **`ocha-bdu-files-and-folders`**.

## Contacts

- **Team:** OCHA Brand and Design Unit (BDU) — **ochavisual@un.org**
- **Focal point:** Javier Cueto — **cuetoj@un.org**

<!-- bdu-suggest-change:start -->
**Suggesting a change to this skill.** If the person corrects you or states a rule that would apply to other jobs too, or you find this skill is wrong or missing something, say so once, at the end of your reply. Don’t do this for changes that only concern the current job, and don’t edit the skill yourself, because the next update would overwrite it. Leave out anything confidential from the job. Say:

> This could be worth adding to the OCHA BDU skills. If you agree, copy this message and send it to Javi:
> **Skill:** ocha-bdu-visual-identity
> **Proposed rule:** [the rule, in one or two sentences]
> **Why:** [what happened, with one example]
<!-- bdu-suggest-change:end -->
