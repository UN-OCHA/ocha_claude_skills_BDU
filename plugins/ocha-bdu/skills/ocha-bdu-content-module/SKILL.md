---
name: ocha-bdu-content-module
description: >
  Edit OCHA’s HPC content module (content.hpc.tools, “Content Module”), the Drupal site behind
  humanitarianaction.info, through Claude in the person’s own signed-in Chrome: find a document or
  article, change text and top figures, replace an image or map (media), swap or resize Datawrapper
  embeds, change the hero image, captions, credits and alt text, save revisions and publish, and check
  the public page, including embargoed ones. Covers getting an account (role and content space).
  Use whenever someone mentions the content module, content.hpc.tools, CM, NCMS, humanitarianaction.info,
  an HPC or GHO article, “update the web article”, “replace the map on the web”, “change the top
  figures online”, “the web page still shows the old image”, “publish the article”, “embargo”, a node
  or media number, or a GHO, HNRP or Flash Appeal web page. For the Datawrapper side use
  ocha-bdu-datawrapper.
---

# HPC content module (content.hpc.tools)

The **content module** is the Drupal back office where OCHA’s planning documents are written for the
web: the Global Humanitarian Overview (GHO), country Humanitarian Needs and Response Plans (HNRP),
Flash Appeals, regional plans and their updates. What is published there appears on
**humanitarianaction.info** (the public site). It belongs to the HPC tools team, not to BDU; BDU edits
content in it for its jobs.

**There is no API.** Every address, `/jsonapi` and `/graphql` included, sends you to the sign-in page
(`/ncms/login`). So Claude works **in the person’s own Chrome, signed in as them** (Claude in Chrome).
That is the standing reason to use Chrome here: don’t look for an API again, and don’t ask before
reading. Load the Chrome tools in one go (`chrome-browser` skill) and open a **new tab** for the work.

**Rules for every change. Published articles are live:**

- Reading and opening edit forms is free. Before any **Save, Publish, Remove or Delete**, say exactly
  what will change and wait for the person’s yes.
- Check who else is editing: the form shows **Last saved** and **Author** (top right). If someone
  saved since you last looked, read their change first (Versions, §8) and don’t undo it.
- Every save needs a **revision log message**: one plain line saying what changed and why.
- After a change, check the result (§9) and give the person the link.
- Close Claude’s tab when done. Leave nothing half edited: an open edit form with unsaved changes is
  lost when the tab closes.

---

## 1. Getting an account

Accounts are created by the **HPC tools team** (BDU cannot create them; even BDU’s accounts can’t open
the user list). Ask through the team that owns the document you work on (for the GHO, SPPB) or the
HPC tools support channel. Ask for:

1. **An account** on content.hpc.tools, with your UN email.
2. **A role that can edit and publish** articles and media (an editor role; publishing may be a separate
   permission: ask for it if you will publish).
3. **The content spaces** you need. A content space is the area a team works in: **Global** (the GHO,
   and BDU’s usual one), one per country office (“Chad CO”, “Sudan CO”…), “HNO/HRP/FA/RRP/Other plans
   pages”, “GHO Monthly update” and others. You only see and edit the spaces you’re given.

Then sign in at https://content.hpc.tools in Chrome. The person signs in themselves; Claude never
types a password.

## 2. How content is organised

- **Content space** (top left of every list, “Content space: Global”): picks whose content you see.
- **Document**: one publication, e.g. *Global Humanitarian Overview 2027* (node 4565). Its
  **Document structure** holds **chapters**, and each chapter lists its **articles** in order.
  Tabs: Document (title, short title, structure), Image (main document image, caption, image location),
  Properties (document type, year, month, country, theme tags, summary).
- **Article**: one web page in a document, e.g. *At a glance* (node 4566). Built from **paragraphs**
  (blocks, §4).
- **Media**: images, maps and infographics, stored once and used by articles, e.g. media 5086 (the
  At a glance map) and 5087 (the cover photo used as hero image).
- **Stories**: separate story pages that articles can embed.
- Every item has a number: `/node/<n>` for documents and articles, `/media/<n>` for media.
  Edit form: `/node/<n>/edit`, `/media/<n>/edit`. History: `/node/<n>/revisions`.

## 3. Finding a document or article

`https://content.hpc.tools/admin/content` → tabs **Articles, Documents, Stories, Media, Trash**.

1. Set **Content space** (e.g. Global).
2. Filter by **Title**, **Tags**, **Document** (e.g. “Global Humanitarian Overview 2027”) or **Status**,
   then **Filter**.
3. The list shows the latest version, the latest *published* version, status and last change. A
   higher “Latest version” than “Latest published” means someone saved a draft that isn’t live.
4. **Edit** opens the form; the arrow next to it has more actions.

Or open the document (`/node/<n>/edit`), where the structure lists every article in reading order.
Write the node and media numbers in the job notes: next time you go straight there.

## 4. The article form

Tabs on the left, status panel on the right.

**Content tab**
- **Title**, **Short title** (max 45 characters, used in menus), **Summary** (plain text, shown when the
  article appears as a related article).
