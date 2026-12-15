# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=es, reader=ja). 8 pages, 150 exercises, A2–B2.
Built 2026-12-14 by the W52 fanout-es-ja builder; render + KIT completed
2026-12-15 by takeover builder. No insert, no commit, no push.
Spanish core frozen from core-es (FINAL); only the explanation layer is
Japanese (glosses, notes, furniture, answer notes, instructions).
TO-FILL slots and the 29-N proclamation wording are verbatim; no party
seats printed as official.

## Spec
- Masthead VOL.9, week of 21–27 December 2026. Pairing visible:
  スペイン語の本文・日本語の解説 (masthead) and footer
  本文はスペイン語　解説は日本語 on every page.
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 48 /
  B1 74 / B2 28. P8 model text 89 words. P8 answers minimum font
  10.12pt; last answer baseline SVG y=2551.30, footer rule y=2596,
  clearance 44.70px.
- Contents identical to the core: P1 El Gordo Tue 22 9:00 Teatro Real;
  P2 Christmas at home (Nochebuena, OCU table +8.6%, Reyes letter);
  P3 «Corazonada» advert, markets, cinema; P4 La Liga matchday 17 and
  Christmas break, San Silvestre; P5 second-hand presents, surveys,
  Stranger Things vol. 2 Fri 25; P6 new Cortes Wed 23 10:00, 29-N
  proclamation status (not complete at 14 Dec close; no party seats
  printed as official), lottery odds and tax; P7 future simple /
  compartir + me gustaría / cuando + subjunctive, word of the week
  compartir, editor example letter + disclosure, 8 sentences quoted
  from this issue, VOL.10 preview; P8 assessment + all answers.
- Japanese layer native-written; shortenings preserve qualifiers,
  scope, denominators and modality (56% 検討, 42.7% denominator
  18–24歳, 31% 買い物のどこかの段階, 73% 今も実店舗 OBS, OCU
  17品目・7都市・11月末・全国一律ではない, proclamación
  12月14日の締め切り時点で未完了, tax 税引き後 per-décimo,
  décimo 宝くじの10分の1券, 締め切りまでに含当日).

## TO-FILL (10 spots, verbatim from the core)
1. P1 El Gordo winning number and place of sale (SELAE, after Tue 22).
2. P2 king's message theme (Thu 24 21:00, Casa Real text only).
3. P2 OCU third price check before Nochebuena (with its date).
4. P3 Jumanji opening-weekend box office (distributor figures).
5. P4 matchday 17 results incl. Athletic–Betis (3 spots: article,
   results box, table note; LaLiga official).
6. P4 San Silvestre Salmantina results (Sun 27).
7. P6 29-N proclamation date and official publication (specialist
   fill task; this edition only mirrors the status).
8. P6 Congreso and Senado presidents (after Wed 23 sitting).
Counts: SVG 10, text.md 10, pdftotext print 10, web 10.

## Target identity (fan-out proof)
- Core four SHA-256 re-verified, all matched core KIT: text
  57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f,
  print b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57,
  web be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86,
  ABSTRACT 4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988.
- freeze.py baseline: core 8/8 SVG byte-identical, core integrity intact.
- freeze.py diff core→edition: added CJK 3,773 chars = Japanese
  explanation layer; added Latin strings 105 adjudicated as
  gloss-term fragments / P8 reflow (incl. SNS in Japanese layer).
- Registry vs core: keys identical except reader-language translation
  keys 137/138 and writing label 150. Notes changed 141/150.
- p8.py compare: CLEAN, 150/150 both, missing=[] extra=0,
  keydiff=[137,138] (note-set equality).
- Non-euc_jp kanji in sources: 0. Kinsoku line-start scan: 4 hits,
  all same-line x-gap artifacts verified in SVG coordinates.

