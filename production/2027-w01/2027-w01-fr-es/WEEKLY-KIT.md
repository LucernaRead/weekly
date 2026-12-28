# WEEKLY-KIT — Le Lucerna · French Weekly VOL.11 · Spanish (es) explanations

- Target fr, reader native es, slug fr-es, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start and end, all match KIT/dispatch: text
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B); print
  5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B); web
  d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B); ABSTRACT
  ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
- Reference edition: 2026-w53-fr-es (same pair) — furniture, badge, gloss prefix `Nota — `,
  footer `TEXTO EN FRANCÉS　EXPLICACIONES EN ESPAÑOL`, `Página {n} de 8`,
  `VOL. 11　N.º 11`, _D5_READER latin, PDF naming La-Lucerna-VOL11-fr-es.pdf.
- Only expl.py differs from core (309 keys, Spanish native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2027-01-21]),
  plus svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py,
  bslib4.py, run.py, dump_reg.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-es/map.json (296 literal entries, 317 occurrences, two-phase
  apply_map.py, count-verified before writing; 13 values unchanged by design incl.
  note_wrap, stem_e1–e5, head_micro/head_micro6).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs core: only
  note fields (142) and #150 writing key+note differ; all other answer keys identical.
- Images as core, licences as core KIT: Galeries Lafayette ceiling CC0 (Joe deSousa),
  Serre Chevalier public domain, galette CC0 (Syced), Concarneau port public domain
  (Paul Géniaux, captioned as the port). Captions remain French (core layer, SOP §6),
  as W53 fr-es.
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry January bilan
  2027-02-01; P3 cinema first-weekend entries 2027-01-11; P4 Coupe de France
  Clermont/Red Star place 2027-01-08, weekend results 2027-01-10, Ligue 1 15e j. +
  Top 14 14e j. results 2027-01-03 (P8 cloze repeats the weekend-results marker);
  P5 Clermont/Red Star place 2027-01-08; P6 budget decision/promulgation
  2027-01-21 ×2 (article + calendar). Grep: text.md 9, pdftotext print 9. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-fr-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-es.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md; standalone U+3000 runs dropped, nodes stripped); header Spanish.
ABSTRACT.txt single line, no ASCII double quotes. Dates/weekdays verified with
`TZ='Europe/Paris' date -d` (2027-01-04 Monday … 2027-01-10 Sunday, 2027-01-02
Saturday, 2027-02-09 Tuesday, 2027-01-21 Thursday, 2027-04-11/25 Sundays).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  P1-quiz 2527/2560; P2-ex 2540/2560; P6-ex 2555/2560; P8-keys 2252.5/2560.
  Fixes during build (boxtitle DEFECT ×1 → 0, no content*.py change):
  mots_photo « un monde ouvert — inmenso por explorar » → « — inmenso »;
  self-proof note n_micro6a « Consejo requerido » → « Consejo consultado ».
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 16 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt (PyMuPDF, print PDF).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  288 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  0 SPILL / 110 OBSERVE.
- pdftotext print vs web byte-identical (49,504 B, sha256 aa3cb31e…), unchanged by
  JPEG passthrough q80 (4 images swapped in each PDF). Render mean-abs-diff
  (72 dpi grey) worst page: print 1.64e-04, web 4.66e-04, both ≤0.0005.
  Print PDF 646,048 B (<1 MB), web 336,984 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC + DejaVu
  Sans subsets embedded (fullwidth separators); reader layer Latin (Newsreader),
  no tofu on cards. Both PDFs 8 pages, 1462.5×2025 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core.
- Render lock claimed/released once by this builder for the final render (atomic
  mkdir, owner.txt read back, own lock released; available 1,185 MB at claim,
  ≥500 MB gate). Earlier lock waits timed out twice under contention (one stale
  fr-de lock, pid dead >30 min, was removed by another waiter at the stale mark);
  a first render attempt that started after a lock-wait timeout without the lock
  was stopped immediately and discarded, final cards/PDFs are from the locked run.

## Files & SHA256
- 2027-w01-fr-es.text.md — 48,932 B — 1ad2bbfbe712aad759eabf57ee73b399cef60268b9efb7bb11ad11fe53a70cab
- La-Lucerna-VOL11-fr-es.pdf — 646,048 B — 617a69b427a22e064366982e11482c0cab3b13f17387fdeb40b1e9ca80243d32
- La-Lucerna-VOL11-fr-es.web.pdf — 336,984 B — 101d03afa4a1471d5079aaead075fd2ad553cb8c764dffb11da25d10660e72bb
- ABSTRACT.txt — 509 B — a3b24ee5e98b7de4e160042cfd4ae7c095a2756487d0f132a690eba13782dc82

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
