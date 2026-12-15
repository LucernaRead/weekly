# WEEKLY-KIT — W52 zh-tw-nl (VOL.9, 2026-12-21–2026-12-27)

## Edition identity

- Pairing: Traditional Chinese text × Dutch explanations
  (`2026-w52-zh-tw-nl`). Masthead Lucerna, badge
  `繁體中文正文　荷蘭語講解　Tekst in traditioneel Chinees, uitleg in
  het Nederlands`, footer pairing on all 8 pages, `Pagina N van 8`.
- 8 pages, 1462.5 x 2025 pts, 150 exercises (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38; types 單選 67 / 完成句子 54 /
  配對 16 / 完形單選 12 / 寫作 1; MCQ keys A 27 / B 29 / C 23),
  same registry, layout, images and charts as the core.
  P8 model text 132 chars. P8 answer font 9.75pt; per-page minimum
  font pt: P1 12.0, P2–P5/P7 11.62, P6 12.75, P8 9.75.
- Traditional Chinese is native Taiwan/Hong Kong production; never
  converted from Simplified. Explanation layer rewritten natively in
  Dutch; Chinese examples shown in original form. TC font face only
  (pdffonts: NotoSerifCJKtc / NotoSansCJKtc print,
  LucernaNoto*TC web; no SC/JP face), Latin in Newsreader.

## Core (frozen, re-verified 2026-12-14)

