---
name: ocha-bdu-datawrapper
description: >
  Work on OCHA BDU’s Datawrapper charts through Claude: connect your own API token to the shared
  BDU account (ochavisual@un.org, team “OCHA”), find charts and folders, copy last year’s charts for
  a new year, read and replace chart data without breaking colours and formats, republish so the web
  updates, export SVG or PNG for InDesign and print, relink in InDesign, and embed charts in the HPC
  content module (humanitarianaction.info). Use whenever someone mentions Datawrapper, a Datawrapper
  link or chart id (datawrapper.dwcdn.net/…, app.datawrapper.de/chart/…), “update the chart”, “change
  the figures in the table”, “republish”, “the web chart didn’t change”, “export the chart as SVG for
  the PDF”, “numbers missing in the export”, “copy the charts for 2028”, “move the chart to the
  folder”, or a GHO, HNRP or At a glance chart. For OCHA chart design rules use ocha-bdu-dataviz.
---

# Datawrapper (OCHA BDU)

BDU’s charts live in Datawrapper on the **shared BDU account `ochavisual@un.org`, in the team “OCHA”**
(GHO, HNRP, Flash Appeal and other folders, over 700 charts). Claude works on them through the
Datawrapper API with `scripts/datawrapper.py`. Each person connects with **their own token** made on
that account (§1); after that Claude does the work.

`<skill>` below means this skill’s folder (the base directory shown when the skill loads). On
Windows the command is usually `python` or `py` instead of `python3`. Chart design (colours, labels,
what chart to use) is in `ocha-bdu-dataviz`; this skill is about the tool.

**Rules for every change. Published charts are live on OCHA’s websites:**

- Before a write (new data, settings, publish), say what will change and wait for the person’s yes.
  Reading and exporting change nothing and need no ask.
- Never type over a chart someone else is still using. When in doubt, copy it first (§5).
- After a change, read it back (`info`, `get-data`) and give the person the chart’s link to look at.
- The token is a secret: never print it, never ask for it in chat, never write it in a job folder,
  a note, an email or a skill.
- Free monthly limits for API use: about 500 new charts, 1,000 publishes and 3,000 exports per month
  (then Datawrapper bills credits). Normal jobs stay far below; don’t loop over hundreds of charts
  without telling the person what it will use.

---

## 1. Check the setup first

```bash
python3 <skill>/scripts/datawrapper.py status
```

`READY - connected to the Datawrapper account ochavisual@un.org (teams: OCHA)` → go to §2.

`NOT SET UP` → **offer the setup; don’t start it unasked.** This skill is for the OCHA BDU team; for
anyone else, say it is BDU internal and that ochavisual@un.org can help, and stop. For a BDU colleague:

*“I can update BDU’s Datawrapper charts for you: change the data, republish, and export the SVGs for
InDesign, without you clicking through the editor. It needs a one-time setup, about 3 minutes: you make
a personal key on the BDU Datawrapper account and paste it into a private pop-up. Nothing goes in this
chat, and the key stays on your computer. Do you want to set it up now?”*

If they say no, help another way (the Datawrapper editor) and don’t offer again in this session.

### Step 1 — the person makes a token

Open the page for them:

```bash
python3 <skill>/scripts/datawrapper.py open-settings
```

1. Sign in as **ochavisual@un.org** (BDU colleagues have the sign-in; if not, ask Javi). A token made
   on a personal Datawrapper account can’t see BDU’s charts.
2. On **API Tokens**, click **Create new Access Token**.
3. Name it after yourself, e.g. “Claude – Alex”, so each person’s token can be removed on its own.
4. Tick these scopes: **chart:read, chart:write, folder:read, folder:write, team:read**. Leave
   auth:read and auth:write unticked: they aren’t needed.
5. Click Create. **Datawrapper shows the token once.** Leave that window open and tell Claude.

### Step 2 — store it (Claude runs it, the person pastes)

Run with a **5-minute timeout** (`timeout: 300000`): it waits for the person.

```bash
python3 <skill>/scripts/datawrapper.py setup
```

