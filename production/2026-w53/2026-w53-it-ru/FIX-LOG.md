# FIX-LOG — 2026-w53-it-ru (proofread round 2, 1 defect class, fixed 2026-12-22)

Source of findings: `proofread-round2.md` (independent, NOT FINAL) —
serif Cyrillic seam spacing collapsing in P8 answer notes (ex. 55,
59, 86, 90, 103, 133/135/136; ex. 101/138 tight). Italian core text
untouched; no content string changed. The only source edit is in the
edition `svglib.py`, by a count-asserted Python replace script
(scratch-fix-it-ru/fix_seam.py). No append_answers.py, no git/insert.

## Root cause (measured)

The source spaces and the PDF advances were already correct (ex. 86
«сумма двух»: PDF space advance 2.38 pt, SVG x positions exact).
The defect is ink-gap size at answer size: a space touching
Cyrillic is an isolated Newsreader run (or the edge of one) with a
3.17 px advance at 13 px, and Cyrillic side bearings are small, so
the ink gap is 2–3 px on the card — the same as inter-letter gaps —
and words read glued («суммадвух», «—День»). Across all 150 answer
lines, the 720 single-space Cyrillic seams had glyph-bearing ink
gaps of 3.31–5.00 px (median 4.17), vs 4.35 px median for
Latin-only spaces; the builder's compensating double spaces in the
16 match/dialogue notes measure 7.17–7.82 px.

## Fix (root, in svglib.py; no compensation strings added)

1. `_seam_extras(s, kind, bold, size, italic)`: in serif text, a
   space cluster touching Cyrillic — directly, or through attached
   punctuation («дат: il», «key — День», «степень — meglio») — is
   widened to a 0.38em advance (extra capped at 2.0 px so larger
   serif sizes keep their proportions; at 13 px the extra is
   +1.77 px). A cluster already that wide gets nothing, so the 16
   double-space match notes are unchanged and no extra-wide gap
   opens. Spaces before `)`/`»` or after `(`/`«` are excluded.
   `text_w` includes the extra, so wrapping accounts for it;
   `Page.text` splits runs at seam clusters and inserts the extra
   advance. Latin-only strings (probe: identical extras=[] and
   text_w) and the sans layer (single Noto Sans face for
   Latin+Cyrillic) are untouched.
2. Closing bracket/`»` after a Cyrillic run joins that run at
   render time (the es-ru round-2 fix), so the seam widening never
   trades a collapsed space for an extra-wide gap before `)` —
   e.g. ex. 86 now renders «(сумма двух разных средних)» with the
   bracket tight. `_runs`/`text_w` unchanged by this part.

Layout effect: run.py zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE,
TOTAL 150; every flow end identical to the builder run except
P8-keys (y 2469 → 2542, bottom 2552; last answer baseline
1900.4 pt, footer rule 1947 pt). P6 SVG byte-identical; other
pages change only in mixed Cyrillic/Latin serif lines.

## Full-coverage seam audit (all 150 P8 notes)

- Numeric: all 736 Cyrillic-seam space clusters in the 150 answer
  lines re-measured (scratch-fix-it-ru/seam_audit.py +
  seam_audit_after.py, JSON in scratch). 720 single-space seams:
  ink gap now 5.08–6.77 px (min/median/max 5.08/5.94/6.77, was
  3.31/4.17/5.00). 16 double-space seams: unchanged, extra applied
  to none. Flagged/tight spots after: 55 «возобновляется (c)»
  5.74, 59 «bene: неправильная» 5.81, 86 «сумма двух» 5.21,
  90 «одобрения вступает» 5.39, 101 «Для дат: il» 5.29/6.27,
  103 «mezzanotte, без» 6.37, 133 «— День» 5.89, 135 «— Вопрос
  начинается» 6.19/5.72, 136 «— Подлежащее» 6.47, 138 «род: la»
  5.42 px.
- Visual: all 150 answers read at 2× enlargement in 8 column crops
  (scratch-fix-it-ru/qc/after-p8-col{1..4}-{1,2}.png) — no glued
  and no extra-wide seams; closing brackets tight throughout.
- All 8 cards re-inspected: no overflow, overlap, footer intrusion
  or caption/image mismatch.

## Rebuild and gates (all re-run, scratch-fix-it-ru logs)

- run.py: TOTAL 150, zero warnings. Render under atomic lock
  (claimed after 3 tries, available 1247 MB ≥ 500 MB gate, own
  lock released); print/web JPEG q80 (7 image streams swapped in
  each; text layer byte-identical pre/post; render mean-abs-diff
  worst page print 0.000102, web 0.000267, gate ≤0.0005).
- checks.py PASS (8 golden FRASI counts [1,1,2,2,1,1,1,1], footer
  ×8, TO-FILL == 11, forbidden strings 0, page lines 1–8).
- freeze baseline 8/8 byte-identical, core SVGs unchanged;
  freeze diff vs core: added CJK only U+3000 ×35, added Latin
  strings 231 (same as builder), removed strings per-page
  identical to the builder run — no Italian article/headline/
  stem/key removed.
- p8 extract noted set 150/150; p8 compare CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit selftest OK, 0 flags. boxtitle_check 24 titles,
  280 body lines, 0 DEFECT/OBSERVE/marginal. spill_sweep 29
  boxes, 0 SPILL (101 OBSERVE, as builder). style_check rc=0,
  P8 min font 9.75 pt, paper #fbfaf6, badges 141 (A2 43/B1 68/
  B2 30), mismatches none, CJK visible 0. pdf_edge_scan 8 pages,
  0 TOUCH, 0 NEAR.
- pdftotext print vs web: plain byte-identical (59,908 B),
  -layout byte-identical (122,218 B); both 8 pages,
  1462.5 × 2025 pt, embedded text layer.
- Unchanged, as required: Russian explanation text, furniture,
  TO-FILL 11 in place, 150 keys, ABSTRACT, excerpt. Only
  `svglib.py` changed among build sources; content*.py untouched.

## New four SHA-256

- text `2026-w53-it-ru.text.md`, 58,742 B:
  `252df2c4dd140cdd92e8c13565e9b1b8472c223b6926df94297ba7d29a8ce7f0`
- print `Lucerna-VOL10-it-ru.pdf`, 756,630 B:
  `9924ba55f23b1756b315119a213bd2328023b10dfdac8dfe11d85ae8c116002b`
- web `Lucerna-VOL10-it-ru.web.pdf`, 675,703 B:
  `f113c7753ef3be2a309743c636653dce0d426fe22f4073b1079cc16180f1ad5f`
- ABSTRACT `ABSTRACT.txt`, 621 B (unchanged):
  `74ae8c33ab58fef23b89775bd873e5fed5fdf8a2640c7a2bc0e2243b4cc6c525`

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.
