# WEEKLY-KIT — 2027-w01-zh-tw-ja, VOL.11 (2027-01-04–01-10)

## Spec

- Target: Traditional Chinese (Taiwan usage), native core, never
  converted from Simplified; zh-cn not consulted.
- Explanation layer: Japanese, native-written (glosses, word entries
  with Japanese definitions, exercise instructions, answer notes,
  captions, furniture, ABSTRACT). Core layer verbatim.
- Masthead badge visible: 繁體中文正文　日本語解説　繁体字中国語の
  本文、日本語の注釈 (P1 + every footer). Gloss prefix 注釈｜,
  page line 第{n}ページ／全8ページ.
- 8 pages, 150 exercises continuous 1–150 (P1 10, P2–P6 18 each,
  P7 12, P8 38; A2 44 / B1 74 / B2 32). P8 writing model 126 chars.
- P6 sync sentence verbatim in source: 比連假前多兩天、後多一天，
  共多三天.

## Contents / trend / licences / TO-FILL / promises

Identical to core-zh-tw WEEKLY-KIT.md (same articles, images,
sources). TO-FILL 31 preserved verbatim in source and text.md:
[2026-12-27]×4, [2027-01-01]×6, [2027-01-03]×9, [2027-01-05]×2,
[2027-01-10]×10; no answer depends on them. Core FINAL text SHA
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d
(48,154 B); core print 3f3566f6… (894,051 B), web fc2d6ede…
(901,529 B), ABSTRACT 983efb63… (471 B).

## Fonts (dual CJK layering, Method C)

svglib.py/bslib4.py = W53 zh-tw-ja dual-face version (diff vs core
purely the dual-face patch + _D5_READER="cjk"; D2 boundary pad
included): core Traditional Chinese on TC face (TTC 3), Japanese
explanation on JP face (TTC 0), in-band LAYER_READER/LAYER_CORE
markers; kana always JP, Han JP only in reader layer, quoted
Chinese terms marker-wrapped on TC. pdffonts print/web: Noto Serif
CJK TC + Noto Sans CJK TC + Noto Sans CJK JP + Newsreader +
UnifrakturMaguntia/DejaVu, emb/sub/uni all yes; no SC/KR face.
checks.py simplified-only scan restricted to TC-face runs: [].

## Build reproduction

From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python

1. `run.py` → 8 SVG in svg/; TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE.
2. `checks.py` → quotes 2× each, SIMP_ONLY_HITS [] (TC runs),
   chart geometry PASS.
3. Render under render lock + memory gate (available ≥500 MB,
   foreground polling; claimed 519 MB and 830 MB, own lock only):
   `render.py` → cards/*.png + raw print PDF;
   `tools/webpdf.py svg <web-raw.pdf>` (intermediates in scratch).
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.
5. `export_zhtw_textmd.py svg 2027-w01-zh-tw-ja.text.md
   "Lucerna — 繁体字中国語週刊 VOL.11"`.

Translation: scratch map.json (260 entries, 354 replacements,
count-checked two-phase apply_map.py, longest-first for 3 substring
overlaps) + counted fixes (P7 B1 head shortened, caption credits
shortened after occlusion COVER flags, P3/P6 band names, P7 quote
page refs 第nページ for CJK–digit boundary).

## Measurements

- Print PDF: 1,278,123 B, 8 pages, 1462.5×2025 pts (above 1 MB
  target due to dual TC+JP CJK subsets; recorded honestly).
- Web PDF: 1,080,782 B. pdftotext -layout print vs web
  byte-identical, 91,776 B; jpeg-step text identical too.
  Render diff (72 dpi mean abs/255, jpeg step → final): max page
  0.0034 on photo pages (image recompression), P7 0.00019,
  P8 0.00009; text layer byte-identical.
- Gates: freeze baseline core 8/8 byte-identical, core unchanged;
  freeze diff --strict-cjk rc=1 adjudicated: added CJK 5,090 =
  Japanese explanation layer; removed CJK 41 = furniture only
  （版16/英9/講9/共7, badge/footer/page line), no core article
  character lost. p8 compare CLEAN missing=[] extra=0 keydiff=[]
  (150/150). occlusion_audit 0 flags (positive control fired;
  first run 4 COVER on caption credits, fixed and re-run 0).
  boxtitle_check 48 titles, 826 body lines, 0/0/0. spill_sweep
  46 boxes, 0 SPILL (192 OBSERVE, same class as core).
- Kinsoku: wrap() kinsoku pass; visual line-start scan of JP runs
  0 hits. CJK↔Latin/digit boundaries inspected on all 8 cards;
  no glued/overlapping glyphs (P7 page refs fixed to 第nページ).
- Dates/weekdays verified date -d Asia/Taipei (Jan 4 Mon, 5 Tue,
  9 Sat, 10 Sun, 20 Wed, 21 Thu, 22 Fri, 23 Sat, 31 Sun,
  Feb 4 Thu, 5 Fri, 6 Sat, 10 Wed), matching core copy.
- P8 answer keys: minimum font 13.0; last baseline y=2542.16,
  footer 2624, margin 81.8px.
- SHA-256 / bytes:
  - 2027-w01-zh-tw-ja.text.md 55,511 B
    5d2561a7b949fbf47af8eed1047630ff1ffc4bb03217d4bd6c58bef75812c66f
  - Lucerna-VOL11.pdf 1,278,123 B
    f5bf1c00272518af22e8f881e6a81dca64c1bb224c6120a55b66141c42f5ee30
  - Lucerna-VOL11-web.pdf 1,080,782 B
    10180713464cd9545f774832345f25eb6f58825ee52e857cc269064182277d53
  - ABSTRACT.txt 602 B
    bd093cf90312c707ef24ab7a11348e020c96472e81ea65d29c08dc8bd3d5e999

## Proofread record

Builder self-proofread round 1 complete: proofread-round1.md
(full text + 8 cards + all 150 answer notes rechecked against
core). Findings fixed and re-rendered (see above); final full
round zero problems. Not self-certified FINAL; independent
proofread pending. No insert/commit/push/index change.
