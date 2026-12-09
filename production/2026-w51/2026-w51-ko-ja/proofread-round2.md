# Proofread round 2 (independent) — 2026-w51-ko-ja

Date: 2026-12-08. Proofreader: independent round-2 (fresh run of every gate;
builder/resume logs used only to locate artifacts, never trusted as conclusions).
Target Korean, reader native Japanese. Artifacts: render-2 (print PDF + web PDF
+ text.md rebuilt 22:34–22:36 UTC after the two boxtitle fixes; render 1 stale
and superseded). Source core: core-ko, round-3 FINAL 2026-12-07.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-ja-r2-dec08/`
(all logs / JSONs / scripts for this round).

## SHA verification (all four match the handoff)

- `2026-w51-ko-ja.text.md` (53,073 B):
  `7f2115482e9940ee804e1992182a92dfec9ccab24f9419105318aeae45e95033` ✓
- Print PDF `Lucerna-VOL8.pdf` (60,178,127 B, fat file, not for commit):
  `5118027a7a481f60aa020ff5933e6ad1160299b1a2ee9125a412ff663f215038` ✓
- Web PDF `Lucerna-VOL8-web.pdf` (2,769,958 B):
  `9d053485f65d0bb72b0a5d50756114266850637d8f401c8f2d0b30eab8440969` ✓
- `WEEKLY-KIT.md`:
  `f04051ed760459ea86a403907504d6ed806bce62b01ac557ae3e7eb01b9d2a5e` ✓
- `ABSTRACT.txt` (not in the handoff four, recorded):
  `79694d28b8fb5f5ae981820f2960c6364414532cabce9ab9c24fa55a6113306a`
  (397 B, single line, no ASCII double quotes).
- SHAs re-verified after all my gate runs: unchanged. No build source, PDF,
  SVG, KIT or FIX-LOG file was modified by this round (only this report added).

## Gates (all re-run independently on the render-2 artifacts)

- `tools/freeze.py diff` (core vs edition SVGs): per-page
  +22/−28, +49/−45, +39/−34, +32/−30, +56/−52, +30/−32, +68/−67, +356/−359;
  TOTAL added CJK 2,953; added Latin strings 15.
  **UNEXPLAINED ADDED 0, UNEXPLAINED REMOVED 0** (adjudicated below).
- `tools/p8.py extract`: noted set **150 of 150**. `compare` (this P8 vs core
  P8): **CLEAN** (missing=[], extra_count=0, uncertain=[]),
  keydiff=**[137, 138, 139]** — the three KO→JA translation keys, legitimate
  (sentence keys translated into the reader language; Q150 prints `✓`).
- 150-item three-way check: (a) registry keys vs core **146/150**,
  diff=[137, 138, 139, 150] — exactly the legitimate translation diffs;
  (b) registry vs printed keys (p8 extract) **150/150**, mismatch=[];
  Q150 printed as `✓` (by design: writing task); (c) noted set **150/150**.
- Key-in-article (article body only, token-aware, numeric keys not skipped):
  84 checked, 2 misses — Q137/Q138, both adjudicated translation keys (see
  below). Q42 `1000` passes (article `1,000원`, commas normalised).
- `tools/occlusion_audit.py` (real run, selftest OK: all 6 planted classes
  fired, clean controls silent): **0 flags**.
- `tools/boxtitle_check.py`: 101 titles, 1,088 body lines,
  **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py`: 56 boxes, 418 candidates,
  **0 SPILL, 418 OBSERVE** (all non-spill candidates, same class as core run).
- Text layer: pdftotext print vs web **byte-identical** (54,725 B raw;
  97,944 B `-layout`). Both > 0.
- P8 true last baseline (PyMuPDF span origins, print PDF): **1887.41 pt =
  2516.55 px**; footer hline 1935.0 pt — **47.6 pt clear**. P8 answer-zone
  min font **9.975 pt** (n=869 spans).
- Registry (`dump_reg.py` re-run): TOTAL **150**; by page 1:10, 2:18, 3:18,
  4:18, 5:18, 6:18, 7:12, 8:38; by level A2 50 / B1 73 / B2 27; by type
  穴埋め 48, 選択問題 52, 組み合わせ 16, 文型変換 4, 文を作る 8, 正誤 4,
  空所補充 13, 翻訳 4, 作文 1. Model text **151 chars** (verified by
  independent count, whitespace-insensitive).