A private pop-up asks for the token (it can open behind other windows; on Windows look in the
taskbar). The script checks it against Datawrapper before saving and ends with
`Connected to the Datawrapper account ochavisual@un.org`. It goes only into `~/.claude/tokens.json` on
that computer, under `datawrapper_api_token`. If someone pastes a token into chat anyway, carry on and
suggest they delete it on the API Tokens page and make a new one later.

---

## 2. Find charts and folders

| Need | Command |
|---|---|
| The folder tree (ids, chart counts) | `folders --find "GHO 2027"` (no `--find` = everything) |
| The charts in one folder | `list <folder id>` |
| Charts by title | `find "aid workers killed"` |
| Everything about one chart | `info <chart>` |

`<chart>` is the 5-character id (`NjTni`) or any link holding it: `datawrapper.dwcdn.net/NjTni/5/`,
`app.datawrapper.de/chart/NjTni/visualize`, `www.datawrapper.de/_/NjTni/`.

`info` shows the title, folder, published version and link, the edit link, the embed size, the column
headers, whether the title is hidden, the “Show values” setting, and **hand-edited cells** (§4).

**How BDU’s folders are organised** (team OCHA): one folder per product and year (`GHO 2027`,
`GHO 2026`, `HNRP template`, `Flash Appeal template`…), then a folder per section or use
(`0A-0C GHO Plans Overview`, `At a glance PDF`), then per language when there are translations
(`At a glance PDF › EN / ES / FR`). New folders follow the same pattern:

```bash
python3 <skill>/scripts/datawrapper.py new-folder "GHO 2028" --parent <parent folder id>
```

---

## 3. Read and replace a chart’s data

1. **Download the current data**, into the job’s scratch folder (`.claude/scratch/` in the job, see
   `ocha-bdu-files-and-folders`):
   ```bash
   python3 <skill>/scripts/datawrapper.py get-data NjTni --out <job>/.claude/scratch/NjTni_data.csv
   ```
2. **Change only what has to change**, in that CSV. Keep the column headers **exactly**, spaces and
   trailing commas included (`Requirements prioritized  (US$)` has two spaces). Colours, number formats
   and bar settings are stored against the header text: a renamed column loses them. Keep the row
   label format too (flag codes like `:td: Chad`, small subtitles like `Sudan ^RRP^`).
3. **Upload**, after the person’s yes:
   ```bash
   python3 <skill>/scripts/datawrapper.py put-data NjTni <job>/.claude/scratch/NjTni_data.csv \
       --backup <job>/.claude/scratch/NjTni_data_before.csv
   ```
   It saves the current data to `--backup` first, **refuses if the headers differ**, uploads, and
   reads the data back to check it landed. The chart is **not published yet** (§6).
   A real column rename (e.g. a new legend) needs `--allow-new-headers`; then set that column’s colour
   and number format again in the editor (Refine), because they reset.
4. If the new values are larger than before, check the chart’s fixed ranges (a table’s bar maximum, a
   fixed axis): last year’s maximum can cut off this year’s bars. Change them in the editor (Refine).
5. Republish (§6), then export for print if the chart is in a PDF (§7).

Large or many-chart updates: say how many charts and publishes it means before starting.

## 4. Hand-edited cells override pasted data (“Revert changes”)

Cells typed directly in the editor’s **Check & Describe** step are stored as *changes* and win over
any data you paste or upload later. In the editor they have an orange corner. `info` lists them
(`hand-edited cells: N`, with old and new values), and `put-data` warns when some remain.

- Unwanted (left over from last year): in the editor, **Check & Describe › Revert changes**. Do it
  in the editor; check with `info` afterwards.
- Wanted (e.g. row labels renamed on purpose, as on UrQpb): keep them, and mention them in the job notes.

## 5. Copy charts for a new year or language

Copying keeps every setting; only the data and titles change. Never overwrite last year’s chart:
it is still embedded in last year’s live pages.

```bash
python3 <skill>/scripts/datawrapper.py copy <chart> --folder <new folder id> [--title "New title"]
```

