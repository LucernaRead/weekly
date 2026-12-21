# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · German (de) explanations

- Target fr, reader native de, slug fr-de, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match KIT/dispatch: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Reference editions: 2026-w53-fr-en (same family, FINAL) for build/gates; 2026-w53-es-de
  and 2026-w52-fr-de for German furniture. Furniture from tools/tables.json de column
  (tables.py furniture de --target fr --week 2026-w53): badge FRANZÖSISCHER TEXT　
  DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER, footer Le Lucerna　
  FRANZÖSISCHE WOCHENZEITUNG VOL.10　TEXT AUF FRANZÖSISCH　ERKLÄRUNGEN AUF DEUTSCH,
  Seite {n} von 8, gloss prefix HINWEIS　, P8 separator — SEITE {pg} —.
- Only expl.py differs from core (309 keys, German native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-31]),
  plus svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py,
  bslib4.py, run.py, dump_reg.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-de/map.json (291 literal entries, 308 occurrences, two-phase
  apply_map.py, count-verified before writing; 24 values unchanged by design).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only
  note fields (138) and #150 writing key differ; all answer keys/stems identical.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0, Lens–PSG
  archive Sept 2020 CC0, Serre Chevalier public domain (Domaine public credit on P2).
  Captions remain French (core layer, SOP §6), as fr-en.
- Weekday/date pairs verified TZ='Europe/Paris' date -d: 28 Dec Mon … 31 Dec Thu,
  1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 6 Jan Wed, 15 Jan Fri, 28 Jan Thu,
  1 Feb Mon, 18 Apr 2027 Sun.
- Gloss check: every g1–g6 / mots_* French head term (with article) occurs in the
  issue body text (counted against core text.md; tirage au sort / jeu vidéo seen on
  P5 card).
- TO-FILL: 14 literal markers preserved verbatim (11 items, core KIT table): P1
  president's wishes 2026-12-31, Île-de-France free transport 2026-12-30; P2 CSA
  sample 2026-12-27, Bison Futé times 2026-12-30, snow 2026-12-28; P3 cinema box
  office 2027-01-04; P4 Ligue 1 results 2027-01-03, Top 14 results 2027-01-03 (P8
  cloze repeats the weekend-results marker); P5 Coupe de France Clermont/Red Star
  place 2027-01-08; P6 budget promulgation 2026-12-31 ×2 (article + timeline),
  presidential dates decision 2027-01-03, Harris sample 2026-12-27. Grep: text.md
  14, pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-de.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header German. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings (final run4.log).
  Fixes during build: head_comp6 and head_outils shortened (HEAD TOO WIDE ×2 → 0),
  head_asuivre and one mots_photo line shortened (boxtitle DEFECT ×2 → 0).
  No content*.py change.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 30 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra_count=0 uncertain=[],
  keydiff=[150] (translated writing label). P8 answer min font 11.25 pt; last answer
  baseline y=1913.46 pt (bbox bottom 1916.44 pt / 2025 pt), footer baseline 1968 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired, NEW vs core 0). boxtitle_check:
  38 titles, 286 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  0 SPILL / 103 OBSERVE.
- pdftotext print vs web byte-identical (49,018 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF). Render mean-abs-diff (72 dpi grey) worst page:
  print 9.22e-05, web 2.40e-04, both ≤0.0005. Print PDF 574,861 B (<1 MB), web 321,929 B.
- pdffonts web/print: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC +
  DejaVu Sans subsets embedded (fullwidth separators); reader layer Latin
  (Newsreader), no tofu on cards. Both PDFs 8 pages, 1462.5×2025 pt.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core, Serre Chevalier PD credit on P2.
- Render lock claimed/released once by this builder only (atomic mkdir, owner.txt
  read back before rendering, own lock released, available 899 MB at claim).

## Files & SHA256
- 2026-w53-fr-de.text.md — 48,410 B — e44a2586c2e822d208c6657dfa6be0b6bf5605eae581b3aefc25bd01db99ca3b
- La-Lucerna-VOL10-fr-de.pdf — 574,861 B — 18575ae97b8564e9faaf6c61468b7775d47ffbfacdfa093c9e232afcfe1f6f41
- La-Lucerna-VOL10-fr-de.web.pdf — 321,929 B — 991cd86cebc0940a47bdc99b9c4f85917529f244824d8c4c071bd8c6dc2345f3
- ABSTRACT.txt — 471 B — 0b452648fedbbaa56c792f50d250d408518c75f3eb3fcea3e7ee3a4649e41957

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
