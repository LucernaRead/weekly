# WEEKLY-KIT — Die Lucerna · 德語週報 VOL.10 · 繁體中文講解 (de-zh-tw)

- Target de, reader native zh-tw, slug 2026-w53-de-zh-tw, week 2026-12-28–2027-01-03,
  VOL.10, 8 pages, A2–B2, 150 exercises. Fan-out of FINAL core `core-de`
  (independent proofread round 4, FINAL). Build only; not published.
  First Traditional-Chinese-column edition of W53.
- Core four SHA recomputed at start, all match core KIT §8:
  text 4a2d001aa25a089023b79f84dbe7ff300118ce18c1c34dcfe34705ca25e76cea (45,249 B);
  print 1fd0321b740509c5484196a0be937334e4f797861cdfb6c418ea6128c1834fcb (642,022 B);
  web bcec307289b085da0109e4fe798c421e0589bd4ccfac2b99dddf592f6e744c44 (328,233 B);
  ABSTRACT f70b5c26f4d0eae1411c6328e20c1c2c03839838436d8902195c03f2586457e2 (314 B).
  Core not modified (freeze baseline re-hash unchanged).
- Reference editions: W53 `2026-w53-de-zh-cn` (slot inventory / build route only),
  W52 `2026-w52-de-zh-tw` (furniture/ABSTRACT frame: 德語週報, 譯註｜,
  德語正文　繁體中文講解 — 給繁體中文讀者的版本, footer 正文德語　講解繁體中文
  + 第N版／共8版, TC font faces), donor `2026-w53-de-en` excerpt.
  Excerpt for insert (donor de-en, verbatim): "Am Montag springen die Frauen in
  Oberstdorf. Am 28. Dezember um 15.15 Uhr beginnt dort die Vierschanzentournee
  der Frauen — zum ersten Mal springen sie an allen vier Orten mit: Oberstdorf,
  Garmisch-Partenkirchen, Innsbruck und Bischofshofen." exercises=150.
- Explanation layer authored natively in Traditional Chinese (Taiwan usage)
  directly from the German core — never converted from Simplified, no OpenCC:
  bridges, glosses （譯註｜), vocab boxes, UND SIE prompts, instr/type labels
  （完形填空 55 / 選擇題 52 / 造句 13 / 改寫 4 / 判斷對錯 8 / 詞語配對 12 /
  對話 5 / 寫作 1), captions + photo credits （照片：… — CC0/公共領域）,
  P7 toolbox/phrase glosses + Fehlerklinik notes, furniture, footer.
  Section bands and box titles byte-identical to core; P8 band adds
  練習與答案 / 期末測驗 / 全部答案見本頁下方. Qualifiers kept
  （攝於2021年新年，一如每年午夜； der Glücksbringer 據說能帶來好運；
  gesetzt 種子名單裡有固定編號； 556 Milliarden，即5560億； 每季393歐元）.
  Simplified-only probe {} in SVG and .text.md (shared chars 面/里/後
  adjudicated TC-valid and excluded from the probe; none occur as simplified
  forms). No German explanation residue (HINWEIS / ERKLÄRUNGEN AUF DEUTSCH /
  Antworten auf Seite 8 absent).
- German core frozen: registry vs core n/page/level/key identical 150/150;
  92 answer notes carry Traditional Chinese. P8 compare CLEAN, keydiff [].
- Fonts: svglib `_tc_index` (TC face index 3 in all four Noto CJK TTCs,
  verified), `_D5_READER="cjk"`, Noto Serif/Sans CJK TC only for the reader
  layer, Latin in Newsreader. pdffonts print/web: Newsreader +
  UnifrakturMaguntia + Noto Sans/Serif CJK TC embedded subsets only —
  no SC/JP/KR. CJK↔Latin direct adjacency in SVG runs: 0; junctions viewed
  on all 8 cards, no overlap/tofu, no eaten spaces.
