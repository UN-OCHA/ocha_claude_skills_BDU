# Icon morph starter

OCHA Humanitarian Icons that come apart into the next one, in a loop. Method, rules and checks:
`references/icon-morph.md` in this skill.

- `icon_morph.py`: the icons split into parts (order on screen, main shapes, parts and their
  movements). `python3 icon_morph.py` writes `demo.html` to watch it.
- `icon_morph.js`: the player (timing constants at the top). Plays every `[data-icon-morph]` block.
- `icons/`: the 14 OCHA aid icons of the worked example (OCHA’s 2026 Year in Review).

In your own page: insert `icon_morph_html()` where the icon goes, add the script once, and style
`.im-icon` (size, `fill`, `overflow: visible`) and `.im-icon .w { fill: var(--im-paper) }`.
