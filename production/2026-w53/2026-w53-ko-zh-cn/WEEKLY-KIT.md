# WEEKLY-KIT — 2026-w53-ko-zh-cn (VOL.10)

Edition: Korean target × Simplified Chinese reader, issue
2026-12-28 (Mon) – 2027-01-03 (Sun), VOL.10, 8 pages, A2–B2,
150 exercises. Fan-out of core-ko (independent proofread round 4
FINAL, 2026-12-21); the core explanation layer is already
Simplified Chinese, so this edition carries it verbatim.
Builder self-proofread round 1 complete (`proofread-round1.md`);
**not final** — fresh full independent proofread follows.
No insert, no commit, no push, index.json untouched.

## Source / core verification

Core four SHA recomputed before work, matching core KIT / FINAL:
text 40,171 B `6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54`;
print 790,098 B `6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade`;
web 1,538,824 B `a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596`;
ABSTRACT 348 B `c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846`.

Excerpt for insert (donor ko-en / ko-it frontmatter, verbatim,
both identical): "12월 31일 목요일 밤, 보신각 종이 울려요. 자정에
서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가 떠요."
exercises=150.

Korean core frozen verbatim: freeze diff added/removed strings
0 on P1–P7; P8 +2/−1 strings is the Q140 font-face split only
(see below), added CJK chars 0, added Latin 0. SVG P1–P7
byte-identical to core; P8 differs only in that one run's
font-family (KR→SC) plus the split text node.

## Spec

- 1950×2700, SOP §1.1 colours; masthead `Lucerna` (no article);
  footer 「Lucerna　韩语周报 VOL.10　LUCERNA KOREAN WEEKLY　正文韩语
  讲解简体中文」; page line 「第N版／共8版」; gloss prefix 「译注｜」
  (W52 ko-zh-cn furniture frame, VOL.9→10).
- Font layering: Hangul Noto Serif/Sans CJK KR; Han ideographs
  Noto Sans CJK SC (sans layer) and Noto Serif CJK SC (serif
  layer, Q140 stem); Latin Newsreader. Per-glyph census over
  8 SVGs: Han-not-SC 0, Hangul-not-KR 0; no TC/JP faces.
  pdffonts both PDFs: KR + SC faces only (plus Newsreader,
  UnifrakturMaguntia).
- Builder fix vs core: svglib serif branch routed Han to the
  KR serif face (Q140 「从周五到周日是三天连休。」 11 glyphs).
  Added serif_sc routing (count-asserted replace script in
  scratch); census bad glyph-face 11→0, text unchanged.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38;
  A2 50 / B1 73 / B2 27), answers from registry on P8,
  model 161 chars (printed range 150–200).
- Contents as core-ko (Bosingak bell 33 Thu night, first sun
  Fri 7:31 Ganjeolgot, three-day break, six year-end shows,
  농구영신, Stray Kids/BTS, minimum wage 10,700 / pension 10%,
  KDCA flu week 50, P7 -에 / -부터-까지 / -번-회).

## Build / repro

Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
render under `tools/render.lock.d` atomic mkdir + owner.txt
(`w53-ko-zh-cn-builder`), MemAvailable 1,460,380 kB at claim
(≥500 MB gate), own lock released after owner check.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ko-zh-cn/`

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-zh-cn
python run.py            # TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w53-ko-zh-cn 2026-w53-ko-zh-cn.text.md "Lucerna 韩语周报 VOL.10 — 제야의 종 · 첫 해 · 사흘 연휴"
python render.py         # under render.lock.d; print-raw to scratch
python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10.pdf
python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL10-web.pdf
```

## Gates (final build, 2026-12-22)

- run.py rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  NOSPACE; textmd regen byte-identical to shipped .text.md
  (562 items, pages 1–8).
- freeze.py baseline 8/8 byte-identical, core integrity
  re-hash unchanged; diff added CJK 0, added Latin 0
  (P8 +2/−1 = Q140 font split only).
- p8.py extract noted 150/150; compare CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality).
  Answers three-way: registry 1–150 = P8 printed keys
  (149 keys contained verbatim; no. 150 open task prints ✓)
  = core P8 keys (keydiff []).
- occlusion_audit 0 flags (selftest six classes fired),
  NEW vs core 0. boxtitle_check 77 titles / 1,144 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep 53 boxes,
  0 SPILL / 420 OBSERVE (core-identical geometry).
- Chinese kinsoku scan (visual lines rebuilt from SVG,
  scanner validated on it-zh-cn = its known 8): 0 line-start
  forbidden punctuation, 0 line-end opening brackets,
  0 punctuation-only lines.
- check_core gloss fails 0, P7 phrases 8/8 verbatim, orphan 0;
  check_gloss gloss fails 0.
- .text.md internal-semantics grep all 0: serif/sans standalone
  lines, hex colours, font names, saved,/exercises so far/
  TOTAL exercises/MODEL words/flow[, wrap, SOP/proofread/lint/
  scratch, W53/TODO/placeholder/registry/freeze/occlusion/cover.
  Duplicated long lines: 1 (Q68/Q128 stem, by design).
  Traditional-only probe {}, kana 0, cyrillic 0.
- Dates/weekdays `TZ='Asia/Seoul' date -d`: 2026-12-24 Thu,
  25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu;
  2027-01-01 Fri, 02 Sat, 03 Sun, 09 Sat, 10 Sun, 15 Fri,
  19 Tue, 02-04 Thu, 02-07 Sun — all match print.
- PDFs 8 pages each, 1462.5×2025 pt; pdftotext print = web
  byte-identical (50,343 B plain, 91,501 B -layout);
  TO-FILL 14 occurrences in text.md / print / web.
- Render mean-abs-diff fat vs slim: print worst page 0.000072,
  web worst 0.000289 (≤0.0005); text layer byte-identical.
  Print 791,327 B (<1 MB).
- P8 answer min font 9.98 pt; last answer baseline 1886.2 pt
  (footer baseline 1968 pt).
- 8 cards viewed in full: no overflow/overlap/footer
  intrusion/tofu; SC glyph forms correct; badge/footer
  pairing visible every page; captions match images
  (P1 Donghae sunrise CC0, P2 DDP CC0, P3 concert crowd CC0,
  P4 Siena arena Public domain, P7 1893 Montreal rink
  Public domain, P8 Yongpyong ski CC0; assets/flu.jpg copied
  unprinted as in core).

## Deliverable hashes

- text 2026-w53-ko-zh-cn.text.md: 40,171 B,
  sha256 6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54
- print Lucerna-VOL10.pdf: 791,327 B,
  sha256 35cd7a7233a79fdf34a234c20081f87f1328af57712883ac78c48a6b8a5ba371
- web Lucerna-VOL10-web.pdf: 1,521,343 B,
  sha256 33247b2d880455da49b224d707b6b5a63c1217b92bcbfc0b9ee1f16eb9f5384c
- ABSTRACT.txt: 348 B, Simplified Chinese single line,
  no ASCII double quotes,
  sha256 c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846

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
