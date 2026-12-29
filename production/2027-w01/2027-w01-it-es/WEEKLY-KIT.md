# WEEKLY-KIT — La Lucerna · Italian Weekly VOL.11 · Spanish (es) explanations

- Target it, reader native es, slug it-es, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-it (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start and end, all match KIT/dispatch: text
  575fa8f75f267a6ce8988241d8f33d84426c72351a03288a77dac60560ce266b (49,869 B); print
  c5901722efd92e69d566779d5cf0ceeb2af6675762c435895c5bea0bb3c1c6d9 (454,004 B); web
  ba5d545a18028941c9ac2281ab36ded46e343dfe1dd10cf80e669022e0ff47ab (351,490 B); ABSTRACT
  9c540c9c53fd41f6c2a8d0e5f1e30d720ba9ff8e03da6766eb8538111d5571ce (331 B).
- Reference editions: 2027-w01-it-en (same core, map structure/build/gates) and
  2027-w01-fr-es (Spanish furniture: `Nota — ` gloss prefix, footer
  `TEXTOS EN ITALIANO　EXPLICACIONES EN ESPAÑOL`, `Página {n} de 8`).
- Only the explanation layer translated (native Spanish): furniture, glosses, captions/
  credits, exercise types/instructions, all answer notes. Translation map:
  scratch-fanout-it-es/map.json (270 literal entries, 517 occurrences, two-phase
  apply_map.py, count-verified before writing), plus layout fixes: P2/P3/P4 gloss
  shortened, P4 byline shortened, 4 box titles Spanish-only (boxtitle EDGE), P4 match
  option shortened (column overlap seen on card), P8 band Spanish-only.
  Italian core text unchanged (freeze diff removed strings are furniture/captions/notes).
- Exercises 150 (10/18/18/18/18/18/12/38; A2 46 B1 71 B2 33). Registry vs core: only
  note fields (143), type labels and #150 key+note differ; all other answer keys identical.
- Images/licences as core KIT §6 (Duomo CC0, Trieste PD, Pinelli CC0, Sailer PD 1956,
  Mina PD 1960, Hayez PD, Vermeer PD); captions/credits in Spanish.
- TO-FILL: 8 printed occurrences preserved verbatim (core KIT §7 six grouped items:
  Lotteria winners P1; cinema box office P3; Serie A results P4 ×2 + programme line;
  sci/SuperLega results P4; manovra Senate/Gazzetta P6 article + note). None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-it-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-it-es.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
ABSTRACT.txt single line, no ASCII double quotes. Dates/weekdays verified with
`TZ='Europe/Rome' date -d` (2027-01-04 Monday … 2027-01-10 Sunday; Epifanía Wed 6 Jan).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. P4-ex 2573/2580;
  P8-keys 2516/2552; P8 answer min font 9.75 pt (PyMuPDF, print PDF).
- freeze.py baseline: 8/8 core SVGs byte-identical. freeze.py diff core→edition:
  added CJK = 31 chars, all U+3000 furniture separators, no CJK glyphs.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0, keydiff=[].
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 24 titles,
  208 body lines, 0 DEFECT / 0 OBSERVE. spill_sweep: 29 boxes, 0 SPILL / 92 OBSERVE.
- pdftotext -layout print vs web byte-identical (114,204 B), TO-FILL 8 in both.
  JPEG q80 render mean-abs-diff (72 dpi grey) worst page: print 2.36e-05,
  web 2.07e-04, both ≤0.0005. Print PDF 462,599 B (<1 MB), web 360,117 B.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets
  embedded (U+3000 separators); reader layer Latin (Newsreader), no tofu on cards.
  Both PDFs 8 pages, 1462.5×2025 pt.
- Render lock claimed/released by this builder twice (final render try=42,
  avail 2,532 MB ≥500 MB gate, own lock released).
- 8 cards viewed (P4/P8 re-viewed after fixes): no overflow/overlap/footer
  intrusion; footer pairing every page; images match captions/credits as core.

## Files & SHA256
- 2027-w01-it-es.text.md — 51,213 B — 98cd83398bb1ba62653a7f06deabe33daa8bf055ce068377f8dccd935c6c4346
- La-Lucerna-VOL11-it-es.pdf — 462,599 B — dc7b6ec48ca3b483372e7cbff72a448fdfa4542e03e64382bb31cd81d9980c86
- La-Lucerna-VOL11-it-es.web.pdf — 360,117 B — 3f21e098709a71f37e4ccce824c36a137fd458a7bb282445f469b86ddbfef181
- ABSTRACT.txt — 382 B — ce190d69d9e90136fe2db84d09e4db89492711c0309c8333ee576bf49d43ed79

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not published: no insert/commit/push, index.json untouched.
