# WEEKLY-KIT — La Lucerna · 義大利語週報 VOL.10 · 繁體中文講解 (it-zh-tw)

- Target it, reader native zh-tw, slug 2026-w53-it-zh-tw, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of FINAL core `core-it` (independent proofread round 6,
  FINAL, 0 findings). Build only; not published.
- Core four SHA recomputed at start, all match core KIT §8:
  text b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a (50,453 B);
  print 854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc (449,679 B);
  web a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7 (371,943 B);
  ABSTRACT f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f (314 B).
  Core not modified (freeze baseline re-hash unchanged).
- Reference editions: W53 `2026-w53-it-zh-cn` (explanation-slot
  inventory only), W52 `2026-w52-it-zh-tw` (Traditional furniture:
  義大利語週報 / 正文義大利語　講解繁體中文 / 講解 — prefix /
  換你試試 / 簡訊 / 快問快答 / 你呢？ / 測驗與答案 /
  答案 — 按版整理，依題號找 / 本週金句（摘自本期文章） /
  第N版／共8版 / 第N版練習), W53 `2026-w53-it-en` donor excerpt
  for insert (verbatim): "Giovedì 31 dicembre l'Italia festeggia il
  Capodanno in piazza. A Palermo la Rai trasmette in diretta
  «L'anno che verrà», con Marco Liorni." exercises=150.
- Italian core frozen: registry vs core n/page/level/key identical
  150/150 except no. 150 open-task label translated; types translated
  only （完成句子 62 / 單選 61 / 詞彙配對 12 / 造句 7 / 判斷對錯 3 /
  找錯誤 4 / 寫作 1). P8 compare CLEAN, keydiff [].
- Explanation layer all Traditional Chinese native-written (Taiwan
  usage, never converted from Simplified): bridges （講解 —), vocab
  boxes, E TU? prompts (Italian question kept, instruction Chinese),
  instr/type labels, captions + photo credits （照片：… — Wikimedia
  Commons，公有領域/CC0), P7 Nota boxes + errori tipici notes +
  frasi glosses (Pagina N labels kept per precedent), furniture.
  Section bands keep Italian title + Chinese （生活/文化/體育/青年/
  深讀/語言/測驗與答案）; band subtitles Italian + Chinese.
  Qualifiers/scope kept (P4 台伯河跳水預計1月1日中午（尚待確認）;
  P6 講解 付印時最終投票還沒結束…不寫結果； P2 整個假期出遊的人裡，
  91%留在義大利 — population scope; P6 圖表是真實數據，並註明來源；
  P8 582＋679＝1261（兩個不同平均數相加）; P7 沒有真正的來信及時送到）.
  P7 Nota keeps BOTH triggers «spero che» and «è bello che»
  (text.md: spero che ×6, è bello che ×2). Simplified-only probe {}
  in .text.md and ABSTRACT (里/雪 are shared TC forms, excluded);
  no Italian explanation residue (Nota — / SPIEGAZIONI /
  Le risposte sono / dominio pubblico / Foto: / Completa con /
  Leggi la pagina / Testo modello / SETTIMANALE all 0).
- Fonts: svglib _D5_READER=cjk, TC face index + Noto Serif/Sans CJK
  TC family names (count-asserted swap from core SC), Latin in
  Newsreader. pdffonts print/web: Newsreader + UnifrakturMaguntia +
  Noto Sans/Serif CJK TC embedded subsets only, no SC/JP/KR.
  CJK↔Latin junctions viewed on all 8 cards: no overlap/tofu.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md);
  captions checked against crops (P1 Politeama old photo, P2
  spumante, P3 Fenice 1950, P4 Bormio stands, P5 Mina 1960, P7
  Manzoni/Hayez, P8 Vermeer letter).