- **Paragraphs**: the article body, as a list of blocks. Each block has a bar with its type, ↑ ↓ to
  reorder, ✎ edit, copy and 🗑 delete. The **+** between blocks adds one. Block types:

| Group | Blocks |
|---|---|
| Content | Heading, Text, Top figures, Top figures (small) |
| Media | Image with text, Infographic, Photo Gallery |
| Widgets | Interactive content, Interactive content (multiple columns) |
| Embedded | Story, Sub-article |
| Lists | Achievement list, Article list, Facts and figures |
| Misc | Download button, Further reading, Separator |

- **Top figures**: up to 4 figures per block, each with Label, Value, Emphasis and Footnote; a Source
  (URL and name).
- **Text**: rich text. Footnotes go in the Footnotes box, one per line, and are referenced as `[1]` in
  the text.
- **Infographic**: one media item (an image), a caption, and “Display at full width?”.
- **Interactive content**: Title, Link, **Embed code** (an iframe only: Datawrapper, Power BI or ArcGIS;
  no `<script>`), Fallback image with “Show interactive content” (off = show the image instead),
  Source (URL, name), “Display at full width?”.
- Every block also has **Visible** (hide without deleting) and **Promoted** (lets other sites feature it).

**Hero image tab**: the image at the top of the page (a media item), its **Image location**
(“Cabo Delgado, Mozambique”) and **Caption**. The photo credit is not here: it is on the media item (§6).

**Properties tab**: Document type, Year, Month, Country, Theme (tags), Author, and the article’s **PDF**
(one PDF, 100 MB max).

