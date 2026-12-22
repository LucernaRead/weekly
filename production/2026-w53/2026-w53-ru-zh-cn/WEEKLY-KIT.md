# WEEKLY-KIT — Lucerna · 俄语周报 VOL.10 · 简体中文讲解 (ru-zh-cn)

- Target ru, reader native zh-cn, slug 2026-w53-ru-zh-cn, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of FINAL core `core-ru` (independent proofread round 4,
  FINAL, whole round zero issues). Build only; not published.
- Core four SHA recomputed at start, all match core KIT:
  text 9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8 (74,218 B);
  print 27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c (524,991 B);
  web 39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b (566,176 B);
  ABSTRACT 49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3 (658 B).
  Core not modified.
- Reference editions: W53 `2026-w53-it-zh-cn` (zh-cn furniture/frame),
  W53 `2026-w53-ru-en` (explanation-layer inventory of this core;
  source diff core↔ru-en), W52 `2026-w52-ru-zh-cn` (furniture:
  译注｜, 正文俄语　讲解简体中文, 第N版／共8版, type/instr labels
  补全句子/选择题/连线配对/组句/改写/换一种说法/作文 + 填空/连一连/
  连日期/连日期和城市). Excerpt for insert (donor ru-en frontmatter,
  verbatim): "В четверг, 31 декабря, Новый год придёт одиннадцать
  раз. Сначала полночь наступит на Камчатке. Последним Новый год
  встретит Калининград." exercises=150.
- Russian core frozen: source diff vs core is explanation lines only
  (content12 142, content34 144, content56 172, content7 90,
  content8 110, bslib4 7 [footer/gloss/NOTE_RIGHT], svglib 65
  [-kern CJK measurement + kinsoku + MCQ option seam-merge],
  render 2; run/dump_reg/ru_textmd/check_core identical).
  Printed P8 keys vs core diff [] (150/150); registry n/page/level/key
  identical to core except #150 open-task label translated.
- Explanation layer all Simplified Chinese native-written (never
  converted from Traditional): 译注｜ glosses, bridges, vocab boxes,
  instr/type labels, captions + credits （照片：… — CC0 / 插图：… —
  公共领域， Wikimedia Commons), P7 error-clinic notes, golden-phrase
  glosses with 第N版 sources, furniture （俄语周报 VOL.10 / 正文俄语
  讲解简体中文 / 第N版／共8版）. Section bands Russian + Chinese
  （生活/文化/体育/青年/深读/语言/测验与答案）. Qualifiers kept
  (e.g. 约520万； P6 联邦数字，依法制定；养老金1月不变； P7
  还没有真正的来信：这里是编辑部的示例。承诺留到 VOL.11).
  Traditional-only probe {} in .text.md and pdftotext; no Russian
  explanation residue （Пояснение/Страница/Фото：/Образец all 0).
- Fonts: _D5_READER=cjk (core), Noto Serif/Sans CJK SC only for the
  reader layer, Cyrillic Noto Serif/Sans, Latin Newsreader.
  pdffonts print/web: SC subsets only, no TC/JP/KR.
