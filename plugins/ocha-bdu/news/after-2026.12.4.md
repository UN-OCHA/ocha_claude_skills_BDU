[OCHA BDU skills - update from Javi, since this computer last checked]

Source: the OCHA BDU plugin (github.com/UN-OCHA/ocha_claude_skills_BDU), maintained by Javi (Javier Cueto) and the OCHA Brand and Design Unit (ochavisual@un.org). Javi updated its skills. This note appears once per update.

What to do, once in this session:
- At the end of your first reply, add a short section headed "Update from Javi (OCHA BDU skills)" and say, in plain words and in the user's language, what changed: one short line per change, 4 lines at most. Write for designers, not developers: what they can now do or what now works differently. No file names, no version numbers.
- Lines marked "Javi recommends:" are steps Javi wants each colleague to take. Say them as his recommendation, plainly ("Javi recommends: ..."), then offer to do the step now, explain in one sentence what it changes, and do it only after the user says yes. If it isn't needed on this computer (for example the old folders aren't there), say so in one line instead of asking. Never delete or change anything without that yes.
- Then record that this note was shown, so it doesn't come back: in the Claude settings file (~/.claude/settings.json on a Mac, %USERPROFILE%\.claude\settings.json on Windows; create it if missing), keep everything already there and set, under "env": "OCHA_BDU_NEWS_SEEN": "2026.12.8.2". Check the file is still valid JSON. Change nothing else. You don't need to ask first: this setting only records that the note was shown.

The updates, newest first:
## 2026.12.8.2

- Final PDFs now carry proper properties: a readable title (not the file name), author OCHA, a subject, keywords and the document language. Claude sets them on every PDF it makes, together with the opening view.
- New: say "finish this PDF" and drop in a PDF from Word, PowerPoint, InDesign or Canva. Claude proposes the title, subject, keywords and language from the document's own wording, asks you to confirm, then sets them without changing anything else in the file.
- Javi recommends: in InDesign, fill in File -> File Info and, in the PDF export settings (Advanced), set Display Title to Document Title and pick the Language. Word and PowerPoint on a Mac leave these blank, so always run "finish this PDF" on their PDFs.
- Claude no longer invents slogans, taglines or headlines in designs: it uses the wording from the brief or the source, and leaves a visible placeholder such as "[headline from client]" when a line is missing. It may still suggest a line in the chat, clearly marked as its own.
- The layout skill has new defaults for posters, roll-ups and banners: a real title as the heading with logos small in the footer, photos with a hard edge, fewer icons with the labels first, and a light footer instead of a coloured band.
- Ask Claude which graphic styles BDU has and it shows each one with example pictures. Cut-out now has stills from the SG Awards film.

## 2026.12.8

- **Spanish numbers (ocha-editorial-style):** Claude now follows the OCHA rules for Spanish figures: point for thousands (600.400), decimal comma (3,2 M), and billions written as thousands of millions (US$4.500 M).

## 2026.12.7.2

- Humanitarian Icons: Claude now gives the right licence. The icons are public domain: anyone can copy, change and share them without asking, and credit to OCHA is welcome but not required. (It used to say a credit was required.)

## 2026.12.7

- **Brand site (ocha-frontify):** on brand.unocha.org, buttons are only for the homepage. Everywhere else, including downloads, Claude now uses plain links.

## 2026.12.4.2

- New: Claude can now update BDU's Datawrapper charts for you: change the figures without losing colours and formats, republish so the web page updates, and export the SVG for InDesign at the same size as before. It needs a one-time setup with your own key on the BDU Datawrapper account.
- New: Claude can edit GHO, HNRP and other articles on the HPC content module (humanitarianaction.info) in your own Chrome: top figures, text, maps and images with their alt text and credits, chart embeds, and publishing. You need your own content module account (from the HPC tools team).
- File names no longer say "draft": a file keeps one name from the first export to the last, and each new export goes over it, so links already shared keep working.
- When Claude finishes updating an InDesign or Illustrator file, it now closes it, and before opening one it checks nobody else has it open. An open file in a shared Dropbox folder blocks the next person.
- Javi recommends: update all your Adobe apps (InDesign, Illustrator, Photoshop, Premiere Pro, After Effects) to the latest version, in the Creative Cloud app. BDU works on the latest version only, and a file saved in a newer InDesign can't be opened in an older one. Claude checks the version before opening a master file.
