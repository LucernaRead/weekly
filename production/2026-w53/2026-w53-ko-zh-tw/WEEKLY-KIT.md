# WEEKLY-KIT — 2026-w53-ko-zh-tw (VOL.10)

Edition: Korean target × Traditional Chinese reader, issue
2026-12-28 (Mon) – 2027-01-03 (Sun), VOL.10, 8 pages, A2–B2,
150 exercises. Fan-out of core-ko (independent proofread round 4
FINAL, 2026-12-21). Builder self-proofread round 1 complete
(`proofread-round1.md`); **not final** — fresh full independent
proofread follows. No insert, no commit, no push, index.json
untouched.

## Source / core verification

Core four SHA recomputed before and after work, matching core
KIT / FINAL: text 40,171 B
`6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54`;
print 790,098 B
`6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade`;
web 1,538,824 B
`a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596`;
ABSTRACT 348 B
`c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846`.

Reference: W53 ko-zh-cn slot inventory; W52 ko-zh-tw furniture
（韓語週報 / 譯註｜ / 第N頁／共8頁）; donor ko-en excerpt for
insert, verbatim: "12월 31일 목요일 밤, 보신각 종이 울려요.
자정에 서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가
떠요." exercises=150.

Korean core frozen: Hangul multiset per page identical to core
(P1–P7 diff {}; P8 −안/내 only, the Q111 answer note's Korean
안내 replaced by Traditional Chinese 說明 in the explanation
layer). Explanation layer authored natively in Traditional
Chinese (Taiwan usage: 手帳、倒數、煙火、螢幕、計畫、報導、
最低工資、年終結算）, never converted from Simplified:
291 map entries / 489 replacements, count-verified two-phase
(scratch `build_map.py` + `map.json` + `apply_map.py`), plus
ABSTRACT rewritten natively. Source qualifiers kept in
half-sentence notes: 疑似患者每1,000名門診患者 (Q90/91/95/127),
票價…據公告 (Q72/78), 阿爾法羊是作者們的展望 (Q69), 預計人潮
chart keeps （행정안전부 공식 예상）.

## Spec

- 1950×2700, SOP §1.1 colours; masthead `Lucerna` (no article);
  footer 「Lucerna　韓語週報 VOL.10　LUCERNA KOREAN WEEKLY
  正文韓語　講解繁體中文」; page line 「第N頁／共8頁」;
  gloss prefix 「譯註｜」.
- Dual CJK font layering: Hangul Noto Serif/Sans CJK KR;
  Han ideographs Noto Serif/Sans CJK TC (TTC KR=1, TC=3),
  incl. serif TC routing for the Q140 translation stem;
  Latin Newsreader. Per-glyph census over 8 SVGs: Han 2,266
  glyphs all TC (sans 2,255 + serif 11), Han-not-TC 0,
  Hangul-not-KR 0. pdffonts print/web: KR + TC faces only
  (plus Newsreader, UnifrakturMaguntia) — 0 SC, 0 JP.
  Simplified-only probe {} in SVG, .text.md and ABSTRACT
  (scanner validated on core, where it fires).
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38;
  A2 50 / B1 73 / B2 27), answers from registry on P8,
  model 161 chars (printed range 150–200). Types: 完成句子 48,
  單選 52, 詞彙配對 16, 句型轉換 4, 造句 8, 判斷 4,
  完形單選 13, 翻譯 4, 寫作 1.
- Contents as core-ko (Bosingak bell 33 Thu night, first sun
  Fri 7:31 Ganjeolgot, three-day 連休， six year-end shows,
  농구영신, Stray Kids/BTS, minimum wage 10,700 / pension 10%,
  KDCA flu week 50, P7 -에 / -부터-까지 / -번-회）.

## Build / repro

Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
render under `tools/render.lock.d` atomic mkdir + owner.txt
(`w53-ko-zh-tw-builder-157447-1797938065`), MemAvailable
1,472,772 kB at claim (≥500 MB gate), own lock released after
owner check. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ko-zh-tw/`
(stale core PDFs/text/KIT/proofreads moved there, not deleted;
QC in qc/, no f-prefixed frames).

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-zh-tw
python run.py            # TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w53-ko-zh-tw 2026-w53-ko-zh-tw.text.md "Lucerna 韓語週報 VOL.10 — 제야의 종 · 첫 해 · 사흘 연휴"
python render.py         # under render.lock.d; print-fat to scratch
python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-fat.pdf <scratch>/print-jpeg.pdf
python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10.pdf
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf <scratch>/web-jpeg.pdf
python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/web-jpeg.pdf Lucerna-VOL10-web.pdf
```

## Gates (final build, 2026-12-22)

- run.py rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE;
  textmd 562 items, pages 1–8.
- freeze.py baseline 8/8 byte-identical, core integrity
  re-hash unchanged; diff rc 0, added CJK 853 = Traditional
  Chinese explanation layer, added Latin 0.
- p8.py extract noted 150/150; compare CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138, 139]
  (translation keys only; note-set equality). Answers
  three-way: registry 1–150 = P8 printed keys (149 contained
  verbatim; no. 150 open task prints ✓) = core P8 keys
  except the three translation keys.
