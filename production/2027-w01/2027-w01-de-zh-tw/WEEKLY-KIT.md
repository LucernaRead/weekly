# WEEKLY-KIT — Die Lucerna · 德語週報 VOL.11 · 繁體中文講解 (de-zh-tw)

- Target de, reader native zh-tw, slug 2027-w01-de-zh-tw, week 2027-01-04–01-10,
  VOL.11, 8 pages, A2–B2, 150 exercises. Fan-out of core `core-de`.
  Build only; not published, no git, not FINAL (awaiting independent proofread).
- Core four SHA recomputed at start, match core KIT §8 / dispatch:
  text 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 (44,951 B);
  print f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8 (638,947 B);
  web 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9 (352,228 B);
  ABSTRACT 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4 (374 B).
  Core not modified (freeze baseline re-hash unchanged).
- Reference: W52/W53 de-zh-tw furniture/font route only （德語週報， 譯註｜,
  德語正文　繁體中文講解 — 給繁體中文讀者的版本, footer 正文德語　講解繁體中文
  + 第N版／共8版, TC faces). The zh-cn edition was not consulted.
- Explanation layer authored natively in Traditional Chinese (Taiwan usage)
  directly from the German core — never converted from Simplified:
  bridges, glosses （譯註｜), vocab boxes (every entry with TC gloss),
  UND SIE prompts, instr/type labels （完形填空 55 / 選擇題 52 / 造句 13 /
  改寫 4 / 判斷對錯 8 / 詞語配對 12 / 對話 5 / 寫作 1), captions + photo
  credits （照片：… — CC0/公共領域）, P7 toolbox/phrase glosses + Fehlerklinik
  notes, furniture, footer. Section bands/box titles byte-identical to core;
  P8 band adds 練習與答案 / 期末測驗 / 全部答案見本頁下方. Masthead pairing
  badge visible P1 （德語週報 VOL.11 + 德語正文　繁體中文講解） and footer
  every page. Simplified-only probe {} in SVG and .text.md. No German
  explanation residue (HINWEIS / ERKLÄRUNGEN AUF DEUTSCH / Antworten auf
  Seite 8 / public domain absent).
- German core frozen: registry vs core n/page/level/key identical 150/150;
  102 answer notes carry Traditional Chinese. P8 compare CLEAN, keydiff [].
- Fonts: svglib `_tc_index` (TC face), `_D5_READER="cjk"`, Noto Serif/Sans
  CJK TC only for reader layer, Latin in Newsreader. CJK SVG runs: 402 sans
  TC + 57 serif TC, non-TC 0. pdffonts print/web: Newsreader +
  UnifrakturMaguntia + Noto Sans/Serif CJK TC (tc) embedded subsets only —
  no SC/JP/KR.