- Kinsoku: visual-line scan (runs grouped by baseline, columns segmented by
  true run-end gap via svglib text_w) 1,459 lines, 0 violations.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md); captions
  checked against crops (P1 Berlin fireworks/Brandenburg Gate, P3 crowned
  Sternsinger, P4 1907 ski jump, P7 reading room, P8 darts in board).
- Applied via scratch `map.json` (215 literal rules, 389 replacements,
  incl. 4 TC-face rules) + `apply_map.py` (two-phase count-verified,
  abort-writes-nothing; clean first run). Later fix rounds (P8 note
  shortening) via exec Python replace scripts with count asserts.
  Build sources never edited with muse.write/edit. Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-de-zh-tw/`
  (stale core PDFs/text/KIT/proofreads moved there, not deleted; QC in qc/,
  no f-prefixed frames).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-de-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + 2026-w53-de-zh-tw.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Die-Lucerna-VOL10-de-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> <web-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-q80> Die-Lucerna-VOL10-de-zh-tw.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends: P1-headline 1713, P1-quiz 2486, P2-ex 2247 (col 3/3), P3-ex 2141,
  P4-ex 2347, P5-ex 2132 (col 2/3), P6-ex 2220, P7 col3 1454.5, P8-battery 1260,
  P8-keys 2548 (bottom 2560; first build 2564 — answer notes shortened,
  re-measured 2548).
- verify.py rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18,
  7:12, 8:38}, by level A2 69 / B1 68 / B2 13, numbering continuous,
  SVGs byte-identical on re-run, SOP 1.1 style audit True, P7 verbatim ≥2 each
  (phrase 1 = 3 incl. MUSTER), forbidden terms none (incl. HINWEIS /
  ERKLÄRUNGEN AUF DEUTSCH), CJK on all 8 pages, Simplified-only probe {},
  headline 30/56, Chinese footer + 第N版／共8版 8/8, top band no overlap,
  MUSTER 範文（100詞） = 100 words, P8 min font 13.0 units = 9.75 pt.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition rc=0: added CJK 1,994 chars =
  Traditional Chinese explanation layer; added Latin strings 221, adjudicated
  run fragments split at CJK boundaries (German headwords in glosses, numbers,
  furniture, P8 key rewrap) — no new German core text; removed strings are the
  German explanation layer/furniture + P8 key rewrap fragments only.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0 uncertain=[] keydiff=[] (note-set equal to core; all 150
  answers rechecked against registry keys). P8 deepest non-footer bbox
  bottom 1897.2 pt / 2025 pt, last answer baseline origin y=1894.4 pt
  (web PDF, PyMuPDF), min font 9.75 pt; keys flow end y=2548 SVG units
  (footer line 2596).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 30 titles, 304 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep.py: 32 boxes, 96 candidates, 0 SPILL / 96 OBSERVE.
- .text.md internal-semantics grep: serif/sans standalone lines 0, hex
  colours 0, font names 0, saved,/exercises so far/TOTAL/MODEL/flow[ 0,
  SOP/proofread/lint/scratch 0; duplicated long line is the legitimately
  repeated exercise stem (P2/P8). Stems, golden-sentence sources and TOC
  present (P1 IN DIESER AUSGABE, P7 SÄTZE DER WOCHE with 第N版 tags).
- Dates/weekdays verified `TZ='Europe/Berlin' date -d`: 28 Dec Mon,
  29 Dec Tue, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue,
  6 Jan Wed, 8 Jan Fri — all match print + ABSTRACT.
- pdftotext print vs web byte-identical 45,218 B (cmp clean; also identical
  to print-fat and web-raw), 10 TO-FILL each. Both PDFs 8 pages,
  1462.5×2025 pt.
- Print PDF 906,721 B (<1 MB): raw 4,770,025 → flate q80 1,894,833 →
  font_dedup (4 CJK TC families merged) 906,721; render mean-abs-diff
  fat vs final worst page 0.000164, mean 0.000040 (≤0.0005).
- Web PDF 628,576 B: webpdf raw 1,357,513 → flate q80 747,784 →
  font_dedup 628,576; render diff worst page 0.000217, mean 0.000077
  (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; TC glyph
  forms correct; badge/footer pairing visible every page; images credited
  as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-de-zh-tw-fix-vol11`) first try, MemAvailable 1,606,428 kB at claim
  (≥500 MB gate), released own lock only after verifying marker.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII double quotes, 396 B.

