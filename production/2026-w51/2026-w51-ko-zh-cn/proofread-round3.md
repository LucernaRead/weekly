# Independent proofread round 3 — 2026-w51-ko-zh-cn

Date: 2026-12-08 (UTC). Proofreader: independent round-3 proofreader (not the builder, not the round-2 fixer).
Scope: full re-proofread from scratch per SOP §8 — full re-read of the exported source manuscript (`2026-w51-ko-zh-cn.text.md`, 1,129 lines) + all 8 rendered cards + every mechanical gate re-run from scratch. Builder self-check (round 1) and round-2 report were read for context only; no conclusion was taken from them. Q39/Q111/Q112 do not apply to this edition (ko target).

## SHA verification (all four match the coordinator's values)

- text.md `2026-w51-ko-zh-cn.text.md` (39,859 B):
  `3d65551010eeb50023a1b309199c05da96d749703f4d09d952503fdbb4239a73` ✓
- print PDF `Lucerna-VOL8.pdf` (55,071,922 B):
  `c1b991cb7f14155d938f9b527f58188e445586431f5a6547e0cc17645d97f003` ✓
- web PDF `Lucerna-VOL8-web.pdf` (2,586,986 B):
  `d2385dc0ca33a89884cb313191ef1909b0e000d58303b438e2567430cb8341c7` ✓
- ABSTRACT.txt (422 B):
  `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` ✓

## Round-2 fix verified landed (the only round-2 finding)

Round-2 finding 1 (P6 gloss typo 「유예 猝期、暂缓」 → 「유예 延期、暂缓」) is fixed in every layer, verified independently this round:

| Layer | 「延期」 | 「猝期」 |
|---|---|---|
| `content56.py:144` | ×1 | ×0 |
| `2026-w51-ko-zh-cn.text.md:737` | ×1 | ×0 |
| `svg/p6-gipi.svg` | ×1 | ×0 |
| print PDF text layer (`pdftotext`) | ×1 (line 1662) | ×0 |
| web PDF text layer (`pdftotext`) | ×1 | ×0 |
| all 8 SVGs combined | ×1 (P6 only) | ×0 |

