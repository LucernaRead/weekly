# SYNC-LOG — 2026-w52-pt-de (fan-out from core-pt, VOL.9)

Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-pt/`
(round-3 independent FINAL, `proofread-round3-independent.md`, whole round
zero findings). Core four SHA re-verified before work, all match dispatch:

- text `2026-w52-pt-pt.text.md` 51,695 B
  `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
- print `A-Lucerna-VOL9.pdf` 960,965 B
  `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
- web `2026-w52-pt-pt.web.pdf` 400,870 B
  `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
- ABSTRACT `ABSTRACT.txt` 407 B
  `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`

Method: copied core to the edition dir; translated only the explanation
layer to German via `map.json` (200 entries, counts measured before
replacement) + `apply_map.py` (two-phase: verify all counts on copies,
abort writing nothing on mismatch, then replace longest-first; 429
replacements). Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-pt-de/`
(gen_map.py, map.json, apply_map.py, logs, export_text.py, render_driver.sh).

German (explanation layer only): masthead furniture, foot/page lines,
gloss prefix `HINWEIS`, all glosses and bridges, exercise instructions and
type names (Satz vervollständigen / Mehrfachauswahl / Wörter zuordnen /
Sätze bilden / Richtig oder falsch / Umschreiben / Schreiben), all 150
answer-key notes, photo captions, word-of-the-week explanation, the four
«Und du?» prompts, P7 word box, reader-letter label and disclosure,
ABSTRACT.txt.

Portuguese (byte-identical to core): articles, headlines, stems, options,
match-set definitions, registry keys 150/150, facts, box/section titles,
P7 teaching paragraphs and error clinic, example letter, model text,
next-week strip, and both TO-FILL markers verbatim:
`[TO-FILL: resultado da final da Copa Intercontinental, 16 de dezembro]`
and `[TO-FILL: resultados da Liga Portugal, 21, 22 e 27 de dezembro]`
(P4; no exercise depends on them).

Fixes during build (see FIX-LOG.md): F1 P2 gloss shortened (FLOW
OVERFLOW); F2 Q134 registry key restored (note string coincided with the
key); F3 P5 facts-box line restored (note string coincided with a core
facts line). After each fix: rebuild + gates re-run.

Reference edition: W51 pt-de
(`/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-de/WEEKLY-KIT.md`)
for German furniture, type names and build/gate commands.
