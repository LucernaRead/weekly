# WEEKLY-KIT — 2027-w01 zh-cn-it (VOL.11)

## Spec
- Target: Simplified Chinese (zh-cn, mainland-native core); reader native:
  Italian (it). Issue week 2027-01-04–01-10, VOL.11. 8 pages, A2–B2,
  150 exercises (A2 59 / B1 65 / B2 26; pages 10/18/18/18/18/18/12/38;
  完成句子 69, 单选 49, 词汇配对 20, 完形单选 11, 写作 1, model 133 chars).
- Source core: /home/hatch/workspace/weekly-git/production/2027-w01/core-zh-cn/
  round3 independent FINAL (zero findings; TO-FILL by design).
  Core four SHA re-verified before building: text
  9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc (49,534 B);
  print 27bd7c64f335e0428b7993334fc172e9983c3a7c24e977986a38cc1c4494e0ac
  (879,701 B); web 0f2c9aa2ceca5ed842ea67205b433157f726ee2dade90b233ea05bc9b2e15e34
  (717,357 B); ABSTRACT
  56b3993bdf2f0e4bf66d66c553d0a0589ef2e5c16bec9337b49ae629e2e02779 (398 B).
- Simplified-Chinese core frozen (SC face; never converted to/from
  Traditional); English explanation layer rewritten natively in Italian
  via map.json (299 entries, 468 replacements, two-phase count-verified;
  scratch-fanout-zh-cn-it), plus layout shortenings (P1 numbers-box dates
  and box titles, P5 Parole chiave, B Completa head, footer separators to
  keep added CJK = 0). Masthead badge 简体中文版 VOL.11 retained; pairing
  TESTI IN CINESE SEMPLIFICATO / SPIEGAZIONI IN ITALIANO; footer
  SETTIMANALE CINESE SEMPLIFICATO — SPIEGAZIONI IN ITALIANO; page line
  Pagina {n} di 8; gloss prefix Nota — (tables.json it column).
- Fonts: Chinese core Noto Serif/Sans CJK SC face (TTC index 2); Italian
  layer Newsreader. pdffonts print+web: SC faces + Newsreader +
  UnifrakturMaguntia only, no TC/JP/KR.
- Trend/facts: core KIT + hidden_files/w01/trend-zh-cn.md (unchanged).
- Images: core CC0 set unchanged (fireworks/shanghai/popcorn/mountain/
  phone/brush/writing + moth), Italian captions, credits retained.

## TO-FILL (printed bridges, byte-identical to core, not pre-filled)
1. TO-FILL-1 x2 (P1/P6, due 2027-01-04) New Year holiday travel total.
2. TO-FILL-2 (P3, 2027-01-04) New Year gala final line-ups/guests.
3. TO-FILL-3 (P3, 2027-01-04) season box office + two films still showing.
4. TO-FILL-4 (P4, 2027-01-10) CBA fixtures check + scores.
5. TO-FILL-5 (P4, 2027-01-04) New Year climb participation.
6. TO-FILL-6 (P5, 2027-01-04) listening-report sharing/hot songs.
7. TO-FILL-7 (P7, 2027-01-11) real reader letters / best writing.

## Build reproduction
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python.
Edition /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-it
Scratch /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-zh-cn-it
1. run.py -> 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
2. Render under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
   (claimed 2026-12-28T16:52:10Z after ~40 min rotation, MemAvailable
   1087 MB >= 500, owner verified own, released own lock only):
   render.py -> cards/*.png + raw print PDF (6,719,853 B);
   tools/webpdf.py svg <scratch>/web-raw.pdf (1,794,457 B).
3. Print: tools/flate_to_jpeg.py --quality 80 <print-raw> <print-jpeg>
   (4,756,522 B); tools/font_dedup.py <print-jpeg> Lucerna-VOL11.pdf.
4. Web: tools/flate_to_jpeg.py --quality 80 <web-raw> <web-jpeg>
   (1,275,715 B); tools/font_dedup.py <web-jpeg> Lucerna-VOL11-web.pdf.
5. dump_reg.py --textmd -> 2027-w01-zh-cn-it.text.md.

## Measurements / gates (2026-12-28)
- run.py TOTAL 150 (A2 59/B1 65/B2 26), zero warnings.
- freeze.py baseline 8/8 byte-identical, core untouched; freeze diff
  --strict-cjk: added CJK = 0 (all pages), added Latin 559 strings.
- p8.py compare --total 150: CLEAN, 150/150 noted both sides, keydiff [].
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 62 titles,
  631 body lines, 0 DEFECT/0 OBSERVE/0 marginal (after Parole chiave fix).
  spill_sweep: 39 boxes, 0 SPILL (137 OBSERVE).
- pdftotext print = web byte-identical, 50,118 B each; pdfinfo 8 pages
  1462.5x2025pt both. Web-vs-print render diff 72dpi mean 0.000435
  (<=0.0005), max page P1 0.001642 (large image downscale, as core).
- P8 answer max baseline 1892.8pt (footer line 1947.0pt), min font
  9.975pt (>=9.75pt).
- Dates/weekdays verified date -d Asia/Shanghai: Jan 4 Mon, 5 Tue,
  7 Thu, 8 Fri, 9 Sat, 10 Sun.
- All 8 cards visually inspected: no overflow/overlap/footer intrusion,
  Italian layer clean, captions match images, CC0 credits present.
- Print PDF 866,571 B (<1 MB); web PDF 704,219 B; text.md 50,815 B;
  ABSTRACT.txt 497 B (Italian single line, no ASCII double quotes).

## SHA-256
- 2027-w01-zh-cn-it.text.md 50,815 B
  7ddd012d69a0e91a9f973f5bc727f053d00cfdda3a2a973e9e77da8b6d7d69cc
- Lucerna-VOL11.pdf 866,571 B
  11ef09d77c4f0f88bcd4e95159519d3f659df3c21a2af4c85925f185487df421
- Lucerna-VOL11-web.pdf 704,219 B
  6aefad00a220e6f87e54b754696c7d17c2ee7faf5a7d3ad4443c8d2ebf4f9810
- ABSTRACT.txt 497 B
  9537737e682457c6aad24b1217c91d3eb533cf8d1e98a43f77c9db478864d5da

## Proofread record
Builder self-proofread round 1 complete; see proofread-round1.md.
Not self-certified FINAL; independent proofread required before FINAL
(SOP section 8), after the TO-FILL fill. Not inserted/committed/pushed.
