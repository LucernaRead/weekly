NOT FINAL — builder/fixer self-proofread, round 3

# Self-proofread round 3 — 2026-w53-en-es (VOL.10, target=en, reader=es)

2026-12-21, after fix round 3 (fix-round3.md). Scope: the two coordinator-
ruled changes, full mechanical gates, all 8 cards viewed, P1 word-box 2x
crop. Content otherwise unchanged from the build that independent round 2
read in full (150 answers, Spanish layer, dates, TO-FILL — all clean there
except the two items now fixed); pdftotext diff vs that build proves only
the two ruled changes differ, so no new content risk was introduced.

## Checks

- P1 word-of-the-week box: gloss "segundos finales antes de medianoche:
  “Ten, nine, eight... the countdown begins.”" wraps to two lines
  (baselines y=1760 / 1790.1); tagline "Todas cuentan atrás. La noche es
  la misma." baseline y=1830.2, section rule y=1862 — whole line above
  the rule with a visible gap (31.8 px baseline-to-rule). Confirmed on
  the 2x crop scratch qc/p1-wordweek-round3.png and on the full P1 card:
  no horizontal line through any text. Gloss remains accurate and
  complete (definition + full example sentence).
- P2 YOUR TURN box now reads "para VOL.11 (página 2, «¿Y tú?»)", matching
  the ¿Y TÚ? heading on the same page (seen on the P2 card). Whole-edition
  grep: no other Spanish-layer English cross-reference name; the P8
  "Readers' Corner" reference is frozen English core matching its English
  heading. Old wordings («And you?», the three-line gloss) grep zero
  residual in sources, SVG, text export and PDF text.
- Spanish address tú throughout (usted/ustedes/vosotros/vosotras
  word-boundary grep: zero hits). English core untouched (freeze diff).
- run.py TOTAL 150, zero warnings; by page 10/17/18/18/18/18/12/39, by
  level A2 60 / B1 68 / B2 22 (dump_reg).
- freeze.py diff: added Latin 329 (Spanish layer only), added CJK 11, all
  U+3000. p8.py compare CLEAN, noted 73/150. occlusion_audit 0 flags
  (selftest OK). boxtitle 29 titles, 0 DEFECT/OBSERVE/marginal.
  spill_sweep 45 boxes, 0 SPILL, 202 OBSERVE.
- pdftotext print/web byte-identical (51,620 B each, also identical to
  raw pre-compression text). Both PDFs 8 pages; pdffonts all
  embedded/subset/unicode. Render diff raw vs q80 worst print 0.000102 /
  web 0.000293 (≤ 0.0005).
- All 8 cards viewed one by one: masthead/badge fit, Spanish
  notes/glosses/captions correct, images match captions, no overflow,
  overlap or footer intrusion, P8 answers end above the footer rule,
  TO-FILL boxes as in core.

## Verdict

Zero issues found in this self round. This is NOT a FINAL certification —
independent proofreading is assigned separately by the coordinator.
