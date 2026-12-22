NOT FINAL

# Independent proofread round 2 — 2026-w53-en-zh-cn (VOL.10, English body frozen, Simplified Chinese explanation layer)

Verdict: NOT FINAL — 5 definite defects, all in the .text.md export / registry note layer. The printed edition (SVG/cards/print+web PDF) itself passed every gate below; the defects must be fixed and the whole round re-run before FINAL. No edition file was modified by this proofread (only this report and qc/ logs).

## Defects (position / printed-or-exported / should be / evidence)

1. **.text.md missing the P8 cloze passage and dialogue passage (f-string stems dropped by exporter).**
   - Exported: text.md A CLOZE section goes straight from the Q112–119 key/note list to "选项：" and the option rows; G DIALOGUE goes straight from the Q145–149 key/note list to CHECK YOURSELF. `grep -c "Maya is a student"` = 0, `grep -c "Good evening! Two tickets"` = 0, `等级：145–149` also absent.
   - Should be: the full cloze passage ("Maya is a student in London… On (112)___ evening, December 31…") and dialogue ("— Good evening! Two tickets for the darts final, please… Good (149)___! — Goodbye!") plus "等级：145–149 [A2]", as printed on card p8-test.png and present in core-en text.md (Maya ×1, dialogue line 2235), donor en-de text.md (Maya ×1) and W52 en-zh-cn text.md (Maya ×1).
   - Cause visible in scratch exporter: JoinedStr (f-string) constants are excluded, so content8.py:28 (cloze), content8.py:116–117 (dialogue + level line) never reach the export. The website body would show cloze/dialogue questions with no passage.

2. **.text.md missing all 8 golden-sentence attributions; stray "P" line instead.**
   - Exported: text.md lines 1401–1421 list the 8 golden sentences with no "——出自本期第N版。" after any of them (`grep -c 出自本期` = 0), followed by a lone line "P" (line 1421).
   - Should be: "——出自本期第1/2/3/4/5/6/1/3版。" after each sentence, as printed on card p7-lang.png (pdftotext print: 第1版×2, 第2版×1, 第3版×2, 第4/5/6版×1) and as in W52 en-zh-cn text.md (lines 837–861). The stray "P" is the `src.replace('P','')` constant leaking through the exporter; content7.py:66 is the f-string attribution the exporter dropped. This is the source-line qualifier class: printed layer correct, text layer lost it.

3. **.text.md contents list lost its page references.**
   - Exported: IN THIS ISSUE lists the 7 section titles with no p.2–p.8 refs (and single-level badges A2/B1/B2 dropped; only A2→B1 / A2→B2 survive).
   - Should be: p.2 A clean page for January A2 / p.3 … / p.8 Exercises & answers all, as printed on card p1-front.png, in core-en and donor en-de text.md (p.2–p.8 present), and W52 en-zh-cn text.md (p.2–p.5… present). Exporter keep() drops `p\.\d` and `[AB][12]` lines wholesale.

4. **.text.md internal-semantics residue before ## Answers.**
   - Exported lines 1835–1845: lone lines "page", "n", "key", "type", "改正错误", "读图表" between the ANSWERS heading and "## Answers" — registry field names and two type names leaking from the P8 answer-table code. KIT claims "internal-semantics grep 0"; the build-log classes are indeed 0 (see gates), but these field-name lines are internal semantics in the reader-facing body and must go.

5. **English explanation residue: Q33 and Q49 answer notes left in English.**
   - Registry/text.md: Q33 note "the London parade starts at 1 p.m." (content34.py:47; text.md line 535 and answer line 1913), Q49 note "the darts final is Jan 3" (content34.py:138). Every other sentence-length note is Simplified Chinese; arrow notes (read → will read) and match notes (resolution c) are language-neutral per W52 precedent and are not counted here.
   - Should be e.g. "伦敦游行在1月1日下午1点开始" / "飞镖决赛在1月3日星期日" (the forms already used for the same facts at Q21/Q10). Note: Q33/Q49 are not in the P8 printed-note set (73), so the printed PDF does not show these notes; the residue is in the registry and .text.md answer layer. Fixing the notes does not change keys or the printed-note set, but text.md SHA will change.

## Four SHA recomputed (all match KIT verbatim)
- text 2026-w53-en-zh-cn.text.md — 60,582 B — 36a176f21159d2c1e61fbfb1e3216d17fdc6d93ccf61317835f4d9aefa22e0b7 ✓
- print The-Lucerna-VOL10-en-zh-cn.pdf — 941,634 B — 4bf3fec7ebde9be5deb6d7ac4dede8d2e7326b93c9cf304be563f6eab9377f18 ✓
- web The-Lucerna-VOL10-en-zh-cn.web.pdf — 711,339 B — fcbc43d5f8bfce8ba1947fdae36c7a4cb75a8ca54aad9f544c5fe08871031c38 ✓
- ABSTRACT.txt — 495 B — 37924802da466d0807aeb4d28e8ec7b42ccecfa64f0819df1f389f9da2d9061d ✓ (Simplified Chinese, single line, no ASCII double quotes)

