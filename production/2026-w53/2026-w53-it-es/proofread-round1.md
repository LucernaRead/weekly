# Builder self-proofread round 1 — 2026-w53-it-es (self-check only, NOT FINAL)

Date: 2026-12-21. Scope: full visible text of the 8 pages read in the
text export (1,853 lines) + all 8 cards visually inspected; all 150
answer notes read against the articles/tables/chart; Spanish layer
checked for tú address throughout (instructions, ¿Y TÚ? boxes,
ABSTRACT), accents (Página, PÁGINA, Epifanía, Milán, Bolonia, Tíber),
and agreement; weekdays re-verified with `date -d` Europe/Rome;
mechanical gates re-run (see WEEKLY-KIT §6).

## Findings and fixes

1. P8 answers flow ended at y=2559, past the 2552 bottom (Spanish
   notes wrap longer than the core's). Fixed (fix1): shortened the
   Treviso botti note, the 91% note (×3), the 10% pension note and
   the esercizio provvisorio note; flow now ends y=2516, last answer
   baseline 1902.3 pt, above the footer. Whole issue re-built and
   rendered after the fix.
2. Answer note 67 «optimistas para sí» rephrased to «optimistas para
   ellos y pesimistas para Italia» (fix1).

## Checked, no change

- Italian core layer unchanged (freeze baseline 8/8 byte-identical;
  freeze diff added CJK only U+3000 ×36, removed strings are
  explanation/furniture/instruction/answer-note only).
- 150 answers: keys identical to core (p8 compare CLEAN, keydiff=[]);
  arithmetic notes rechecked (57,78−33,27=24,51; 582+679=1.261).
- TO-FILL: 11 printed markers, 8 groups (KIT §7), none pre-written;
  reader-letters disclosure + VOL.11 rollover in Spanish.
- P3 band single CULTURA: identical word in Italian and Spanish,
  no duplicated bilingual head.
- Verb-form answer notes and gloss word lists stay in Italian, as in
  the it-fr/ja-es references; section headings keep Italian with
  Spanish bilingual heads.
- All 8 cards: no overflow, overlap, clipped caption or footer
  intrusion; badge, footer and page lines correct on every page.

This is the builder's self-check only. It does not certify FINAL; a
fresh independent proofread round is still required.
