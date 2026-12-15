[OCHA BDU skills - update from Javi, since this computer last checked]

Source: the OCHA BDU plugin (github.com/UN-OCHA/ocha_claude_skills_BDU), maintained by Javi (Javier Cueto) and the OCHA Brand and Design Unit (ochavisual@un.org). Javi updated its skills. This note appears once per update.

What to do, once in this session:
- At the end of your first reply, add a short section headed "Update from Javi (OCHA BDU skills)" and say, in plain words and in the user's language, what changed: one short line per change, 4 lines at most. Write for designers, not developers: what they can now do or what now works differently. No file names, no version numbers.
- Lines marked "Javi recommends:" are steps Javi wants each colleague to take. Say them as his recommendation, plainly ("Javi recommends: ..."), then offer to do the step now, explain in one sentence what it changes, and do it only after the user says yes. If it isn't needed on this computer (for example the old folders aren't there), say so in one line instead of asking. Never delete or change anything without that yes.
- Then record that this note was shown, so it doesn't come back: in the Claude settings file (~/.claude/settings.json on a Mac, %USERPROFILE%\.claude\settings.json on Windows; create it if missing), keep everything already there and set, under "env": "OCHA_BDU_NEWS_SEEN": "2026.12.15". Check the file is still valid JSON. Change nothing else. You don't need to ask first: this setting only records that the note was shown.

The updates, newest first:
## 2026.12.15

- FTS dashboard figures work again: the FTS team changed how their Power BI dashboard is published around 10 December, and asking Claude for figures from it (funding, coverage, donors, plans) stopped working. Fixed.

## 2026.12.14

- Office templates: Word templates (the generic OCHA ones and the Situation Report) stay in Arial with no embedded fonts, because Word files are shared and edited online, where embedded fonts get swapped. PowerPoint uses Roboto, embedded in the file. Claude now follows this when it makes or edits a template.

## 2026.12.10

- Fixed: the PDF step of the editable .ai export (and "finish this PDF") crashed on computers with an older version of the PDF tool (pikepdf 9). It now works with old and new versions, so there's nothing to update by hand.
- Javi recommends: if you made a temporary patched copy of the export script to get around this crash, delete it once your skills have updated.

## 2026.12.8.3

- Newsprint style: photos can now be in colour as well as black and white. Claude offers both and you choose; colour photos look printed onto the paper, with slightly muted colour and the paper grain over them.

## 2026.12.8.2

- Final PDFs now carry proper properties: a readable title (not the file name), author OCHA, a subject, keywords and the document language. Claude sets them on every PDF it makes, together with the opening view.
- New: say "finish this PDF" and drop in a PDF from Word, PowerPoint, InDesign or Canva. Claude proposes the title, subject, keywords and language from the document's own wording, asks you to confirm, then sets them without changing anything else in the file.
- Javi recommends: in InDesign, fill in File -> File Info and, in the PDF export settings (Advanced), set Display Title to Document Title and pick the Language. Word and PowerPoint on a Mac leave these blank, so always run "finish this PDF" on their PDFs.
- Claude no longer invents slogans, taglines or headlines in designs: it uses the wording from the brief or the source, and leaves a visible placeholder such as "[headline from client]" when a line is missing. It may still suggest a line in the chat, clearly marked as its own.
- The layout skill has new defaults for posters, roll-ups and banners: a real title as the heading with logos small in the footer, photos with a hard edge, fewer icons with the labels first, and a light footer instead of a coloured band.
- Ask Claude which graphic styles BDU has and it shows each one with example pictures. Cut-out now has stills from the SG Awards film.
