# WEEKLY-KIT — 2027-w01 zh-cn-nl (VOL.11)

## Spec
- Target: Simplified Chinese (zh-cn, mainland-native core); reader native:
  Dutch (nl). Issue week 2027-01-04–01-10, VOL.11. 8 pages, A2–B2,
  150 exercises (A2 59 / B1 65 / B2 26; pages 10/18/18/18/18/18/12/38;
  完成句子 69, 单选 49, 词汇配对 20, 完形单选 11, 写作 1, model 133 chars).
- Source core: /home/hatch/workspace/weekly-git/production/2027-w01/core-zh-cn/
  Core four SHA re-verified before building: text
  9a90fed8c0285543a4fbc6f9de5bda3ba1739bad9e2662af1bb752fffd509fcc (49,534 B);
  print 27bd7c64f335e0428b7993334fc172e9983c3a7c24e977986a38cc1c4494e0ac
  (879,701 B); web 0f2c9aa2ceca5ed842ea67205b433157f726ee2dade90b233ea05bc9b2e15e34
  (717,357 B); ABSTRACT
  56b3993bdf2f0e4bf66d66c553d0a0589ef2e5c16bec9337b49ae629e2e02779 (398 B).
- Simplified-Chinese core frozen byte-identical (SC face; never converted
  to/from Traditional); English explanation layer rewritten natively in
  Dutch via map.json/apply_map.py (288 entries, 452 replacements,
  two-phase count-verified, plus 1 missed note 3 procentpunten and layout
  shortenings: P1 numbers-box dates, P1 Drie dingen title, P4
  Wedstrijdwoorden, P5 Weekwoorden, P8 Vragen head, badge/footer lines
  to keep added CJK = 0; scratch-fanout-zh-cn-nl). Masthead badge
  简体中文正文 Nederlandse uitleg — TEKSTEN IN HET CHINEES
  (VEREENVOUDIGD) UITLEG IN HET NEDERLANDS; footer CHINEES WEEKBLAD
  VOL.11 — Chinese tekst, Nederlandse uitleg; page line Pagina {n} van 8;
  gloss prefix Uitleg — .
- Fonts: Chinese core Noto Serif/Sans CJK SC face (TTC index 2); Dutch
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
Edition /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-nl
Scratch /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-zh-cn-nl
Build ran in scratch copy (build/, OUT/BASE repointed to scratch), never
in the edition dir; svg/cards/text/PDFs copied back.
1. run.py -> 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
2. Render under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
   (claimed 2026-12-28T18:36:11Z, MemAvailable 2577 MB >= 500, owner
   fanout-zh-cn-nl-w01 verified own, released own lock only):
   render.py -> cards/*.png + raw print PDF;
   tools/webpdf.py svg <scratch>/web-raw.pdf.
3. Print: tools/flate_to_jpeg.py --quality 80 <print-raw> <print-jpeg>;
   tools/font_dedup.py <print-jpeg> Lucerna-VOL11-zh-cn-nl.pdf.
4. Web: tools/flate_to_jpeg.py --quality 80 <web-raw> <web-jpeg>;
   tools/font_dedup.py <web-jpeg> Lucerna-VOL11-zh-cn-nl.web.pdf.
5. dump_reg.py --textmd -> 2027-w01-zh-cn-nl.text.md.

## Measurements / gates (2026-12-28)
- run.py TOTAL 150 (A2 59/B1 65/B2 26), zero warnings.
- freeze.py baseline 8/8 byte-identical, core untouched; freeze diff
  --strict-cjk: added CJK = 0 (all pages), added Latin 531 strings.
- p8.py compare --total 150: CLEAN, 150/150 noted both sides, keydiff [].
- occlusion_audit: selftest OK, 0 flags. boxtitle_check: 62 titles,
  632 body lines, 0 DEFECT/0 OBSERVE/0 marginal. spill_sweep: 39 boxes,
  0 SPILL (132 OBSERVE).
- pdftotext print = web byte-identical, 49,628 B each (post round-3 fix); pdfinfo 8 pages
  1462.5x2025pt both. Web-vs-print render diff 72dpi mean 0.000405
  (<=0.0005), max page P1 0.001609 (large image downscale, as core).
- P8 answer max bbox bottom above footer 1895.6pt (footer line 1947.0pt),
  min font 9.98pt (>=9.75pt).
- Dates/weekdays verified date -d Asia/Shanghai: Jan 4 Mon, 5 Tue,
  7 Thu, 8 Fri, 9 Sat, 10 Sun, 14 Thu, 15 Fri, 20 Wed.
- All 8 cards visually inspected: no overflow/overlap/footer intrusion,
  Dutch layer clean, captions match images, CC0 credits present.
- Print PDF 876,384 B (<1 MB); web PDF 714,026 B; text.md 50,272 B;
  ABSTRACT.txt 465 B (Dutch single line, no ASCII double quotes).

## SHA-256
- 2027-w01-zh-cn-nl.text.md 50,272 B
  47397fb53fb047b761fd91def67d1922eecf1039c0bd4d38fa252a12786bb4d6
- Lucerna-VOL11-zh-cn-nl.pdf 876,384 B
  759852078a6fdac3d3cc74c01db937bdd1813d43a1075b2bf9b24bc857d4f73d
- Lucerna-VOL11-zh-cn-nl.web.pdf 714,026 B
  52d5f4152c0a525125d1ee05fdce72560d56aaa6c04ec54cae7f08b22bcff745
- ABSTRACT.txt 465 B
  e0c54804b382fc9f513d7ce0ea65cfcb146762d144d7e08061a794b260c38c16

## Proofread record
Builder self-proofread round 1 complete; see proofread-round1.md.
Independent round 2 found 4 Dutch-layer issues (proofread-round2.md);
all fixed + 1 same-class sweep fix, rebuilt, gates re-run green
(occlusion 0 flags, freeze added CJK = 0 / Latin 531, p8 CLEAN
150/150, pdftotext print = web 49,597 B, 8 pp 1462.5x2025pt);
see FIX-LOG.md. Independent round 3 found 2 Dutch-layer issues
(proofread-round3.md: Telwoorden->Maatwoorden; geld afhalen at the
till reworded) + same-class sweep vaste->directe korting x2; all
fixed, rebuilt, gates re-run green (occlusion 0 flags, freeze added
CJK = 0 / Latin 531, p8 CLEAN 150/150, pdftotext print = web
49,628 B, 8 pp 1462.5x2025pt); see FIX-LOG.md. Awaiting a fresh
full independent proofread.
Not self-certified FINAL; independent proofread required (SOP section 8),
after the TO-FILL fill. Not inserted/committed/pushed.