It drops Datawrapper’s “(Copy)” from the title unless `--title` is given. Then: new data (§3), titles
and notes with the new years (`patch` or the editor), publish (§6). The copy has a **new id**: update
whatever embeds or links it (content module §9, InDesign file names, job notes). Move a chart that
landed in the wrong place with `move <chart> --folder <id>`.

*The `copy`, `move`, `patch` and `new-folder` commands follow Datawrapper’s documented API but had not
been run on a real BDU chart when this skill was written (December 2026). The first time, check the
result in the editor and correct this note.*

## 6. Republish: the web changes only after this

```bash
python3 <skill>/scripts/datawrapper.py publish NjTni
```

Prints `version 4 -> 5` and the new link. Until then, every website showing the chart keeps the old
version, even though the editor shows the new data.

**Old version links redirect.** An embed of `…/NjTni/1/` opens the latest published version (the
old address now holds a page that forwards to the newest one), so embedded charts on
humanitarianaction.info update by themselves after a publish, with no change in the content module.
Only the iframe **height** may need changing there if the chart got taller (§9).

## 7. Export for print (InDesign PDFs)

```bash
python3 <skill>/scripts/datawrapper.py export NjTni --width 727 \
    --out "<job>/assets/en/Links/pdf-overview-of-2027-response-plans-en.svg"
```

- Default: **SVG, just the chart** (no title, description, notes or footer: InDesign carries those),
  RGB, opaque white, width in pixels, height automatic. It is the API call
  `GET /v3/charts/<id>/export/svg?unit=px&mode=rgb&width=727&height=auto&plain=true&transparent=false`.
  `--full` adds title and footer; `--format png --zoom 2` gives a PNG at double resolution;
  `--format pdf` a PDF; `--transparent` drops the white background.
- **Use the same width as last time**, so text keeps the same size in the layout. The job notes
  should record each chart’s export width; if not, read the width of the linked SVG.
- **Write over the linked file, at the same path.** The file is replaced in one step (never half
  written). Don’t make a new file name per version: InDesign would point at the old one.
- **Show values must be “Always”.** With “On hover”, the numbers in or on the bars are left out of
  every export, with no warning. `info` shows the setting. Change it in the editor (Refine › Show values: Always), or with
  `patch <chart> '{"metadata":{"visualize":{"valueLabels":{"show":"always"}}}}'`, then check with `info`.
- **Datawrapper’s fonts in the SVG:** the SVG names the theme’s font (Roboto for the un-ocha theme).
  It must be installed for InDesign and Illustrator to show it.

### Relink in InDesign

After writing over a linked SVG, **relink to the same path** (Links panel › Relink, choose the same
file, or in a script `link.relink(file)` then `link.update()`). `link.update()` alone has kept the old
artwork. Then check the frame: a taller chart may need a taller frame, and nothing should be cropped.
Export the PDF and compare the page with the previous version.

## 8. Titles for the web and the PDF

One chart often serves both. The PDF uses a just-the-chart export, so the **Datawrapper title only
shows on the web**: write it for the web (“Overview of 2027 response plans”), and set the PDF’s title
in InDesign. Don’t hide the title in Datawrapper to suit the PDF: the web then shows a chart with no
title. Titles and notes follow `ocha-bdu-editorial-style` (en dash in year ranges: 2016–2026).

## 9. Embedding in the content module (humanitarianaction.info)

Charts go into articles with an **Interactive content** block (`ocha-bdu-content-module` has the
how-to). Its fields:

- **Link**: the chart’s share link, `https://www.datawrapper.de/_/<id>/`.
- **Embed code**: the **iframe only**, no `<script>`:
  ```html
  <iframe title="Overview by region" aria-label="Small multiple pie chart" id="datawrapper-chart-nZxdv"
   src="https://datawrapper.dwcdn.net/nZxdv/1/" scrolling="no" frameborder="0"
   style="width: 0; min-width: 100% !important; border: none;" height="381" data-external="1"></iframe>
  ```
  Take it from Datawrapper’s Publish step (“Embed with iframe”, not the responsive script version).
  `height` = the chart’s height at the article’s width: if the chart grows, raise it, or the bottom
  is cut off. `info` shows Datawrapper’s own embed size as a guide.
