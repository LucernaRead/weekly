# Proofread round 1 (builder self-check) — 2026-w53-ru-en

NOT independent, NOT FINAL. Builder self-check only; a fresh independent
proofread round with zero findings is still required (SOP §8).

## Method
- Full read of the English explanation layer in `2026-w53-ru-en.text.md`
  (310 blocks) against the Russian core text; gloss headwords checked to
  occur in the articles (check_core gloss fails 0).
- All 150 registry notes checked against keys/stems; keys vs core
  registry identical except #150 writing label.
- Weekdays verified with `date -d` Europe/Moscow: 2026-12-28 Mon,
  12-31 Thu, 2027-01-01 Fri, 01-03 Sun, 01-07 Thu, 01-14 Thu — all
  printed weekday labels agree.
- 8 cards viewed (p1–p8) plus P1 masthead and P2 match-set crops.
- Mechanical gates re-run on final build: run TOTAL 150 zero warnings;
  occlusion 0 flags; boxtitle 0 DEFECT; spill 0; p8 compare CLEAN
  keydiff=[]; freeze baseline 8/8; freeze diff added CJK only U+3000
  (47); pdftotext print = web byte-identical (64,154 B); TO-FILL ×10.

## Defects found and fixed during build
1. P1 masthead badge `ПО-РУССКИ TEXT IN RUSSIAN EXPLANATIONS IN
   ENGLISH` touched the date line (occlusion TEXTX in first build,
   then visually merged `ENGLISHНЕДЕЛЯ`). Shortened to
   `TEXT IN RUSSIAN ENGLISH EXPLANATIONS`; crop viewed clean.
2. Bilingual box titles over width: `ФАКТ ИЛИ ПЛАН? FACT OR PLAN?`
   boxtitle DEFECT +46.3 px; `ПИСЬМА ЧИТАТЕЛЕЙ READERS' LETTERS`
   ink past page edge (EDGE). Both reverted to Russian-only titles
   (English disclosure inside the letters box retained).
3. P7 English disclosure made the letters box cross the phrases rule
   (LINEX). Shortened to `No real letters yet: editorial examples.
   The promise: VOL.11.`; box now ends y=1812.9, rule at 1802+14.
4. Non-contextual note replacements mistranslated core strings:
   key #1 `одиннадцать`→`eleven` (p8 keydiff=[1] caught it) and
   match-set lefts P2 26/28 (`31 December`, `2 January`), P5 76
   (`30 December`), P8 141 (`полночь = midnight`) — seen on cards.
   Map entries made contextual (full ex call), sources restored from
   core, map re-applied (281 entries, 470 replacements), whole issue
   rebuilt and re-rendered; match lefts and key #1 verified Russian
   in source, text.md and cards; p8 compare CLEAN keydiff=[].

## Retained as designed
- TO-FILL ×10 printed verbatim from core, none filled or pre-written.
- Reader letters: two labelled editorial examples (пример от редакции)
  retained with English disclosure; no real letters invented.
- Russian side-box bodies, contents, band subtitles, exercise section
  heads and stems stay Russian (core layer, W52 precedent).
- text.md chart heading `Диаграмма (рубли в месяц)` and answers
  separator `— СТРАНИЦА 8 —` are exporter/core forms, as in core.
- Print render diff vs raw max 0.001359 (jpeg_passthrough A4-150PPI
  image downscale, core route); web diff max 0.000363 ≤ 0.0005;
  text layers byte-identical in both.
- One same-baseline collision p1 y=1712 'полночь' vs '»' as in core;
  card viewed clean.

## Conclusion
Builder self-check complete; no remaining known defects. Ready for
independent proofread. This round does not certify FINAL.
