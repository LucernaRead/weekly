# Independent proofread round 2 — 2026-w51-ko-zh-cn

Date: 2026-12-08 (UTC). Proofreader: independent round-2 proofreader (not the builder).
Scope: full re-read of the exported source manuscript (`2026-w51-ko-zh-cn.text.md`,
1,130 lines) + all 8 rendered cards + every mechanical gate re-run from scratch
(SOP §8). Builder self-check (round 1) claimed 0 findings; this round does not
rely on it. Q39/Q111/Q112 do not apply to this edition (ko target).

## SHA verification (all four match the coordinator's values)

- print PDF `Lucerna-VOL8.pdf` (55,071,970 B):
  `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108` ✓
- web PDF `Lucerna-VOL8-web.pdf` (2,587,458 B):
  `86ea0f9da646ae7f764e11dc9da7b34a90eb35a248d50206c142ee41b82f0f2c` ✓
- text.md (39,859 B):
  `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc` ✓
- ABSTRACT.txt (422 B):
  `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` ✓

## Issue

### 1. P6 gloss typo: 「유예 猝期、暂缓」 — 猝期 is not a word; should be 延期

- **Location:** `content56.py:144` (`f.gloss("통과 通过 · 유예 猝期、暂缓 · 전년 동월 去年同月。")`),
  `2026-w51-ko-zh-cn.text.md:737`, `svg/p6-gipi.svg` (gloss box, baseline y=946.45),
  print + web PDF text layers (1 occurrence each, verified by `pdftotext`).
  Visually confirmed on the rendered P6 card (crop `typo-p6-cuoqi.png` in this
  round's scratch): the gloss box prints 「유예 猝期、暂缓」.
- **Why it is wrong:** 유예 means deferment / grace period; the correct Chinese
  gloss is 延期、暂缓. 猝 means "sudden, abrupt" (猝死, 猝然); 「猝期」 is not a
  Chinese word. This is a wrong character in the printed Simplified-Chinese
  explanation layer, not a rendering artifact.
- **Inheritance note:** the line is byte-identical to core-ko `content56.py:144`
  (freeze diff +0/−0, see below) — the core's round 3 missed it. That does not
  change this edition: the typo is printed in this edition's P6 and must be
  fixed here. Fixing the core as well is a coordinator decision (same line
  exists in core-ko and every ko fan-out).
- **Fix:** `content56.py:144`: 「유예 猝期、暂缓」 → 「유예 延期、暂缓」; re-render
  P6 + web PDF, re-run freeze diff / p8 / occlusion, and re-proofread from scratch.

## Gates re-run (all independent, this round)

- **freeze diff** (`tools/freeze.py diff --strict-cjk`, core-ko SVG vs edition SVG):
  all 8 pages +0/−0 strings, added CJK 0, added Latin 0 (unexpected 0). rc=0.
  Core layer byte-identical to FINAL core-ko; identity fan-out confirmed.
- **p8 compare** (`tools/p8.py compare --total 150`): CLEAN — core 150 noted,
  edition 150 noted, missing=[], extra_count=0, keydiff=[]. P8 note-set equal.
- **p8 extract**: noted set 150/150. Registry vs printed keys: 150/150 except
  Q150, where the registry key `(开放题，范文如下)` is the writing prompt and
  the printed key is `✓` + model text — expected, not a mismatch.
- **key-in-article** (token-aware, corpus = text.md before the P8 printed-key
  header, i.e. main text only, answer zone excluded; numeric keys included,
  none skipped; script `key_in_article2.py` in this round's scratch):
  150 keys checked, 0 missing. Letter keys resolved to their option text
  per-page; matching keys resolved to their right-column item; Q137–139 Chinese
  translation keys checked against their Korean source sentences
  (12월 6일은 일요일이에요 / 독감 의사환자 분율은 48.2명이에요 /
  영화 두 편이 같은 날 개봉해요), all grounded in P1–P3 articles.
  Q150 model text verified separately: 151 chars (spaces excluded; 194 with
  spaces), inside the 150–200 range, verbatim in the print text layer.
- **occlusion audit** (`tools/occlusion_audit.py`, real run, no `--selftest`):
  selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- **boxtitle**: 101 titles, 1073 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- **spill sweep**: 56 boxes, 406 candidates, 0 SPILL (406 OBSERVE are
  sub-threshold near-misses, e.g. −24.48 px above a box top).
- **print vs web text layer**: `pdftotext` raw byte-identical (51,185 B) and
  `-layout` byte-identical (92,509 B). The 7-byte web-PDF difference vs the
  core's web PDF is confirmed benign: first differing byte sits inside a
  FlateDecode subsetted-font stream (Length 2497 vs 2498) — fontTools
  subsetting nondeterminism, zero content difference. Not a defect.
- **P8 last-line baseline** (PDF span origins, not flow cursor): last body span
  origin y = 1886.19 pt (2514.92 px), 85.81 pt clear of the footer rule
  (1972 pt); minimum answer font 9.975 pt (floor 9.75 pt). No footer intrusion.
- **check_core.py**: rc=0 (8/8 金句 verbatim, orphan scan 0, dates verified).
- **check_gloss.py**: 16 misses — each adjudicated individually this round, all
  false positives of the checker: 5× exercise-instruction lines (not glosses),
  3× P7 grammar patterns (present in the P7 column itself), and 8× words whose
  conjugated / particle-attached form is in the article (배출했어요, 방청 신청은,
  선제 중단했어요, 피해 규모가, 전년 동월 대비, etc.). No real gloss miss.
- **ABSTRACT.txt**: in place, single line, 422 B, 0 ASCII double quotes,
  Simplified Chinese, contains 刊名 (Lucerna 韩语周报 VOL.8), 目标语 (韩语),
  A2–B2, 150道练习; all facts taken from this issue only.
- **Dates/weekdays** (`date -d`, Asia/Seoul): Dec 14 Mon, 15 Tue, 16 Wed,
  17 Thu, 18 Fri, 19 Sat, 20 Sun, 22 Tue, Dec 6 Sun, Dec 7 Mon, Dec 2 Wed,
  Dec 4 Fri, Dec 9 Wed, Dec 12 Sat, Nov 28 Sat, Dec 3 Thu, Dec 8 Tue,
  Nov 29 Sun — all match the paper. Festival span Dec 11–Jan 31 = 52 days
  inclusive ✓; 22승 8무 8패 = 74 points ✓; 48.2/12.9 ≈ 3.7× ✓;
  1,356 ≈ 2× 708 ✓.
- **Numbering**: registry 150/150, continuous 1–150, by page 10/18/18/18/18/18/
  12/38; A2 50 / B1 73 / B2 27; types 单选 52 / 完成句子 48 / 词汇配对 16 /
  完形单选 13 / 造句 8 / 句型转换 4 / 判断 4 / 翻译 4 / 写作 1.
- **D2 junction re-measurement** (CJK↔Latin, trailing-space runs): all 580
  trailing-space junctions in the 8 SVGs measured with PIL + the real fonts
  (script `d2_scan.py`); ink gap min 3.00 px, median 5.30 px, 0 junctions
  < 3 px. Five crops visually confirmed on the rendered cards: P3 `DDP, 보신각,`,
  P5 `'Afterglow', 김지웅의 첫 EP`, P5 `DAY6 스페셜`, P8 Q81 `DAY6 콘서트는`,
  P2 `A(H1N1)pdm09` — spaces survive everywhere, no gluing.

## Full-read notes (checked, not issues)

- All 19 gloss lines read; only the one above is wrong. All other Chinese
  glosses, exercise-type names, instructions, P7 disclosures and the 150 P8
  key notes are correct Chinese and factually consistent with the articles.
- Cross-page references check out: P1 → P2 (flu), P3 (films), P6 (LG deep
  read), P4 (K League awards); contents page numbers match the actual pages;
  P7 金句 8/8 verbatim from this issue's own articles with correct page
  attributions (check_core.py).
- P4 「승강 플레이오프 결과는 인쇄 시점에 채워요」 is the sanctioned TO-FILL
  line, copied verbatim with no invented result (SOP: TO-FILL 照抄, no
  self-filled numbers); recorded as an observation, not a defect.
- P6 table 「국내외」 under the 상태 column is odd wording, factually harmless
  (core round 2 adjudicated non-issue).
- P8 C-section passage has 하은 watching 「두번째 시그널」 on Sunday; the drama
  airs Mon/Tue — the passage is a fictional reading text (catch-up viewing is
  possible), not a factual claim. Not a defect.
- P8 F word 「컴백」 does not occur in P1–P7 articles (only in the P8 matching
  exercise itself); its matched definition's tokens are all grounded in the
  articles. Not a defect.
- Q22 key note 「上个季度峰值住院患者708人」 renders 지난 절기 as 「季度」
  (quarter) rather than 「流感季」 — loose wording in a one-line note, number
  and referent correct. Observation only, not counted as an issue.
- Builder round-1 non-defect observations 1–5 (Q9 stale-value distractor,
  Q127/Q145 marginal distractors, P1 tagline wording, 65% lower-bound claim,
  fat print PDF) re-checked; none is a defect.

## 8-card visual check

- P1: clean — masthead, headline, drop cap, numbers box, calendar, contents,
  battery photo + caption, quiz Q7–10; no overflow/overlap.
- P2: clean — flu + tax articles, charts, photo + caption, date boxes,
  exercises Q11–28; no overflow/overlap.
- P3: clean — festival/film articles, photo + caption, calendar boxes,
  exercises Q29–46. Middle of the page has whitespace below the article
  columns (content does not fill the page); layout whitespace, not a defect.
- P4: clean — FC Seoul, standings box, MVP, playoff, coronation, KBO, photo +
  caption, schedule strip, exercises Q47–64; no overflow/overlap.
- P5: clean — Jungkook/new songs/concerts/SBS/AI cheating/fortune, calendar
  boxes, exercises Q65–82; no overflow/overlap.
- P6: clean except Issue 1 above (gloss typo, visually confirmed in the gloss
  box). Table, numbers box, exercises Q83–100; no overflow/overlap.
- P7: clean — A2/B1/B2 columns in their lanes, error clinic 4 items in the
  right rail, frame box, reader corner with Korean + Chinese disclosure,
  8 金句 with page attributions, VOL.9 preview band; no overflow/overlap.
- P8: clean — test sections A–H Q113–150, ski photo + caption, full answer key
  1–150 with Chinese notes, last key line well clear of the footer.

## Evidence

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-zh-cn-r2-dec08/`
(freeze-diff.log/json, p8-compare/extract, occlusion.log/json, boxtitle.log,
spill.log, check_core/gloss logs, print/web pdftotext outputs,
key_in_article2.py, d2_scan.py, d2-junctions.txt, D2 crops, typo-p6-cuoqi.png).

**Verdict: NOT FINAL — 1 issue.**
