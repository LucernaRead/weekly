# WEEKLY-KIT — 2026-w53-ja-zh-cn (VOL.10)

Edition: Japanese target × Simplified Chinese reader, issue
2026-12-28 (Mon) – 2027-01-03 (Sun), VOL.10, 8 pages, A2–B2,
150 exercises (A2 48 / B1 75 / B2 27; per page
10/18/18/18/18/18/12/38; types 完成句子 50, 单选 51, 词汇配对 12,
造句 8, 判断对错 11, 完形单选 13, 翻译 4, 写作 1). Builder
self-proofread round 1 complete (`proofread-round1.md`); **not
FINAL** — independent proofread required (SOP §8). No insert, no
commit, no push, index.json and weekly-direct untouched.

Excerpt (for publish, verbatim from published donor
ja-de/ja-en frontmatter): `箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。`
exercises=150.

## Source / core verification

Core `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
is itself the Japanese-text + Simplified-Chinese-explanation form
(W52 core-ja convention), independent proofread round 4 FINAL.
Core four SHA recomputed before and after this build, unchanged
and matching core KIT: text 37,106 B
`17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`;
print 916,662 B
`bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`;
web 1,764,869 B
`9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`;
ABSTRACT 302 B
`64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`.

This edition copies the core sources/assets byte-identically
(content*.py, bslib4.py, svglib.py, run.py, dump_reg.py,
textmd.py, ja-core-checks.py, assets/, ABSTRACT.txt all `cmp`
identical); the only source change is `render.py` BASE repointed
to this edition dir and print name `Lucerna-VOL10-ja-zh-cn.pdf`
(W52 ja-zh-cn naming convention, VOL.9→VOL.10), patched by exec
Python replace with count assertions. The explanation layer is
already native Simplified Chinese, so no translation map was
needed and the Japanese core layer is frozen verbatim: all 8
rebuilt SVGs are byte-identical to the core SVGs.

## Contents (same as core)

P1 Hakone Ekiden lead (result TO-FILL), Kohaku song-list
secondary, trend box, contents, word たすき, briefs
（一般参賀/高校サッカー/年末ジャンボ), lightning quiz.
P2 帰省・9連休, のぞみ全席指定 Dec 25–Jan 5, 大掃除/年越しそば,
初詣・三が日, 初日の出 Tokyo ~6:50, 初売り Jan 2/3 split,
仕事始め Jan 4 preview. P3 Kohaku song list Dec 18 （紅21+白21,
7 debuts) + order/result TO-FILL; Record Taisho Dec 30 +
result TO-FILL; 除夜の鐘 108 (Chion-in 1636, ~3.3 m, ~70 t,
17 monks); 一般参賀 Jan 2. P4 Hakone 103rd (21 teams, 336
entered, 区間エントリー Dec 29) + result TO-FILL; New Year
Ekiden Jan 1 (37 teams, 7 legs, 100.0 km) + result TO-FILL;
high-school soccer Dec 28 （堀越対三重, 48 schools); Hanazono
rugby (51 teams); university rugby semi-finals Jan 2
（早稲田大–帝京大, 明治大–京都産業大) + result TO-FILL.
P5 お年玉の相場 (Intage 2026: budget avg ¥24,039; 忌み数
4,000/9,000), 未年 2027, high-school winter sports, fukubukuro.
P6 JTB forecast (38.89M, ¥2.0013 trillion, domestic avg
¥45,000, overseas avg ¥355,000 — labelled 予測, not 実績);
ふるさと納税 Dec 31 / Jan 10; Hakuhodo customs chart
(69.9/64.7/61.7/49.5/39.9, past-year, metro+Hanshin 20–69).
P7 language focus, error clinic, 〜までに〜てください, editor's
example reader letter + disclosure, kanji 「未」, 8 golden
phrases from this issue, VOL.11 preview. P8 test + 150
registry answers with Chinese notes, writing model 150 chars.
Headline `たすきをつなぐ正月、箱根駅伝`.

## TO-FILL (6, carried verbatim, by design)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK / Dec 31.
3. P3 Record Taisho winning work — after Dec 30.
4. P4 Hakone overall winner + seed rights — after Jan 3.
5. P4 New Year Ekiden winner — after Jan 1.
6. P4 University rugby semi-final results — after Jan 2.

## Explanation layer / fonts

Simplified Chinese native throughout （译注｜ prefix, furniture
「Lucerna　日语周报 VOL.10　LUCERNA JAPANESE WEEKLY」, page line
「第N版／共8版」). Hedges retained: P1 source line
「来源与日期见各篇文章，非精确统计」 in print SVG/PDF (pdftotext
count 1; text.md exporter drops that furniture half-line, same
as core and published ja-de donor — retained, not hand-edited);
JTB 予測 vs 実績, 明治神宮 約300万人と言われます, 帰省 peak
見込み, 初日の出 ごろ, bell 約3.3m/約70t. No Japanese
explanation residue, no Traditional mixing in the explanation
layer (traditional-looking characters are Japanese core
words/proper nouns). CJK dual-layer (Method C PUA markers):
Japanese core runs → Noto Serif/Sans CJK JP face, Chinese
explanation runs → Noto Sans/Serif CJK SC face. SVG run audit:
faces Newsreader 2026 / Serif JP 1555 / Sans JP 378 / Serif SC
339 / Sans SC 313 / UnifrakturMaguntia 1; kana in SC runs 0;
simplified-only chars in JP runs 0; TC/KR runs 0. pdffonts:
print and web both embed JP + SC faces, no TC/KR.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-zh-cn/`
(run/dump/gate/render logs, reg.tsv, raw PDFs, qc/). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-zh-cn`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
   WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE warnings.
2. `dump_reg.py <scratch>/reg.tsv` (151 lines);
   `textmd.py . 2026-w53-ja-zh-cn 2026-w53-ja-zh-cn.text.md
   "Lucerna 日语周报 VOL.10 — たすきをつなぐ正月、箱根駅伝・紅白歌合戦・初詣"`
   (byte-identical to core text.md).
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir + owner.txt verified own, MemAvailable 1,333 MB at
   claim / 1,635 MB before webpdf, ≥500 MB gate, only own lock
   released): `render.py` → cards 1950×2700 (4× supersampled,
   D2 fix) + raw print PDF; `tools/webpdf.py svg
   <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py <scratch>/print-raw.pdf
   <edition> <scratch>/print-jpeg.pdf` then
   `tools/font_dedup.py <scratch>/print-jpeg.pdf
   Lucerna-VOL10-ja-zh-cn.pdf`.
5. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL10-ja-zh-cn-web.pdf --quality 80`.

