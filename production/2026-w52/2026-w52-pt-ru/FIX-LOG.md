# FIX LOG — 2026-w52-pt-ru (takeover, 2026-12-14)

- F1 (serif Cyrillic spacing): first takeover render showed collapsed
  inter-word spaces in serif Russian boxes (P1 word-of-the-week
  «Рождествоходит», P3/P4 «E VOCÊ?» boxes, P3 caption). Cause: serif
  Cyrillic fell through to Noto Serif CJK SC, whose PIL measurement
  under-measures CairoSVG advances. Fix (`scratch/fix_serif_cyr.py`,
  count-verified): Cyrillic-range chars in the serif branch route to
  Noto Serif (core-ru parity), measured with Medium/Bold faces
  (MediumItalic/BoldItalic for italic). Latin/core routing unchanged.
- F2 (unkerned run measurement): P1 head line still glued
  «ПОРТУГАЛЬСКИЙЕЖЕНЕДЕЛЬНИК» — PIL kerned getlength under-measures
  runs vs CairoSVG/Pango (no GPOS kerning), next run ate the U+3000
  separator. Fix (`scratch/fix_unkerned.py`, count-verified): port
  core-ru `_run_w` (sum of single-char advances) for run placement and
  anchor total in Page.text only; text_w/wrap unchanged, no reflow.
- After F1+F2: run TOTAL 150 zero warnings; all gates re-run green
  (p8 CLEAN, occlusion 0, boxtitle 0, spill 0, freeze diff unchanged);
  re-rendered; all 8 cards re-viewed, Cyrillic word spacing clean
  incl. head line and P8 answer notes.

## R2 — independent round-2 fixes (2026-12-14, fixer)

All 10 findings fixed (count-verified scripts in
`scratch-fix-pt-ru/fix_round2.py`, 24 pairs; residuals
субъект/объект/varejo-tautology/другой тираж = 0):
Q22/Q23 рождественских scope restored; Q90 потребителей
denominator; Q117 оценивается estimate; Q85 общая + по февраль
включительно; Q100 следующий тираж; sujeito/objeto 7 notes ->
подлежащее (x7) / дополнение (x2); Q66 rewritten («так фанаты
называли премьеру…»); varejo -> розничная торговля (P2/P6
glosses) / розничные магазины (Q28/Q98); Q13 самое искомое
направление.

Same-class sweep (all 150 notes + glosses/bridges/captions/
instructions vs core, fix_shorten/fix_shorten2 pairs re-audited):
Q30 Рождественская ярмарка Россиу (Natal scope); Q32/Q125
Prêmio Multishow full name; Q65/Q80 вышел (estreou); Q69 летних
каникул; Q81 занятия subject restored; Q128 рисунок Томаса
Наста (desenhista); Q132 с Копакабаны; P2 gloss panetone
итальянский кекс бразильского Рождества + temporário только на
декабрь. Checked clean, no change: Q11/Q21/Q126 denominator
продаж present; Q48 по 2 марта inclusive date; Q31 бесплатно =
gratuito; Q91 без переноса = não acumula; captions/bridges/
ABSTRACT qualifier-complete.

Layout: restored qualifiers overflowed P8 keys at 13.5 px;
lossless compactions (Q32/Q125 взяла, Q68 Португалия:, Q49
Rio Ave×Benfica, Q97 случится, Q80 dash, Q100 приз уходит)
plus P8 keys 13.5 -> 13.2 px (9.9 pt, above SOP 9.75 floor);
flow ends col 3 y=2539/2560, zero warnings. Rebuilt, re-rendered
(lock 21:31:37Z, 1,683 MB available, rc 0, own lock released),
q80 both PDFs (web max diff 0.000469, print 0.000159, gate
0.0005; q85 pre-authorised, unused). Gates: TOTAL 150;
p8 CLEAN keydiff=[]; occlusion 0; boxtitle 0/0/0; spill 0 SPILL
64 OBSERVE; freeze baseline 8/8, diff added CJK 1xU+3000, added
Latin 275 re-wrap; pdftotext print=web 60,449 B plain /
120,522 B layout; TO-FILL exactly 2; 8 cards viewed, word
spacing present (space 0.24 em measured), no overflow/glue.
New four SHA in WEEKLY-KIT Measurements. Not final: fresh
zero-finding independent round required (SOP §8.4).
