# WEEKLY-KIT — W52 zh-tw-ja (VOL.9, 2026-12-21–2026-12-27)

## Spec

- Target Traditional Chinese (`zh-tw`), reader Japanese (`ja`):
  Traditional Chinese core text frozen from core-zh-tw, explanation
  layer rewritten natively in Japanese (glosses, heads, rails, P7,
  all 150 answer notes, furniture, ABSTRACT). No Simplified
  conversion, no zh-cn×zh-tw pairing.
- Badge/footer `繁體中文正文　日本語解説`; page line
  `第Nページ／全8ページ`; gloss prefix `注釈｜`; instr `穴埋め` /
  `組み合わせ` / `作文`; P8 separators `— Nページ —`, note
  `注釈は日本語　✓はモデル文`.
- 8 pages, 150 exercises (A2 44 / B1 74 / B2 32; by page
  10/18/18/18/18/18/12/38; MCQ keys A 27 / B 29 / C 23), same
  registry, images, charts and TO-FILL markers as the core.
- Dual CJK font layering: core Traditional Chinese on Noto Serif/Sans
  CJK TC, Japanese explanation on Noto Sans CJK JP (Method C markers;
  D2 trailing-space fix + 0.12em CJK<->Latin boundary pad inherited).
  pdffonts: print NotoSerifCJKtc / NotoSansCJKtc + NotoSansCJKjp,
  web LucernaNoto*TC + LucernaNotoSansCJKJP; no SC face, no
  single-face default. SVG text nodes: TC serif 1369 + TC sans 145,
  JP sans 838.
- Family defect sweep kept with qualifiers: Hong Kong holidays
  Dec 25 Christmas + Dec 27 (the Sunday after Christmas) inside
  the Dec 25-27 break; 連假 = 数日続く休み / 3日間の連休; NT$ and HK$ kept,
  never 円; HBL boys' last eight ベスト8, girls' preliminary second
  stage Dec 19-27 in Hsinchu to the final day (progress TO-FILL,
  no champion claim); answer 66 keeps
  大巨蛋初の日本人ソロ歌手; extra trains 増発 with 加開 core text;
  TRA/HSR 台湾鉄路（台鉄）/台湾高速鉄道（高鉄）; 自由座 =
  座席指定なし; 福袋 kept beside 商品カード; フル9,000人 /
  ハーフ19,000人, 合計約28,000人; 延べ480万回 is 12月4日までに;
  tree 22m超; P7 B1 head 訂票考試的話 = 予約・試験語彙 (both
  予約 and 試験 kept).

## Core (frozen, verified)

- text `be28c8dc4596a3412e03df35425f41dc463ae6da2ed066b642bb7ad84aa04bfd` 49,446 B
- print `392ed9bb524eb504343fc4d2444dde40cdd8f16d8b808803e1b5ac85123a972e` 1,137,577 B
- web `cbd344583b63339ca6161135b6f9509e621d974ad22d7da819d8043da1959114` 905,689 B
- ABSTRACT `b866c129fa7e759ab4df7d6e1f92310315d0a19b48df18d5ce6d3960632f9c04` 465 B

## Method

Copied core, applied 260-entry literal map.json (two-phase
count-verified apply_map.py) + font-layering patches. Scratch:
`hidden_files/w52/scratch-fanout-zh-tw-ja/` (map.json, apply_map.py,
logs, raw PDFs). TC-face SVG text-node diff vs core: additions only
furniture run splits; removals only the English badge/page line and
the word-of-the-week explanation paragraph. Takeover builder
re-verified all gates, rendered under the render lock, slimmed,
viewed all 8 cards, wrote this KIT. Not inserted/committed/pushed.

