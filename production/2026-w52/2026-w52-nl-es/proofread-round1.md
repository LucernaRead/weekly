# Proofread round 1 (self) — 2026-w52-nl-es

Builder self-proofread, 2026-12-14. Full read of the Spanish
explanation layer against the Dutch core (registry notes 1–150,
glosses, bridges, furniture, ABSTRACT), all 8 cards viewed
full-page, dates/weekdays checked with TZ=Europe/Amsterdam date -d.
This round does NOT certify FINAL; independent proofreading required.

## Findings fixed (4 batches, Spanish layer only)
1. Layout overflow: P1-headline flow (bridge + word-of-week gloss
   too long, DE WEEK IN CIJFERS box pushed into the exercise
   column, ex. 6 colliding with WAT IS DE TOP 2000?) and P8-keys
   over the bottom (y=2590/2560). Shortened P1 bridge/gloss, P7
   letters lines and P8 notes (fix1/fix2). Final: P1-headline
   y=1465/1828, P8-keys y=2504/2560, zero run.py warnings.
2. Boxtitle DEFECT ×3: `EN CIFRAS` (+10.2px), contents-box body
   `Véanse también los artículos de las páginas 2 a 6.` (+26.5px),
   `RECUÉRDALO` (+58.0px). Changed to `CIFRAS` (via `RESUMEN`,
   still +5.2px), `Véanse las páginas 2 a 6.`, `TRUCO` (fix3).
   Final boxtitle: 0 DEFECT / 0 OBSERVE.
3. Missing space before Spanish halfwidth parentheses inherited
   from Chinese fullwidth parentheses: P1 CIFRAS box ×4, P5
   ZO DOE JE MEE ×4, P6 VUURWERK box ×2 (fix4, leading space;
   P6 F1 gloss also shortened, last box line back inside the box).
   Re-rendered and P1/P6 cards re-viewed clean.
4. Note wording checked against Dutch stems/keys: ex. 110/111
   notes show the corrected Dutch forms `doneer je` / `zing ik`;
   ex. 56 `finales = plural de finale`; ex. 42 `hebben meegezongen`
   shown verbatim; deadline semantics kept exact (`hasta el 3 de
   enero`, `acceso a partir de las 16:00`, `desde los 12 años`,
   `en vigor desde el 1 de agosto`); sterretjes = bengalas,
   vuurpijlen = cohetes (ex. 140 stem/key consistent).

## Verified clean
- Dutch core text unchanged: freeze baseline 8/8 byte-identical;
  freeze diff added CJK 16, all U+3000 furniture separators, no
  Han added; only svglib.py comments retain Han (not rendered).
- 150 exercises, levels A2 47 / B1 71 / B2 32, pages
  10/18/18/18/18/18/12/38; p8 compare CLEAN 150/150,
  keydiff [137, 138] (Spanish translation keys, precedent).
- TO-FILL 9 markers byte-identical to core (T1, T2×2, T3×2, T4,
  T5, T6, T7); nothing invented.
- Occlusion 0 flags; spill 0 SPILL (67 OBSERVE); 8 pages both
  PDFs; pdftotext print == web byte-identical (52,713 B), text
  layer present; q80 render diff print 0.000083 / web 0.000140.
- Masthead pairing (SEMANARIO NEERLANDÉS) and footer pairing
  (Texto en neerlandés / Explicaciones en español) visible on
  cards; ABSTRACT Spanish single line, no ASCII double quotes.
- P8 answers min font 10.125 pt; last keys baseline y_svg=2554.6,
  footer rule 2596.

## Remaining
- Independent proofread round required before FINAL.
- TO-FILL fills pending their due dates (see WEEKLY-KIT).
