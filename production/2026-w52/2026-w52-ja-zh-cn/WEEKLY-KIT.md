# WEEKLY-KIT — 2026-w52-ja-zh-cn (VOL.9)

Edition: Japanese target × Simplified Chinese reader, issue
2026-12-21 (Mon) – 2026-12-27 (Sun), VOL.9, 8 pages, A2–B2,
150 exercises (A2 48 / B1 75 / B2 27; per page
10/18/18/18/18/18/12/38; types 完成句子 50, 单选 51, 词汇配对 12,
造句 8, 判断对错 11, 完形单选 13, 翻译 4, 写作 1; MCQ keys
A17/B17/C17). Builder self-proofread round 1 complete
(`proofread-round1.md`); **not FINAL** — independent proofread
required (SOP §8). No insert, no commit, no push, index.json and
weekly-direct untouched.

## Source / core verification

Core `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`
is itself the Japanese-text + Simplified-Chinese-explanation form
(W51 core-ja convention), independent proofread round 4 FINAL
2026-12-14. Core four SHA recomputed before and after this build,
unchanged and matching core KIT: text 38,325 B
`2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`;
print 916,947 B
`26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2`;
web 1,732,763 B
`74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d`;
ABSTRACT 357 B
`6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`.

This edition copies the core sources/assets byte-identically
(content*.py, bslib4.py, svglib.py, run.py, dump_reg.py,
textmd.py, ja-core-checks.py, assets/, ABSTRACT.txt all `cmp`
identical); the only source change is `render.py` BASE repointed
to this edition dir and print name `Lucerna-VOL9-ja-zh-cn.pdf`
(W51 ja-zh-cn naming convention). The explanation layer is already
native Simplified Chinese, so no translation map was needed and
the Japanese core layer is frozen verbatim: all 8 rebuilt SVGs are
byte-identical to the core SVGs.

## Contents (same as core)

P1 M-1 lead (winner TO-FILL) + 今年の漢字「嵐」 + quiz; P2 weekday
Christmas, 冬至 Dec 22 ゆず湯, 年賀状 deadline Dec 27 / ¥85,
supermoon Dec 24; P3 今年の漢字「嵐」 45,473/218,570 = 20.8%,
紅白 Dec 31 19:20–23:45 preview （紅組21組＋白組21組 = 42 acts,
特別企画2つ： 稲葉浩志＋ちいかわ; song list TO-FILL), Dec 25
films; P4 全日本フィギュア Dec 24–27 Osaka Kadoma, 高校駅伝
Dec 20 Kyoto, 天皇杯 quarter-finals Dec 23 (results TO-FILL),
university rugby, 箱根駅伝; P5 ボンドロシール, ちいかわ film,
流行語大賞「りくりゅう」; P6 Dec price rises 167 items (195 food
firms, avg +11%; 2026 total 20,368; 2027 to April 4,144),
年賀はがき ~560M (−~25%), kanji vote chart 嵐/高/雨; P7
three-level language focus, error clinic （〜までに), editor's
example reader letter + disclosure, 8 golden phrases, VOL.10
preview; P8 test + 150 registry answers with Chinese notes,
writing model 152 chars. Headline `M-1グランプリ、新王者が決定`.

Q31: 「紅白には、紅組と白組を合わせて何組出ますか。 A. 42組
B. 41組 C. 36組」, registry key **A** (21+21=42), P8 note
「31. A — 红白共42组出演（红组21组＋白组21组，特别企画2个另计）」.

## TO-FILL (5, carried verbatim)

1. P1 M-1 champion name/result — after Dec 20 final.
2. P3 紅白 song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26 (women) / Dec 27 (men).
4. P4 高校駅伝 men's + women's champion schools — after Dec 20.
5. P4 天皇杯 quarter-final results — after Dec 23.

## Explanation layer / fonts

