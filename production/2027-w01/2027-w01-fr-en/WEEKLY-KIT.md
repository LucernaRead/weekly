# WEEKLY-KIT — Le Lucerna · French Weekly VOL.11 · English (en) explanations

- Target fr, reader native en, slug fr-en, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero findings).
  Core four SHA recomputed at start, all match KIT/dispatch: text
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B); print
  5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B); web
  d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B); ABSTRACT
  ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
- Reference edition: 2026-w53-fr-en (same pair) — furniture, badge, gloss prefix NOTE,
  _D5_READER latin, PDF naming La-Lucerna-VOL11-fr-en.pdf followed from it.
- Trend: core trend file hidden_files/w01/trend-fr.md (rentrée Mon 4 Jan, soldes Wed 6
  five weeks, Epiphany/galette, Coupe de France + Champions Cup 8–10 Jan); no new
  trend research for the fan-out, explanation layer only.
- Only expl.py differs from core (309 keys, English native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2027-01-21]),
  plus svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py,
  bslib4.py, run.py, dump_reg.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-en/map.json (291 literal entries, 312 occurrences, two-phase
  apply_map.py, count-verified before writing; 21 values unchanged by design).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs core: only
  note fields (141) and #150 writing key differ; all answer keys/stems identical.
- Images as core, licences as core KIT: Galeries Lafayette ceiling CC0 (Joe deSousa),
  Serre Chevalier public domain, galette CC0 (Syced), Concarneau port public domain
  (Paul Géniaux). Captions remain French (core layer, SOP §6), as W53 fr-en.
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry January bilan
  2027-02-01; P3 cinema first-weekend entries 2027-01-11; P4 Coupe Clermont/Red Star
  place 2027-01-08, weekend results 2027-01-10, Ligue 1/Top 14 results 2027-01-03
  (P8 cloze repeats the 2027-01-03 marker); P5 Clermont/Red Star place 2027-01-08;
  P6 budget decision/promulgation 2027-01-21 ×2 (article + timeline). Grep: text.md 9,
  pdftotext print 9, web 9. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-fr-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-en.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header English. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings. P1-headline ends
  y=1731/1812; P6-ex 2555/2560; P1-quiz 2527/2560; P8-keys 2155/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 26 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1899.7 pt / 2025 pt
  (footer clear below).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  289 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 0 SPILL /
  102 OBSERVE.
- pdftotext print vs web byte-identical (48,379 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF). Render mean-abs-diff (72 dpi grey) worst page:
  print 0.000164, web 0.000466, both ≤0.0005. Print PDF 644,986 B (<1 MB), web 335,908 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC + DejaVu Sans
  subsets embedded (fullwidth separators); reader layer Latin (Newsreader), no tofu on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge pairing visible P1,
  footer pairing every page; images credited as core, PD credits retained P2/P4.
- Render lock claimed once by this builder (atomic mkdir, owner.txt read back, own lock
  released; avail 981 MB at claim, 982 MB at render). Earlier attempts timed out behind
  a stale fr-de lock (owner pid dead, cleared by another waiter after the 30-minute
  stale rule) and queue contention; no other lock touched.

## Files & SHA256
- 2027-w01-fr-en.text.md — 47,781 B — e528c1735b91b419bbf6cba759f11ae5891e622ff1f7440ff5249172cc248ac7
- La-Lucerna-VOL11-fr-en.pdf — 644,986 B — 40ad0b2bfb579d5c56ebfeb280902afa227963219ce6ee463d5445cec6cea515
- La-Lucerna-VOL11-fr-en.web.pdf — 335,908 B — aaac711759e57b62bb0e3afddca09bc09c87efc0de4b52dff948aa1251652081
- ABSTRACT.txt — 401 B — fecf3dccc51cb91bb48c16257a5d18a7213db67b27409a551728db48910c45ab

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