`production/2026-w52/core-zh-tw/` FINAL round 4: text
`be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
49,446 B; print
`392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
1,137,577 B; web
`cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
905,689 B; ABSTRACT
`b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`
465 B. All four match dispatch, before and after this build.
Core not modified. TO-FILL 19 carried over verbatim.

## Build method

Translation table map.json (265 mapped explanation strings incl.
5 photo credits + 6 page references, literal replacement,
count-verified two-phase apply) applied to a copy of the core
sources; only the explanation layer changed. Builder was replaced
mid-build (drain); takeover re-ran every gate on current sources,
re-rendered under the render lock, and fixed three residual items:
English `Taiwanese dollars/tijd` -> `Taiwanse dollars/tijd` (5x);
P3 gloss museum-closes -> exhibitions-close (`Expo's in het
Nationaal Paleismuseum sluiten 27 dec.: eerst die.`); P8 note 83
`Nieuwjaarsbalk van de conventionele spoorwegen`. Own scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-nl/`
cleaned after delivery per dispatch.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only,
tight polling.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-nl
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
T=/home/hatch/workspace/weekly-git/tools
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-nl
$PY run.py                 # TOTAL 150, zero warnings
$PY checks.py              # CHECKS PASS
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-nl.text.md "Lucerna — Weekblad in traditioneel Chinees, VOL.9"
$PY $T/occlusion_audit.py svg
$PY $T/boxtitle_check.py .
$PY $T/spill_sweep.py .
$PY $T/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg --edition-svg svg --strict-cjk
$PY $T/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock (atomic mkdir + owner.txt), then:
$PY render.py              # cards/*.png + Lucerna-VOL9-zh-tw-nl.pdf (raw print)
cp Lucerna-VOL9-zh-tw-nl.pdf $S/print-raw.pdf
$PY $T/webpdf.py svg $S/web-raw.pdf
# release own lock, then JPEG passthrough q80 + font dedup (print AND web):
$PY $T/flate_to_jpeg.py --quality 80 $S/print-raw.pdf $S/print-jpeg.pdf
$PY $T/font_dedup.py $S/print-jpeg.pdf Lucerna-VOL9-zh-tw-nl.pdf
$PY $T/flate_to_jpeg.py --quality 80 $S/web-raw.pdf $S/web-jpeg.pdf
$PY $T/font_dedup.py $S/web-jpeg.pdf Lucerna-VOL9-zh-tw-nl-web.pdf
```

## Measurements / gates (2026-12-14)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings.
  Flow ends: P1-lead 1784/1935, P1-quiz 2130/2560, P2 2540/2560,
  P3 2324/2560, P4-main 881/1020, P4-ex 1919/2560, P5 2259/2560,
  P6-main 819/860, P6-ex 2364/2560, P7 a2/b1/b2 1277/1376/1378 of
  1560, P8-ex 856/1050, P8-keys 2301/2560.
- checks.py PASS (8 golden quotes exactly 2x, SIMP_ONLY_HITS [],
  P4 dots [188.0, 864.29, 1371.5], P6 bars [578.1, 782.6, 521.7, 980.0]).
- occlusion_audit 0 flags (positive control fired).
- boxtitle_check 46 titles, 609 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep 0 SPILL (158 OBSERVE, neighbouring column/box text).
- freeze diff --strict-cjk rc=1 ADJUDICATED PASS: added CJK only
  荷蘭語 (badge + footer, 27 multiset), no new target-language text;
  added Latin 471 = Dutch explanation layer (measured 2026-12-15 fix round; earlier KIT count 472 was wrong).
- p8.py compare CLEAN, 150/150 noted both sides, missing=[],
  extra=0, uncertain=[], keydiff=[] (printed keys identical to core).
- TO-FILL 19 markers verbatim (P2x2 2026-12-21, P3x1 2026-12-27,
  P4x13 = 8x 2026-12-20 + 5x 2026-12-27, P5x3 2026-12-26) in SVG,
  text.md and web PDF; none filled or invented.
- Render: lock claimed by tight polling at avail 1598 MB
  (2026-12-14T21:32Z), released after print + web raw; only own
  lock touched.
- Slimming q80 + font_dedup: print raw 7,970,858 -> JPEG 5,741,566
  -> final 1,139,664 B; web raw 2,147,329 -> JPEG 1,666,735 ->
  final 907,778 B. Render diff raw->final (100 dpi, mean abs/255):
  print max 0.000045, web max 0.000205; both ≤0.0005 at q80 (fix round re-measured identical maxima),
  no q85 needed.
- pdftotext -layout byte-identical raw->final for both PDFs
  (print 113,499 B, web 113,500 B after fix round); print vs web differ by one
  masthead centering space only, sorted lines identical. Web PDF
  has a real text layer.
- CJK↔Latin junction scan (PDF ink bboxes, incl. negative gaps):
  1,112 junctions, min gap 0.30 pt, negative 0 (D2 0.12em pad
  inherited from core).
- P8 lowest non-footer bbox bottom 1920.12 pt (origin 1917.54 pt),
  footer rule at 1947.0 pt; no footer collision.
- All 8 cards visually inspected in full: no overflow, overlap,
  footer collision or broken Dutch wraps; captions match images
  (harbour.jpg is the c.1920 public-domain photo, caption says so).

## Translation decisions

- 連假 = drie vrije dagen achter elkaar / vrije dagen (never
  feestdagen; 26–27 Dec weekend not holidays); 公眾假期 =
  officiële feestdag; Hong Kong 25 + 27 Dec (Christmas + first
  Sunday after Christmas) kept distinct in ABSTRACT and glosses.
- Deadlines inclusive with both carriers' times: uiterlijk op
  23 dec. om 17.00 uur (T-Cat), uiterlijk op 22 dec. om 17.00 uur
  (7-ELEVEN), arrival uiterlijk op 24 dec.
- Currency Taiwanse dollars (never NT$/bare dollars); HK$ 1.280
  kept as in core/siblings. Dutch number/time format: 9.000,
  28.000, 4,8 miljoen, 356.738 km, 1.280, 6.30/9.28/17.00/00.00 uur.
- 故宮博物院 = Nationaal Paleismuseum (exhibitions close, not the
  museum); 台鐵 = conventionele spoorwegen (van Taiwan), never bare
  spoorwegen; 高鐵 = hogesnelheidstrein, never TGV; 加班車 = extra
  treinen, New Year 28 = extra treinen na de aftelling.
- HBL 八強 = acht jongensteams door (advancing, not laatste acht);
  girls' 27 Dec close = sluiten af, not finale; 冠軍/完賽人數 =
  kampioenen en aantal finishers. Answer 66 scope in full: eerste
  Japanse soloartiest met een soloconcert in de Taipei Dome.
- Christmas Eve extension: in de nacht van 24 op 25 dec. open tot
  1.30 uur. Solstice and Christmas Eve both inside exam period.
  P7 heads: A2 Vrije dagen, B1 Reis, examen (booking + exams),
  B2 Twee woordlijsten.
- 自由座 = niet-genummerde stoel, geen reservering nodig (no
  free-seat contradiction). Answer notes not weakened (26 nov. om
  00.00 uur; dalen tot 14 graden; normaal tot warmer; 907 treinen
  in vijf dagen). 聖誕大餐 = feestmaal / kerstavonddiner.
  《沙丘：第三部》 Taiwan Shaqiu, derde deel vs Hongkong Shaqiu
  Hanzhan, derde hoofdstuk. 福袋 = gelukszakken. Marathon full
  (max. 9.000, 6.30 uur) vs half (19.000, 7.00 uur) distinguished.
- Photo credits Dutch: Foto: … — publiek domein / CC0.
  text.md H1 in Dutch; export-template English page headings
  retained, as in sibling editions.

## TO-FILL list (19 markers, fill after the dates)

1. Daily weather 2026-12-21–27 (P2).
2. Taipei Marathon champions / finisher count (P4).
3. HBL boys last eight (P4).
4. HBL girls progress to 2026-12-27 (P4).
5. Christmasland closing attendance (P3/P4).
6. First-night setlists, both domes (P5).

## Files (four SHA)

- `2026-w52-zh-tw-nl.text.md`
  `0909549025e8c1879d8e32e1499c7943ed2143a75cf924665fa1c3a666613106`
  51,536 B
- `Lucerna-VOL9-zh-tw-nl.pdf`
  `e42c6e42e6620088564b388f71ed519a944359d881734ac241649b010f740737`
  1,139,761 B
- `Lucerna-VOL9-zh-tw-nl-web.pdf`
  `4ec26b1a3b2671f24b8802024b88ca9dd272b29fbdf363a8746273f2ebbd0392`
  907,870 B
- `ABSTRACT.txt` (Dutch, one line, no ASCII double quotes)
  `0dd0f8833d957485e843904d2a607f7312b94f4839993febdf04b84313c93e17`
  603 B

## Proofread record

- Round 1 self-proofread + takeover addendum: `proofread-round1.md`
  — READY FOR INDEPENDENT PROOFREAD (builder does not
  self-certify FINAL).
- Round 2 independent: `proofread-round2-independent.md` — NOT FINAL,
  3 Dutch items (Cadeaubudgetten; Neem vier dagen verlof;
  met-verlof overbruggen x3) + KIT Latin count 472->471.
  Fix round 2026-12-15: all applied count-verified, same-class sweep
  clean, re-rendered under render lock (avail 1075 MB), all gates
  re-run (see FIX-LOG.md). Awaiting fresh independent round;
  fixer does not self-certify FINAL.
- No insert / commit / push by builder/fixer.
