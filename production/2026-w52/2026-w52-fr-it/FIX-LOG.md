# FIX-LOG — 2026-w52-fr-it (VOL.9, target fr, reader it)

Takeover fix, 2026-12-14. Source: proofread-round2-independent.md finding 1
(the only finding; NOT FINAL until fixed + fresh independent round).

## State found on takeover
- Predecessor fixer (killed by restart drain) had already edited expl.py
  chart_sub and regenerated svg/ + 2026-w52-fr-it.text.md (14:42–14:43 UTC):
  text 47,867 B, sha256 d0526199…edc91 (pre-fix 47,869 B, 011e8060…ca2b; −2 B
  = "dei"→"i"). Cards/PDFs were still the pre-fix render (print e4bd1d24…3578,
  web dd63ee8a…82c4, matching dispatch pre-fix SHA). ABSTRACT unchanged
  (9bb85ae9…fef4, 311 B). Core-fr four SHA all matched dispatch, untouched.

## Fix
- expl.py chart_sub (P6 calendar box sub-line):
  "Programma previsto, può cambiare — non confonderlo con dei risultati."
  → "Programma previsto, può cambiare — non confonderlo con i risultati."
  (partitive article dei cannot follow preposition con).
- Same-class sweep of all expl.py string literals (Italian layer):
  preposition + partitive/articulated article (dei/delle/degli/dello/della/del
  after con/per/tra/fra/a/in/su/da/di): 0 hits. Unfused di/a/da/in/su +
  article (il/lo/la/i/gli/le): 0 hits. Remaining con/per + article are
  grammatical: "con il comparativo" ×2, "con i risultati" (the fix),
  "PER I LETTORI ITALIANI", "per la vincitrice". No other change needed.
- TO-FILL: 10 markers preserved verbatim (text.md 10, svg/ 10 total,
  pdftotext 10; same slots/dates as core).

## Rebuild (render lock + memory gate)
- Render lock /home/hatch/workspace/weekly-git/tools/render.lock.d claimed
  atomically (mkdir) after 64×5 s foreground polls, owner.txt written,
  MemAvailable 1,448 MB at claim (≥500 MB gate), released by owner only.
- run.py: TOTAL 150 (A2 51 / B1 76 / B2 23; by page 10/15/18/18/17/18/12/42),
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- render.py: 8 cards + print PDF (fat 4,926,055 B) → flate_to_jpeg q80 →
  830,401 B. webpdf.py: web fat 1,443,690 B → flate_to_jpeg q85 (per KIT;
  q80 previously 0.000524 > 0.0005 gate) → 408,094 B.

## Gates re-run (all pass)
- 150 exercises, numbering/levels/pages as registry (run.py above).
- p8.py compare vs core-fr: CLEAN, noted 121/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[150] (translated writing label).
- occlusion_audit.py svg/: selftest OK (6 classes fired), 0 flags.
- boxtitle_check.py: 38 titles, 279 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep.py: 33 boxes, 0 SPILL, 105 OBSERVE.
- freeze.py baseline (core-fr): 8/8 SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition: added CJK = 14 chars, all
  U+3000 fullwidth furniture separators, no CJK glyphs (same as KIT).
- Text layer: pdftotext print vs web byte-identical (48,405 B each; pre-fix
  48,407 B, −2 B from the fix); both PDFs 8 pages; fix line present in
  pdftotext ("…non confonderlo con i risultati.").
- Render diff fat vs compressed (pdftoppm 72 dpi, mean abs diff/255):
  print q80 worst page 0.000038, mean 0.000006; web q85 worst page 0.000056,
  mean 0.000011 — both ≤ 0.0005 gate.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion or
  tofu; P6 calendar sub-line now reads "con i risultati"; badge/footer
  (Pagina N di 8) correct on all pages; images credited as core.

## New four SHA (edition)
- 2026-w52-fr-it.text.md — 47,867 B — d05261997a1e6228864100f1c21ab3ab6830317528a4b7abd49ed590578edc91
- La-Lucerna-VOL9-fr-it.pdf — 830,401 B — fd2a515a3b8bcaf2d7a7c73e17f1b255d7bc2d86dd381c230495e226df184c01
- La-Lucerna-VOL9-fr-it.web.pdf — 408,094 B — 7592b715ce4a55688968bbbf999d01ab2c4720be8d0c2f6b6e9429f888dc052d
- ABSTRACT.txt — 311 B — 9bb85ae9093c5cdafbe495b03fd4a7062deb43f48f3baf351914ca0340cdfef4 (unchanged)

Core-fr re-hashed after fix, all four unchanged vs dispatch (text
5a437053…8760 48,082 B; print c12a1c46…ad7 830,538 B; web d9731dd1…099
393,579 B; ABSTRACT f2734450…da3a 338 B).

Not published: no insert/commit/push; weekly-direct untouched (SOP read only).
Awaiting fresh full independent proofread round.
