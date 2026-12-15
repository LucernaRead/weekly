# WEEKLY-KIT — W52 zh-tw-en fan-out (VOL.9, 2026-12-21–2026-12-27)

## Edition identity

- Pairing: zh-tw × en — Traditional Chinese text, explanations in English.
- Slug: `2026-w52-zh-tw-en`. Edition dir:
  `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-en/`.
- Masthead: Lucerna (no article — Chinese is article-less).
- Top strip (P1): left `VOL.9　繁體中文版`, centre
  `台灣　香港　TAIWAN AND HONG KONG`, right `2026年12月21日至12月27日`.
- Edition line (P1): `繁體中文週報　VOL.9　冬至湯圓　聖誕連假　雙蛋演唱會`.
- Badge line (P1): `繁體中文正文　英文講解　Traditional Chinese text, English notes`.
  Footer on all pages: `Lucerna　繁體中文週報 VOL.9　繁體中文正文　英文講解`.
  NOTE prefix: `Notes |` (English explanation layer throughout).
- Format: 8 pages, 1462.5 × 2025 pt (1950 × 2700 px), 4 columns,
  newsprint paper #fbfaf6. PDF naming follows the core convention:
  `Lucerna-VOL9.pdf` (print) / `Lucerna-VOL9-web.pdf` (web, text layer).
- Traditional Chinese is natively produced for the Taiwan/Hong Kong
  ecosystem; no Simplified↔Traditional conversion anywhere in this build.

## Fan-out method

- Core `/home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/`
  is FINAL (independent proofread round 4, verdict FINAL, 0 issues).
  Core four SHA re-verified before building, all matching the dispatch:
  text `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`
  49,446 B; print
  `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e`
  1,137,577 B; web
  `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114`
  905,689 B; ABSTRACT
  `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04` 465 B.
- The core is already in zh-tw-en form (Traditional Chinese body, English
  explanation layer, badge/footer pairing already labelled zh-tw × en),
  so this edition is an independent rebuild in its own directory with
  **zero text changes**: sources, assets and ABSTRACT copied from the
  core; SVG, cards, print PDF, web PDF and text.md regenerated here.
  No translation map was needed; no content was altered.
- Result: all 8 edition SVGs are byte-identical to the core SVGs, and
  `2026-w52-zh-tw-en.text.md` is byte-identical to the core text.md.
  Print/web PDF bytes differ from the core only by rebuild metadata
  (print same byte count; web 4 B smaller).
- CJK font layering: Noto Serif/Sans CJK TC faces only (print
  NotoSerifCJKtc / NotoSansCJKtc; web LucernaNoto*TC subsets), Latin in
  Newsreader; pdffonts shows no SC/JP face. D2 trailing-space and
  CJK↔Latin boundary-pad fixes are inherited in `svglib.py` unchanged.

## Contents (unchanged from core)

- P1: solstice Dec 22 + Dec 25–27 Taiwan/HK three-day break;
  Christmasland closes Dec 27; calendar, hot searches, word of the week
  連假； quiz 1–10. Lead: 「湯圓還沒吃完，聖誕連假就來了」.
- P2: gift-exchange budgets and shipping deadlines; bridging leave
  Dec 28–31 → 10 days; Christmas Eve full moon Dec 24 09:28; cold air;
  holiday table; New Year planning.
- P3: solstice customs, HK reunion dinner; Christmasland 4 Banqiao
  districts, HK WinterFest; HK Ballet Nutcracker Dec 11–27; Taipei
  exhibitions; Santa meet-and-greets.
- P4: Taipei Marathon Sun Dec 20; HBL boys Dec 14–20 / girls Dec 19–27;
  WTT Hong Kong finals results; Dec 20–27 timeline chart.
- P5: final exams; twin domes Dec 26–27; anime exhibitions; Taiwan/HK
  film title difference.
- P6: transport booking war (HSR +82/+74, TRA +111/+139); warmer winter
  vs cold snaps; bar chart 82/111/74/139.
- P7: A2 holiday words, B1 travel/exam words, B2 Taiwan/HK contrast;
  error clinic; sentence frame 「還沒……就……」; readers' corner editor's
  example + disclosure; 8 verbatim golden quotes; VOL.10 preview.
- P8: A true/false 6, B big quiz 10, C fill-in 10, D read-and-answer 5,
  E say-it-in-context 6, F writing 《我的聖誕連假計畫》; keys in page order.
- 150 exercises, continuous 1–150. By page 10/18/18/18/18/18/12/38;
  by level A2 44 / B1 74 / B2 32; by type 單選 67 / 完成句子 54 /
  配對 16 / 完形單選 12 / 寫作 1; MCQ key balance A 27 / B 29 / C 23;
  P8 writing model 132 chars (120–180).
- Images and licences identical to the core KIT (rain.jpg CC0,
  harbour.jpg public domain c.1920, basketball.jpg public domain,
  notes.jpg CC0, books.jpg CC0, lucerna-moth.svg house mark).

## TO-FILL (19 markers, verbatim from core, never invented)

P2 ×2 `[TO-FILL 2026-12-21]`; P3 ×1 `[TO-FILL 2026-12-27]`;
P4 ×13 (8× `[TO-FILL 2026-12-20]`, 5× `[TO-FILL 2026-12-27]`);
P5 ×3 `[TO-FILL 2026-12-26]`. No 待補 wording in print.

1. Daily weather Dec 21–27 — after CWA weekly forecast
   `[TO-FILL 2026-12-21]` (P2 weather box title + English gloss).