## Gates re-run by this proofreader (logs in qc/, no f-prefix names)
- occlusion_audit.py svg/: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 29 titles, 297 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep.py: 45 boxes, 204 candidates, 0 SPILL, 204 OBSERVE.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- style_check.py: pages 8; min font P1–P5/P7 11.62pt, P6 12.75pt, P8 11.25pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; badges 121 (A2 42/B1 57/B2 22), badge mismatches none, badge non-ASCII none. Fills outside §1.1 palette (#34483A etc., chart colours) are byte-identical set in core-en — inherited, not a fan-out regression.
- freeze.py diff core→edition: added CJK 2,156 chars (Simplified Chinese explanation layer); long removed strings audited item by item — explanation layer / furniture / captions / rewrap fragments only, no article text, stem, headline or key removed. English body freeze: zero drift.
- p8.py compare vs core: CLEAN, noted set 73/150 = core 73, missing=[], extra_count=0, uncertain=[], keydiff=[].
- pdftotext print vs web: byte-identical, 50,863 B each. pdfinfo both 8 pages, 1462.5×2025 pts.
- pdffonts print+web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC subsets only, all emb/sub/uni yes; no TC/JP/KR face. SVG font-family inventory: Newsreader / Noto Sans CJK SC / Noto Serif CJK SC / UnifrakturMaguntia only; Han characters on a non-CJK face: 0.
- .text.md internal classes: saved, / exercises so far / TOTAL exercises / MODEL words / FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE / serif-alone / sans-alone / Newsreader / Unifraktur / colour hex / flow tag / anchor — all 0. Adjacent duplicate (wrap) lines: 0. Adjacent duplicate English words: none. (But see defects 1–4: exporter dropped real content and left field-name residue.)
- Traditional-character scan of text.md: none found; explanation layer all Simplified, person consistent (你), no Simplified/Traditional mixing.
- Qualifiers kept in Chinese layer: 新年第一缕日出约在早上5:46 (Q69 note), 每支球队/每队至少休息60个小时 (Q48/Q85), 近十分之九是BEM、MBE或OBE (Q83), 练习数据/不是真实的搜索次数 (P1 searches box), 2026年名单上共有1,157人 (Q82; chart head keeps "2026 list, published in December 2025"), 截稿时还没有来信 + 姓名和城市只在你提供时才刊登 (Readers' Corner). Golden attributions correct in print (lost only in text.md, defect 2); credit lines verbatim (6 Wikimedia credits present in text.md and print).
- Answers three-way: edition registry 150, numbering 1–150 continuous, by page 10/17/18/18/18/18/12/39, A2 60/B1 68/B2 22; text.md answers 150/150 match registry (n/level/key); P8 printed keys vs core printed keys diff = [] (150/150, incl. Q139 "In Britain, days grow longer after Dec 21." identical in both print layers and both text layers — the scratch core registry.json Q139 entry is stale, not an edition defect). All 150 keys spot-recalculated against articles/chart (dates, 60 hours, £5m/£1m, 1,157, 107th, 628, 18 countries, match pairs, cloze/dialogue grammar) — no key error found.
- TO-FILL: 8 boxes, text.md 8 / pdftotext print 8, verbatim and same order as core (P1 T1/T2, P1 T7, P3 T2, P4 T1, P4 T6/T7, P4 T3/T4, P5 T5, P6 T8), none pre-written, no answer depends on them.
- Excerpt/exercises for insert: KIT excerpt verbatim identical to published donor en-de and en-es frontmatter ("On Thursday, December 31, four cities count down to midnight. Auckland goes first: lights on the Sky Tower from 9 p.m., then fireworks at midnight, in summer."); donors exercises=150.
- Dates/weekdays date -d (Europe/London): Dec 21 Mon, 25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue — all printed weekday pairings match.
- 8 cards viewed (p1–p8): masthead/kicker/badge fit, 英语正文/简体中文讲解 pairing visible P1 and in every footer, Chinese glosses/captions/notes clean, no overflow/overlap/footer intrusion/tofu, CJK↔Latin junctions clean, P8 keys end above footer rule, images correct and captions match (Sky Tower Auckland, English Bay postcard, Edinburgh Castle, Alexandra Palace, Sydney summer sky with bridge at edge, Samuel Johnson). P7 golden attributions and P8 cloze/dialogue passages are present and correct in print — defects 1–3 are export-only.
- Furniture scope vs W52 en-zh-cn precedent: headings/section heads/bylines/contents/P7 teaching paragraphs/example letter/model text/TO-FILL boxes/chart labels/match right-hand definitions/credit lines kept in English as scoped; no other English explanation residue found beyond defect 5.

## Required fix before re-proof
Fix the text exporter (keep f-string stems/attributions, contents page refs; drop registry field-name lines), translate Q33/Q49 notes, regenerate .text.md (new SHA/size in KIT), re-run internal-semantics grep + this full round. Print/web PDF and ABSTRACT need no change unless the builder chooses to rebuild; if rebuilt, all four SHA must be re-pinned and re-verified.
