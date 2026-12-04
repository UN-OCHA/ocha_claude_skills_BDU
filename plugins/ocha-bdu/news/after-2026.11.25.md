[OCHA BDU skills - update from Javi, since this computer last checked]

Source: the OCHA BDU plugin (github.com/UN-OCHA/ocha_claude_skills_BDU), maintained by Javi (Javier Cueto) and the OCHA Brand and Design Unit (ochavisual@un.org). Javi updated its skills. This note appears once per update.

What to do, once in this session:
- At the end of your first reply, add a short section headed "Update from Javi (OCHA BDU skills)" and say, in plain words and in the user's language, what changed: one short line per change, 4 lines at most. Write for designers, not developers: what they can now do or what now works differently. No file names, no version numbers.
- Lines marked "Javi recommends:" are steps Javi wants each colleague to take. Say them as his recommendation, plainly ("Javi recommends: ..."), then offer to do the step now, explain in one sentence what it changes, and do it only after the user says yes. If it isn't needed on this computer (for example the old folders aren't there), say so in one line instead of asking. Never delete or change anything without that yes.
- Then record that this note was shown, so it doesn't come back: in the Claude settings file (~/.claude/settings.json on a Mac, %USERPROFILE%\.claude\settings.json on Windows; create it if missing), keep everything already there and set, under "env": "OCHA_BDU_NEWS_SEEN": "2026.12.4.2". Check the file is still valid JSON. Change nothing else. You don't need to ask first: this setting only records that the note was shown.

The updates, newest first:
## 2026.12.4.2

- New: Claude can now update BDU's Datawrapper charts for you: change the figures without losing colours and formats, republish so the web page updates, and export the SVG for InDesign at the same size as before. It needs a one-time setup with your own key on the BDU Datawrapper account.
- New: Claude can edit GHO, HNRP and other articles on the HPC content module (humanitarianaction.info) in your own Chrome: top figures, text, maps and images with their alt text and credits, chart embeds, and publishing. You need your own content module account (from the HPC tools team).
- File names no longer say "draft": a file keeps one name from the first export to the last, and each new export goes over it, so links already shared keep working.
- When Claude finishes updating an InDesign or Illustrator file, it now closes it, and before opening one it checks nobody else has it open. An open file in a shared Dropbox folder blocks the next person.
- Javi recommends: update all your Adobe apps (InDesign, Illustrator, Photoshop, Premiere Pro, After Effects) to the latest version, in the Creative Cloud app. BDU works on the latest version only, and a file saved in a newer InDesign can't be opened in an older one. Claude checks the version before opening a master file.

## 2026.12.4

- Every final PDF now opens the same way in Acrobat: page only (no sidebar), single page, the whole page in view, on page 1, with the document's title in the window bar. Claude sets this itself when it prints, exports or compresses a PDF, and asks for a proper title when the file has none (Preview and Chrome ignore these settings).
- Editable .ai files: map labels now come in once, as live text in the map's label layer, even when the same word also appears elsewhere on the page. They used to be there twice, partly as loose letters.
- Javi recommends: let Claude install pikepdf, the small free tool that sets the PDF opening view (one command, about a minute, no password, works on Mac and Windows). If you already compress PDFs with Claude, you have it.

## 2026.12.3

- Brand portal image blocks with text beside them now use the middle or small image size, never the large one.
- Image blocks get a border only when the picture has a white background.

## 2026.11.29

- Pop-ups on websites and web apps now open and close smoothly: they rise and fade in, and on closing (also with Escape or a tap outside) they sink and fade out instead of vanishing. Claude has ready-made code for it.
- Prices and totals that change can count up to the new figure, while a screen reader hears only the final number once.
- Looping animations with a transparent background: Claude now knows when to use an animated WebP and when a video, and adds a version number to files that are regenerated, so browsers don't keep showing the old one.

## 2026.11.26.4

- Updating a Word review document that others are commenting on: Claude now makes the change in Word for the web, and checks whether comments are attached to a picture before replacing it, so nobody's edits or comments get lost.