- `checks_ko_ja.py`: gloss occurrence fails **0**; P7 phrases **8/8 verbatim**;
  orphan scan **0** issues; all dates correct weekdays (Dec 14 Mon …
  Dec 20 Sun, plus Dec 6 Sun, Dec 7 Mon, Dec 3 Thu, Dec 2 Wed, Dec 4 Fri,
  Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 9 Wed, Dec 11 Fri, Dec 31 Thu —
  weekdays re-verified with `date -d` in this round).
- `check_gloss_ko_ja.py`: 15 fails — all adjudicated false positives (below).
- VOL: `tools/tables.py vol 2026-w51` → **vol 8** ✓ (masthead/footer VOL.8).
- Abstract: `ABSTRACT.txt` present, Japanese, single line, no ASCII double
  quotes; masthead + target language + A2–B2 + 150 questions + real topics
  (LG cyberattack, flu 48.2, Signal eps 4–5, two films Dec 16, FC Seoul
  title, concerts/new songs). (The text.md export carries no abstract
  section, same as the core's text.md; the abstract lives in ABSTRACT.txt
  and is added to the repo md frontmatter at insert.)
- Old-side sweep on the print text: `韩语周报`, `讲解简体中文`, `损失、受害`,
  `先行中断`, `去年同月`, `猝期` — **0 occurrences each**.
- Core typo fixed: gloss reads `통과 通過 · 유예 猶予・延期 · 전년 동월
  前年同月。` in the print text layer and in the P6 card gloss box;
  `猝期` 0 times. (Core itself untouched — coordinator note stands.)

## Adjudications (checked, not content defects)

1. **Freeze-diff unexpected Latin 15**: P5 `SBS`, P6 `LG`, P7 `FC` (single
   tokens, all occur in core prose — re-flow splits of the same strings)
   and P8 12 key fragments (`47. A — FC`, `49. A — FC`, `52. 74 — FC`,
   `53. 7 — FC`, `123. A — FC`, `84. A — 12`, `8. B — 12`, `74 b`, `=KIA`,
   `H`, `KSPO`, `PBR0.8` — Latin tokens inside translated P8 keys; every
   token occurs in core prose).
2. **Freeze-diff added/removed strings with Hangul** (verified from my own
   `freeze-diff.json`): every added Hangul string is a gloss-box header
   pairing a Korean headword with its Japanese gloss (`訳注｜…`), a
   bilingual section title (Korean + Japanese), or a P8 key fragment
   quoting a Korean stem inside a Japanese note; every removed Hangul
   string is the exact zh-cn counterpart (`译注｜…`, Chinese titles).
   No new Korean article text appeared; no Korean article text was removed.
3. **Key-in-article misses Q137/Q138**: both are 翻訳 items whose Japanese
   keys translate Korean article sentences — the key cannot occur verbatim
   in a Korean article by design. Korean sources verified present in the
   article body (whitespace-insensitive, print text layer): Q137 ← P1
   `12월 6일 일요일 새벽, LG에너지솔루션이 외부 사이버 공격을
   확인했어요` (FIX-LOG's quote drops the comma after 새벽; the sentence
   is present); Q138 ← P2 `외래환자 1,000명당 48.2명이에요` (subject
   `독감 의사환자 분율은` in the same passage). Q139 passes (its Japanese
   key also appears in a P3 explanation line).
4. **check_gloss 15 fails**: 8 are exercise-instruction sentences the
   crude parser mistakes for headwords (`빈칸에 알맞은 말을 넣으세요` ×5,
   `문장을 과거형으로 바꾸세요`, `말을 바른 순서로 놓아 문장을 만드세요`,
   `문장이 맞으면 맞다`); the other 7 are real headwords each verified
   present as contiguous sequences in article prose on their pages:
   `방청 신청` (P5 prose, 2 occurrences incl. gloss), `선제 중단` (P1/P6
   prose), `피해 규모` (P1/P6 prose), `전년 동월` (P6 prose: `11월
   소비자물가 상승률 (전년 동월 대비 2.7%…`), `-기 전에` / `-은 후에` /
   `-는 바람에` (P7 grammar columns). 0 real misses. (Note: the KIT/FIX-LOG
   split this as "10 instruction + 5 real"; my own count is 8 + 7 — the
   conclusion is the same: 0 real misses.)
5. **p8 compare keydiff [137, 138, 139]**: the three KO→JA translation keys
   (sentence keys translated into the reader language); Q150 prints as
   `150. ✓ …` in both. Legitimate, same class as ko-zh-tw.
