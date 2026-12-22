# WEEKLY-KIT — 2026-w53-ja-zh-tw (VOL.10)

Edition: Japanese target × Traditional Chinese reader, issue
2026-12-28 (Mon) – 2027-01-03 (Sun), VOL.10, 8 pages, A2–B2,
150 exercises (A2 48 / B1 75 / B2 27; per page
10/18/18/18/18/18/12/38; types 完成句子 50, 單選 51, 詞彙配對 12,
造句 8, 判斷對錯 11, 完形單選 13, 翻譯 4, 寫作 1; P8 writing
model 150 chars). Builder self-proofread round 1 complete
(`proofread-round1.md`); **not FINAL** — independent proofread
required (SOP §8). No insert, no commit, no push, index.json and
weekly-direct untouched.

Excerpt (for publish, verbatim from published donor ja-en
frontmatter): `箱根駅伝の往路は、1月2日に行われます。朝8時に東京の大手町を出て、箱根の芦ノ湖まで走ります。`
exercises=150.

## Source / core verification

Core `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
(Japanese core + Simplified Chinese explanation form). Core four
SHA recomputed before and after this build, unchanged and matching
core KIT: text 37,106 B
`17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701`;
print 916,662 B
`bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8`;
web 1,764,869 B
`9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719`;
ABSTRACT 302 B
`64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295`.

Japanese core frozen verbatim; explanation layer rewritten
natively in Traditional Chinese (Taiwan usage: 驛傳/壓歲錢/紅白歌合戰/
唱片大賞/橄欖球四強賽/日圓/週一/開工/受詞), never converted from
Simplified. Literal map in scratch (`build_map.py` + `map.json` +
`apply_map.py`, two-phase count-verified, 260 entries / 392
replacements, plus masthead-badge import, textmd call-unwrap, and
three reader-note terms kept in Japanese 年越しそば/延べ).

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
registry answers with Traditional Chinese notes, writing model
150 chars. Headline `たすきをつなぐ正月、箱根駅伝`.

## TO-FILL (6, carried verbatim, by design)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK / Dec 31.
3. P3 Record Taisho winning work — after Dec 30.
4. P4 Hakone overall winner + seed rights — after Jan 3.
5. P4 New Year Ekiden winner — after Jan 1.
6. P4 University rugby semi-final results — after Jan 2.

## Explanation layer / fonts

Traditional Chinese native throughout （譯註｜ prefix, masthead
badge `正文日語　講解繁體中文`, footer
`Lucerna　日語週報 VOL.10　正文日語　講解繁體中文`, page line
`第N版／共8版`). Source hedge half-line retained in print:
`來源與日期見各篇，非精確統計` (P1 trend box); JTB 予測 vs 実績,
明治神宮 約300万人と言われます, 帰省 peak 見込み, 初日の出 ごろ,
bell 約3.3m/約70t all retained. CJK dual-layer (Method C PUA
markers): Japanese core runs → Noto Serif/Sans CJK JP face,
Traditional Chinese explanation runs → Noto Sans/Serif CJK TC
face (TTC index 3). SVG run census: faces Newsreader 2018 /
Serif JP 1555 / Sans JP 387 / Serif TC 339 / Sans TC 328 /
UnifrakturMaguntia 1; kana in TC runs 0; SC runs 0; KR runs 0;
simplified-only probe in TC runs {} (remaining probe hits are
TC-valid shared characters, adjudicated). Kana multiset per page
identical to core P1–P8. pdffonts: print and web both embed
JP + TC faces only, no SC/KR.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-zh-tw/`
(map, run/dump/gate/render logs, reg.tsv, raw PDFs, qc/).
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-zh-tw`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
   WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE warnings.
2. `dump_reg.py <scratch>/reg.tsv` (151 lines);
   `textmd.py . 2026-w53-ja-zh-tw 2026-w53-ja-zh-tw.text.md
   "Lucerna 日語週報 VOL.10 — たすきをつなぐ正月、箱根駅伝・紅白歌合戦・初詣"`
   (542 items; textmd unwraps seg_title/mark_reader/_join_marked
   call args so titles and reader lines export).
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir + owner.txt verified own, MemAvailable 1,124 MB at
   claim / 1,496 MB before webpdf, ≥500 MB gate, only own lock
   released): `render.py` → cards 1950×2700 (4× supersampled,
   D2 fix) + raw print PDF; `tools/webpdf.py svg
   <scratch>/web-raw.pdf`.
4. Print: `tools/jpeg_passthrough.py <scratch>/print-raw.pdf
   <edition> <scratch>/print-jpeg.pdf` then
   `tools/font_dedup.py <scratch>/print-jpeg.pdf
   Lucerna-VOL10-ja-zh-tw.pdf`.
5. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL10-ja-zh-tw-web.pdf --quality 80`.

## Measurements / gates

- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff: added CJK 841 (TC explanation layer,
  adjudicated; strict-cjk n/a for zh-tw fan-out), added Latin 0;
  per-page changes explanation-layer only.
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  missing=[], extra_count=0, keydiff=[137,138,140]
  (translation keys only). Answers three-way: registry 150 rows
  n=1..150 notes nonempty 150; P8 printed noted set 150/150.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 527 body lines, 0 DEFECT.
- spill_sweep: 35 boxes, 0 SPILL (138 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8), kinsoku [],
  TO-FILL=6, VOL.10=10, VOL.9=0.
- text.md internal-semantics grep all 0: serif/sans, hex
  colours, font names (Noto/Newsreader/Unifraktur), `saved,`,
  `exercises so far`, `TOTAL exercises`, `MODEL words`, `flow[`,
  SOP/proofread/lint/scratch; wrap duplicate consecutive lines 0;
  TO-FILL 6; 8 pages of items.
- PDFs 8 pages both, 1462.5×2025 pt; pdftotext print = web
  byte-identical, 49,623 B each (>0); TO-FILL 6 in extracted text.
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
  assets/CREDITS.md); badge/footer pairing visible.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII
  double quotes, VOL.10 / A2至B2 / 練習150題 / 繁體中文講解 present.

## Deliverables SHA-256

- `2026-w53-ja-zh-tw.text.md` 38,772 B
  `688699f01debfc55e5ec923f64fb467ab1c709cfc9ff32d81d303e614ef4f280`
- `Lucerna-VOL10-ja-zh-tw.pdf` 997,436 B
  `c39c4c3b215d20021284822e6e379aa8d17be62455c93735efe8169f3c90a761`
- `Lucerna-VOL10-ja-zh-tw-web.pdf` 1,891,013 B
  `7a3a20258d874beadcf8b87435e1c08cc163fd4b0c4ba5f675576d12d48139d6`
- `ABSTRACT.txt` 317 B
  `90c3f7360130805295171426d7a4f0a24bcb2c44933cc138a958eae828f21798`