## Build reproduction

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Render under render lock + memory gate (available ≥500 MB; claimed
at 899 MB available after tight polling, own lock released cleanly).

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-zh-tw-ja
PY=/home/hatch/workspace/weekly-git/tools/venv/bin/python
$PY run.py                 # TOTAL 150, zero warnings
$PY checks.py
$PY /home/hatch/workspace/weekly-git/tools/occlusion_audit.py svg
$PY /home/hatch/workspace/weekly-git/tools/boxtitle_check.py .
$PY /home/hatch/workspace/weekly-git/tools/spill_sweep.py .
$PY /home/hatch/workspace/weekly-git/tools/p8.py compare --core-p8 ../core-zh-tw/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
# claim render lock, then:
$PY render.py              # cards/*.png + Lucerna-VOL9-zh-tw-ja.pdf (raw print)
cp Lucerna-VOL9-zh-tw-ja.pdf <scratch>/print-raw.pdf
$PY /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# release lock, then JPEG passthrough q85 + font dedup (print AND web):
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9.pdf
$PY /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
$PY /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL9-web.pdf
$PY export_zhtw_textmd.py svg 2026-w52-zh-tw-ja.text.md "Lucerna — 繁体字中国語週刊 VOL.9"
```

## Measurements

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; checks.py
  PASS (8 quotes exactly 2x, SIMP_ONLY_HITS [] on TC-face nodes,
  P4 dots [188.0, 864.29, 1371.5], P6 bars [578.1, 782.6, 521.7,
  980.0]).
- occlusion_audit 0 flags (positive control fired); boxtitle 49
  titles, 0 DEFECT / 0 OBSERVE / 0 marginal; spill_sweep 0 SPILL
  (179 OBSERVE).
- freeze baseline 8/8 core SVGs byte-identical, core integrity
  re-hashed; freeze diff --strict-cjk rc=1 adjudicated: added CJK
  4,422 = the Japanese explanation layer itself (kana/kanji
  glosses); TC-face diff above proves the Traditional Chinese core
  frozen. Added Latin strings 149 = TO-FILL splits, proper nouns,
  credits.
- p8 compare CLEAN: core 150 noted, edition 150 noted, missing [],
  extra 0, keydiff [] (note-set equal).
- TO-FILL in SVG: 19, same as core (P2 x2 2026-12-21, P3 x1
  2026-12-27, P4 8x 2026-12-20 + 5x 2026-12-27, P5 x3 2026-12-26).
- PDFs 8 pages, 1462.5 x 2025 pts. pdftotext -layout print vs web
  byte-identical, 95,123 bytes each; raw vs final text identical
  for both PDFs (web text layer present). Slimming q85 (recorded
  per dispatch; independent-proofread fix re-render): print raw
  11,635,470 -> JPEG q85 9,429,093 -> font_dedup 1,360,123 B
  (6 CJK families merged, 8/8 pages remapped); web raw
  2,709,878 -> JPEG q85 2,235,558 -> font_dedup 1,111,628 B. JPEG-stage render diff vs raw (72 dpi
  mean abs/255): print max 0.0001493, web max 0.0000192, both
  ≤0.0005 at q85.
- Page min fonts (print = web): [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt. P8 last baseline 1906.62 pt = SVG
  2542.16 px (< 2560), same as core.
- Weekdays verified `date -d` Asia/Taipei (Dec 20 Sun, 21 Mon,
  22 Tue, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu, Jan 1 Fri,
  Jan 3 Sun).
- ABSTRACT Japanese, single line, no ASCII double quotes, 480 B.
- 8 cards viewed in full by takeover builder: no overflow,
  overlap, footer intrusion, tofu or CJK/Latin join defect; P7 B1
  head 予約・試験語彙 fits; answer 66 大巨蛋初の日本人ソロ歌手
  present.
- SHA-256 / bytes:
  - `2026-w52-zh-tw-ja.text.md` 6b73c43503a466823407fbbc3373f79162db7ee1aba80b4ad90415824660ff77, 54,598 B
  - `Lucerna-VOL9.pdf` a3c6928b9d6350a484fbe355f3a0cb7666dccd2ac7bace18acc980f0039000cc, 1,360,123 B
  - `Lucerna-VOL9-web.pdf` 4353acd68dfa49e50c125beab511d709a76a13410cad036d46c99d898515306f, 1,111,628 B
  - `ABSTRACT.txt` 19ab11a41c3ab660979f9fbccd08a4c64d1a5b33def2a57cf31a98c1eaf10b92, 480 B

## TO-FILL carried over (19, never invented)

1. Daily weather Dec 21-27 `[TO-FILL 2026-12-21]` (P2 x2).
2. Taipei Marathon champions/finishers `[TO-FILL 2026-12-20]` (P4).
3. HBL boys' last eight `[TO-FILL 2026-12-20]` (P4).
4. HBL girls' progress `[TO-FILL 2026-12-27]` (P4).
5. Christmasland final attendance `[TO-FILL 2026-12-27]` (P3/P4).
6. Twin-dome first-night setlists `[TO-FILL 2026-12-26]` (P5 x3).

## Proofread record

Self-proofread round 1 complete, see `proofread-round1.md`.
Independent round 1 NOT FINAL (10 findings); all 10 fixed in the
Japanese explanation layer + ABSTRACT only (Hong Kong Dec 25 +
Dec 27 Sunday-after-Christmas, text.md title, 延べ480万回,
クリスマスのごちそう, P7 quote qualifiers, weather lower bound/
rain/cold-wave, P5 exam scope, 冬節圓 naming, Santa photo claim
removed, marathon total + HBL girls stage/Hsinchu), clean
re-render + all gates re-run, 8 cards viewed. Independent round 2
NOT FINAL only for two stale KIT counts (JP sans nodes 819 -> 838;
freeze added CJK 4,227 -> 4,422), both re-measured and corrected
in this KIT; no re-render, four SHAs unchanged. Not self-certified
FINAL; independent re-proofread to be assigned.