- Applied via scratch `map.json` (267 literal rules, 466
  replacements) + `apply_map.py` (two-phase count-verified,
  abort-writes-nothing), plus one count-asserted key restore
  (#1 key одиннадцать, hit by a note rule; caught by p8 keydiff).
  Build sources never edited with muse.write/edit. Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ru-zh-cn/`
  (stale core PDFs/text/KIT/proofreads in stale-core/, qc/ crops).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ru-zh-cn
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry
/home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2026-w53-ru-zh-cn.text.md "VOL.10 · 正文俄语 · 简体中文讲解"
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print raw, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/jpeg_passthrough.py <print-raw> . <print-slim>
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/font_dedup.py <print-slim> Lucerna-VOL10-ru-zh-cn.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/webpdf.py svg <web-raw>
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/flate_to_jpeg.py --quality 80 <web-raw> Lucerna-VOL10-ru-zh-cn.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page 10/18/18/18/18/18/12/38, by level A2 41 / B1 84 / B2 25,
  model 89 words. check_core: golden 8 (7 ×2, 8th P7 only as core),
  BAD 0, gloss fails 0, one same-baseline collision p1 y=1712
  'полночь' vs '»' (as core; card viewed clean); orphan line-starts
  are Cyrillic→CJK run boundaries mid-line (adjudicated, kinsoku
  visual-line scan below = 0).
- freeze.py baseline: 8/8 SVGs byte-identical, core integrity
  unchanged. freeze.py diff core→edition: added CJK 2,182 chars =
  Simplified Chinese explanation layer; added Latin 124 strings are
  Cyrillic/Latin run fragments split at CJK boundaries + P8 answer
  rewrap (source diff proves no new Russian core text); removed
  strings are the Russian explanation layer + rewrap only.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[]
  extra_count=0 uncertain=[] keydiff=[] (note-set equal to core).
  Answers three-way: registry keys = P8 printed keys (diff vs core
  []) = .text.md answer lines 1–150. P8 min answer font 9.75 pt;
  last answer (150.) baseline 1619.77 pt / 2025 pt, above footer.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 81 titles, 883 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 37 boxes, 216 candidates, 0 SPILL / 216 OBSERVE.
- Seam scan (PyMuPDF char geometry, both PDFs, qc_scan.py):
  1,809 lines, 21,217 Cyrillic chars, 364 CJK↔Cyrillic/Latin seams,
  0 negative seams, 0 overlap/gap/zero-width/double-space/
  space-before-closing/space-after-opening/punct-nospace outside
  the letter-spaced masthead (29 masthead flags, identical in core).
  Amplified crops viewed both directions (qc/crop-p1-gloss.png,
  crop-p7-clinic.png, crop-p8-answers.png): no collapsed spaces,
  bracket spacing, glued words or swallowed periods.
- Kinsoku visual-line scan of both PDFs: 0 lines starting with
  closing punctuation or ending with opening bracket.
- .text.md internal-semantics grep: serif/sans standalone 0, hex
  colours 0, font names 0, saved,/exercises so far/TOTAL/MODEL/
  flow labels 0, SOP/proofread/lint/scratch 0, 2026-w53/W53/TODO 0;
  exercise stems, golden-phrase sources （第1–7版）, TOC present.
- Dates/weekdays verified `TZ='Europe/Moscow' date -d`: 28 Dec Mon,
  30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 7 Thu, 10 Sun, 11 Mon,
  14 Thu — all match print.
- pdftotext print vs web byte-identical: plain 63,523 B, -layout
  116,817 B (cmp clean), 10 TO-FILL occurrences each. Both PDFs
  8 pages, 1462.5×2025 pt.
- Print PDF 756,499 B (<1 MB): raw 5,093,754 → jpeg_passthrough
  (A4 150 PPI, 4 images) 2,475,829 → font_dedup 756,499; render
  mean-abs-diff raw vs final at 72 dpi worst page 0.001573 (image
  pages only; text pages 0), text layer byte-identical. Web PDF
  932,445 B: webpdf raw 1,713,838 → flate q80 932,445; render diff
  at 72 dpi worst 0.000533 (P1 image page), mean 0.000167, text
  pages 0 (same q80 pipeline as before the fix).
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  SC glyph forms correct; badge/footer pairing visible every page;
  images credited as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-ru-zh-cn-builder`) first try, MemAvailable 1,098,056 kB at
  claim (≥500 MB gate), released own lock only after verifying
  marker.
- ABSTRACT.txt: Simplified Chinese single line, no ASCII double
  quotes, 475 B.

## Files & SHA256

