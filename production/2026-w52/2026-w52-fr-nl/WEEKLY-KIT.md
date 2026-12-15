# WEEKLY-KIT — Le Lucerna · Frans Weekblad VOL.9 · Dutch (nl) explanations

- Target fr, reader native nl, slug fr-nl, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start and at end, all match dispatch: text 5a437053…8760
  (48,082 B); print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B);
  ABSTRACT f2734450…da3a (338 B). Core untouched.
- Reference edition: 2026-w51-fr-nl (same pair, in weekly-direct production) — furniture,
  badge `TEKSTEN IN HET FRANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
  NEDERLANDSTALIGE LEZERS`, footer pairing, `Pagina {n} van 8`, gloss prefix `Uitleg — `,
  vol_line `VOL. 9　NR. 9`, strapline, _D5_READER latin, PDF naming followed from it.
- Only expl.py differs from core (309 keys, Dutch native-written; stem_e1–e5 frozen French
  reformulation stems byte-identical; chart_note keeps [TO-FILL 2026-12-27]), plus
  svglib.py _D5_READER cjk→latin and render.py print PDF name. content*.py, bslib4.py,
  dump_reg.py, run.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-nl/map.json (292 literal entries, two-phase apply_map.py,
  count-verified on a copy before writing; placeholder pass for substring overlaps).
- Deadline wording checked explicitly: no `vóór`/`voor` + deadline date anywhere in the
  Dutch layer; the parcel line reads `Dinsdag 22 december — de laatste pakketten,
  uiterlijk op deze dag` (uiterlijk op = inclusive, matching the core's
  "le mardi 22 pour l'express" last announced day). French examples shown in original
  form in every gloss/note; no Dutch note contradicts a French stem or key
  (e.g. Q91 note `Even belangrijk (aussi importante)`, Q134 `Prévu que + indicatif`).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). P8 noted set 121/150,
  equal to core (core design, adjudicated compliant).
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27. Grep: text.md 10, SVG 10,
  pdftotext 10 (3 markers wrap the date to the next printed line, as in core).

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-nl
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL9-fr-nl.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> La-Lucerna-VOL9-fr-nl.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web-raw> La-Lucerna-VOL9-fr-nl.web.pdf  # see Measurements
```
text.md exported from SVG text runs in document order (method verified byte-exact against
core text.md body); header Dutch. ABSTRACT.txt single line Dutch, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings (P1-headline ends
  y=1825/1812 same as core, visually clear; P6-ex 2555/2560; P1-quiz 2557/2560;
  P8-keys 2252.5/2560). Fixes during build: head_outils shortened to core form
  `BOÎTE À OUTILS` (HEAD TOO WIDE, same fix as W51 fr-nl); agenda_sub and one
  mots_photo line shortened (boxtitle DEFECT ×2 → 0). No content*.py change.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 14 chars, all U+3000 fullwidth furniture
  separators, no CJK glyphs; added Latin strings 499 (the Dutch layer).
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150] (translated
  writing label). P8 answer min font 11.25 pt; last content bbox bottom 1914.4 pt / 2025 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  280 body lines, 0 DEFECT. spill_sweep: 33 boxes, 0 SPILL / 104 OBSERVE.
- pdftotext print vs web byte-identical (48,385 B each), unchanged by JPEG passthrough.
- Print PDF 833,633 B after flate q80 (from 4,929,287 B), render mean-abs-diff worst page
  0.000137 (≤0.0005). Web PDF 411,319 B: q80 gave worst-page diff 0.000524 (>0.0005 gate),
  so web used q85 under the dispatch pre-authorisation (worst 0.000141, mean 0.000032,
  text layer byte-identical) — fr-family web q85 precedent, recorded here.
- pdffonts web: Newsreader + UnifrakturMaguntia + DejaVuSans + Noto Sans/Serif CJK SC
  subsets embedded (fullwidth separators); reader layer Latin (Newsreader), no tofu on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; P1 pairing badge and every footer
  pairing visible; images credited as core.
- Render lock: first attempt 2 s poll timed out after 20 min under contention (no lock
  touched); second attempt 1 s tight poll claimed and released own lock only;
  memory available 2,827 MB at claim (gate ≥500 MB).

## Files & SHA256
- 2026-w52-fr-nl.text.md — 47,822 B — 4b532f864fe9e352c06c6cdc37831de4e6f6825cb13791dc6cb664bd154c9b58
- La-Lucerna-VOL9-fr-nl.pdf — 833,633 B — 46a551e5ba9c3e2fc31f1ad19da08af2a1fbf5000e678601257a1227491b37b8
- La-Lucerna-VOL9-fr-nl.web.pdf — 411,319 B — 6e2abdc591a1a2f008dc5480e38b2d7560e039cf98e6dec06ab169d269b7f695
- ABSTRACT.txt — 414 B — c28b6a816bb4c3f903f4fe3dd542ab5040368b821acf051104ae8b644cf726e3

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
