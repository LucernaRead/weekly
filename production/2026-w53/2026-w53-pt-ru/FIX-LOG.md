# FIX-LOG — 2026-w53-pt-ru (proofread round 2, 2 finding classes, fixed 2026-12-21)

Source of findings: `proofread-round2.md` (independent, NOT FINAL).
Portuguese core text untouched; Russian explanation text untouched;
TO-FILL 14 markers untouched. Source edits by count-asserted Python
replace script (scratch-fix-pt-ru/fix_seam.py): edition `svglib.py`
and `ABSTRACT.txt` only. No append_answers.py, no git/insert/publish,
index.json untouched.

## 1. Cyrillic seam geometry, both directions (svglib.py, Page.text)

Root cause: the edition's x1.028 whole-run advance compensation at
Cyrillic/Latin handovers over-corrected in proportion to the
preceding run length (spaces up to 0.778em, normal 0.26em), while
one-sided seam segments stayed in separate Newsreader runs
(«( они)» in notes 78/107; bracket/dash/digit detachment).
Fix, generic (es-ru seam-merge ported, it-ru extra scoped):

- Every maximal segment of spaces/punctuation/digits/symbols
  touching Cyrillic on either side joins the Noto Serif run at
  render time (opening/closing brackets, dash, digits, %, the
  space between a Latin and a Russian word, line-end segments).
  Latin letters stay Newsreader, so Portuguese-only strings are
  byte-identical; characters Noto Serif lacks (check mark,
  ideographic space) keep their class. The x1.028 compensation
  is deleted; the next run advances by the unkerned width.
  `_runs`/`text_w` untouched: wrap geometry and flow ends are
  identical to the builder run (P8 keys y=2493/2560, TOTAL 150,
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE).
- Collapse direction: a space before «(» after a Cyrillic word
  (notes 16-20/40-43/60-64/93-96 «время (он/…):») is widened to
  a 0.38em advance (extra capped at 2.0px, it-ru _seam_extras
  scoped to this cluster); «(они)» is tight inside by the merge
  above. The check mark (CJK-face advance 0.68em) advances at
  0.60em so «Знак \u2713 отмечает» (P8 header) reads as one normal
  space on each side.

Whole-book char-geometry scan (PyMuPDF rawdict, space advance /
font size, scratch-fix-pt-ru/scan.py, scan-before/after.txt):

- Before: 1,286 Cyrillic-involved spaces, 131 > 0.45em
  (9 letter-spaced P1 head lines + 122 seam spaces), max
  0.778em, 201 > 0.35em; «( они)» extracted twice.
- After: 1,290 Cyrillic-involved spaces, 9 > 0.45em — all nine
  are the letter-spaced P1 head lines at 0.46em; next widest
  is 0.383em (the 32 bracket-space extras at 0.376-0.383em);
  every other Cyrillic-involved space is 0.253-0.267em
  (normal ~0.26em). «( они)» extracts 0 times; «время (он»
  spaced in all 17 время-(он/она/они/мы) notes.
- Enlarged crops (scratch-fix-pt-ru/qc/after-*.png): P8 notes
  6/16-20/30/48/78/81/83/91/107/122, dash/bracket notes,
  P8 header and 1927-1933 caption, P2 «Cartas dos leitores»,
  P3/P5 captions, P7 VOL.9 — seam spaces normal in both
  directions, brackets tight inside, no gluing, no detachment.
  All 8 cards inspected: no overflow/overlap/footer intrusion.

## 2. ABSTRACT silent-fireworks fact (ABSTRACT.txt)

«бесшумные фейерверки Сальвадора, Форталезы и Сан-Паулу» ->
«бесшумные фейерверки Форталезы и Сан-Паулу» (count 1; the
issue's silent fireworks are Fortaleza and Sao Paulo only).
ABSTRACT now 805 B, sha256 below; still Russian, single line,
no ASCII double quote.

## Rebuild and gates (all re-run, scratch-fix-pt-ru logs)

- run.py zero warnings, TOTAL 150 (A2 47 / B1 72 / B2 31; by
  page 10/18/18/18/18/18/12/38), flow ends identical to the
  builder final; dump_reg TOTAL 150; export text; render under
  atomic lock (claimed after the foreign lock cleared,
  available 1,687 MB >= 500 MB gate, own lock released);
  webpdf; flate_to_jpeg q80 on print and web (6 image streams
  swapped in each; text layer byte-identical pre/post;
  render mean-abs-diff at 72dpi print mean 0.000045 / worst
  0.000096, web mean 0.000164 / worst 0.000469, gate <=0.0005).
- freeze baseline 8/8 SVGs byte-identical, core integrity
  unchanged; freeze diff vs core-pt rc 0, added CJK = 2 x
  U+3000 only (P1 head-line separators).
- p8 compare CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit selftest OK (6 classes fired), 0 flags,
  NEW vs core 0. boxtitle_check 20 titles, 243 body lines,
  0 DEFECT / 0 OBSERVE. spill_sweep 31 boxes, 0 SPILL,
  61 OBSERVE (same as builder/core).
- style_check rc=0: 8 pages, P8 min font 9.75pt, paper
  #fbfaf6, CJK visible 0, badges 141 (A2 44 / B1 69 / B2 28)
  mismatches none. pdf_edge_scan 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical: plain 61,141 B each,
  -layout 120,091 B each; both PDFs 8 pages, 1462.5x2025pt.
  TO-FILL in print text exactly 14.
- Three-way check: stems/match diffs 0 (141 ex/match calls),
  TO-FILL in SVG 14 = core 14, gloss headwords 27/27 present,
  Portuguese explanation residue 0, page lines 8/8.
- Unchanged, as required: Portuguese frozen layer (freeze
  diff + p8 keydiff above), Russian explanation text,
  TO-FILL 14 in place, 150 keys, excerpt.

## New four SHA-256

- text `2026-w53-pt-ru.text.md`, 60,197 B:
  `8e36d3092d8bff2a1c5c6b69f5edb5b49085282456ea6b835c5d7e801d25642a`
- print `A-Lucerna-VOL10.pdf`, 1,176,946 B:
  `8b8e1661d991e17a06582a710191b86365a94e895330924d6f080b7b7712475c`
- web `2026-w53-pt-ru.web.pdf`, 675,232 B:
  `bde43b8ff694b34a9e31d9bde7b23eea0fa57fce5ef37f6c1f6e34c2349728c4`
- ABSTRACT `ABSTRACT.txt`, 805 B:
  `947eb3886362c99385088f10a6d8a44e5761e6350fd3d12f0f1d3cd34d99bad0`

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.