**Right panel**: version and status (“#14 Published”), Last saved, Author, “Create new revision”
(always on), **Revision log message**, Authoring information (date).

**Editing a block:** ✎ opens a dialog. Its **Save** only keeps the change in the form: nothing is saved
until the article itself is saved or published (§8). **Cancel** discards the block edit.

## 5. Editing text and figures

1. Open `/node/<n>/edit`, find the block, ✎.
2. Change only the text or number asked for. Figures follow `ocha-bdu-editorial-style` and must match
   the PDF and the source exactly (same rounding).
3. Save the dialog, write the revision log message, publish (§8).

## 6. Images and media (maps, infographics, photos)

**Replace the file inside the existing media item** when an image changes (a new map, a corrected
photo): every article using it shows the new file, with no article edit. Make a new media item only
for a different picture.

Media edit form (`/media/<n>/edit`): **Name**, **Image** (the file, with **Alternative text**), and for
photos (*Image* media) **Credits** (“OCHA/Jane Doe”). *Infographic* media (maps, charts as pictures)
have no credit field. Right panel: Create new revision, Revision log message.

**Replacing the file, step by step** (learned the hard way, GHO 2027):
1. **Copy the current alternative text first.** Remove clears it.
2. Click **Remove** next to the file.
3. Upload the new file (Claude in Chrome: the file upload tool, with the file’s full path).
4. **Type the alternative text again**, updated if the picture changed (what the map or photo shows, in
   one or two sentences; not “image of”).
5. Set **Name** to the new file’s name. The module adds `_1`, `_2`… to file names already used; that is
   normal.
6. Write a revision log message.
7. Click the **top blue Save** button (next to the title). **The Save at the bottom of the form has
   silently done nothing before**, leaving only an unused upload behind.
8. Reopen the media item and check the file name, alt text and credit stuck (§9).

**Web images:** PNG for maps and infographics (white background, about 2,400 px wide, e.g. an
Illustrator artboard exported at 200%), JPEG for photos. `ocha-bdu-files-and-folders` has the
export rules and where the file goes in the job (`export/web/`).

## 7. Hero image, captions, credits, alt text

- **Hero image** (article, Hero image tab): choose or upload the media item; set **Image location** and
  **Caption** as in the print version.
- **Credit**: on the media item, **Credits** field, as “Organization/Photographer” (“OCHA/Irène
  Ndilnodji”). Same credit as in the PDF.
- **Alt text**: on the media item. For a photo, what it shows (the caption text often works, if it
  describes the picture); for a map, its subject and main message. Keep it in step with the image:
  when the map changes, the alt text usually does too.

## 8. Revisions and publishing

Buttons (top bar, repeated at the bottom of the form; prefer the top ones):

- **Save as draft**: saves a new version that is **not** live. The live page keeps the last published one.
- **Publish as revision**: saves and publishes a new version.
- **Publish as correction**: saves and publishes, for fixing a mistake in the version already live.
  How the public site shows the difference wasn’t confirmed when this was written (December 2026):
  BDU’s GHO 2027 updates were published as revisions; use that unless the document’s owners say otherwise.
- **Preview**: shows the article as it will look (in the module, interactive blocks show on a dark
  background; the public site is white).

**Versions** tab (`/node/<n>/revisions`): every version with number, author, date, status (Published,
Archived) and log message. Actions per version: **Publish**, **Unpublish**, **Revert** (makes an
old version the current one), and **Compare selected versions** (pick two with the radio buttons).
Revert and Unpublish change the live page: ask first, like any publish.

## 9. Checking the result and the public page

- **In the module:** reopen the edit form, or Preview. To check images and embeds, read the article’s
  HTML for the image file name and the Datawrapper ids and versions it loads.
- **On humanitarianaction.info:** `https://humanitarianaction.info/document/<document>/article/<article>`
  (e.g. `/document/global-humanitarian-overview-2026/article/glance-17`).
- **Embargo:** before a launch the public document is **password protected** on humanitarianaction.info:
  “This page is currently embargoed. Please enter the password to access this content.” The embargo
  is not a setting in the article form. The password comes from the document’s owners (for the GHO,
  SPPB). Without it, check in the module (Preview) instead. After launch, check the public page and
  reload with the cache emptied.
- Datawrapper charts: after a republish in Datawrapper, the embedded chart updates by itself (its
  `/1/` link redirects to the newest version); nothing changes in the module.

## 10. Datawrapper embeds

To swap a chart (e.g. last year’s for this year’s), edit the **Interactive content** block:
**Title** (block title), **Link** = `https://www.datawrapper.de/_/<id>/`, **Embed code** = the iframe
from Datawrapper’s Publish step (“Embed with iframe”, no script), with the chart’s id in `src`,
`id="datawrapper-chart-<id>"`, and a `height` that fits the chart (raise it if the chart is cut off).
Full detail, and the ready-made iframe: `ocha-bdu-datawrapper` §9.

## 11. Pitfalls (all seen on real jobs)

- **Bottom Save on media did nothing**: use the top blue Save (§6).
- **Remove clears the alt text**: copy it first (§6).
- **A block dialog’s Save isn’t a save**: the article must still be published or saved as draft (§4).
- **Two people editing**: a colleague saved a version between two of BDU’s edits on the GHO; check
  Last saved and Versions before you start (§8).
- **Preview colours**: dark backgrounds behind charts appear only in the module (§8).
- **Uploads pile up**: each failed save can leave an unused file (`_1`, `_2`…). Harmless; don’t chase them.
- **For Claude:** when reading the page with JavaScript, strip addresses from what you return
  (the Chrome tool blocks output that contains query strings), and never click Save, Publish,
  Remove or Delete without the person’s yes.

## 12. Worked example: GHO 2027 At a glance (December 2026)

Space Global › document *Global Humanitarian Overview 2027* (4565) › article *At a glance* (4566).
Blocks: two Top figures (5 key figures), Interactive content (Datawrapper nZxdv, regional pies), Text
(heading), Infographic (map, media 5086), Interactive content (2 columns: UrQpb funding, XHME6 aid
workers), Interactive content (NjTni response plans table), sub-article (country plans dashboard).
Hero image: media 5087 (cover photo, with credit and caption).

- **Map updated** several times as figures changed: PNG of the map’s artboard 2 at 200% → media 5086,
  Remove, upload, alt text retyped, name set, log message, top Save. The article updated without an edit.
- **Top figures** changed (e.g. 147 → 148 million people targeted), published as a new revision with a
  log message naming the source.
- **Charts** swapped from last year’s to the 2027 ones by editing the embed code, then left alone:
  later data changes were published in Datawrapper only.
- The public page stayed under embargo until launch (7 December 2026); checks were done in the module.

---

## 13. When something fails

| Problem | Fix |
|---|---|
| Sent to `/ncms/login` | The person signs in again in Chrome (Claude never types the password) |
| “Access denied” on a page or content space | The account lacks that role or space: ask the HPC tools team (§1) |
| Saved, but the change isn’t there | Media: use the top Save (§6). Article: the block dialog was saved but the article wasn’t (§4) |
| Alt text empty after replacing an image | Remove cleared it: type it again and save (§6) |
| Public page asks for a password | Embargo (§9): check in the module, or ask the owners for the password |
| Public page still old | Not published (only a draft), or browser cache: check Versions, reload |
| Chart cut off or not updated on the page | Embed height (§10); for data, republish in Datawrapper |
| Claude in Chrome not connected | Follow the `chrome-browser` skill; don’t switch to another browser without asking |

## Project Owner

Javier Cueto, Head of Brand and Design Unit

## Maintained by

**OCHA Brand and Design Unit (BDU)**
- Team: ochavisual@un.org
- Focal point: Javier Cueto (cuetoj@un.org)

<!-- bdu-suggest-change:start -->
**Suggesting a change to this skill.** If the person corrects you or states a rule that would apply to other jobs too, or you find this skill is wrong or missing something, say so once, at the end of your reply. Don’t do this for changes that only concern the current job, and don’t edit the skill yourself, because the next update would overwrite it. Leave out anything confidential from the job. Say:

> This could be worth adding to the OCHA BDU skills. If you agree, copy this message and send it to Javi:
> **Skill:** ocha-bdu-content-module
> **Proposed rule:** [the rule, in one or two sentences]
> **Why:** [what happened, with one example]
<!-- bdu-suggest-change:end -->
