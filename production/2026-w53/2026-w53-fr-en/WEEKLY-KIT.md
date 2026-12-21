# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · English (en) explanations

- Target fr, reader native en, slug fr-en, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round zero issues).
  Core four SHA recomputed at start, all match KIT/dispatch: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Reference edition: 2026-w52-fr-en (same pair) — furniture, badge, gloss prefix NOTE,
  _D5_READER latin, PDF naming La-Lucerna-VOL10-fr-en.pdf followed from it.
- Only expl.py differs from core (309 keys, English native-written; stem_e1–e5 frozen French
  reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-31]), plus
  svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py, bslib4.py,
  run.py, dump_reg.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-en/map.json (295 literal entries, 312 occurrences, two-phase
  apply_map.py, count-verified before writing; 20 values unchanged by design).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only note
  fields (142) and #150 writing key differ; all answer keys/stems identical.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0, Lens–PSG archive
  Sept 2020 CC0, Serre Chevalier public domain (Domaine public credit retained on P2).
  Captions remain French (core layer, SOP §6), as W52 fr-en.
- TO-FILL: 14 literal markers preserved verbatim (11 items, core KIT table): P1 president's
  wishes 2026-12-31, Île-de-France free transport 2026-12-30; P2 CSA sample 2026-12-27,
  Bison Futé times 2026-12-30, snow 2026-12-28; P3 cinema box office 2027-01-04;
  P4 Ligue 1 results 2027-01-03, Top 14 results 2027-01-03 (P8 cloze repeats the
  weekend-results marker); P5 Coupe de France Clermont/Red Star place 2027-01-08;
  P6 budget promulgation 2026-12-31 ×2 (article + timeline), presidential dates decision
  2027-01-03, Harris sample 2026-12-27. Grep: text.md 14, pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-en.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact against
core text.md); header English. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings. P1-headline ends
  y=1794/1812; P6-ex 2555/2560; P1-quiz 2527/2560; P8-keys 2155/2560.
  Fixes during build: agenda_sub shortened (boxtitle DEFECT ×1 → 0), strapline_mid shortened
  (touched the P1 date line on the card → clear gap). No content*.py change.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 26 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1920.2 pt / 2025 pt
  (footer baseline clear below).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  284 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 0 SPILL /
  103 OBSERVE.
- pdftotext print vs web byte-identical (47,773 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF). Render mean-abs-diff (72 dpi grey) worst page:
  print 9.22e-05, web 2.39e-04, both ≤0.0005. Print PDF 570,258 B (<1 MB), web 317,294 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC + DejaVu Sans
  subsets embedded (fullwidth separators); reader layer Latin (Newsreader), no tofu on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1, footer
  pairing every page; images credited as core, Serre Chevalier PD credit on P2.
- Render lock claimed/released twice by this builder only (atomic mkdir, owner.txt read
  back before rendering, own lock released); memory available 1,291 MB and 1,681 MB at claim.

## Files & SHA256
- 2026-w53-fr-en.text.md — 47,158 B — 3d0a0699fd785167aa86cfb874c9e86389436dd6f3a5e3a07981113467997ee3
- La-Lucerna-VOL10-fr-en.pdf — 570,258 B — 20b215e9b6d150f5cf33cead13ba1a37aebf86c1b61081f4825566a4a83175f1
- La-Lucerna-VOL10-fr-en.web.pdf — 317,294 B — a5e63cae04c91d68316f38af2cc23274e85152a4536041f8d6aa50c8f693cc4f
- ABSTRACT.txt — 312 B — 2862ddf2c42e514eb0d42e1d09ea8deb2ec441c8274a688d6c19c3fe7c41ecb7

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
