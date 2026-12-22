# WEEKLY-KIT — Lucerna · 俄語週報 VOL.10 · 繁體中文講解 (ru-zh-tw)

- Target ru, reader native zh-tw, slug 2026-w53-ru-zh-tw, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of FINAL core `core-ru` (independent proofread round 4,
  FINAL, whole round zero issues). Build only; not published.
- Core four SHA recomputed at start, all match core KIT:
  text 9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8 (74,218 B);
  print 27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c (524,991 B);
  web 39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b (566,176 B);
  ABSTRACT 49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3 (658 B).
  Core not modified.
- Reference editions: W53 `2026-w53-ru-zh-cn` (slot inventory / build
  route only), W52 `2026-w52-ru-zh-tw` (furniture: 譯注｜, 俄語正文
  繁體中文講解, 第N版／共8版), donor `2026-w53-ru-en` excerpt.
  Excerpt for insert (donor ru-en frontmatter, verbatim): "В четверг,
  31 декабря, Новый год придёт одиннадцать раз. Сначала полночь
  наступит на Камчатке. Последним Новый год встретит Калининград."
  exercises=150.
- Russian core frozen: source diff vs core is explanation lines only
  (content12 140, content34 144, content56 170, content7 90,
  content8 110, bslib4 7 [footer/gloss/NOTE_RIGHT], svglib 75
  [TC faces + -kern CJK measurement + kinsoku + MCQ option seam-merge],
  render 2; run/dump_reg/ru_textmd/check_core identical).
  Matching/cloze stems stay Russian (left items 28/30/31 декабря etc.
  verified on cards P2/P5); only the explanation layer is translated.
- Explanation layer authored natively in Traditional Chinese (Taiwan
  usage) directly from the Russian core — never converted from
  Simplified, no OpenCC: 譯注｜ glosses, bridges, vocab boxes,
  instr/type labels （完成句子54/選擇題55/配對連線20/重組句子12/
  改寫句子4/換句話說4/寫作1 + 填空/連連看/連日期/連日期與城市）,
  captions + credits （照片：… — CC0 / 插圖：… — 公共領域，
  Wikimedia Commons), P7 error-clinic notes, golden-phrase glosses
  with 第N版 sources, furniture （俄語週報 VOL.10 / 俄語正文
  繁體中文講解 / 第N版／共8版）. Section bands Russian + Chinese
  （生活/文化/體育/青年/深讀/語言/測驗與答案）. Qualifiers kept
  （約520萬； P6 聯邦數字，依法訂定；退休金1月不變； P7
  目前還沒有真正的來信：這裡放的是編輯部的範例。承諾留到 VOL.11).
  Simplified-only probe {} in .text.md and ABSTRACT; no Russian
  explanation residue （Пояснение/Страница/Фото：/Образец all 0).
- Fonts: _D5_READER=cjk, svglib `_tc_index` (TC face), Noto Serif/Sans
  CJK TC only for the reader layer, Cyrillic Noto Serif/Sans, Latin
  Newsreader. pdffonts print/web: TC subsets only, no SC/JP/KR.
- Applied via scratch `map.json` (236 literal rules, 466
  replacements) + `apply_map.py` (two-phase count-verified,
  abort-writes-nothing). Build sources never edited with muse.write/edit.
  Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ru-zh-tw/`
  (stale core PDFs/text/KIT/proofreads in stale-core/, qc/ crops,
  no f-prefixed frames).

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ru-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry
/home/hatch/workspace/weekly-git/tools/venv/bin/python ru_textmd.py . 2026-w53-ru-zh-tw.text.md "VOL.10 · 俄語正文 · 繁體中文講解"
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print raw, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/jpeg_passthrough.py <print-raw> . <print-slim>
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/font_dedup.py <print-slim> Lucerna-VOL10-ru-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/webpdf.py svg <web-raw>
/home/hatch/workspace/weekly-git/tools/venv/bin/python ../../../tools/flate_to_jpeg.py --quality 80 <web-raw> Lucerna-VOL10-ru-zh-tw.web.pdf
```

## Measurements / gates (final build, 2026-12-22)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE.
  By page 10/18/18/18/18/18/12/38, by level A2 41 / B1 84 / B2 25,
  model 89 words. check_core: golden 8, BAD 0, gloss fails 0, one
  same-baseline collision p1 y=1712 'полночь' vs '»' (as core; card
  viewed clean); orphan line-starts are Cyrillic→CJK run boundaries
  mid-line (adjudicated, kinsoku visual-line scan below = 0).