## Build / repro commands
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
# render under tools/render.lock.d atomic mkdir + owner.txt, memory
# gate available >=500MB, tight poll, release only own lock:
# render.py does cards PNG, print raw -> flate_to_jpeg q80 ->
# font_dedup -> La-Lucerna-VOL9-es-ja.pdf; webpdf.py web raw ->
# flate_to_jpeg q85 -> La-Lucerna-VOL9-es-ja-web.pdf (q85, see below).
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w52/core-es --core-svg production/2026-w52/core-es/svg --out <scratch>/freeze-baseline-takeover
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-ja/svg --json <scratch>/freeze-diff-takeover.json
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-ja/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-ja/svg --core production/2026-w52/core-es/svg --json <scratch>/occlusion-takeover.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-ja --json-dir <scratch>
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-ja --json-dir <scratch>
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-ja/La-Lucerna-VOL9-es-ja.pdf production/2026-w52/2026-w52-es-ja/svg
pdftotext La-Lucerna-VOL9-es-ja.pdf print.txt
pdftotext La-Lucerna-VOL9-es-ja-web.pdf web.txt   # byte-identical
```
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-ja/
(map.json 280 entries / 495 replacements, apply_map.py, logs, gate JSON,
print-raw.pdf, web-raw.pdf).

## Measurements
- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 89.
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs
  core 0. boxtitle_check: 47 titles, 549 body lines, 0 DEFECT.
  spill_sweep: 38 boxes, 191 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 138 mismatch 0;
  font minima P1/P3/P5/P7 11.62pt, P2/P4/P6 12.75pt, P8 10.12pt.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- Dates/weekdays verified `TZ='Europe/Madrid' date -d`: 21 Mon –
  27 Sun, 28 Mon, 31 Thu, 2027-01-05 Tue, 01-06 Wed, 2027-03-22 Mon.
- pdftotext print vs web byte-identical, 58,942 bytes; web raw vs
  web final text byte-identical. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF La-Lucerna-VOL9-es-ja.pdf: 751,742 B (raw 8,823,379 ->
  flate q80 8,246,491 -> font_dedup 751,742, 4 CJKjp families merged);
  render mean-abs-diff raw vs final worst page 0.000056.
- Web PDF La-Lucerna-VOL9-es-ja-web.pdf: 867,095 B (raw 1,000,037 ->
  flate_to_jpeg q85 867,095); render mean-abs-diff raw vs final
  worst page 0.000039 (≤0.0005 gate), text layer byte-identical.
  q85 recorded here per dispatch (JP editions exceed gate at q80).
- pdffonts print/web: NotoSans/Serif CJK JP (jp) subsets only,
  0 SC/TC/KR faces; Latin Newsreader, masthead UnifrakturMaguntia;
  web Lucerna* subsets. Japanese glyph forms verified on cards.
- 8 cards viewed (takeover, 2026-12-15): no overflow/overlap/footer
  intrusion; badge P1 and footer pairing visible every page;
  images credited as core (PD Teatro Real 1890, book of hours,
  swan pen; editorial line illustrations P3/P5 labelled).
- Render lock: predecessor timed out under contention; takeover
  claimed atomically 2026-12-15T07:24:07Z after 5,839,103 tight
  polls (avail 685MB ≥500MB; one earlier claim released on memory
  gate 444MB), render rc=0, own lock released. No other lock touched.

## Files & SHA256
- 2026-w52-es-ja.text.md — 58,580 B — 2914e9cc542d727c2d035d36da3c1e525768e9b0419987215c509bf6b73b983e
- La-Lucerna-VOL9-es-ja.pdf — 751,742 B — 39ce14a889433742263c79a40b47484a7b17251c2f7a16bc52f14b36c8a7354b
- La-Lucerna-VOL9-es-ja-web.pdf — 867,095 B — 5234124d9d2cf35402626112e17a022d30d3065b7ff022d318a4ffecc68dc332
- ABSTRACT.txt — 438 B — 909f2b846c6a339245bbc894e83d9dc94921b6272af7989c7ba9c1d1e26a8cb3
  (Japanese single line, no ASCII double quotes)

## Proofread
proofread-round1.md: builder self-check (not FINAL).
proofread-independent-round1.md: NOT FINAL, 10 Japanese-layer items.
Fix round 2026-12-15 (predecessor + takeover): all 10 fixed in the
Japanese layer only, Spanish frozen (Q139 tense/scope + P2 en un año,
P3 ¿Y tú? yes/no, colapsar ダウン x3, Q101-103 future modality,
Q132 una Navidad, Q118 56% 検討, Q140 pactar 合意, Q22/Q84/Q92,
P1 CIFRAS 1,807 restored, P1 tocar nos toca example); same-class
sweep clean (崩壊/だろう/交渉しなければならない = 0). Rebuilt TOTAL
150 zero warnings; gates re-run: freeze baseline 8/8, diff added CJK
3,773 / Latin 105, p8 CLEAN keydiff=[137,138], occlusion 0 flags,
boxtitle 47/549 0 DEFECT, spill 38 boxes 0 SPILL, style rc=0
(P8 min 10.12pt), pdftotext print=web 58,942 B, TO-FILL 10 in
text/SVG/print/web, JP faces only. Render lock claimed avail 947MB,
rc=0, own lock released; 8 cards re-viewed clean. Awaiting
independent re-proofread.
