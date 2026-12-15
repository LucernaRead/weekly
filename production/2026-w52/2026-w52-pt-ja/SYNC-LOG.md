# SYNC-LOG — 2026-w52-pt-ja (fan-out from core-pt, VOL.9)

Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-pt/`
(round-3 independent FINAL). Core four SHA re-verified 2026-12-14 by the
takeover builder, all match dispatch:

- text `2026-w52-pt-pt.text.md` 51,695 B
  `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
- print `A-Lucerna-VOL9.pdf` 960,965 B
  `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
- web `2026-w52-pt-pt.web.pdf` 400,870 B
  `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
- ABSTRACT `ABSTRACT.txt` 407 B
  `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`
- TO-FILL: 2 (P4 Intercontinental final result; P4 Liga Portugal results
  21/22/27 December), carried verbatim, no exercise depends on them.

Method: core copied to the edition dir; only the explanation layer was
translated to Japanese via `map.json` (199 entries, 426 replacements,
counts measured before replacement) + `apply_map.py` (two-phase).
Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-ja/`
(gen_map.py, map.json, apply_map.py, fix_takeover.py, export_text.py,
junction_scan.py, kinsoku_scan.py, pdf_diff.py, render_takeover.sh, logs).
The first builder was drained while waiting for the render lock
(render.log–render4.log, lock never claimed); the takeover builder
re-verified the edition, applied 14 small Japanese fixes
(`fix_takeover.py`, see FIX-LOG.md), re-ran run/gates, and rendered.

Japanese (explanation layer only): masthead furniture, foot/page lines,
gloss prefix `解説`, all glosses and bridges, exercise instructions and
type names (文の完成 74 / 選択 49 / 語彙 12 / 文を作る 7 / 正誤 3 /
書きかえ 4 / 作文 1), all 150 answer-key notes, photo captions,
word-of-the-week explanation, the four «あなたは？» prompts, P7 word box,
reader-letter label and disclosure, ABSTRACT.txt. `feriado prolongado`
is glossed 長い週末 throughout.

Portuguese (byte-identical to core): articles, headlines, stems, options,
match-set definitions, registry keys 150/150 (same strings, keydiff []),
facts, box/section titles, P7 teaching paragraphs and error clinic,
example letter, model text, next-week strip, both TO-FILL markers.

Fonts: `svglib.py` JP face (`_jp_index`, Noto Serif/Sans CJK JP) with the
CJK `-kern` measurement fix (junction negative-gap guard) and kinsoku
wrap; Latin in Newsreader. No SC/TC/KR face.
