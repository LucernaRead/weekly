FINAL

# Independent proofread round 3 — 2026-w53-en-zh-cn (VOL.10, English body frozen, Simplified Chinese explanation layer)

Verdict: FINAL — one full round, zero problems. The 5 round-2 defects are all closed; no new defect found. No edition file was modified by this proofread (only this report and qc/round3-* logs).

## Round-2 five defects — closure verification

1. **Cloze/dialogue passages in .text.md — CLOSED.** Cloze passage present verbatim with blanks (112)–(119) ("Maya is a student in London… On (112)___ evening, December 31… On Sunday, she (119)___ the darts final…", text.md line 1657); dialogue present verbatim with blanks (145)–(149) ("— Good evening! Two tickets for the darts final, please… Good (149)___! — Goodbye!", line 1849) plus level line "等级：145–149 [A2]" (line 1851).
2. **Golden-sentence attributions — CLOSED.** "出自本期" ×8, in order 第1/2/3/4/5/6/1/3版 (lines 1429–1457); lone "P" line count 0. Each of the 8 golden sentences occurs exactly twice in the export (article + P7 list).
3. **Contents page refs/badges — CLOSED.** IN THIS ISSUE lists p.2–p.8 with titles and single-level badges A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / all (lines 127–167), matching card p1-front.
4. **Field-name residue before ## Answers — CLOSED.** Lines before "## Answers" (line 1877) end with "ANSWERS　全部答案（第1–8版），73条带简短说明"; no page/n/key/type/改正错误/读图表 residue lines there. (The one lone "page" in the file, line 1475, is the golden-sentence drill word with its gloss "page在这里指的是纸的一面" — legitimate content, not residue.)
5. **Q33/Q49 notes — CLOSED.** Q33 note "伦敦游行在1月1日下午1点开始", Q49 note "飞镖决赛在1月3日星期日举行" (text.md answers lines 1943/1975; content34.py:47/138); the English forms grep 0. Both >12 chars, P8 printed-note set unchanged (see p8 gate).

## Four SHA recomputed (all match KIT verbatim)

- text 2026-w53-en-zh-cn.text.md — 61,921 B — f8842327d6542e47878381e16f4aad3e932cb6e0eb68a83cb6a095b327c4be44 ✓
- print The-Lucerna-VOL10-en-zh-cn.pdf — 941,634 B — 4bf3fec7ebde9be5deb6d7ac4dede8d2e7326b93c9cf304be563f6eab9377f18 ✓
- web The-Lucerna-VOL10-en-zh-cn.web.pdf — 711,339 B — fcbc43d5f8bfce8ba1947fdae36c7a4cb75a8ca54aad9f544c5fe08871031c38 ✓
- ABSTRACT.txt — 495 B — 37924802da466d0807aeb4d28e8ec7b42ccecfa64f0819df1f389f9da2d9061d ✓ (Simplified Chinese, single line, no ASCII double quotes)

## Full round (gates self-run, logs in qc/round3-*)

- Full text read P1–P8 + all 150 answers recalculated against stems/articles/chart (dates, 60 hours, £5m/£1m, 1,157, 107th, 628, 18 countries, match pairs, cloze/dialogue grammar): no key error, no spelling/truncation/repeated-word defect in the English body, explanation layer all Simplified Chinese, person consistent (你), glossed words all present in the body.
- Answers three-way: text.md answers 150/150 (numbering 1–150 continuous; A2 60 / B1 68 / B2 22; types 选择题45 完成句子33 词语配对20 改写16 补全金句8 完形填空8 读图表6 对话5 改正错误4 换个说法4 写作1) = P8 printed keys 150/150 = core P8 printed keys, keydiff=[] (Q150 "open question" printed short form identical in core).
- freeze.py diff core→edition: added CJK 2,156 chars (Simplified Chinese explanation layer); long removed strings audited item by item — explanation layer / furniture / captions / rewrap fragments only, no article text, stem, headline or key removed. English body freeze: zero drift (core long lines absent verbatim from the edition are exactly the 32 explanation/caption/prompt lines, each with its Chinese replacement present).
- p8.py compare vs core: CLEAN, noted set 73/150 = core 73 (set equality), missing=[], extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py svg/: selftest OK (6 planted classes fired), 0 flags. boxtitle_check.py: 29 titles, 297 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep.py: 45 boxes, 204 candidates, 0 SPILL, 204 OBSERVE. pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- style_check.py: pages 8; min font P1–P5/P7 11.62pt, P6 12.75pt, P8 11.25pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; badges 121 (A2 42/B1 57/B2 22), badge mismatches none, badge non-ASCII none. Fills outside §1.1 palette are the inherited core chart colours, not a fan-out regression.
- pdftotext print vs web: byte-identical, 50,863 B each. pdfinfo both 8 pages, 1462.5×2025 pts.
- pdffonts print+web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets only, all emb/sub/uni yes; no TC/JP/KR face. Kana 0, hangul 0 in text.md; Traditional-character scan: none.
- .text.md internal-semantics classes all 0: saved, / exercises so far / TOTAL exercises / MODEL words / FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE / serif / sans / Newsreader / Unifraktur / colour hex / wrap literal / lone P. Adjacent duplicate lines: 0.
- Qualifiers kept in Chinese layer: 新年第一缕日出约在早上5:46 (Q69), 每支球队/每队至少休息60个小时 (Q48/Q85), 近十分之九是BEM、MBE或OBE (Q83), 练习数据/不是真实的搜索次数 (P1 searches box), 2026年名单上共有1,157人 (Q82; chart head keeps "2026 list, published in December 2025"), 截稿时还没有来信 + 姓名和城市只在你提供时才刊登 (Readers' Corner). Credit lines verbatim (6 Wikimedia credits in text.md and print).
- TO-FILL: 8 boxes, text.md 8 / pdftotext print 8, verbatim and same order as core (P1 T1/T2, P1 T7, P3 T2, P4 T1, P4 T6/T7, P4 T3/T4, P5 T5, P6 T8), none pre-written, no answer depends on them.
- Excerpt for insert: KIT excerpt verbatim identical to published donor frontmatter (en-de/en-es/en-fr/en-it/en-ru in weekly-direct issues/2026-w53: "On Thursday, December 31, four cities count down to midnight. Auckland goes first: lights on the Sky Tower from 9 p.m., then fireworks at midnight, in summer."); exercises=150.
- Dates/weekdays date -d (Europe/London): Dec 21 Mon, 25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue — all printed weekday pairings match.
- 8 cards viewed (p1–p8): masthead/kicker/badge fit, 英语正文/简体中文讲解 pairing visible P1 and in every footer （正文英语　讲解简体中文）, Chinese glosses/captions/notes clean, no overflow/overlap/footer intrusion/tofu, CJK↔Latin junctions clean, P8 keys end above footer rule, images correct and captions match (Sky Tower Auckland, English Bay postcard, Edinburgh Castle, Alexandra Palace, Sydney summer sky with bridge at edge, Samuel Johnson).
- Furniture scope vs W52 en-zh-cn precedent: headings/section heads/bylines/contents/P7 teaching paragraphs/example letter/model text/TO-FILL boxes/chart labels/match right-hand definitions/credit lines kept in English as scoped; no English explanation residue beyond language-neutral arrow/match notes.
