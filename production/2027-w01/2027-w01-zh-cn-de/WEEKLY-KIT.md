# WEEKLY-KIT — 2027-w01 zh-cn-de (VOL.11)

## Spec
- Target: Simplified Chinese (zh-cn, mainland-native core); reader native:
  German (de). Issue week 2027-01-04–01-10, VOL.11. 8 pages, A2–B2,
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
- Simplified-Chinese core frozen byte-identical (SC face; never converted
  to/from Traditional); English explanation layer rewritten natively in
  German via map.json/apply_map.py (289 entries, 453 replacements,
  two-phase count-verified; scratch-fanout-zh-cn-de), plus layout
  shortenings (P1 numbers-box dates, P1 Drei Dinge title, P8 Lesen head,
  footer/pairing line to keep added CJK = 0). Masthead badge
  简体中文版 VOL.11 retained; footer CHINESISCHE WOCHENZEITUNG VOL.11 —
  Chinesischer Text, deutsche Erklärungen; page line Seite {n} von 8;
  gloss prefix Anm.｜.
- Fonts: Chinese core Noto Serif/Sans CJK SC face (TTC index 2); German
  layer Newsreader. pdffonts print+web: SC faces + Newsreader +
  UnifrakturMaguntia only, no TC/JP/KR.
- Trend/facts: core KIT + hidden_files/w01/trend-zh-cn.md (unchanged).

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
Edition /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-de
Scratch /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-zh-cn-de
1. run.py -> 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
2. Render under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
   (claimed 2026-12-28T15:26:20Z, MemAvailable 2055 MB >= 500, owner
   verified own, released own lock only): render.py -> cards/*.png +
   raw print PDF; tools/webpdf.py svg <scratch>/web-raw.pdf.
3. Print: tools/flate_to_jpeg.py --quality 80 <print-raw> <print-jpeg>;
   tools/font_dedup.py <print-jpeg> Lucerna-VOL11-zh-cn-de.pdf.
4. Web: tools/flate_to_jpeg.py --quality 80 <web-raw> <web-jpeg>;
   tools/font_dedup.py <web-jpeg> Lucerna-VOL11-zh-cn-de.web.pdf.
5. dump_reg.py --textmd -> 2027-w01-zh-cn-de.text.md.

## Measurements / gates (2026-12-28)
- run.py TOTAL 150 (A2 59/B1 65/B2 26), zero warnings.
- freeze.py baseline 8/8 byte-identical, core untouched; freeze diff
  --strict-cjk: added CJK = 0 (all pages), added Latin 537 strings.
- p8.py compare --total 150: CLEAN, 150/150 noted both sides, keydiff [].
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 62 titles,
  642 body lines, 0 DEFECT/0 OBSERVE/0 marginal (after Drei Dinge fix).
  spill_sweep: 39 boxes, 0 SPILL (132 OBSERVE).
- pdftotext print = web byte-identical, 49,401 B each; pdfinfo 8 pages
  1462.5x2025pt both. Web-vs-print render diff 72dpi mean 0.000435
  (<=0.0005), max page P1 0.001642 (large image downscale, as core).
- P8 answer max baseline 1892.8pt (footer line 1947.0pt), min font
  9.98pt (>=9.75pt).
- Dates/weekdays verified date -d Asia/Shanghai: Jan 4 Mon, 5 Tue,
  7 Thu, 8 Fri, 10 Sun.
- All 8 cards visually inspected: no overflow/overlap/footer intrusion,
  German layer clean, captions match images, CC0 credits present.
- Print PDF 881,235 B (<1 MB); web PDF 718,904 B; text.md 50,050 B;
  ABSTRACT.txt 455 B (German single line, no ASCII double quotes).

## SHA-256
- 2027-w01-zh-cn-de.text.md 50,050 B
  668c3bd5595619d72e586a4713a6db39eca807cee6aff6d92ed240c79e0b76bd
- Lucerna-VOL11-zh-cn-de.pdf 881,235 B
  fb193ad118fbe736abc3e1b3335f03f083e761f6db15c2b38075d4c4927bbb90
- Lucerna-VOL11-zh-cn-de.web.pdf 718,904 B
  88893db1bba9c6594b2201e91bc700e3581bfd3c016aeef151fc246e4ff5c1cd
- ABSTRACT.txt 455 B
  fa92fc2271976423ebef40a0a280468d2644305750df1325d3969f4b75699cb4

## Proofread record
Builder self-proofread round 1 complete; see proofread-round1.md.
Independent round 2 NOT FINAL (7 German-layer items) fixed 2026-12-28,
see FIX-LOG.md; gates re-run green. Not self-certified FINAL; a fresh
full independent round is required before FINAL (SOP section 8), after
the TO-FILL fill. Not inserted/committed/pushed.