6. **Q130 option A `AAA를 봐요`**: deliberate distractor, not a
   placeholder — core round-2 already adjudicated it (AAA = Asia Artist
   Awards, the W50 P5 topic); inherited verbatim from the FINAL core.
   Not an issue.
7. **TO-FILL inherited from the core**: P4 box carries the honest Korean
   placeholder line `승강 플레이오프 결과는 인쇄 시점에 채워요`
   (relegation-playoff result, Dec 9 / Dec 12 — not yet played at print
   time). No literal TO-FILL marker in print; fill at print time per KIT.
   Not a defect for this issue.

## Full text read (text.md, 1,447 lines, all 8 pages + Answers appendix)

- Numbering continuous 1–150, no gaps/duplicates; every answer key checked
  against its stem (spot-verified all sections; three-way check confirms
  150/150 registry vs printed).
- Facts/dates spot-checked against the articles: Seoul Winter Festival
  Dec 11–Jan 31 = 52 days ✓; flu 48.2 / 1,356 / 110.4 / 65% / 12.9 ×3.7 ✓;
  FC Seoul 74 pts, 22-8-8, 7th title, coronation 4–1 vs Daejeon Nov 28,
  27,477 crowd ✓; films Dec 16, Signal eps 4–5 Dec 14–15, rink Dec 18,
  Dongji Dec 22 05:50, SBS Gayo Daejeon Dec 24–25, 44 teams, 30th ✓;
  budget 825조, exports $1,216억, CPI +2.7% YoY, PBR 0.8, drone appeal
  23 years (1st instance 30) ✓; weekdays for every cited date verified
  with `date -d` (see Gates).
- P7: 8 quotes verbatim from this issue's own articles, each with its page
  attribution; clinic 4 items; reader letter is the editor's example with
  disclosure in Korean and Japanese (no real letter arrived; promise
  carried to VOL.9); next-week preview (SBS results, Christmas, Dongji
  Dec 22) consistent with W50 carry-overs.
- Q39/Q111/Q112: not applicable to this edition (ko edition), per handoff.
- No internal labels, no version codes, no SOP/process language in the
  printed text; Japanese explanation layer throughout, no Simplified-Chinese
  residue (old-side sweep 0).

## Visual sweep (all 8 cards read in full, render 2)

- P1 표지: masthead, headline, lead (drop-cap `1` of `12월 6일` reads
  correctly), numbers box (15/7/48.2/3.7/16), week calendar, contents,
  word of the week `재가동`, battery photo + caption, lightning quiz 7–10.
  Clean.
- P2 생활: flu + year-end tax preview; fixed box title `독감 예방 수칙
  インフルエンザ予防法` fits its box; date strip; exercises 11–28. Clean.
- P3 문화: Seoul Winter Festival, Signal eps 4–5, two films Dec 16, Jeon
  Do-yeon Oscar race, Dongji preview; fixed box title `12월 문화 달력
  12月文化カレンダー` fits; D2 site `서울광장, DDP, 보신각,` reads with a
  clear space after `DDP,`; exercises 29–46. Clean.
- P4 스포츠: FC Seoul title, standings boxes, fixtures diagram (Dec 5/6/9/12),
  coronation, KBO; honest placeholder line; exercises 47–64. Clean.
- P5 청년: Jungkook / Seventeen / Kim Ji-woong / Chuu, concerts Dec 18–20,
  AI-cheating case, fortune box; D2 site `'Afterglow', 김지웅의 첫 EP`
  reads with a clear space; exercises 65–82. Clean.
- P6 깊이 읽기: battery deep read, stock-price bill + 825조 budget, drone
  sentencing; gloss box reads `통과 通過 · 유예 猶予・延期 · 전년 동월
  前年同月。`; table renders correctly; exercises 83–100. Clean.
- P7 말 공부: A2/B1/B2 columns end 1145, clear above the rink photo;
  Q106 C option `12월 11일에 가요` on one line; 8 quotes verbatim with
  page attributions tight to the quotes; clinic, reader letter +
  disclosure, next-week preview. Clean.
- P8 시험과 답: A–H sections, 38 exercises, all 150 answers with Japanese
  notes (137/138/139 in Japanese, Q150 `✓ モデル文は本ページH区 (151字)`),
  model text 151 chars, ski photo + caption; last key row clear of the
  footer. Clean.

No commit, no push, no publish (per brief; coordinator handles those).

**Verdict: FINAL — 0 issues.**
