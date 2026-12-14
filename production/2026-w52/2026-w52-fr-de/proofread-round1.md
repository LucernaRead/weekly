# Proofread round 1 (builder self-check) — W52 fr-de VOL.9

Builder self-check, 2026-12-14. Not a FINAL certification; independent
proofread still required. Scope: SOP + brief + core KIT + W51 fr-de KIT read;
core FINAL verdict and four SHA recomputed (all match dispatch); all visible
text read in full (`.text.md`, 8 pages), German explanation layer checked
against the French core layer item by item (gloss terms occur in the articles;
notes match keys/dates/numbers), all 150 keys rechecked against stems via
registry + p8 compare, dates checked with `TZ='Europe/Paris' date -d`,
all 8 cards viewed, gates re-run on the final build.

## Findings during builds (all fixed, then full re-check)

1. P1-headline FLOW OVERFLOW (German g1 gloss), HEAD TOO WIDE
   (`head_dieppe_ex`), P6-opinion over bottom — shortened German strings;
   rebuilt zero warnings, flows at/inside core values.
2. Boxtitle 6 DEFECT (4 side-box titles + 2 word-list lines overran boxes) —
   shortened; boxtitle 0 DEFECT.
3. German wording: `gp1` „Kalenderfaktum“ → „festes Datum“;
   `n_micro6a` „Eingetragene“ → „Wahlberechtigte“.

## Final round checks

- German layer: furniture/badge/footer/page lines German (tables.json de
  column, W51 same-pair conventions); gloss boxes French term + German gloss;
  bridges/instructions German; answer notes German short form, keys unchanged;
  « il est prévu que » + Indikativ stated correctly in German notes
  (gp7, n_d5, n_gp7) — no Konjunktiv error.
- Core layer frozen: `content*.py`/`bslib4.py`/`run.py`/`dump_reg.py`
  byte-identical to core-fr (`cmp`); freeze baseline 8/8; freeze diff added
  CJK 29 all U+3000, added Latin 516 all from German expl/furniture;
  8 golden sentences verbatim with core-identical counts; stem_e1–e5 frozen.
- Exercises: TOTAL 150, numbering continuous, levels A2 51/B1 76/B2 23;
  p8 compare CLEAN (121/150 notes, keydiff=[150] translated label only).
- TO-FILL: 10 markers in SVG/text.md/print/web, matching core KIT table
  item for item (P2 2026-12-20; P4 2026-12-16, 2026-12-20 ×2, 2026-12-21,
  2026-12-27; P6 2026-12-17, 2026-12-27; P3 2026-12-28; P8 Q111 2026-12-27).
- Gates: run.py zero warnings; occlusion 0 flags; boxtitle 0 DEFECT;
  spill 0 SPILL; checks.py PASS; print/web pdftotext byte-identical
  (48,605 B); JPEG passthrough text identical, render diff ≤0.0005
  (print worst 0.000038, web worst 0.000480); P8 min font 11.25 pt,
  last answers baseline y=1911.4 pt.
- Cards p1–p8 viewed: no overflow/overlap/footer intrusion/stray glyphs;
  badge and footer pairing visible; images credited (Colmar Tangopaso PD,
  Serre Chevalier PD, Rue des Orfèvres Valentin R. CC0, Les Menuires
  Markfox2 PD archive caption).
- ABSTRACT.txt: single line German, no ASCII double quotes, real topics +
  150 + A2–B2.

## Retained, not defects

- P8 notes 121/150 (core PRINT_NOTES design); P8 A/B/E heads hardcoded
  French in frozen core content; P6-ex/P1-quiz tight margins as core;
  P7 editor example + disclosure (F-MAIL).

Verdict: **builder round 0 issues — ready for independent proofread.**