2. Taipei Marathon champions and finisher count — after Dec 20 race
   `[TO-FILL 2026-12-20]` (P4 article, gloss, marathon rail, results
   rail, results gloss).
3. HBL boys' last-eight list — after Dec 20 `[TO-FILL 2026-12-20]`
   (P4 article, gloss, results rail).
4. HBL girls' progress through Dec 27 finale `[TO-FILL 2026-12-27]`
   (P4 article, gloss, results rail HBL女進度）.
5. Christmasland final attendance — after Dec 27 close
   `[TO-FILL 2026-12-27]` (P3 lights rail, P4 results rail + gloss).
6. Twin-dome first-night setlist highlights — after Dec 26
   `[TO-FILL 2026-12-26]` (P5 article, gloss, twin-domes rail).

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB) only.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-en/`.

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-en
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
SCR=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-zh-tw-en
$PY run.py                 # content*.py -> svg/, TOTAL 150, zero warnings
$PY checks.py              # quotes 2x, simplified scan, chart geometry
$PY /home/hatch/workspace/weekly-git/tools/freeze.py baseline --build . --core-svg svg --out $SCR/freeze-baseline
$PY /home/hatch/workspace/weekly-git/tools/freeze.py diff --core-svg /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg --edition-svg svg --strict-cjk
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 /home/hatch/workspace/weekly-git/production/2026-w52/core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock /home/hatch/workspace/weekly-git/tools/render.lock.d, then:
$PY render.py              # cards/*.png + Lucerna-VOL9.pdf (raw print)
cp Lucerna-VOL9.pdf $SCR/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg $SCR/web-raw.pdf
# release own lock, then JPEG passthrough + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 $SCR/print-raw.pdf $SCR/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py $SCR/print-jpeg.pdf Lucerna-VOL9.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 $SCR/web-raw.pdf $SCR/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py $SCR/web-jpeg.pdf Lucerna-VOL9-web.pdf
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-en.text.md "Lucerna — Traditional Chinese Weekly, VOL.9"
```

## Measurements (this build, 2026-12-14; logs in scratch)

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Registry A2 44 / B1 74 / B2 32, pages
  10/18/18/18/18/18/12/38, MCQ A 27 / B 29 / C 23.
- `checks.py`: PASS (8 golden quotes exactly 2×, SIMP_ONLY_HITS [],
  P4 dots [188.0, 864.29, 1371.5], P6 bars [578.1, 782.6, 521.7, 980.0]).
- SVG vs core: 8/8 byte-identical (`cmp` per file).
- `freeze.py baseline`: 8/8 SVGs byte-identical, core integrity re-hash OK.
- `freeze.py diff --strict-cjk` vs core: +0/−0 strings every page,
  added CJK 0, added Latin 0.
- `p8.py compare` vs core: CLEAN, missing [] extra 0 keydiff []
  (150 noted both sides); `p8.py extract` 150/150.
- `occlusion_audit.py svg`: 0 flags, positive control fired (six classes).
- `boxtitle_check.py`: 46 titles, 597 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 0 SPILL, 152 OBSERVE (same class as core).
- Render lock claimed 2026-12-14T14:11:51Z (available 2,262 MB),
  released 14:13:56Z after RENDER_CHAIN_OK; only own lock touched.
- PDFs: 8 pages each, 1462.5 × 2025 pt. pdftotext -layout print vs web
  byte-identical, 107,335 B each; slimming stages text-identical to raw.
  Render diff raw-vs-slim (72 dpi mean abs, normalised): print worst
  0.000140, web worst 0.000204 — both ≤0.0005.
- pdffonts: TC faces only for CJK (NotoSerifCJKtc / NotoSansCJKtc print;
  LucernaNotoSerifCJKTC / LucernaNotoSansCJKTC web) + Newsreader /
  DejaVu / UnifrakturMaguntia (CairoFont in print); no SC/JP face.
- Font minima per page (PyMuPDF, both PDFs):
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt.
- P8 last body baseline 1906.62 pt = 2542.16 SVG units (inside the 2560
  line); footer baseline 1968.0 pt; clearance 61.38 pt.
- Slimming chain: print raw 7,972,357 B → JPEG q80 5,743,065 B →
  font_dedup 1,137,577 B. Web raw 2,141,826 B → JPEG q80 1,661,232 B →
  font_dedup 905,685 B.
- 8 cards viewed page by page: no overflow, overlap, footer intrusion,
  or caption/image mismatch; badge and footer pairing label visible on
  P1 and every footer.
- ABSTRACT.txt: English, single line, no ASCII double quote, carried
  over from the core unchanged.
- SHA-256 / bytes (this edition):
  - `2026-w52-zh-tw-en.text.md` `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd`, 49,446 B
  - `Lucerna-VOL9.pdf` `be33d28e12d47b6ecefbe72cc997b0cfe8cccf9fce1fbb2d2ba7599d65230c47`, 1,137,577 B
  - `Lucerna-VOL9-web.pdf` `03badc526574955792428558045c1f80a71956f6676beb33c9445f88a0b1a243`, 905,685 B
  - `ABSTRACT.txt` `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04`, 465 B

## Proofread record

Builder self-proofread round 1 complete, see `proofread-round1.md`
(0 findings in this rebuild; not self-certified FINAL). Independent
proofread still required before insert. Not inserted, not committed,
not pushed; `index.json` untouched.
