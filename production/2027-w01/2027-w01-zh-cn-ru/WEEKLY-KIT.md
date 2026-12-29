# WEEKLY-KIT — 2027-w01 zh-cn-ru (VOL.11)

## Spec
- Target: Simplified Chinese (zh-cn, mainland-native core); reader native:
  Russian (ru). Issue week 2027-01-04–01-10, VOL.11. 8 pages, A2–B2,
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
  to/from Traditional, zh-tw not consulted; no Chinese domestic politics,
  no international politics). English explanation layer rewritten natively
  in Russian via map.json/apply_map.py (288 entries + 1 missed-note fix +
  layout shortenings, two-phase count-verified;
  scratch-fanout-zh-cn-ru). Masthead badge 简体中文版 VOL.11 retained;
  pairing line 简体中文正文 пояснения по-русски — ТЕКСТ НА КИТАЙСКОМ
  ПОЯСНЕНИЯ ПО-РУССКИ; footer КИТАЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11 — Текст на
  китайском, пояснения по-русски; page line Страница {n} из 8;
  gloss prefix Прим.｜.
- Fonts: Chinese core Noto Serif/Sans CJK SC face (TTC index 2);
  Russian sans Noto Sans (`_D5_READER=ru`), Russian serif (P7
  explanations, P8 notes) Noto Serif measured with the Medium face
  (ported from W01 ja-ru, core-ru parity). pdffonts print+web: SC faces
  + Noto Sans/Serif + Newsreader + UnifrakturMaguntia only, no TC/JP/KR.
- Trend/facts: core KIT + hidden_files/w01/trend-zh-cn.md (unchanged).

## TO-FILL (7 items, 8 markers, byte-identical to core, none filled)
1. TO-FILL-1 x2 (P1/P6, due 2027-01-04) New Year holiday travel total.
2. TO-FILL-2 (P3, 2027-01-04) New Year gala final line-ups/guests.
3. TO-FILL-3 (P3, 2027-01-04) season box office + two films still showing.
4. TO-FILL-4 (P4, 2027-01-10) CBA fixtures check + scores.
5. TO-FILL-5 (P4, 2027-01-04) New Year climb participation.
6. TO-FILL-6 (P5, 2027-01-04) listening-report sharing/hot songs.
7. TO-FILL-7 (P7, 2027-01-11) real reader letters / best writing.

## Build reproduction
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python.
Edition /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-zh-cn-ru
Scratch /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-zh-cn-ru
1. run.py in scratch build copy (OUT repointed) -> 8 SVG, TOTAL 150,
   zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
2. dump_reg.py --textmd -> 2027-w01-zh-cn-ru.text.md.
3. Render under atomic lock /home/hatch/workspace/weekly-git/tools/render.lock.d
   (claimed 2026-12-28T19:34:19Z, MemAvailable 1115 MB >= 500, 5 s tight
   polling after 20 s polling missed the rotating lock; own lock only
   released): render.py -> cards/*.png + raw print PDF;
   tools/webpdf.py svg <scratch>/web-raw.pdf.
4. Print: tools/jpeg_passthrough.py (A4 150 PPI q80 cap) then
   tools/font_dedup.py -> Lucerna-VOL11-zh-cn-ru.pdf (936,025 B < 1 MB;
   flate_to_jpeg route gave 1,113,651 B, superseded).
5. Web: tools/flate_to_jpeg.py --quality 80 then tools/font_dedup.py
   -> Lucerna-VOL11-zh-cn-ru.web.pdf.

## Measurements / gates (2026-12-28)
- run.py TOTAL 150 (A2 59/B1 65/B2 26), zero warnings.
- freeze.py baseline 8/8 byte-identical, core untouched; freeze diff
  --strict-cjk: added CJK = 0 (all pages).
- p8.py compare --total 150: CLEAN, 150/150 noted both sides, keydiff [].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
  boxtitle_check: 62 titles, 646 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
  spill_sweep: 39 boxes, 0 SPILL (135 OBSERVE, 135 candidates).
- pdftotext print = web byte-identical, 58,009 B each; pdfinfo 8 pages
  1462.5x2025pt both. Web-vs-print render diff 72dpi mean 0.000316
  (<=0.0005), max page P1 0.000927.
- P8 answer max baseline 1892.8pt (footer line 1947.0pt), min font
  9.975pt (>=9.75pt).
- Dates/weekdays verified date -d Asia/Shanghai: Jan 4 Mon, 5 Tue,
  7 Thu, 8 Fri, 9 Sat, 10 Sun, 14 Thu, 15 Fri, Feb 6 Sat.
- All 8 cards visually inspected: no overflow/overlap/footer intrusion,
  Russian layer clean, Cyrillic spacing intact, captions match images,
  CC0 credits present.
- Print PDF 936,025 B (<1 MB); web PDF 948,191 B; text.md 58,949 B;
  ABSTRACT.txt 741 B (Russian single line, no ASCII double quotes).

## SHA-256
- 2027-w01-zh-cn-ru.text.md 58,949 B
  31725ec970b0f01fa02e0c962d5087ed336ae3018f1394222bb688ff23ebf1e8
- Lucerna-VOL11-zh-cn-ru.pdf 936,025 B
  e3c7c606274fd8944ec26bd1d119ec9790de85d3a7808086b8f8c697b37cec6f
- Lucerna-VOL11-zh-cn-ru.web.pdf 948,191 B
  52ca3e8cf7e537624f15aedc94c7e8905b92703be3d03b7fe1736e1db40324f7
- ABSTRACT.txt 741 B
  34b7856de77519d4e6c4f9fb752fde5e7017e3b0c3c328b8bba3db8fe0ff56de

## Proofread record
Builder self-proofread round 1 complete; see proofread-round1.md.
Independent round 2 NOT FINAL (6 Russian-layer items); fixed 2026-12-28,
see proofread-round2.md + FIX-LOG.md. Gates re-run green (above).
Not self-certified FINAL; independent re-proofread pending.
Not inserted/committed/pushed.
