# WEEKLY-KIT — La Lucerna · 意大利语周报 VOL.10 · 简体中文讲解 (it-zh-cn)

- Target it, reader native zh-cn, slug 2026-w53-it-zh-cn, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of FINAL core `core-it` (independent proofread round 6,
  FINAL, 0 findings). Build only; not published.
- Core four SHA recomputed at start, all match core KIT §8:
  text b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a (50,453 B);
  print 854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc (449,679 B);
  web a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7 (371,943 B);
  ABSTRACT f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f (314 B).
  Core not modified (freeze baseline re-hash unchanged).
- Reference editions: W52 `2026-w52-it-zh-cn` (furniture/ABSTRACT
  frame, VOL.9→10, gloss prefix 译注｜, footer 正文意大利语　讲解简体中文
  + 第N版／共8版, type/instr labels 完成句子/单选/词汇配对/造句/判断对错/
  找错误/写作 + 填空/把词和释义配对/判断/改正, match definitions kept
  Italian as exercise material, answer notes + captions in Simplified
  Chinese) and W53 `2026-w53-it-en` (explanation-layer inventory of
  this core). Excerpt for insert (donor it-en frontmatter, verbatim):
  "Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A
  Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco
  Liorni." exercises=150.
- Italian core frozen: registry vs core n/page/level/key identical
  150/150 except no. 150 open-task label translated; types translated
  only （完成句子 62 / 单选 61 / 词汇配对 12 / 造句 7 / 判断对错 3 /
  找错误 4 / 写作 1). P8 compare CLEAN, keydiff [].
- Explanation layer all Simplified Chinese native-written (never
  converted from Traditional): bridges （译注｜), vocab boxes, E TU?
  prompts (Italian question kept, instruction Chinese), instr/type
  labels, captions + photo credits （照片：… — Wikimedia Commons,
  公共领域/CC0), P7 Nota boxes + errori tipici notes + frasi glosses
  (Pagina N labels kept per W52 precedent), furniture （意大利语周报
  VOL.10 / 正文意大利语　讲解简体中文）, footer + 第N版／共8版.
  Section bands keep Italian title + Chinese （生活/文化/体育/青年/深读/
  语言/练习与答案）; band subtitles Italian + Chinese. Qualifiers kept
  (e.g. P4 note 台伯河跳水预计在1月1日中午（尚待确认）; P6 Nota
  付印时最终投票尚未结束…不写结果； P2 note 整个假期出行的人中91%
  留在意大利 — population scope kept; P8 note 582＋679＝1261
  （两个不同平均数之和）; P7 letters disclosure 没有真正的来信及时到达）.
  P7 Nota keeps BOTH triggers «spero che» and «è bello che»
  (text.md: spero che ×6, è bello che ×2). Traditional-only probe {}
  in .text.md; no Italian explanation residue (Nota — / SPIEGAZIONI /
  Le risposte sono / dominio pubblico / Foto: / Completa con /
  Leggi la pagina / Testo modello all 0).
- Fonts: svglib _D5_READER=cjk, Noto Serif/Sans CJK SC faces only for
  the reader layer, Latin in Newsreader. pdffonts print/web:
  Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC embedded
  subsets only, no TC/JP/KR. CJK↔Latin junctions viewed on all 8
  cards: no overlap/tofu.
- Images: core PD/CC0 set only, credits as core (assets/CREDITS.md);
  captions checked against crops (P1 Politeama old photo, P2
  spumante, P3 Fenice 1950, P4 Bormio stands, P5 Mina 1960, P7
  Manzoni/Hayez, P8 Vermeer letter).
- Applied via scratch `map.json` (238 literal rules, 467
  replacements) + `apply_map.py` (two-phase count-verified,
  abort-writes-nothing), plus per-file count-asserted ESERCIZI
  第N版练习 labels. Build sources never edited with muse.write/edit.
  Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-it-zh-cn/`
  (stale core PDFs/text/KIT/proofreads moved there, not deleted).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-it-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry.json to scratch + 2026-w53-it-zh-cn.text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF + web PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-fat> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> Lucerna-VOL10-it-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-fat> Lucerna-VOL10-it-zh-cn.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}, by level
  A2 46 / B1 71 / B2 33, model 88 words. Flow ends: P1-quiz 2491,
  P2-ex 2338, P3-ex 2053, P4-ex 2454, P5-ex 2547, P6-ex 2351,
  P7 col3 1412.5, P8-keys 2484 (bottom 2552).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition: added CJK 2,774
  chars = Simplified Chinese explanation layer; added Latin strings
  294 adjudicated run fragments split at CJK boundaries (Italian
  headwords quoted in Chinese notes, numbers, furniture, P8 key
  rewrap) — no new Italian core text; removed strings are the
  Italian explanation layer/captions/furniture + P8 note rewrap only
  (longest removed = P1 Politeama caption, explanation layer).
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0 uncertain=[] keydiff=[] (note-set equal to core).
  Answers three-way: registry keys = P8 printed keys (keydiff [])
  = .text.md answer lines 1–150. P8 min answer font 9.75 pt (both
  PDFs, PyMuPDF spans); last answer baseline 1902.3 pt / 2025 pt,
  above the footer (1968 pt).
- occlusion_audit.py: selftest OK (6 planted classes fired),
  0 flags. boxtitle_check.py: 24 titles, 239 body lines, 0 DEFECT /
  0 OBSERVE. spill_sweep.py: 29 boxes, 124 candidates, 0 SPILL /
  124 OBSERVE (adjudicated: head/band texts near box edges or
  geometry identical to the core).
- .text.md internal-semantics grep: serif/sans standalone lines 0,
  hex colours 0, font names 0, saved,/exercises so far/TOTAL
  exercises/MODEL words/flow[ 0, SOP/proofread/lint/scratch 0,
  2026-w53/W53/TODO 0, duplicated long lines none.
- Dates/weekdays verified `TZ='Europe/Rome' date -d`: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed,
  16 Feb Tue, 20 Feb Sat — all match print.
- pdftotext print vs web byte-identical: plain 50,997 B, -layout
  110,800 B (cmp clean), 11 TO-FILL occurrences each. Both PDFs
  8 pages, 1462.5×2025 pt.
- Print PDF 676,617 B (<1 MB): raw 3,430,465 → flate q80 2,028,093
  (7 image streams) → font_dedup (4 CJK SC families merged)
  676,617; render mean-abs-diff fat vs final worst page 0.000102,
  mean 0.000025 (≤0.0005); text layer byte-identical pre/post.
- Web PDF 770,968 B: webpdf raw 1,786,473 → flate q80 770,968
  (7 image streams); render diff worst 0.000267, mean 0.000104
  (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  SC glyph forms correct; badge/footer pairing visible every page;
  images credited as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-it-zh-cn-builder`) first try, MemAvailable 709,100 kB at
  claim (≥500 MB gate), released own lock only after verifying
  marker.
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double
  quotes, 444 B.

