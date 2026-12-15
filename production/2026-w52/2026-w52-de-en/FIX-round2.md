# FIX round 2 — 2026-w52-de-en VOL.9

Date: 2026-12-14. Fixer for the single finding in
`proofread-round2-independent.md` (NOT FINAL). No insert/commit/push;
`/home/hatch/workspace/weekly-direct` untouched; core-de untouched
(four SHA re-verified unchanged, see below).

## Finding fixed (1)

P7 FEHLERKLINIK item 3, English note mistranslated the German example
and contradicted the correction.

- Before: “Euro has no plural with -s: one euro, five euros. But:
  die Euros in colloquial speech.”
- After: “After a number, German Euro takes no -s: ein Euro, fünf
  Euro. But: die Euros in colloquial speech.”
- Source: `content7.py` clinic list, third tuple (exactly one
  occurrence replaced). FALSCH/RICHTIG German sentences unchanged.
  No “five euros” remains in source, text export, or either PDF
  pdftotext. The note now shows the German forms ein Euro / fünf Euro.

## Same-class sweep (whole edition)

Line-by-line core-vs-edition diff of all changed explanation strings
in `content12.py`, `content34.py`, `content56.py`, `content7.py`,
`content8.py`, `bslib4.py` (90 substantive changed lines after
excluding pure type/instruction label swaps; log in scratch
`sweep.txt`): bridges/glosses (German headword kept), vocab lists,
etvous boxes, P7 toolbox (German headword kept), P7 phrase summaries,
all four clinic notes, defer line, furniture. No other mistranslation
of a German example form and no other self-contradiction found; no
further change made. Notes on borderline items checked and left as
printed: P7 phrase summary “Glühwein: 4.60 euros on average.” is an
English summary of the amount, not a statement of the German form;
clinic item 2 keeps sinken/steigen in German and only converts the
decimal comma in the English explanation (14.60 / 13.90). Answer
notes are core-frozen German, registry n/page/level/key/note
identical to core 150/150.

## Frozen invariants

- German core text frozen: text-export diff vs pre-fix is only the
  clinic note (2 wrapped lines -> 3 wrapped lines); `reg.json`
  byte-identical to pre-fix; 150 exercises, keys and answer notes
  unchanged.
- TO-FILL: 10 markers, source marker multiset byte-identical to
  core-de (incl. #10 verbatim inside the English defer line);
  10 in text export, 10 in print pdftotext, 10 in web pdftotext.
- ABSTRACT.txt untouched: English, one line, no ASCII double quote,
  409 B, SHA unchanged.
- Core-de four SHA unchanged: text
  `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3`
  44,627 B; print
  `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a`
  602,160 B; web
  `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974`
  312,986 B; ABSTRACT
  `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71`
  295 B.

## Rebuild

`run.py` (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / WARNING) ->
`dump_reg.py` (REG 150) -> render under
`/home/hatch/workspace/weekly-git/tools/render.lock.d` (atomic mkdir
+ owner.txt marker `w52-fix-de-en-r2-84544-1797260753`, claimed
2026-12-14T15:08:46Z after tight polling, MemAvailable 1,797,804 kB
at claim and 1,213,876 kB before webpdf, both >= 500 MB gate;
released only own lock 15:10:28Z) -> `render.py` (8 cards + print
fat 3,326,663 B) -> `tools/webpdf.py` (web raw 924,569 B, 45,105
text bytes) -> `tools/flate_to_jpeg.py --quality 80` for both PDFs
(q80 kept; no q85 needed). Scratch/logs:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-de-en-r2/`.

## Gates (re-run after fix)

- occlusion_audit.py: selftest OK (6 planted classes fired),
  **0 flags**.
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- p8.py compare vs core: **CLEAN**, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], **keydiff=[]** (P8 note-set equal).
- freeze.py diff core->edition: rc=0; added CJK = 6 chars, all
  U+3000 furniture separators; 249 added Latin strings (one more
  than pre-fix 248 because the fixed note wraps to 3 lines).
- pdftotext print vs web: **byte-identical, 45,105 bytes each**
  (plain and -layout cmp-clean). Both PDFs 8 pages,
  1462.5x2025 pts. Web PDF has a text layer (45,105 bytes).
- Render diff (100 dpi, mean-abs-diff vs uncompressed): print
  worst page 0.000091, mean 0.000032; web worst page 0.000331,
  mean 0.000131 — both <= 0.0005 gate at q80.
- P7 card clinic crop viewed: fixed note fits its column (3 lines,
  ends y=2321.88, next-issue box at y=2400), no overlap/clipping.

## New four SHA (this edition)

- `2026-w52-de-en.text.md` — 44,044 B —
  `122ff0ef0efd0022ecc83c0ffc286797d960c1279bf202e6eb45c526f390bcfd`
- `Die-Lucerna-VOL9-de-en.pdf` (print, q80) — 603,751 B —
  `9b584a9ae1760c18a44a285c11c4c1876db0be393cc81b54e797280f98c2defc`
- `Die-Lucerna-VOL9-de-en.web.pdf` (web, q80) — 314,592 B —
  `dd252f083a2dced7de0b81fdb0caf157f43c32861171f0e41c6091c153bea25e`
- `ABSTRACT.txt` (unchanged) — 409 B —
  `3360b6053d29027ebd77fc7f5bd56c645a5a657965856c888fa2cb8ce8df1560`

Per SOP §8.4 a fresh full independent proofread round is still
required before FINAL; this fix does not self-certify FINAL.