- occlusion_audit 0 flags (selftest six classes fired),
  NEW vs core 0. boxtitle_check 77 titles / 1,144 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep 53 boxes,
  0 SPILL / 421 OBSERVE.
- Kinsoku visual-line scan 1,452 lines: 0 Traditional Chinese
  violations; 4 line-start 「·」 in Korean exercise options,
  byte-identical in core (frozen Korean). CJK↔Latin boundary
  worst advance gap −0.76, identical to core (D2 trailing-space
  fix already in core svglib, retested).
- check_core gloss fails 0, P7 phrases 8/8 verbatim, orphan 0;
  check_gloss gloss fails 0.
- .text.md complete (562 items, TOC, stems, golden sentences);
  internal-semantics grep all 0: serif/sans, hex colours, font
  names, saved,/exercises so far/TOTAL/MODEL/flow[, wrap,
  SOP/proofread/lint/scratch, W53/TODO/placeholder/registry/
  freeze/occlusion/cover, 簡體/简体. Duplicated long line: 1
  (Q68/Q128 stem, by design). Kana 0, Cyrillic 0.
- Dates/weekdays `TZ='Asia/Seoul' date -d`: 2026-12-24 Thu,
  25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu;
  2027-01-01 Fri, 02 Sat, 03 Sun, 09 Sat, 10 Sun, 15 Fri,
  19 Tue, 02-04 Thu, 02-07 Sun — all match print.
- PDFs 8 pages each, 1462.5×2025 pt; pdftotext print = web
  byte-identical (50,429 B), also identical to print-fat and
  web-raw; TO-FILL 14 occurrences in text.md / print / web.
- Render mean-abs-diff fat vs slim: print worst page 0.000072,
  web worst 0.000289 (≤0.0005); text layer byte-identical.
  Print 866,595 B (<1 MB).
- P8 answer min font 9.98 pt; last answer baseline 1886.2 pt
  (footer baseline 1968 pt).
- 8 cards viewed in full: no overflow/overlap/footer
  intrusion/tofu; TC glyph forms correct; badge/footer
  pairing visible every page; captions match images
  (P1 Donghae sunrise CC0, P2 DDP CC0, P3 concert crowd CC0,
  P4 Siena arena Public domain, P7 1893 Montreal rink
  Public domain, P8 Yongpyong ski CC0; assets/flu.jpg copied
  unprinted as in core).

## Deliverable hashes

- text 2026-w53-ko-zh-tw.text.md: 40,192 B,
  sha256 da28aaa916ef7763a923a87e432ba9f9e87d5f7fbc3e2c4f1dc39e76216688cc
- print Lucerna-VOL10.pdf: 866,595 B,
  sha256 f2a9c15acb7ffc9670b06a9abc3733e2afa8bfa5855f9096f89a7e42965bdbad
- web Lucerna-VOL10-web.pdf: 758,542 B,
  sha256 9a540296d4f490e05e99eb80ca5e43b75dfc38f6db5f4e4366c624ce82bd8b50
- ABSTRACT.txt: 342 B, Traditional Chinese single line,
  no ASCII double quotes,
  sha256 b7ed22cc7381c104c5483e10cef16eeddd144e64b4419165cb58b68f52be404e

## TO-FILL (14 markers, carried verbatim from core)

P2 sunrise final table [2026-12-31]; P2 DDP start [2026-12-31];
P2 short-term forecast [2026-12-29]; P3 award winners
[2026-12-31]; P3 SBS entertainment-award start [2026-12-30];
P3 SBS drama-award start [2026-12-31]; P3 MBC Gayo Daejejeon
stage order [2026-12-31]; P3 SBS Gayo Daejeon results
[2026-12-25]; P3 KBS entertainment-award MC [2026-12-26];
P4 basketball result [2026-12-31]; P4 V-league matchups
[2027-01-01]; P5 BTS live-viewing seats [2026-12-29];
P6 monthly-rent tax credit promulgation [2026-12-31];
P6 KDCA flu week 51 [2026-12-24]. Nothing pre-written;
reader-letters promise rolled to VOL.11 with disclosure.
