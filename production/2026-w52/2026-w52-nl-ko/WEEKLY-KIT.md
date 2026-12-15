# WEEKLY-KIT — W52 nl-ko, De Lucerna VOL.9 (21–27 December 2026)

Fan-out edition (target nl x reader ko). 8 pages, 150 exercises, A2-B2.
Built 2026-12-14/15. Dutch core layer frozen from core-nl; only the
explanation layer is Korean (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations), written natively
for Korean readers. Sanctioned exceptions: translation keys 137/138 in
Korean, stems 139/140 in Korean with Dutch keys frozen, writing key
150 in Korean (registry keydiff [137, 138, 150]; p8 printed-key diff
[137, 138]). TO-FILL markers kept verbatim (9 printed: T1x1, T2x2, T3x2,
T4, T5, T6, T7). Not published; independent proofread required.
Qualifiers kept: tot en met 3 januari = 1월 3일까지(3일 포함);
kerstvakantie always 크리스마스 방학; feestdag = 공휴일 (never 연휴);
Top 2000 제28회 (edition, not anniversary); F1만 허용 with the
lightest-kind list in the golden sentence; avondticket 16:00부터 입장,
12월 31일 없음; meeste winkels = 대부분 가게; winterstop = 겨울 휴식기.

## Core verification
Core FINAL (proofread-round3-independent.md, zero findings). Four SHA
recomputed at start and matched dispatch: text
0d6a19436e56e4ec1042705b0ae423cb1ae6df8e2c8864d61865f72c108c0e40
(49,537 B); print
bcfa72d20dd3d09723cecc3f84f6c3c2f420d36112d1c714bba4b4f0bd31ccbe
(2,245,521 B); web
fcbff0771a7318386887cf22a387ffd8977b57659f56061439651f5b42c8a507
(833,579 B); ABSTRACT
93bce39772fb265a945aa330058d9385d1b5e5ea5c17c452d844e8fbaca93176
(506 B). Contents, TO-FILL T1-T7, W51 promises and image credits as in
core-nl WEEKLY-KIT (unchanged). Edition dir did not exist; created fresh.

## Contents (same as core)
P1 A2 Glazen Huis closes Thu 24 Dec 20:00, Openingsshow 23:00, Top 2000
from Fri 25 Dec 00:00 (ex 1-10). P2 A2 two Christmas days, gourmetten,
solstice Mon 21 Dec 21:50 (11-28). P3 A2->B1 Top 2000 top 10, Jolene
98->10, markets/Light Festival (29-46). P4 B1 Eredivisie MD16 results,
NK Thialf 27-28 Dec, WK darts (47-64). P5 B1 Winter Efteling evening
ticket, short-film day, Robinson, Winter Vol Liefde (65-82). P6 B2
fireworks ban + Belastingplan, real-data chart (83-100). P7 A2/B1/B2
Christmas words, ordinals, als-sentences, clinic, letters, golden
sentences, VOL.10 preview (101-112). P8 assessment + answers
(113-150); model text 92 words.

## Registry
TOTAL 150. Levels A2 47, B1 71, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: 문장 완성 64, 객관식 45, 단어 짝짓기 8, 옳고 그름 판단 7,
문장 만들기 8, 빈칸 채우기 13, 번역 4, 쓰기 1.

## TO-FILL (9 printed markers, verbatim from core)
T1 Serious Request final amount, due Thu 24 Dec 20:00, NPO 3FM (P1).
T2 Belastingplan Eerste Kamer vote, due Tue 15 Dec, eerstekamer.nl
37.022 (P1 briefs, P6). T3 Van Dale Woord van het Jaar, due Tue 15 Dec
(P2, P7). T4 Dutch-language songs in full Top 2000, list 14 Dec,
nporadio2.nl (P3). T5 Eredivisie standings after MD17, due Sun 20 Dec,
eredivisie.nl (P4). T6 NK day-1 leaders, due Sun 27 Dec, schaatsen.nl
(P4). T7 Dutch darts players into round 3, due Wed 23 Dec (P4).

## Fonts
KR face only: svglib _kr_index (Noto Serif/Sans CJK KR, never SC/TC/JP),
_D5_READER=cjk (Latin in Newsreader, Korean in Noto Sans/Serif CJK KR),
_measure kern-off matching CairoSVG full-em advance, kinsoku wrap,
D2 trailing-space fix ported from nl-ja build. pdffonts print/web:
Noto Sans/Serif CJK KR (kr) only, no SC/TC/JP.

