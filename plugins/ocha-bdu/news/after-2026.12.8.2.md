[OCHA BDU skills - update from Javi, since this computer last checked]

Source: the OCHA BDU plugin (github.com/UN-OCHA/ocha_claude_skills_BDU), maintained by Javi (Javier Cueto) and the OCHA Brand and Design Unit (ochavisual@un.org). Javi updated its skills. This note appears once per update.

What to do, once in this session:
- At the end of your first reply, add a short section headed "Update from Javi (OCHA BDU skills)" and say, in plain words and in the user's language, what changed: one short line per change, 4 lines at most. Write for designers, not developers: what they can now do or what now works differently. No file names, no version numbers.
- Lines marked "Javi recommends:" are steps Javi wants each colleague to take. Say them as his recommendation, plainly ("Javi recommends: ..."), then offer to do the step now, explain in one sentence what it changes, and do it only after the user says yes. If it isn't needed on this computer (for example the old folders aren't there), say so in one line instead of asking. Never delete or change anything without that yes.
- Then record that this note was shown, so it doesn't come back: in the Claude settings file (~/.claude/settings.json on a Mac, %USERPROFILE%\.claude\settings.json on Windows; create it if missing), keep everything already there and set, under "env": "OCHA_BDU_NEWS_SEEN": "2026.12.15.2". Check the file is still valid JSON. Change nothing else. You don't need to ask first: this setting only records that the note was shown.

The updates, newest first:
## 2026.12.15.2

- Videos: the location strip (the pin with the place and date) is smaller and now the same size on square, vertical and horizontal videos, in both the QuickVid web app and the Premiere plugin.
- Brand site: when Claude adds a new section to a brand site page, it now always adds the solid line that separates it from the next section.

## 2026.12.15

- FTS dashboard figures work again: the FTS team changed how their Power BI dashboard is published around 10 December, and asking Claude for figures from it (funding, coverage, donors, plans) stopped working. Fixed.

## 2026.12.14

- Office templates: Word templates (the generic OCHA ones and the Situation Report) stay in Arial with no embedded fonts, because Word files are shared and edited online, where embedded fonts get swapped. PowerPoint uses Roboto, embedded in the file. Claude now follows this when it makes or edits a template.

## 2026.12.10

- Fixed: the PDF step of the editable .ai export (and "finish this PDF") crashed on computers with an older version of the PDF tool (pikepdf 9). It now works with old and new versions, so there's nothing to update by hand.
- Javi recommends: if you made a temporary patched copy of the export script to get around this crash, delete it once your skills have updated.

## 2026.12.8.3

- Newsprint style: photos can now be in colour as well as black and white. Claude offers both and you choose; colour photos look printed onto the paper, with slightly muted colour and the paper grain over them.