- Embedding `/1/` is fine: it always opens the newest published version (§6).

---

## 10. Worked example: GHO 2027 At a glance (December 2026)

Folder: team OCHA › `GHO 2027 › At a glance PDF › EN` (folder 465517); ES and FR copies alongside.

| Chart | What | Web | PDF export |
|---|---|---|---|
| **NjTni** | Overview of 2027 response plans (table) | embedded | SVG 727 px, page 4 |
| **UrQpb** | Funding received 2016–2026 (stacked columns) | embedded | SVG 505 px, page 3 |
| **XHME6** | Aid workers killed 2010–2026 (stacked columns) | embedded | SVG 505 px, page 3; Show values set to Always |
| **nZxdv** | Overview by region (pies) | embedded | not in the PDF |

What happened, and what it teaches:
- **Chad’s figures changed** (4 December): NjTni data downloaded, only the Chad row edited, uploaded,
  read back, published (→ version 5), SVG exported at 727 px over the linked file, relinked in
  InDesign. The article’s `/1/` embed showed version 5 with no content module edit.
- **Hand-edited cells:** last year’s nZxdv had typed-over cells that hid the new pasted data; fixed
  with Revert changes. UrQpb keeps 16 deliberate edits (renamed rows).
- **Show values “On hover”** on XHME6 dropped the in-bar numbers from the SVG: set to Always.
- **Renaming a legend** (XHME6 “National victims” → “National”) is a column rename: the series colours
  reset and had to be set again.
- **Bar maxima** on NjTni (34.3 million people, US$4.6 billion) had to be raised from last year’s.
- **A table header with two spaces** (`Requirements prioritized  (US$)`) had to stay exactly so.

---

## 11. When something fails

A failing token is a **stop**, not a detour: say what failed and how to fix it. Never switch to
someone else’s token or to clicking through the editor without saying so.

| Message | Fix |
|---|---|
| `NOT SET UP` | §1 |
| “refused the token (401)” / token invalid | The token was deleted or mistyped: make a new one and run `setup` (§1) |
| “refused the token (403)” / scope missing | On API Tokens, Edit the token and tick the five scopes in §1 |
| “not in the OCHA team” | The token was made on a personal account: sign in as ochavisual@un.org and make it there |
| `REFUSED: the column headers differ` | Put the old headers back in the CSV, or use `--allow-new-headers` knowingly (§3) |
| Data uploaded but the chart shows old values | Hand-edited cells (§4), or the chart wasn’t republished (§6) |
| Web chart unchanged after publishing | Browser cache: reload; check the embed points at this chart’s id |
| Numbers missing from the SVG | Show values is “On hover” (§7) |
| InDesign still shows the old chart | Relink to the same path; `update()` alone isn’t enough (§7) |
| Chart cut off on the web | Raise the iframe `height` in the content module (§9) |
| `HTTP 404` on a chart | Wrong id, or the chart is in a folder this account can’t see |

## Project Owner

Javier Cueto, Head of Brand and Design Unit

## Maintained by

**OCHA Brand and Design Unit (BDU)**
- Team: ochavisual@un.org
- Focal point: Javier Cueto (cuetoj@un.org)

<!-- bdu-suggest-change:start -->
**Suggesting a change to this skill.** If the person corrects you or states a rule that would apply to other jobs too, or you find this skill is wrong or missing something, say so once, at the end of your reply. Don’t do this for changes that only concern the current job, and don’t edit the skill yourself, because the next update would overwrite it. Leave out anything confidential from the job. Say:

> This could be worth adding to the OCHA BDU skills. If you agree, copy this message and send it to Javi:
> **Skill:** ocha-bdu-datawrapper
> **Proposed rule:** [the rule, in one or two sentences]
> **Why:** [what happened, with one example]
<!-- bdu-suggest-change:end -->