## Build / repro commands
Scratch: hidden_files/w52/scratch-fanout-nl-ko/ (map.json 253 entries,
497 replacements + apply_map.py two-phase count-verified; export_text.py
stub export; render_driver.py atomic lock + memory gate, 0.05 s tight
poll; gate logs). Edition sources verified == core sources + map
exactly (except svglib, above).
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-nl-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver.py  # render.py + tools/webpdf.py under lock
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-q80.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-q80.pdf De-Lucerna-VOL9.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf De-Lucerna-VOL9-web.pdf
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-nl/svg --edition-svg ../production/2026-w52/2026-w52-nl-ko/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w52/2026-w52-nl-ko/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-nl-ko/svg --core ../production/2026-w52/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-nl-ko --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-nl-ko --json-dir <scratch>
```

## Measurements (final build, fix round 2026-12-15)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flows: P1-headline 1465/1828, P1-quiz 2491/2560, P2-feature 1462/1540,
  P3-feature 1490/1540, P4-feature 1407/1560, P5-main 1358/1560,
  P5-ex 2435/2580, P6-main 1289/1560, P7 col3 ends 1890.0,
  P8-keys cursor 2429/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2535.64,
  footer rule y=2596, clearance 60.4 px. Answers min font 13.5 SVG
  units = 10.125 pt.
- freeze diff: added CJK 2,884 chars = Hangul 2,876 + U+3000 x8 (Korean
  explanation layer); added Latin strings 119, adjudicated run
  fragments split at CJK boundaries (Dutch headwords, numbers,
  furniture) - no new Dutch core text; removed strings are the Chinese
  explanation layer only.
- p8 extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] (sanctioned translation keys).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (build 1 had
  2 flags from P1 box title, fixed - see SYNC-LOG). boxtitle: 35 titles,
  461 body lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes, 0 SPILL,
  135 OBSERVE.
- Render lock claimed atomically (mkdir + owner.txt marker
  w52-fix-nl-ko) at 0.05 s tight poll after 2,871.6 s,
  MemAvailable 1,940 MB at claim (>=500 MB gate); own lock released
  after marker check; foreign locks never touched.
- Print PDF raw 5,361,504 B -> flate_to_jpeg q80 2,216,279 B ->
  font_dedup (4 CJKkr families merged) 874,321 B.
  Web PDF raw 2,057,613 B -> flate_to_jpeg q80 737,102 B.
  Render diff raw vs slim (72 dpi mean-abs): print mean 0.000083,
  worst page 0.000125; web q80 mean 0.000140, worst page 0.000291
  (both <=0.0005; q85 not needed).
- pdftotext print == web byte-identical, 52,624 B each; raw vs slim
  text also byte-identical both PDFs; text layer present; TO-FILL 9
  in print, web, SVG and text.md; both 8 pages, 1462.5x2025 pt.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (14 Mon, 15 Tue,
  21 Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon; 3 Jan Sun,
  4 Jan Mon) - all match print + ABSTRACT.
- 8 cards viewed: no overflow/overlap/footer intrusion; KR glyph
  forms correct; badge/footer pairing visible every page
  (네덜란드어 본문　한국어 해설 + N / 8 페이지).
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w52-nl-ko.text.md 54,806 B
  2f3ac156c98561a2dad07ef115c7a467c11d70ae5b86fcfa13a25c937ff19c94
- print De-Lucerna-VOL9.pdf 874,321 B
  e49072db4100da102727fa494eaa09ac8492196cfe53ddd3413fb0d79531872c
- web De-Lucerna-VOL9-web.pdf 737,102 B
  fe4506d80221f656ad21231220ac6a53db10e75a1584d359b01d0c4d99ba2145
- ABSTRACT.txt 660 B (Korean, single line, no ASCII double quotes)
  db80a1cc1d7eedaf4a49aacb2e087d6fac5d720158cf3e7b29ef5b3366040e0f

## Fix round (independent proofread round 1, NOT FINAL x4)
See FIX-LOG.md. (1) text.md head now carries the theme
"유리집에서 Top 2000으로" (ABSTRACT first clause, family form).
(2) P6 chart caption restored the comparison anchor:
"실제 데이터: 지난해와 비교한 순위 변화(NPO Radio 2)."
(3) P8 answer 50 note rewritten "NK 스케이팅 12월 27일 시작, 장소는 Thialf"
(no f+에 junction); adjacent-run ink-gap scan (663 true neighbours,
glyph xMin/xMax, CJK kern-off measurement) 0 negative, min +0.37 px
(was 1 negative, Thialf|에서 -0.66 px by this measure).
(4) freeze counts above are the re-measured values (2,884 / 119).
Dutch core text untouched (scoped single-occurrence replacements;
Thialf counts per file and the P8 reading paragraph unchanged).
Clean re-render print+web+8 cards; all gates re-run, see FIX-LOG.md.

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL9.pdf, De-Lucerna-VOL9-web.pdf, 2026-w52-nl-ko.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md, proofread-independent-round1.md, FIX-LOG.md.
No git operations; index.json untouched; nothing published.
