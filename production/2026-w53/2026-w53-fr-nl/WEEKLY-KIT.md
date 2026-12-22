# WEEKLY-KIT — Le Lucerna · Frans weekblad VOL.10 · Nederlandse uitleg (nl)

- Target fr, reader native nl, slug fr-nl, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match KIT/dispatch: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Excerpt seed (shared verbatim with fr-en donor, exercises=150): «Cette année, la
  Saint-Sylvestre tombe un jeudi. Le lendemain, vendredi 1er janvier, est un jour
  férié: le week-end dure donc trois jours, jusqu'au dimanche 3 janvier.»
- Furniture verbatim from `tables.py furniture nl --target fr --week 2026-w53`:
  badge «TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
  NEDERLANDSTALIGE LEZERS», footer «Le Lucerna　FRANS WEEKBLAD VOL.10　TEKSTEN IN
  HET FRANS　UITLEG IN HET NEDERLANDS», page_line «Pagina {n} van 8»,
  gloss_prefix «Uitleg — ». Reference edition 2026-w52-fr-nl for head/bridge style.
- Only expl.py differs from core (Dutch native-written explanation layer; stem_e1–e5
  frozen French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-31]), plus svglib.py _D5_READER cjk→latin and render.py print
  PDF name. content*.py, bslib4.py, run.py, dump_reg.py byte-identical to core
  (cmp). Translation map: scratch-fanout-fr-nl/map.json (294 literal entries, 311
  occurrences, two-phase count-verified before writing; 12 keys unchanged by
  design: note_wrap, MICRO-DRILLS ×2, NIVEAU A2/B1/B2, BOÎTE À OUTILS, stem_e1–e5).
  Two post-map shortenings for boxtitle DEFECTs: agenda_sub «Van 28 december tot
  3 januari», mots_photo «un monde ouvert — immens groot».
- Dutch conventions: de/het, verb-second order, Dutch times (20.45 uur), 46%
  without space, 1.605 with thousands dot, dates «vrijdag 1 januari».
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core:
  only note fields (141) and #150 writing key differ; all other keys/stems identical.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0,
  Lens–PSG archive Sept 2020 CC0, Serre Chevalier public domain (Domaine public
  credit retained on P2). Captions remain French (core layer, SOP §6), as fr-en.
- TO-FILL: 14 literal markers preserved verbatim, same order as core (11 items,
  core KIT table): P1 president's wishes 2026-12-31, Île-de-France free transport
  2026-12-30; P2 CSA sample 2026-12-27, Bison Futé times 2026-12-30, snow
  2026-12-28; P3 cinema box office 2027-01-04; P4 Ligue 1 results 2027-01-03,
  Top 14 results 2027-01-03 (P8 cloze repeats the weekend-results marker); P5
  Coupe de France Clermont/Red Star place 2027-01-08; P6 budget promulgation
  2026-12-31 ×2 (article + timeline), presidential dates decision 2027-01-03,
  Harris sample 2026-12-27. Grep: text.md 14, pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-nl.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified
byte-identical against core text.md); header Dutch. ABSTRACT.txt single line,
no ASCII double quotes, exercise framework.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  P1-headline ends y=1794/1812; P6-ex 2555/2560; P1-quiz 2527/2560; P8-keys 2233/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 26 chars, all U+3000 fullwidth furniture
  separators, visible CJK = 0; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both (PRINT_NOTES design, as core/fr-en),
  missing=[] extra=0, keydiff=[150] (translated writing label). p8.py extract:
  noted set 121 of 150. P8 answer min font 11.25 pt; last content bbox bottom
  1920.2 pt / 2025 pt («— Pagina 4 —» separator), footer clear below.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  285 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal (after 2 shortenings above).
  spill_sweep: 33 boxes, 0 SPILL / 105 OBSERVE.
- style_check rc=0: 8 pages, P8 min font 11.25 pt, visible-text CJK 0, badges
  Latin-only, no badge mismatches. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical (48,638 B), unchanged by JPEG passthrough
  q80 (4 images swapped in each PDF). Render mean-abs-diff (72 dpi grey) worst
  page: print 9.22e-05, web 2.39e-04, both ≤0.0005. Print PDF 570,385 B (<1 MB),
  web 317,458 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC +
  DejaVu Sans subsets embedded (fullwidth separators); reader layer Latin
  (Newsreader), no tofu on cards.
- Weekday/date pairs verified with TZ='Europe/Paris' date -d: 2026-12-28 Monday …
  2027-01-03 Sunday, 01-04 Monday, 01-06 Wednesday, 01-09 Saturday, 01-10 Sunday,
  01-15 Friday, 01-28 Thursday, 02-01 Monday, 02-02 Tuesday, 04-18 Sunday,
  05-02 Sunday — all match print (Dutch weekday names in explanation layer).
- Gloss terms are the core's French terms, unchanged; core round 4 verified each
  glossed word occurs in the body text.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core.
- Render lock claimed/released once by this builder only (atomic mkdir, owner.txt
  read back before rendering, own lock released); memory available 1,022 MB at claim.

## Files & SHA256
- 2026-w53-fr-nl.text.md — 48,040 B — 165f0830f150b7de4f91ba73eec1c0c0fc8348c4f2c122203e4ba47cbdefb49c
- La-Lucerna-VOL10-fr-nl.pdf — 570,385 B — e89447bd6f61d7170d385ac881bb47415afc61e41eac3a6c303902eeae610d80
- La-Lucerna-VOL10-fr-nl.web.pdf — 317,458 B — 746841e90db741ce63ed129c7beb18d9300f56b4dac3f39feed3a24ad2a3cb62
- ABSTRACT.txt — 393 B — 76fec931d75ccc9f7b070e7354970a859f74526aede38e5bb73ce791f44b8576

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