- freeze.py baseline: 8/8 SVGs byte-identical, core integrity
  unchanged. freeze.py diff core→edition: added CJK 2,262 chars =
  Traditional Chinese explanation layer; added Latin 124 strings are
  Cyrillic/Latin run fragments split at CJK boundaries + P8 answer
  rewrap (source diff proves no new Russian core text).
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[]
  extra_count=0 uncertain=[] keydiff=[] (note-set equal to core).
  P8 min answer font 9.75 pt; #150 bbox bottom 1622.6 pt / 2025 pt.
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check.py: 81 titles, 881 body lines, 0 DEFECT / 0 OBSERVE.
  spill_sweep.py: 37 boxes, 216 candidates, 0 SPILL / 216 OBSERVE.
- Seam scan (PyMuPDF char geometry, both PDFs, qc_scan.py):
  1,809 lines, 21,217 Cyrillic chars, 381 CJK↔Cyrillic/Latin seams,
  0 negative seams, 0 overlap/double-space/space-after-opening/
  punct-nospace; 3 space-before-closing flags identical in core
  (letter-spaced masthead VOL.10 + two frozen cloze stems ___ .).
  Amplified crops viewed (qc/crop-p1-gloss.png, crop-p7-clinic.png,
  crop-p8-answers.png): no collapsed spaces, bracket spacing, glued
  words or swallowed periods.
- Kinsoku visual-line scan of both PDFs: 0 lines starting with
  closing punctuation or ending with opening bracket.
- .text.md internal-semantics grep: serif/sans standalone 0, hex
  colours 0, font names 0, saved,/exercises so far/TOTAL/MODEL/
  flow labels 0, SOP/proofread/lint/scratch 0, 2026-w53/W53/TODO 0;
  exercise stems, golden-phrase sources （第1–7版）, TOC Стр.2–8 present.
- Dates/weekdays verified `TZ='Europe/Moscow' date -d`: 28 Dec Mon,
  30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 7 Thu, 10 Sun, 11 Mon,
  14 Thu — all match print.
- pdftotext print vs web byte-identical: 63,558 B each (cmp clean),
  10 TO-FILL occurrences each. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 860,648 B (<1 MB): raw 5,148,754 → jpeg_passthrough
  (A4 150 PPI, 4 images) 2,530,829 → font_dedup 860,648.
  Web PDF 1,035,085 B: webpdf raw 1,816,477 → flate q80 1,035,085;
  text layer byte-identical to print.
- 8 cards viewed in full: no overflow/overlap/footer intrusion;
  TC glyph forms correct; badge/footer pairing visible every page;
  images credited as core, captions match crops.
- Render lock: claimed atomically (mkdir + owner.txt
  `w53-ru-zh-tw-builder`), MemAvailable 1,162,804 kB at claim
  (≥500 MB gate), released own lock only after verifying marker.
- ABSTRACT.txt: Traditional Chinese single line, no ASCII double
  quotes, framework 「以本週話題為素材的150道練習」, thousands
  separators converted (2,027公尺 / 28,935盧布）, 533 B.

## Files & SHA256

- 2026-w53-ru-zh-tw.text.md — 68,743 B — 8c28b63ff2cbad00d28e41f8a9bcc0f82f2045b63ac8ef55f93587b0c358cc6d
- Lucerna-VOL10-ru-zh-tw.pdf — 860,648 B — 49abf3cf31f8c93d961b8382f0de02085f58c2dd40334b3e7834da6bf1fa7529
- Lucerna-VOL10-ru-zh-tw.web.pdf — 1,035,085 B — ea9e31dc583574faa36d9f9725ef16ab72800e7b5b0577f3543f28a4fc059007
- ABSTRACT.txt — 533 B — 6977be7c6ef96bcae2e3e4dcd699a6d3ad26d2df36637b2a613be75764a823ff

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
invented; reader-letters promise rolled to VOL.11 with Traditional
Chinese disclosure, as in the core.

## Proofread

proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL, 1 finding (P8 Q121
answer note measure word 十一次 → 十一個時區, content8.py:33).
Fixed 2026-12-22, rebuilt/re-exported/re-rendered, all gates
re-run green by the fixer (see FIX-LOG.md); fixer self-check is
not FINAL. Awaiting a fresh full independent proofread round
(SOP §8.4). Not inserted/committed/pushed; index.json untouched.
