# Proofread round 1 (self) — 2026-w51-ko-ja

Date: 2026-12-08 (resume agent `resume-ko-ja-dec08`). Scope: the render-2
artifacts only (print PDF 60,178,127 B, web PDF 2,769,958 B, text.md 53,073 B
— rebuilt 22:34–22:36 UTC after the two boxtitle fixes; render 1 was stale
and is superseded). Fan-out source: core-ko, round-3 FINAL 2026-12-07.
Target language Korean, reader native Japanese. Method: full independent
re-run of every gate + full visual read of all 8 cards (not a review of the
dead builder's logs — those were used only to locate what was already done).

## Verdict

**CLEAN — 0 findings.** (Two fixes were already in-map before this round:
the core `猝期` typo fix and the two boxtitle shortenings; both were verified
in the printed output by this round, not merely trusted from the map.)

## Gates (all re-run by this round on the render-2 artifacts)

- `run.py`: rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150 (A2 50 /
  B1 73 / B2 27); by page 1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38;
  model text 151 chars.
- P8 note-set equality (`tools/p8.py`): extract **150 of 150** noted;
  compare vs core P8 **CLEAN** (missing=[], extra_count=0, uncertain=[]),
  keydiff=[137, 138, 139] — the three KO→JA translation keys, legitimate
  (sentence keys translated into the reader language; Q150 prints `✓`).
- Three-way key check: (a) registry vs core 146/150, diff only 137/138/139
  (ja translations) + 150 (open-question note); (b) registry vs printed
  keys 150/150; (c) noted set 150/150.
- Key-in-article (`key_in_article.py`, article body only, token-aware,
  numeric keys not skipped): 84 checked, 2 misses — Q137/Q138, both
  翻訳 items whose Japanese keys translate Korean article sentences
  (Korean sources verified present: P1 `12월 6일 일요일 새벽에…`, P2
  `독감 의사환자 분율은 외래환자 1,000명당 48.2명이에요`). Not defects.
  Q42 `1000` passes (article `1,000원`, commas normalised).
- Freeze diff (`tools/freeze.py diff`): TOTAL added CJK 2,953 — all
  Japanese explanation layer; added Latin strings 15 — all adjudicated
  re-flow artifacts (single tokens SBS/LG/FC present in core prose; P8 key
  fragments whose tokens all occur in core prose). Removed strings are the
  zh-cn explanation layer or re-flow splits. UNEXPLAINED ADDED 0,
  UNEXPLAINED REMOVED 0.
- Geometric occlusion (`tools/occlusion_audit.py`, real run, selftest OK):
  **0 flags**.
- Boxtitle (`boxtitle_check.py`): 101 titles, 1,088 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal** — the two render-1 DEFECTs are fixed (see
  FIX-LOG.md Fix 2).
- Spill sweep (`spill_sweep.py`): 56 boxes, 418 candidates, **0 SPILL,
  418 OBSERVE** (all non-spill candidates, same class as the core run).
- Text layer: pdftotext print vs web **byte-identical** (54,725 B raw;
  97,944 B `-layout`).
- P8 baseline (PyMuPDF, print PDF): last key baseline 1887.41 pt =
  2516.55 px; **47.6 pt clear** of the footer hline; P8 answer-zone min font
  **9.975 pt**.
- `checks_ko_ja.py`: gloss occurrence **0 fails**; P7 phrases **8/8
  verbatim**; orphan scan **0 issues**; all dates correct weekdays.
- `check_gloss_ko_ja.py`: 15 fails, all adjudicated false positives
  (10 instruction sentences the parser mistakes for headwords — same 10
  fail in the core's own run; 5 real headwords each verified present in
  prose on their pages).
- Core-typo watch: gloss `유예 猶予・延期` present in the print text layer
  (full gloss verified whitespace-insensitively); `猝期` **0 occurrences**.
- Old-side sweep on the print text: `韩语周报`, `讲解简体中文`, `损失、受害`,
  `先行中断`, `去年同月`, `猝期` — **0 occurrences each**.
- Abstract: `ABSTRACT.txt` present, 397 bytes, single line, no ASCII double
  quotes, Japanese, masthead + target language + A2–B2 + 150 questions +
  real topics (LG cyberattack, flu 48.2, Signal eps 4–5, two films Dec 16,
  FC Seoul title, concerts/new songs).

## Visual sweep (all 8 cards read in full, render 2)

- P1 표지: masthead, headline, lead (drop-cap `1` of `12월 6일` reads
  correctly), numbers box (15/7/48.2/3.7/16), week calendar, contents, word
  of the week `재가동`, battery photo + caption, lightning quiz 7–10. Clean.
- P2 생활: flu + year-end tax preview; fixed box title `독감 예방 수칙
  インフルエンザ予防法` fits its box; date strip; exercises 11–28. Clean.
- P3 문화: Seoul Winter Festival, Signal eps 4–5, two films Dec 16, Jeon
  Do-yeon Oscar race, Dongji preview; fixed box title `12월 문화 달력
  12月文化カレンダー` fits; D2 site `서울광장, DDP, 보신각,` reads with a
  clear space after `DDP,`; exercises 29–46. Clean.
- P4 스포츠: FC Seoul title, standings boxes, fixtures diagram (Dec 5/6/9/12),
  coronation, KBO; exercises 47–64. Clean.
- P5 청년: Jungkook / Seventeen / Kim Ji-woong / Chuu, concerts Dec 18–20,
  AI-cheating case, fortune box; D2 site `'Afterglow', 김지웅의 첫 EP` reads
  with a clear space; exercises 65–82. Clean.
- P6 깊이 읽기: battery deep read, stock-price bill + 825조 budget, drone
  sentencing; gloss box reads `통과 通過 · 유예 猶予・延期 · 전년 동월
  前年同月。`; table renders correctly; exercises 83–100. Clean.
- P7 말 공부: A2/B1/B2 columns end 1145, clear above the rink photo (ends
  1631.8); Q106 C option `12월 11일에 가요` on one line (F5 fix holds);
  8 quotes verbatim with page attributions tight to the quotes; clinic,
  reader letter + disclosure, next-week preview. Clean.
- P8 시험과 답: A–H sections, 38 exercises, all 150 answers with Japanese
  notes (137/138/139 in Japanese, Q150 `✓ モデル文は本ページH区 (151字)`),
  model text 151 chars, ski photo + caption; last key row clear of the
  footer. Clean.

## Stale-copy cleanup (this round, before proofreading)

- `proofread-round1.md`, `proofread-round2.md`, `proofread-round3.md`:
  cmp-verified byte-identical to core-ko's — **deleted**.
- `FIX-LOG.md` (core copy): cmp-verified byte-identical to core-ko's —
  **deleted**, replaced by the ko-ja FIX-LOG.
- `WEEKLY-KIT.md` (core copy): cmp-verified byte-identical to core-ko's —
  replaced by the adapted ko-ja KIT.

## Artifacts verified (render 2)

- Text export `2026-w51-ko-ja.text.md`: 53,073 bytes, 1,447 lines, 555 items,
  SHA-256 `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033`
- Print PDF `Lucerna-VOL8.pdf`: 60,178,127 bytes,
  SHA-256 `5118027a7a481f60aa020ff5933e6ad1160299b1a2ee9125a412ff663f215038`
- Web PDF `Lucerna-VOL8-web.pdf`: 2,769,958 bytes,
  SHA-256 `9d053485f65d0bb72b0a5d50756114266850637d8f401c8f2d0b30eab8440969`
- WEEKLY-KIT.md: SHA-256 recorded in the report (computed after the KIT was
  written)

No commit, no push, no publish (per brief; parent handles those).
Completion ≠ final draft — an independent proofread round follows.