- Applied via scratch `map.json` (238 literal rules, 467
  replacements) + `apply_map.py` (two-phase count-verified,
  abort-writes-nothing), plus 5 count-asserted ESERCIZI 第N版練習
  labels and 4+2 kinsoku shortenings. Build sources never edited
  with muse.write/edit. Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-it-zh-tw/`
  (stale core PDFs/text/proofreads moved there, not deleted).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-it-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry.json to scratch + 2026-w53-it-zh-tw.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF + web PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Lucerna-VOL10-it-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-fat> Lucerna-VOL10-it-zh-tw.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}, by level
  A2 46 / B1 71 / B2 33, model 88 words. Flow ends as core (P1-quiz
  2491, P2-ex 2338, P3-ex 2053, P4-ex 2454, P5-ex 2547, P6-ex 2351,
  P7 col3 1412.5, P8-keys 2484 bottom 2552).
- kinsoku visual-line scan of all 8 SVGs: 0 flagged lines (first
  build flagged 5 lines / 7 hits; 6 strings shortened/rephrased in
  explanation layer only, Italian frozen; U+00B7 excluded as frozen
  Italian separator).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition: added CJK 2,619
  chars = Traditional Chinese explanation layer; added Latin strings
  298 adjudicated run fragments split at CJK boundaries (Italian
  headwords quoted in Chinese notes, numbers, furniture, P8 key
  rewrap) — no new Italian core text; removed strings are the
  Italian explanation layer/captions/furniture + P8 note rewrap only.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0 uncertain=[] keydiff=[] (note-set equal to core).
  Answers: registry keys = P8 printed keys (keydiff []) = .text.md
  answer lines 1–150. P8 min answer font 9.75 pt (both PDFs,
  PyMuPDF spans); last answer baseline 1902.3 pt / 2025 pt, above
  the footer (1968 pt).
- occlusion_audit.py: selftest OK (6 planted classes fired),
  0 flags. boxtitle_check.py: 24 titles, 238 body lines, 0 DEFECT /
  0 OBSERVE. spill_sweep.py: 29 boxes, 123 candidates, 0 SPILL /
  123 OBSERVE (adjudicated: head/band texts near box edges or
  geometry identical to the core).
- .text.md internal-semantics grep: serif/sans standalone lines 0,
  hex colours 0, font names 0, saved,/exercises so far/TOTAL
  exercises/MODEL words/flow[ 0, SOP/proofread/lint/scratch 0,
  2026-w53/W53/TODO 0, duplicated long lines none. Complete export
  2,518 lines.
- Dates/weekdays verified `TZ='Europe/Rome' date -d`: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed,
  16 Feb Tue, 20 Feb Sat — all match print.
- pdftotext print vs web byte-identical: plain 50,609 B, -layout
  109,902 B (cmp clean), 11 TO-FILL occurrences each; fat/final
  text identical both PDFs. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 764,230 B (<1 MB): raw 3,878,093 → flate q80 2,475,721
  (7 image streams) → font_dedup (4 CJK TC families merged)
  764,230; render mean-abs-diff fat vs final worst page 0.000111,
  mean 0.000025 (≤0.0005); text layer byte-identical pre/post.
- Web PDF 883,305 B: webpdf raw 1,898,810 → flate q80 883,305
  (7 image streams); render diff worst 0.000267, mean 0.000104
  (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  TC glyph forms correct; badge/footer pairing visible every page;
  images credited as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-it-zh-tw-builder`) first try, MemAvailable 914,840 kB at
  claim (≥500 MB gate), released own lock only after verifying
  marker.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII double
  quotes, 416 B.

## Files & SHA256

- 2026-w53-it-zh-tw.text.md — 49,916 B — decd38216ebd843f3b7e62e454b469ddcd28dffd1d19d7f33c2075bf573f7534
- Lucerna-VOL10-it-zh-tw.pdf — 764,230 B — 279949923f47c11bd6296b9c0a8aef7b988cf4a9aff34cbb02db0c0a11892595
- Lucerna-VOL10-it-zh-tw.web.pdf — 883,305 B — 0440df95b2ca8457cc3d4fc0e836dbfa4ac4eb03573c8583041d1cf6dd7dd2f1
- ABSTRACT.txt — 416 B — bfd6aff8f78e6a1661631e11a78ae8c586c8677a7ca29225e3acce523159132b

## TO-FILL (11 literal markers, carried verbatim from the core, 8 groups as core KIT §7)

1. Rai «L'anno che verrà» full cast/scaletta, piazza crowds, TV
   ratings — P1 (2 markers) — after 31 Dec.
2. Cinema weekend box-office ranking — P3 and P5 (2 markers) —
   after 4 Jan.
3. Bormio downhill + super-G results — P4 — after 28/29 Dec.
4. Volleyball Coppa Italia semifinalists + SuperLega scores — P4 —
   after 30 Dec / 3 Jan.
5. Serie A MD17 ten scores + standings — P4 (3 markers) — after
   3 Jan.
6. Tuffo nel Tevere confirmation — P4 (printed «atteso») — 1 Jan.
7. Manovra Camera/Senate vote outcomes + Gazzetta Ufficiale — P6 —
   by 31 Dec.
8. President's year-end message time/words — P6 — 31 Dec evening.

Grep-verified: text.md 11, pdftotext print 11, web 11 (occurrences).
Nothing invented; reader-letters promise rolled to VOL.11 with
Chinese disclosure, as in the core.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting full
independent proofread. Not inserted/committed/pushed; index.json
untouched.