- Applied via scratch `map.json` (278 literal rules, 428 replacements,
  two-phase count-verified apply_map.py; clean first run) + 6 fix replaces
  (P6 chart labels restored to German 8/5 Länder after note-rule collision;
  3 bridge shortenings; 1 clinic-note shortening), each count-asserted.
  Build sources never edited with muse.write/edit. Builds ran in scratch
  copy, not in the edition dir. Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-zh-tw/`
  (stale core deliverables in stale-core/, not deleted).

## Build reproduction

```
# in a scratch copy of this directory (not the edition dir):
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2027-w01-de-zh-tw.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python verify.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print fat, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL11-de-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> <web-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-q80> Die-Lucerna-VOL11-de-zh-tw.web.pdf
```

## Measurements / gates (final build, 2026-12-28)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- verify.py rc=0: by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38},
  by level A2 69 / B1 68 / B2 13, numbering continuous, SVGs byte-identical
  on re-run, SOP 1.1 style audit True, P7 verbatim 8/8 at 2x, forbidden
  terms none, CJK on all 8 pages, headline 36/56, TC footer + 第N版／共8版
  8/8, top band no overlap, MUSTER 範文（100詞） = 100 words, P8 min font
  13.0 units = 9.75 pt, TO-FILL markers 18.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition rc=0: added CJK 2,091
  chars = Traditional Chinese explanation layer; added Latin strings 235,
  adjudicated run fragments split at CJK boundaries (German headwords in
  glosses, numbers, furniture, P8 key rewrap) — no new German core text;
  removed strings are the German explanation layer/furniture + P8 key
  rewrap fragments only.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0 uncertain=[] keydiff=[]. P8 deepest non-footer bbox bottom
  1915.8 pt / 2025 pt, last answer baseline origin y=1913.0 pt (web PDF,
  PyMuPDF), min font 9.75 pt.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 30 titles, 301 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 32 boxes, 92 candidates, 0 SPILL / 92 OBSERVE.
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 4 Jan Mon, 5 Tue,
  6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 11 Mon, 13 Wed — match print.
- pdftotext print vs web byte-identical 45,157 B (cmp clean; also identical
  to print-fat and web-raw), 18 TO-FILL each. Both PDFs 8 pages,
  1462.5×2025 pt.
- Print PDF 875,784 B (<1 MB): raw 4,826,063 → flate q80 1,950,871 →
  font_dedup (4 CJK TC families merged) 875,784; render mean-abs-diff
  fat vs final worst page 0.000126, mean 0.000039 (≤0.0005).
- Web PDF 624,691 B: webpdf raw 1,696,609 → flate q80 770,743 →
  font_dedup 624,691; render diff worst page 0.000367, mean 0.000119
  (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; TC glyph
  forms correct; badge/footer pairing visible every page; images credited
  as core, captions match crops. One defect found and fixed in self-check:
  P6 chart labels 8/5 Länder had been caught by answer-note rules
  (shown as 8個邦/5個邦） — restored to German, rebuilt, all gates re-run,
  P6 card re-viewed.
- Render lock: claimed atomically (mkdir + owner.txt marker, verified
  before rendering; tight 2 s foreground polling under contention),
  MemAvailable ≥500 MB gate held, own lock only released after marker check.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII double quotes, 429 B.

## Files & SHA256

- 2027-w01-de-zh-tw.text.md — 44,488 B — ea86f99e8601f4a2c263ad691599a1a6f61ad57906adf5c7c7a7aa97e25f009a
- Die-Lucerna-VOL11-de-zh-tw.pdf — 875,784 B — 9ed1cbedbfdaddd425dd556e21cb48a5c4273852ad553934511eb2abc3820b17
- Die-Lucerna-VOL11-de-zh-tw.web.pdf — 624,691 B — 6296284bec054756d62db681ca875c1459cddec88e709c0fe89c53d65b595119
- ABSTRACT.txt — 429 B — 637e0f14a5bb2c34edd7caf5465bf9aff3b40520d9f7a958ec992a0d8cb9fc2a

## TO-FILL (12 items, 18 literal markers, carried verbatim from the core, 1:1 with core KIT §5)

1. Berlin „Yeah 27!" attendance — due 31 Dec (P1).
2. Dinner for One ratings — due 31 Dec (P1, P3).
3. Sternsinger Münster exact participation — due 29 Dec (P1, P3).
4. NEINhorn opening audience — due 3 Jan (P1, P3).
5. Vierschanze finals results — due 5–6 Jan (P4; calendar note „TO-FILL 5 bis 8").
6. Tour de Ski results — due 5–10 Jan (P4).
7. Biathlon Ruhpolding results — due 6–10 Jan (P4).
8. Bundesliga MD15 results — due 8–10 Jan (P4).
9. Darts final result — due 3 Jan (P4, P5).
10. Silvesterlauf results — due 31 Dec (P4).
11. Fireworks/PM values — due 1 Jan (P4, P6).
12. Real reader letters — due before VOL.12 (P7, marker inside TC defer line, verbatim).

Grep-verified: text.md 18, pdftotext print 18, web 18. Nothing invented;
no answer depends on a TO-FILL value.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting independent
proofread. Not inserted/committed/pushed; index.json untouched.