## Measurements / gates

- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff --strict-cjk: +0/−0 strings every page, added
  CJK 0, added Latin 0 (edition SVG = core SVG byte for byte).
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  missing=[], extra_count=0, keydiff=[] (note-set equal).
  Answers three-way: registry 150 rows n=1..150 notes nonempty
  150; P8 printed noted set 150/150; core compare keydiff [].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 530 body lines, 0 DEFECT.
- spill_sweep: 35 boxes, 0 SPILL (138 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8), kinsoku [],
  TO-FILL=6, VOL.10=10, VOL.9=0.
- text.md internal-semantics grep all 0: serif/sans (incl.
  standalone lines), hex colours, font names (Noto/Newsreader/
  Unifraktur), `saved,`, `exercises so far`, `TOTAL exercises`,
  `MODEL words`, `flow[`, SOP/proofread/lint/scratch; wrap
  duplicate consecutive lines 0.
- PDFs 8 pages both, 1462.5×2025 pt; pdftotext print = web
  byte-identical, 49,608 B each (>0); TO-FILL 6 in extracted
  text.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000069,
  max page 0.000187 (≤0.0005); text layer unchanged.
- P8 answer max baseline y=2514.92 (true SVG text y, footer
  excluded), answer minimum font size 13.3 px.
- Dates/weekdays verified `TZ=Asia/Tokyo date -d` (Dec 18 Fri,
  25 Fri, 26 Sat, 27 Sun, 28 Mon, 29 Tue, 30 Wed, 31 Thu,
  Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 7 Thu, 10 Sun,
  11 Mon) — all printed weekdays agree.
- All 8 cards viewed full-size: no overflow, overlap, footer
  intrusion or caption/image mismatch (microphone P1, osechi
  P2, Kiyomizu-dera P3, Tokyo Tower P8; CC0 credits in
  assets/CREDITS.md).
- ABSTRACT.txt: Simplified Chinese single line, no ASCII
  double quotes, VOL.10 / A2至B2 / 练习150题 present.

## Deliverables SHA-256

- `2026-w53-ja-zh-cn.text.md` 37,106 B
  `17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`
- `Lucerna-VOL10-ja-zh-cn.pdf` 916,662 B
  `8ee41348302da183f609d917edbc927d70464992e2febce3f3894c0d34a277e5`
- `Lucerna-VOL10-ja-zh-cn-web.pdf` 1,764,877 B
  `a1362169956c2e7f1dfec43fd073be8d6a7a791558f1ea37952ab21fc4f7e5ad`
- `ABSTRACT.txt` 302 B
  `64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`