## Files & SHA256

- 2026-w53-de-zh-tw.text.md — 44,509 B — 73d2fe6248c2fa4c0be42fb02add88a6ae7effc95715b4a80eaa642d9b2bc837
- Die-Lucerna-VOL10-de-zh-tw.pdf — 906,721 B — 498af1efa523e8064344dd8d17854bc18db1193d4313bb10c3f70ddc5997345d
- Die-Lucerna-VOL10-de-zh-tw.web.pdf — 628,576 B — 304c399eec431ae90221dfdf0c4621114fa6364b1c3829778e944fb5a635e78f
- ABSTRACT.txt — 396 B — dacbe87db7ba2c6494aa276337d668d1e42a4487288fd1a1d748c1342573239b

## TO-FILL (10 literal markers, carried verbatim from the core, 1:1 with core KIT §5)

1. [TO-FILL 1 · fällig 28. Dezember bis 3. Januar] P4 Vierschanzentournee results.
2. [TO-FILL 2 · fällig 29. Dezember] P3 Sternsinger actual participation.
3. [TO-FILL 3 · fällig 31. Dezember] P1 Berlin "Yeah 27!" attendance.
4. [TO-FILL 4 · fällig 27. Dezember] P4 darts German round-3 results;
   [TO-FILL 4 · fällig 3. Januar] P4 darts final result (two markers).
5. [TO-FILL 5 · fällig 3. Januar] P3 NEINhorn opening audience.
6. [TO-FILL 6 · fällig 31. Dezember] P4 Silvesterlauf results.
7. [TO-FILL 7 · fällig 31. Dezember] P3 Dinner for One ratings.
8. [TO-FILL 8 · fällig vor VOL.11] P7 real reader letters (marker inside the
   Chinese defer line, verbatim).
9. [TO-FILL 9 · fällig 1. Januar] P6 fireworks sales/PM values.

Grep-verified: text.md 10, pdftotext print 10, web 10. Nothing invented.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting independent
proofread. Not inserted/committed/pushed; index.json untouched.

## Fix log

- 2026-12-22 fix (independent proofread round 2, sole issue): P7 LESERBRIEFE
  defer line wrapped「將刊登在 VOL.1 / 1。」(VOL.11 split, read as VOL.1).
  Shortened in content7.py (exec replace, count-asserted 1) to
  「將刊於 VOL.11。」— VOL.11 now whole on one visual line (P7 card viewed).
  Whole edition re-rendered, all gates re-run: run TOTAL 150 zero warnings
  (P7 col3 ends 1454.5); freeze baseline 8/8 + diff rc=0 (added CJK 1,994,
  added Latin 221 adjudicated as before); p8 compare CLEAN 150/150
  missing=[] extra=0 uncertain=[] keydiff=[]; occlusion 0 flags;
  boxtitle 30 titles/304 body lines 0 DEFECT/0 OBSERVE; spill 32 boxes
  0 SPILL/96 OBSERVE; kinsoku visual-line scan 1,459 lines 0 violations;
  CJK runs 446 all Noto CJK TC, non-TC 0; Simplified-only probe {};
  .text.md complete (TOC S.2–S.8, SÄTZE DER WOCHE, stems), internal grep 0;
  pdftotext print=web byte-identical 45,218 B, TO-FILL 10/10/10;
  print render diff worst 0.000164 mean 0.000040, web worst 0.000217
  mean 0.000077 (≤0.0005); 8 cards viewed, no overflow/overlap/footer
  intrusion. Render lock claimed atomically (mkdir + owner
  `w53-de-zh-tw-fix-vol11`, MemAvailable 1,606,428 kB ≥500 MB), own lock
  only released after marker check. Four SHA above re-measured after fix.
  Not published; awaiting independent re-proofread.
