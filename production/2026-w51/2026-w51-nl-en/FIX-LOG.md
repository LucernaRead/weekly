# FIX-LOG — W51 nl-en fan-out, VOL.8

- Agent: `fanout-nl-en-dec08`
- Time: 2026-12-08/09 (UTC)
- Core: `core-nl`, round-3 FINAL, 0 issues (read-only, untouched)
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-en-dec08/`
  (`build_map.py`, `map.json`, `apply_map.py`, `apply_tagline.py`,
  `port_d2.py`, `fix_overflow.py`, `fix_gates.py`, `render_driver.sh`,
  `render.log`, `run1/2/3.log`, `registry.json`, `freeze-base.json`,
  `freeze-diff.json`, `freeze-diff2.json`, `p8-extract.json`,
  `p8-compare.json`, `occlusion.json`, `export_text_fanout.py`,
  `three_way_check.py`, `d2-scan.py`, `style.log`, `cards/`)
- Method: all `.py` edits via exec-Python replacement scripts, each
  asserted exact 1× and compile-checked; never edited `.py` sources
  with write/edit tools. No git, no publish.

## D0 — D2 fix ported (before build 1)

Core-nl svglib.py already had the D1 leading-space fix and the quote
fix (U+201C/U+201D/U+2019); only the D2 trailing-space block was
missing. Ported verbatim from core-ko svglib.py (same position, after
the D1 block) via `port_d2.py`, rc=0. Verified by `d2-scan.py` on the
final render: 0 small-gap Latin–CJK adjacencies in the edition print
and web PDFs, 0 SPACE verdicts (no eaten space).

## F1 — Overflow fixes, build 1 → build 2 (run1 → run2)

run1 showed 2 overflows: the P1-headline box grew 54 units (English
parentheticals → 3 lines/row) so it jumped from col 1 to col 2,
displacing the head + 6 exercises by ~504 units; and P8-keys +30.
Fixed by `fix_overflow.py`: 9 shortenings of MY English strings only
(core layer untouched), map updated to match (still 253 entries).

- P1 box rows (4): parentheticals shortened to 2 lines each —
  "17 — december: de deadline die Buma niet haalt (the deadline Buma
  will miss)", "15 — januari: het advies komt rond 15 januari (the
  advice comes around then)", "3 — partijen in het minderheidskabinet:
  D66, VVD en CDA (three parties)", "20 — november: Jetten vroeg Buma
  om advies (Jetten asked Buma for advice)".
- P8 keys notes (5): shortened to 1 line each — Q3, Q15, Q39, Q42,
  Q89 ("The minority cabinet has no majority", "The strikes of 14, 15
  and 18 December are cancelled", "present perfect of schrijven",
  "present perfect of zingen", "A fatbike meets at least two of the
  three features").
- run2 after the fix: 0 overflow, TOTAL 150; P1-headline ended y=1357
  (core 1408); P8-keys y=2535 (bottom 2560).

## F2 — Gate fixes, build 1 → build 2 (round-1 render → round-2 render)

Round-1 gates (on the build-1 render): freeze 8/8 identical; p8
150/150 CLEAN keydiff=[137, 138]; occlusion selftest OK but 2 flags
(COVER + TEXTX, both the P2 title "A way to remember"); boxtitle
3 DEFECT + 1 OBSERVE; spill 1 SPILL (inherited, identical in core).
Fixed by `fix_gates.py`: 4 fixes, all MY English strings / edition-local
geometry; map updated, still 253 entries.

- P1 box title "DE WEEK IN CIJFERS　The week in numbers" (521.3px) →
  "DE WEEK IN CIJFERS　Figures" (365.5px). Sibling precedent: es-en/
  ko-en use one-word glosses ("Figures", "Prizes", "Markets").
- P2 box title "ZO ONTHOUD JE HET　A way to remember" (504.1px) →
  "ZO ONTHOUD JE HET　Recall" (355.9px). This also clears both
  occlusion flags.
- P6 chart title "DE GRAFIEK　Chart (practice data)" (427.3px at 24pt)
  → "DE GRAFIEK　Chart" (254.2px); the practice-data disclaimer is
  already in the box body.
- P2 facts box height `sh` +16px (formula `+ 40` → `+ 56` in
  content12.py): fixes the inherited +7.77px spill; EN JIJ box moves
  down 16px; P2 col3 ends 1534.75, still 31px clear of the exercises
  row at 1566. Core untouched.
- Build 2 (run3): 0 overflow, TOTAL 150. Re-rendered 01:13–01:15Z,
  slimmed, all gates re-run on the final render — see WEEKLY-KIT.md
  "Measurements": occlusion 0 flags, boxtitle 0 DEFECT + 1 OBSERVE,
  spill 0 SPILL.

## Inherited, not fixed (reported as OBSERVE)

- P4 box title "SPEELRONDE 16: NOG ONBEKEND" +40.5px: the core's own
  title overflows its box by the same amount (core boxtitle: 1 DEFECT,
  same title). Left as-is — fixing it would change core geometry in a
  fan-out; visible on the card, stays inside the box. Reported as
  OBSERVE for the coordinator.
- Spill OBSERVEs (73) and boxtitle OBSERVE (1): observations, not
  defects; no action taken.
