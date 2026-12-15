# FIX-LOG — W52 nl-ko fix round (2026-12-15)

Independent proofread round 1 NOT FINAL, 4 findings. Dutch core frozen;
all replacements scoped, single-occurrence, count-asserted. No insert /
commit / push; weekly-direct untouched.

## Fixes
1. text.md head: `# De Lucerna · VOL.9 — 유리집에서 Top 2000으로 (2026년 12월 21–27일)`
   (theme = ABSTRACT first clause, family form as nl-zh-cn). Same-class
   scan: only one text head; ABSTRACT/KIT headings carry no competing
   theme line.
2. P6 chart caption (content56.py capcn): `실제 데이터: 순위 변화(NPO Radio 2).`
   -> `실제 데이터: 지난해와 비교한 순위 변화(NPO Radio 2).`
   (88/2/1/-2 are vs last year; Dutch cap line byte-identical to core).
   Same-class scan: capcn is the only Korean caption; the 8 Dutch photo
   captions are frozen core text. Caption wraps to 2 lines in the box;
   P6 chart ends 692, col3 ends 1487.6, no spill.
3. P8 answer 50 note (content34.py ex50): `NK 스케이팅 12월 27일 Thialf에서 시작`
   -> `NK 스케이팅 12월 27일 시작, 장소는 Thialf` (f+에 junction removed).
   Same-class scan: adjacent-run ink gaps over all 8 SVGs (663 true
   neighbours; glyph xMin/xMax via fontTools BoundsPen, measured advance
   with CJK kern-off per svglib _measure): before 1 negative
   (Thialf|에서 -0.66 px by this measure; proofread measured -1.65 px
   with its bbox method), after 0 negative, min +0.37 px.
   Leak guard: Thialf counts per content file unchanged vs core
   (1/9/1/0/1); P8 reading paragraph (`Lisa woont...`, `Zondag kijk ik
   naar het schaatsen in Thialf.`) byte-unchanged.
4. KIT freeze counts corrected to re-measured final-SVG values:
   added CJK 2,884 = Hangul 2,876 + U+3000 x8; added Latin strings 119
   (proofread measured 2,876/118 pre-fix; +8 CJK = caption +7, note +1;
   +1 Latin = caption wrap fragment). Same-class scan: no other stale
   count/SHA/size in KIT (Measurements + four-SHA updated to this build).

## Rebuild + gates (clean re-render print + web + 8 cards)
- run.py TOTAL 150 (A2 47 / B1 71 / B2 32; pages 10/18/18/18/18/18/12/38),
  zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- Render lock: atomic mkdir + owner.txt (w52-fix-nl-ko), 0.05 s poll,
  claimed after 2,871.6 s, MemAvailable 1,940 MB (>=500 MB gate);
  own lock released after marker check; foreign locks never touched.
- freeze.py diff: added CJK 2,884 (Hangul 2,876 + U+3000 x8), added
  Latin strings 119 (run fragments at CJK boundaries; no new Dutch).
- p8.py compare CLEAN: 150/150, missing=[], extra_count=0, uncertain=[],
  keydiff=[137, 138] (sanctioned). Note-set equal by number.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 461 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 26 boxes, 0 SPILL, 135 OBSERVE.
- TO-FILL 9 verbatim (T1x1 T2x2 T3x2 T4 T5 T6 T7) in text.md, print,
  web; pdftotext print == web byte-identical 52,624 B, raw == slim both.
- Compression q80: print raw 5,361,504 -> q80 2,216,279 -> font_dedup
  874,321 B, render diff mean 0.000083 / worst 0.000125;
  web raw 2,057,613 -> q80 737,102 B, render diff mean 0.000140 /
  worst 0.000291 (both <=0.0005, q85 not needed). Web text layer present.
- pdffonts print/web: Noto Sans/Serif CJK KR only, no SC/TC/JP;
  both 8 pages, 1462.5x2025 pt. P8 last answer baseline y=2535.64,
  footer rule 2596 (unchanged). P6/P8 cards viewed: caption inside box,
  answer 50 clean, no overflow/footer intrusion.

## Four SHA (final)
- text 2026-w52-nl-ko.text.md 54,806 B
  2f3ac156c98561a2dad07ef115c7a467c11d70ae5b86fcfa13a25c937ff19c94
- print De-Lucerna-VOL9.pdf 874,321 B
  e49072db4100da102727fa494eaa09ac8492196cfe53ddd3413fb0d79531872c
- web De-Lucerna-VOL9-web.pdf 737,102 B
  fe4506d80221f656ad21231220ac6a53db10e75a1584d359b01d0c4d99ba2145
- ABSTRACT.txt 660 B (unchanged)
  db80a1cc1d7eedaf4a49aacb2e087d6fac5d720158cf3e7b29ef5b3366040e0f
