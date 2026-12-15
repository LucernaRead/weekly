# Proofread round 1 (builder self-check) — 2026-w52-it-ru

Builder self-check only — NOT FINAL, not an independent round.
2026-12-14.

## Scope
- SOP, fan-out brief, trend-it.md, core-it WEEKLY-KIT, W51 it-ru KIT
  read before building. Core FINAL verdict and four SHA verified.
- All 8 cards visually inspected (P1–P8): no overlap, overflow,
  tofu, or footer intrusion; Russian furniture, glosses, captions,
  instructions and P8 notes legible; images and credits in place.
- Russian explanation layer read against the Italian core text:
  glosses match the words printed on each page; exercise
  instructions match exercise types; P8 notes match keys (registry
  vs core: keys identical except ex. 150 parenthetical; 31
  grammar-formula notes kept Italian, 119 translated).
- Dates/weekdays verified with `date -d` Europe/Rome (21 Mon –
  27 Sun Dec 2026; 31 Thu Dec; 2 Sat Jan 2027).
- Mechanical gates: run.py TOTAL 150 zero warnings; checks.py PASS
  (TO-FILL == 11); freeze baseline 8/8, diff adjudicated (added CJK
  only U+3000 ×35); p8 extract 150/150, compare CLEAN; occlusion
  0 flags; boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print == web
  plain + layout, byte-identical pre/post JPEG re-encode.

## Findings during build (all fixed, gates rerun)
1. P8-keys FLOW OVERFLOW with Russian notes — W51 it-ru bslib
   adaptations applied (lh clamp 1.08, match_set instr wrap).
2. Occlusion 3 LINEX on P1 — IN BREVE briefs shortened to fit box.
3. Boxtitle 1 DEFECT on P7 — «ERRORI TIPICI　ОШИБКИ» shortened.

## Remaining
- TO-FILL 11 markers verbatim from core (WEEKLY-KIT §7); fill round
  owns them.
- Independent full proofread still required before any FINAL claim.