- 2026-w53-ru-zh-cn.text.md — 68,625 B — 202ae981e96d89e4aafc7a9d05b369ba971ef001133957823a55a8d1585ba7b8
- Lucerna-VOL10-ru-zh-cn.pdf — 756,499 B — 8415da8d40d5de39bd6227a66bbdd6e4c4b38c32089b5d2cc6f320bd9a0820e5
- Lucerna-VOL10-ru-zh-cn.web.pdf — 932,445 B — e853026e76f33ab00c916a6f2bacb3dde195aa632d7727b5158f95f7b6b78cad
- ABSTRACT.txt — 475 B — 3a5016504572a5d13c42e8f3a11b6a9430102f76702527032e4a950aed1d9519

## TO-FILL (10 markers, carried verbatim from the core)

1. P2 Vologda 3 Jan festival place/time — check before print.
2. P2 official Moscow transport schedule night 31 Dec–1 Jan — mos.ru.
3. P2 «Ледовая Москва» final ticket prices — check before print.
4. P3 four films' box office 1–3 Jan — fill after 3 Jan.
5. P3 exact TV programme 31 Dec — check before print.
6. P4 how many people ran 1 Jan — fill after runs.
7. P4 table: number of participants 1 Jan.
8. P4 table: scores 30 Dec and 3 Jan.
9. P4 scores of matches 30 Dec and 3 Jan — fill after matches.
10. P5 exact Ded Moroz train stop times this week — check before print.

Grep-verified: text.md 10, pdftotext print 10, web 10. Nothing
invented; reader-letters promise rolled to VOL.11 with Chinese
disclosure, as in the core.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting
independent proofread. Not inserted/committed/pushed; index.json
untouched.

## FIX-LOG (2026-12-22, after independent proofread round 2)

- Fixed the 2 NOT-FINAL items only, count-asserted exact replacements
  (each old string count=1): P2 #26 match left item restored to core
  «31 декабря» (content12.py:262, was «12月31日»); P5 #76 match left
  item restored to «30 декабря» (content56.py:102, was «12月30日»).
  Answer notes «12月31日 d» / «12月30日 d» unchanged; no other Chinese
  date touched. Whole issue re-rendered (run.py TOTAL 150, zero
  FLOW/HEAD/NOSPACE warnings; render lock claimed atomically,
  MemAvailable 1,844,516 kB at claim, own lock released only).
- Gates re-run: freeze baseline 8/8 byte-identical, freeze diff added
  CJK 2,182 / added Latin 124; p8 compare CLEAN noted 150/150
  missing=[] extra=0 keydiff=[]; occlusion 0 (selftest OK);
  boxtitle 81 titles/883 lines 0 DEFECT; spill 37 boxes 0 SPILL;
  seam both PDFs 1,809 lines, 21,217 Cyrillic, 364 seams, negative
  seams 0, 29 flags all P1 letter-spaced masthead; kinsoku 0;
  SC-only fonts (pdffonts, no TC/JP/KR), traditional-only probe {}
  in text.md/ABSTRACT/print/web text; .text.md internal grep 0,
  Russian explanation residue 0, 150 stems, golden sources 第1–7版,
  TOC Стр.2–8 present; pdftotext print/web byte-identical plain
  63,523 B, -layout 116,817 B; both PDFs 8 pages 1462.5×2025 pt;
  TO-FILL 10 in text.md/print/web; 8 cards viewed in full, clean,
  #26/#76 now Russian on the page. Print/web compression diffs as
  measured above (image pages only, text pages 0).
- New four SHA (measured): text 68,625 B
  202ae981e96d89e4aafc7a9d05b369ba971ef001133957823a55a8d1585ba7b8;
  print 756,499 B
  8415da8d40d5de39bd6227a66bbdd6e4c4b38c32089b5d2cc6f320bd9a0820e5;
  web 932,445 B
  e853026e76f33ab00c916a6f2bacb3dde195aa632d7727b5158f95f7b6b78cad;
  ABSTRACT 475 B
  3a5016504572a5d13c42e8f3a11b6a9430102f76702527032e4a950aed1d9519
  (unchanged). Not published/inserted/committed.
