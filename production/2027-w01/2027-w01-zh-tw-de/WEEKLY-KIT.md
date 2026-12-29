# WEEKLY-KIT — 2027-w01-zh-tw-de, VOL.11 (2027-01-04–01-10)

## Spec

- Target: Traditional Chinese (Taiwan/Hong Kong ecosystem), native
  production, never converted from Simplified; zh-cn not consulted.
- Explanation layer: German (glosses, answer notes, furniture,
  ABSTRACT), native-written; core layer byte-identical to core-zh-tw.
- 8 pages: P1 front, P2 life, P3 culture, P4 sport, P5 youth,
  P6 deep read + chart, P7 language focus, P8 test & keys.
- 150 exercises, continuous 1–150. By page 10/18/18/18/18/18/12/38;
  by level A2 44 / B1 74 / B2 32; by type 單選 67 / 完成句子 54 /
  配對 16 / 完形單選 12 / 寫作 1. P8 writing model 126 chars.

## Contents / trend / licences / TO-FILL / promises

Identical to core-zh-tw WEEKLY-KIT.md (same articles, images,
sources: hidden_files/w01/trend-zh-tw.md). TO-FILL 31 preserved
verbatim: [2026-12-27]×4, [2027-01-01]×6, [2027-01-03]×9,
[2027-01-05]×2, [2027-01-10]×10. Core FINAL text SHA
233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34.

## Build reproduction

From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python

1. `run.py` → 8 SVG in svg/; TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE.
2. `checks.py` → quotes 2× each, SIMP_ONLY_HITS [], chart geometry.
3. Render under render lock + memory gate (available ≥500 MB):
   `render.py` → cards/*.png + raw print PDF;
   `tools/webpdf.py svg <web-raw.pdf>`.
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.
5. `export_zhtw_textmd.py svg 2027-w01-zh-tw-de.text.md
   "Lucerna — Wochenzeitung für traditionelles Chinesisch, VOL.11"`.

Translation: scratch map.json (238 entries, literal replacement,
count-checked two-phase apply_map.py) + furniture fixes
(footer/badge German, Seite n von 8, Anmerkungen, Leben/Kultur/
Jugend, Spielplan/Ergebnisse, Schreiben, S. n, — Seite n —).

## Measurements

- Print PDF: 1,104,263 B, 8 pages, 1462.5×2025 pts. Above the 1 MB
  target due to CJK font subsets (same class as core); recorded
  honestly, not trimmed by degrading text/images.
- Web PDF: 906,907 B. pdftotext -layout print vs web byte-identical,
  105,080 B; raw vs final text identical for both chains;
  max render diff print 0.000198, web 0.000265 (≤0.0005).
- Fonts: print Noto Serif/Sans CJK TC + Newsreader (+DejaVu bold,
  CairoFont); web LucernaNoto*TC subsets + LucernaNewsreader. No
  SC/JP/KR CJK face.
- Gates: freeze baseline 8/8 byte-identical (core unchanged);
  freeze diff --strict-cjk added CJK 0; p8 compare CLEAN
  missing=[] extra=0 keydiff=[] (150/150); occlusion_audit 0 flags
  (positive control fired), NEW vs core 0; boxtitle_check 46 titles,
  587 body lines, 0 DEFECT/0 OBSERVE/0 marginal; spill_sweep
  46 boxes, 0 SPILL (168 OBSERVE, same class as core).
- P8 answer keys: minimum font size 13.0; last answer baseline
  y=2542.16 (SVG text nodes), footer at 2624, margin 81.8px.
- SHA-256 / bytes:
  - 2027-w01-zh-tw-de.text.md 50,035 B
    a2f4f712d7385f91e307676dd2054ff06ab6733a57893ef5ccf16ee2553562e3
  - Lucerna-VOL11.pdf 1,104,263 B
    f9a9728200267741ccef7ae22a7020924485e6254c155ee448fa28820719a416
  - Lucerna-VOL11-web.pdf 906,907 B
    a8267f8b9b553b76fc8887880ee5445e2690f9beebd387e1913eb552b4a6816c
  - ABSTRACT.txt 603 B
    5306483c1c545fd9bfa33a26ddc5d5d7a6d231aacab2d8933fdd4b94c5cfacb3

## Proofread record

Builder self-proofread round 1 complete: proofread-round1.md.
Independent proofread round 2 (proofread-round2-independent.md,
NOT FINAL): 1 finding — P3 年味小檔 gloss "Festakte" fixed to
"Festkartei" (content34.py, sole change; see FIX-LOG.md), rebuilt
and all gates re-run green. Independent proofread round 3
(proofread-round3-independent.md, NOT FINAL): 1 finding — P2
上期補報 German note "Feuerwerksmengen und Sonnenaufgang"
(fireworks quantities) corrected to "Menschenmengen beim
Feuerwerk und Sonnenaufgang" (content12.py line 209, sole
change; same-class scan of German quantity/crowd wording found
no other mistranslation), rebuilt and all gates re-run green.
Independent proofread round 4 (proofread-round4-independent.md,
NOT FINAL): 1 finding — P3 送神 gloss "Jeder Januarschritt geht
auf den Silvesterabend zu" (31 Dec evening) corrected to "…auf
den Vorabend des Frühlingsfests zu" (除夕 5 Feb; content34.py
line 35, sole change; same-class Silvester/Neujahr scan: no other
Silvester, Neujahrseinkauf/Neujahrswaren/Neujahrseinkäufe for
年貨 kept as established usage), rebuilt and all gates re-run
green. Core-sync fix (zh-tw-nl proofread round 2, problem 1): P6 deep-read
sentence corrected to the core fix verbatim (content56.py line 130,
sole change; see FIX-LOG.md), rebuilt in scratch and all gates
re-run green. Awaiting independent re-proofread; not self-certified FINAL.
No insert/commit/push/index change.
