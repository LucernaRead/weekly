# WEEKLY-KIT — Le Lucerna · Settimanale francese VOL.10 · Spiegazioni in italiano (it)

- Target fr, reader native it, slug fr-it, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match KIT: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Reference editions: 2026-w52-fr-it (same pair — furniture, badge
  `TESTI IN FRANCESE　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I LETTORI ITALIANI`,
  gloss prefix `Nota — `, _D5_READER latin, PDF naming La-Lucerna-VOL10-fr-it.pdf)
  and 2026-w53-fr-en (same family, build/measurements). Italian furniture also
  checked against tools/tables.py furniture it --target fr (badge/footer/page_line/
  gloss_prefix match verbatim).
- Only expl.py differs from core (309 keys, Italian native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-31]),
  plus svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py,
  bslib4.py, run.py, dump_reg.py byte-identical to core (diff -rq). Translation map:
  scratch-fanout-fr-it/map.json (298 literal entries, 315 occurrences, two-phase
  apply_map.py, count-verified before writing; 17 values unchanged by design).
  Two build fixes in expl.py only: head_outils shortened to STRUMENTI (HEAD TOO WIDE,
  as W52 fr-it), mots_photo monde-ouvert line shortened (boxtitle DEFECT → 0).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). fr excerpt seed already
  set by fr-en; later fr editions verbatim, exercises=150.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0, Lens–PSG
  archive Sept 2020 CC0, Serre Chevalier public domain (Domaine public credit retained
  on P2). Captions remain French (core layer, SOP §6), as W52 fr-it / W53 fr-en.
- TO-FILL: 14 literal markers preserved verbatim (11 items, core KIT table): P1
  president's wishes 2026-12-31, Île-de-France free transport 2026-12-30; P2 CSA
  sample 2026-12-27, Bison Futé times 2026-12-30, snow 2026-12-28; P3 cinema box
  office 2027-01-04; P4 Ligue 1 results 2027-01-03, Top 14 results 2027-01-03 (P8
  cloze repeats the weekend-results marker); P5 Coupe de France Clermont/Red Star
  place 2027-01-08; P6 budget promulgation 2026-12-31 ×2 (article + timeline),
  presidential dates decision 2027-01-03, Harris sample 2026-12-27. Grep: text.md 14,
  pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-it.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header Italian. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings after the two
  expl.py shortenings above. P1-headline ends y=1794/1812; P6-ex 2555/2560;
  P1-quiz 2527/2560; P8-keys 2174/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 29 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt; last content bbox bottom
  1914.4 pt / 2025 pt (footer baseline 1968 pt, clear below).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  284 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 0 SPILL /
  104 OBSERVE.
- pdftotext print vs web byte-identical (48,704 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF). Render mean-abs-diff (72 dpi grey) worst page:
  print 9.22e-05, web 2.40e-04, both ≤0.0005. Print PDF 567,688 B (<1 MB), web 314,772 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC + DejaVu Sans
  subsets embedded (fullwidth separators); reader layer Latin (Newsreader), no tofu on cards.
- Weekdays verified TZ='Europe/Paris' date -d: 28 Dec Mon, 30 Wed, 31 Thu, 1 Jan Fri,
  2 Sat, 3 Sun, 4 Mon, 6 Wed, 15 Fri, 28 Thu, 1 Feb Mon, 18 Apr 2027 Sun.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core, Serre Chevalier PD credit on P2.
- Render lock claimed/released once by this builder only (atomic mkdir, owner.txt read
  back before rendering, own lock released); memory available 1,190 MB at claim.

## Files & SHA256
- 2026-w53-fr-it.text.md — 48,118 B — 4bc4af60b0ad75e1e42430d9112fa122f72450b4709bad3043f33a2e7ce216f0
- La-Lucerna-VOL10-fr-it.pdf — 567,688 B — 4ec49e06af491c7c30608e6710df01e82f39714b8de7c1f0e0b8f6e53aa23bf9
- La-Lucerna-VOL10-fr-it.web.pdf — 314,772 B — 05d80eee87f2eaa7bff7f7669eaa3f3c1110fcf00c0feabfdcf27764f68eb85d
- ABSTRACT.txt — 327 B — e8ead9c7a01367ef45afb13c6862960babbf456bfdabed7d5bef1ae1eaf4090f

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