Visual confirmation: P6 card gloss box reads 「译注｜통과 通过 · 유예 延期、暂缓 · 전년 동월 去年同月。」 cleanly (crop `qc-p6-gloss.png` in this round's scratch); no overflow, no overlap, box intact. Core-ko `content56.py:144` still carries the original 「猝期」 typo — the core was correctly not touched; the fix lives in this edition only, as instructed.

The only remaining 「猝期」 hits inside the edition directory are in `proofread-round2.md` and `FIX2-LOG.md` themselves (records describing the fix, not deliverables). Not a defect.

## Issues

None. Zero findings this round.

## Gates re-run (all independent, this round)

- **freeze diff** (`tools/freeze.py diff --strict-cjk`, core-ko SVG vs edition SVG): P1–P5, P7, P8 **+0/−0** strings, added CJK 0, added Latin 0; P6 **+1/−1** — added string 「延期、暂缓」 ×1, removed 「猝期、暂缓」 ×1, added CJK char {延: 1}. That is exactly the round-2 fix and nothing else. `--strict-cjk` therefore reports rc=1, which is the expected outcome of the deliberate one-character divergence, not a defect.
- **SVG hashes vs core**: 7/8 byte-identical to core-ko; only `p6-gipi.svg` differs (core `b9587b1add70…` → edition `8a9f168fa4bb…`).
- **p8 compare** (`tools/p8.py compare --total 150`): **CLEAN** — core 150 noted, edition 150 noted, missing=[], extra_count=0, keydiff=[].
- **p8 extract**: noted set **150/150**.
- **key-in-article** (token-aware, corpus = text.md before the P8 printed-key header, i.e. main text only, answer zone excluded; numeric keys included, none skipped; script `key_in_article2.py` in this round's scratch): **150 keys checked, 0 missing**. Q150 model text verified separately: 151 chars (spaces excluded; 189 with spaces), inside the 150–200 range, verbatim in the print text layer.
- **occlusion audit** (`tools/occlusion_audit.py`, real run): selftest OK (all 6 planted classes fired, clean controls silent); **0 flags**.
- **boxtitle**: 101 titles, 1073 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- **spill sweep**: 56 boxes, 406 candidates, **0 SPILL** (406 OBSERVE are sub-threshold near-misses).
- **print vs web text layer**: `pdftotext` raw byte-identical (51,185 B) and `-layout` byte-identical.
- **P8 last-line baseline** (PDF span origins, not flow cursor; SVG `<text y>` maxima below the footer hline, cross-checked): last body span origin y = **1886.19 pt** (2514.92 px), **48.81 pt clear** of the footer hline (1935 pt / 2580 px); minimum answer font **9.975 pt** (floor 9.75 pt). No footer intrusion.
- **registry three-way check**: fresh single-edition registry dump in this round's scratch (150 entries; by page 10/18/18/18/18/18/12/38; A2 50 / B1 73 / B2 27; types 单选 52 / 完成句子 48 / 词汇配对 16 / 完形单选 13 / 造句 8 / 句型转换 4 / 判断 4 / 翻译 4 / 写作 1) — **byte-identical to core `reg.json` (150/150)**. No second edition's content module was loaded in the same process (dump ran in its own process, this edition only).
- **check_core.py**: rc=0 (gloss fails 0; P7 phrases 8/8 verbatim; orphan issues 0; dates verified).
- **check_gloss.py**: 16 misses — each adjudicated individually this round, all false positives of the checker, same 16 as round 2: 8× exercise-instruction lines (not glosses), 1× dictionary-form vs inflected form (`배출하다` — prose has 배출했어요), 7× wrap-split (`방청 신청`, `선제 중단`, `피해 규모`, `전년 동월`, `-기 전에`, `-은 후에`, `-는 바람에` — every one verified present as a contiguous character sequence in reading order on its page). No real gloss miss.
- **D2 junction re-measurement** (CJK↔Latin, trailing-space runs; script `d2_scan.py` in this round's scratch): all 580 trailing-space junctions in the 8 SVGs measured with PIL + the real fonts; ink gap min 3.00 px, p5 3.40 px, median 5.30 px, **0 junctions < 3 px**. Spaces survive everywhere, no gluing.
- **ABSTRACT.txt**: in place, single line, 422 B, 0 ASCII double quotes, Simplified Chinese, contains 刊名 (Lucerna 韩语周报 VOL.8), 目标语 (韩语), A2–B2, 150道练习; all facts taken from this issue only (15家工厂中7家复工、流感就诊率48.2、个税预填12月18日截止、《第二信号》第4、5集、12月16日两片同日上映、FC首尔十年后再夺冠 — all match the issue).
- **Dates/weekdays** (`date -d`, Asia/Seoul): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 22 Tue, Dec 6 Sun, Dec 7 Mon, Dec 2 Wed, Dec 4 Fri, Dec 9 Wed, Dec 12 Sat, Nov 28 Sat, Dec 3 Thu, Dec 8 Tue, Nov 29 Sun, Nov 22 Sun, Dec 24 Thu, Dec 25 Fri, Dec 31 Thu, Jan 31 2027 Sun — all match the paper. Festival span Dec 11–Jan 31 = 52 days inclusive ✓.
- **Arithmetic re-checked**: 22승 8무 8패 = 22×3+8 = 74 points ✓; 48.2/12.9 ≈ 3.7× ✓; 1,356 vs 708 peak = 1.915×, printed as "2배에 가까워요" (close to 2×) ✓; 15 = 7+8 ✓.
- **Leakage scan**: 0 hits for `TO-FILL` / `TODO` / `FIXME` / `VOL.7` / `VOL.6` / `2026-w50` / `2026-w49` in SVG text nodes, text.md and ABSTRACT.txt. (Raw-byte `W50` substrings remain only inside base64 image data, 0 in any `<text>` node.)
- **Numbering**: registry 150/150, continuous 1–150, by page 10/18/18/18/18/18/12/38; A2 50 / B1 73 / B2 27.
- **KIT note**: `WEEKLY-KIT.md` still lists the pre-fix PDF/text.md sizes + SHAs; per the brief this is a known stale measurement, not a defect — the current values are the four SHAs verified above and the FIX2-LOG.md table.

## Full-read notes (checked, not issues)

- All 19 gloss lines read; only the round-2 one was wrong and it is now fixed. All other Chinese glosses, exercise-type names, instructions, P7 disclosures and the 150 P8 key notes are correct Chinese and factually consistent with the articles.
- Cross-page references check out: P1 → P2 (flu), P3 (films), P6 (LG deep read), P4 (K League awards); contents page numbers match the actual pages; P7 金句 8/8 verbatim from this issue's own articles with correct page attributions (check_core.py).
- P4 「승강 플레이오프 결과는 인쇄 시점에 채워요」 is the sanctioned TO-FILL line, copied verbatim with no invented result; recorded as an observation, not a defect.
- P6 table 「국내외」 under the 상태 column is odd wording, factually harmless (core round 2 adjudicated non-issue).
- P8 C-section passage has 하은 watching 「두번째 시그널」 on Sunday; the drama airs Mon/Tue — the passage is a fictional reading text (catch-up viewing is possible), not a factual claim. Not a defect.
- P8 F word 「컴백」 does not occur in P1–P7 articles (only in the P8 matching exercise itself); its matched definition's tokens are all grounded in the articles. Not a defect.
- Q22 key note 「上个季度峰值住院患者708人」 renders 지난 절기 as 「季度」 (quarter) rather than 「流感季」 — loose wording in a one-line note, number and referent correct. Observation only, not counted as an issue.
- Builder round-1 non-defect observations 1–5 (Q9 stale-value distractor, Q127/Q145 marginal distractors, P1 tagline wording, 65% lower-bound claim, fat print PDF) re-checked; none is a defect.

## 8-card visual check

- P1: clean — masthead, headline, drop cap, numbers box, calendar, contents, battery photo + caption, quiz Q7–10; no overflow/overlap.
- P2: clean — flu + tax articles, charts, photo + caption, date boxes, exercises Q11–28; no overflow/overlap.
- P3: clean — festival/film articles, photo + caption, calendar boxes, exercises Q29–46. Middle of the page has whitespace below the article columns (content does not fill the page); layout whitespace, not a defect.
- P4: clean — FC Seoul, standings box, MVP, playoff, coronation, KBO, photo + caption, schedule strip, exercises Q47–64; no overflow/overlap.
- P5: clean — Jungkook/new songs/concerts/SBS/AI cheating/fortune, calendar boxes, exercises Q65–82; no overflow/overlap.
- P6: clean — gloss box now prints 「유예 延期、暂缓」 (verified in full card and in the `qc-p6-gloss.png` crop); table, numbers box, exercises Q83–100; no overflow/overlap.
- P7: clean — A2/B1/B2 columns in their lanes, error clinic 4 items in the right rail, frame box, reader corner with Korean + Chinese disclosure, 8 金句 with page attributions, VOL.9 preview band; no overflow/overlap.
- P8: clean — test sections A–H Q113–150, ski photo + caption, full answer key 1–150 with Chinese notes, last key line well clear of the footer.

## Evidence

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-ko-zh-cn-r3-dec08/`
(freeze-diff.log/json, p8-compare/extract, occlusion.log/json, boxtitle.log, spill.log, check_core/gloss logs, print/web pdftotext outputs + layout, key-in-article.log, d2.log, registry-r3.json, dump-reg-r3.log, qc-p6-gloss.png).

**Verdict: FINAL — 0 issues.**
