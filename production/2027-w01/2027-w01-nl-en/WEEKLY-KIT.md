# WEEKLY-KIT — De Lucerna · Dutch Weekly VOL.11 · English (en) explanations

- Target nl, reader native en, slug nl-en, week 2027-01-04–2027-01-10,
  VOL.11, 8 pages, A2–B2. Fan-out of core-nl FINAL (fix round 2).
- Core four SHA recomputed, all match core KIT: text
  6de5e3af08aeb7beab07b16c9bf789f1cb7360fce7db798bd8f640a2ee41b7ee
  (49,933 B); print e8b8ee0de039988e39613ccb98b268821f889a58992d92a2bca2bf7362b63330
  (2,244,470 B); web 8b6ba4d9bd59eb16d6093d78cb7a412943de4c57e6d22a1224957a3c26196ba2
  (793,460 B); ABSTRACT 02099bd886e042ae006bb3917b329e48789bd0dbeb57a64b28228bc4aef8da1c
  (532 B).
- Trend: core trend file hidden_files/w01/trend-nl.md (school/work
  restart Mon 4 Jan, Driekoningen Wed 6 Jan, EK schaatsen +
  Eredivisie Fri 8 Jan, Wie is de Mol? ep.2 Sat 9 Jan); no new trend
  research for the fan-out, explanation layer only.
- Explanation layer translated to English via map.json (257 literal
  entries, 535 occurrences, two-phase apply_map.py in
  scratch-fanout-nl-en, count-verified before writing); svglib
  _D5_READER latin; render.py PDF name nl-en. Dutch core text
  unchanged. Assets byte-identical to core (licences as core KIT:
  Anefo CC0 x5, Nationaal Archief CC0, Berit Wallenberg PD,
  Aaron Burden/Unsplash CC0).
- Exercises 150 (10/18/18/18/18/18/12/38; A2 46 B1 72 B2 32).
- TO-FILL: 9 markers preserved verbatim (T1 x3 P1/P1-brief/P6,
  T3 NK champions, T4 darts champion, T5 Mol eliminee, T6 KNSB
  selection, T7 Eredivisie results, T8 European champions; core
  KIT list). Grep: text.md 9, pdftotext print 9, web 9. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-nl-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> De-Lucerna-VOL11-nl-en.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> De-Lucerna-VOL11-nl-en-web.pdf
```
text.md exported from SVG text runs in document order (re-export
byte-identical). ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze.py diff core→edition: added CJK = 0; added Latin strings 414
  (English explanation layer); removed strings are the Chinese
  explanation layer only.
- p8.py compare: CLEAN, noted 150/150 both, missing=[] extra=0,
  keydiff=[137,138] (translation into English, expected). P8 answer
  min font-size 13.5 (SVG units); last answer baseline y=2535.6
  (footer excluded).
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 25 titles,
  220 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep:
  26 boxes, 0 SPILL / 64 OBSERVE.
- pdftotext print vs web byte-identical (51,250 B each), unchanged by
  flate_to_jpeg q80. Print PDF 848,785 B (<1 MB), web 453,376 B.
  pdfinfo 8 pages both, 1462.5x2025 pt.
- pdffonts web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC subsets embedded with ToUnicode (fullwidth separators and
  TO-FILL brackets); reader layer Latin (Newsreader), no tofu.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge
  pairing visible (DUTCH WEEKLY VOL.11, footer every page); images
  credited as core.
- Render under tools/render.lock.d (atomic mkdir, owner.txt, memory
  gate >=500MB at claim, own lock released after).

## Files & SHA256
- 2027-w01-nl-en.text.md — 50,048 B — 35d29adc29a21001a27e0d1ee438cb37ab5d12c35401325f4bf5ad00ca87d113
- De-Lucerna-VOL11-nl-en.pdf — 848,785 B — e00f9b28579d9733501aac1093086048106ffecb6b84d33a90568fba467714bf
- De-Lucerna-VOL11-nl-en-web.pdf — 453,376 B — f9cebc72b3641a005ba0f252b42e5b00a484da4f9b78bdc374e95f6987cf967c
- ABSTRACT.txt — 491 B — 79e8f49ac008ea9f86fd5de2d70bc572d66843f811edb16230ab226f2feb9f40

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting
independent proofread. Not published: no insert/commit/push,
index.json untouched.