## Files & SHA256

- 2026-w53-it-zh-cn.text.md — 50,317 B — 8afc816b130ea05b41f9097f4e9d5c958f8a63034ad1568139272c66d5682936
- Lucerna-VOL10-it-zh-cn.pdf — 676,617 B — baa44d9da6a6d5360421c06c3c1f5ca897a8f9341d53311abaa2344f8d3143c2
- Lucerna-VOL10-it-zh-cn.web.pdf — 770,968 B — ee5349f47cb62dbf2019de418e6d6a430f8563c90c4e56a55cd2b5e93d893d03
- ABSTRACT.txt — 444 B — f198aba5fde48381ae81ea5d66b5bb564d3f71ca3c4411d75fa88cae570ee519


## FIX log

- 2026-12-22 fix after independent proofread round 2 (NOT FINAL,
  1 class, 8 instances: Simplified Chinese kinsoku line-breaking).
  Chinese explanation layer only, Italian frozen; 8 strings
  shortened/rephrased via count-asserted Python replace
  (content12.py ×4, content56.py ×1, content7.py ×3, the LA PAROLA
  string in both its height-calc and print sites): P1 gloss
  倒计时→倒数； IN BREVE MANOVRA 须→必须； IN BREVE SANREMO
  音乐节在2月→音乐节2月举行； P2 E TU? 写两句，寄给编辑部：最好的
  →写两句寄编辑部：佳作； P5 Mina caption 1960年→1960年的；
  P7 A2 Nota dropped 但； LA PAROLA 在广场或在家：→广场或家里：;
  LETTERE 编辑部的示例/最好的→编辑部示例/佳作. Whole issue
  re-rendered under render.lock.d (owner w53-it-zh-cn-fix,
  MemAvailable 1,340,836 kB at claim, own lock released).
  Gates re-run: kinsoku visual-line scan of all 8 SVGs 0 flagged
  lines (pre-fix scan reproduced the 8; U+00B7 excluded as the
  frozen Italian gloss/option separator); run.py TOTAL 150, zero
  FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; freeze baseline 8/8
  core SVGs byte-identical, core→edition added CJK 2,774 / added
  Latin 294 (as before), pre-fix→post-fix edition diff added
  Latin 0 (Italian zero drift; P3/P4/P6/P8 SVGs byte-identical,
  registry identical 150/150); occlusion 0 flags; boxtitle
  24 titles/239 body lines 0 DEFECT/0 OBSERVE; spill 29 boxes
  0 SPILL/124 OBSERVE; pdf_edge_scan 8 pages 0 TOUCH/0 NEAR;
  style paper #fbfaf6, badges 141 Latin-only, P8 min 9.75 pt;
  p8 compare CLEAN 150/150, keydiff []; pdftotext print/web
  byte-identical (plain 50,997 B, -layout 110,800 B), fat/final
  text identical, render diff print worst 0.000102 / web worst
  0.000267 (≤0.0005); .text.md internal-semantics grep all
  classes 0, TO-FILL 11/11/11; 8 cards viewed in full, the 8
  spots clean, no overflow/overlap/footer intrusion. Scratch:
  `hidden_files/w53/scratch-fix-it-zh-cn/` (old SVGs/text/PDFs,
  kinsoku_scan.py, gate logs). Awaiting full independent
  re-proofread; not published.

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

proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL, 8 kinsoku instances —
fixed above (FIX log). Awaiting full independent re-proofread.
Not inserted/committed/pushed; index.json untouched.