Simplified Chinese native throughout （译注｜ prefix, furniture
「Lucerna　日语周报 VOL.9　LUCERNA JAPANESE WEEKLY」, page line
「第N版／共8版」). Spot checks: 優勝→冠军， 風物詩→季节的风物，
冬至→冬至/一年中白天最短的一天， 男女各58校→男女各58所学校，
品目→品目/12月涨价167个品目， 〜までに→表示期限要用「までに」/
在……之前请……. No Traditional residue in the explanation layer:
traditional-looking characters in the sources （漢語時後開問間東風
話語認結編練約紅， plus 會 in 東京會舘， 門 in 門真市， 龍 in
木原龍一） are all Japanese core words/proper nouns.
CJK dual-layer (Method C PUA markers in bslib4/svglib): Japanese
core runs → Noto Serif/Sans CJK JP face, Chinese explanation runs
→ Noto Sans/Serif CJK SC face. pdffonts: print embeds
NotoSans/SerifCJKjp + NotoSans/SerifCJKsc; web embeds
Lucerna-prefixed JP + SC families likewise. D2 4×-supersample
card rendering kept from core (no glyph overlap at CJK↔Latin
junctions; p6「約 2.7倍」and p7「作文は 8面です」checked on cards).

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-zh-cn/`
(run/dump/gate/render logs, reg.tsv, raw PDFs). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-zh-cn`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
   WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH warnings.
2. `dump_reg.py <scratch>/reg.tsv` (151 lines, Q31 key A);
   `textmd.py . 2026-w52-ja-zh-cn 2026-w52-ja-zh-cn.text.md
   "Lucerna 日语周报 VOL.9 — M-1グランプリ新王者・今年の漢字「嵐」・全日本フィギュア"`
   (exported from source literals; byte-identical to core text.md).
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir + owner.txt, tight polling, claimed avail=1085 MB
   ≥500 MB gate, only own lock released): `render.py` → cards
   1950×2700 (4× supersampled) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py <scratch>/print-raw.pdf
   <edition> <scratch>/print-jpeg.pdf` then
   `tools/font_dedup.py <scratch>/print-jpeg.pdf
   Lucerna-VOL9-ja-zh-cn.pdf`.
5. Web: `tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf
   Lucerna-VOL9-ja-zh-cn-web.pdf` (q80 sufficed, no q85 needed).

## Measurements / gates

- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff --strict-cjk: +0/−0 strings every page, added
  CJK 0, added Latin 0 (edition SVG = core SVG byte for byte).
- p8.py compare: CLEAN, 150/150 noted both sides, missing=[],
  extra_count=0, keydiff=[] (note-set equal).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 490 body lines, 0 DEFECT.
- spill_sweep: 35 boxes, 0 SPILL (145 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8), kinsoku [], TO-FILL=5,
  VOL.9=10, VOL.8=0.
- PDFs 8 pages both, 1462.5×2025 pt; pdftotext print = web
  byte-identical, 51,255 B each (>0); TO-FILL 5 in extracted text.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000069,
  max page 0.000187 (≤0.0005, q80 recorded, no q85); text layer
  unchanged by compression. Print slim (jpeg passthrough + font
  dedup) diff mean 0.003568 (font-dedup hinting change, as core;
  visually clean, text identical).
- P8 answer max baseline y=2514.92 (true SVG text y, identical
  SVG to core), answer minimum font size 13.3 px.
- Dates/weekdays verified `TZ=Asia/Tokyo date -d` (Dec 20 Sun,
  21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu).
- All 8 cards viewed full-size (1950×2700): no overflow,
  overlap, footer intrusion or caption/image mismatch
  (microphone P1, osechi nishime P2, Kiyomizu-dera P3, Tokyo
  Tower P8; CC0 credits in assets/CREDITS.md).
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double
  quotes, VOL.9 / A2–B2 / 150题 present.

## Deliverables SHA-256

- `2026-w52-ja-zh-cn.text.md` 38,325 B
  `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`
- `Lucerna-VOL9-ja-zh-cn.pdf` 916,947 B
  `de93aedc9cbaece3d1a6f6845f388fc3753b080abc69c55e21b75ac284022159`
- `Lucerna-VOL9-ja-zh-cn-web.pdf` 1,732,768 B
  `775454f384b057d644d21f64683fe288e4e5ea74b0c520e3663f148030775529`
- `ABSTRACT.txt` 357 B
  `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`

## Proofread record

Builder self-proofread round 1 complete, zero issues found; see
`proofread-round1.md`. Not FINAL — independent proofread required
before FINAL (SOP §8).
