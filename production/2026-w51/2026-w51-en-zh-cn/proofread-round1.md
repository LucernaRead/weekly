# Self-proofread round 1 — 2026-w51-en-zh-cn (2026-12-07)

Scope: full round on the RENDERED product (all 8 cards viewed; all 150
printed keys checked against their stems; explanation layer checked for
Simplified Chinese throughout; target content checked byte-identical to
the FINAL core; TO-FILL T1–T6 intact; reader-facing rules checked).

## Rendered product under review

- Print PDF: `The-Lucerna-VOL8-en-zh-cn.pdf` — 17,480,798 B, sha256
  `f24b71fca918de41cfba69cde67fc4695db5c73e8120e7d33760376ffffd3049`
  (re-rendered after the F1/F2 fix; see § Defects).
- Web PDF: `The-Lucerna-VOL8-en-zh-cn.web.pdf` — 2,065,294 B, sha256
  `21505834fc9954650caa0942a948caba339560a231d42a2ed1df1fd03f64c328`.
- Build: run.py rc=0, zero warnings, TOTAL 150, MODEL 99 words.
- Gates (all run after the re-render): freeze.py baseline 8/8
  byte-identical (core self-reproduction); p8.py extract 100/150 noted,
  compare vs core EXTRA_ONLY, missing=[], keydiff=[150]; occlusion_audit
  0 flags (selftest OK); pdftotext print vs web byte-identical.
- Three-way key check: registry keys vs core 149/150 (only Q150, the
  translated "open question" label — legitimate, same as W50);
  registry vs P8-SVG printed keys 150/150 exact; key-in-article
  150 checked, 0 missing.

## Checks performed (all 8 cards viewed)

1. P1: masthead Chinese lines, kicker "英语周报 · VOL.8 · CITY · SPOTY ·
   THE JUNGLE" (1611.2 px wide, matches core 1612.0), TO-FILL T1/T2
   boxes present and unfilled, gloss "提示：a verdict = 法院的裁决；
   guilty = 法院认定你有罪。", word-of-the-week "裁决。A verdict ends
   the argument — or starts the appeal.", quiz instruction "读头版，选出
   正确答案。答案在第8版。", footer "The Lucerna 英语周报 VOL.8 正文英
   语 讲解简体中文". No overflow; IN BRIEF 2+2+2 lines inside the box.
2. P2: gloss "译注｜to break up = 放假；a market = 室外小店铺聚集的
   地方；the solstice = 一年中最短的一天。", AND YOU? Chinese, "说日期
   的三种方式", "答案在第8版，按题号查找。", 填空/改写/词语配对.
   No overflow.
3. P3: TO-FILL T3 present; gloss "译注｜a blockbuster = 非常卖座的大片；
   a preview = 首映前的预映；a race = 争第一的比赛。"; "提示：五句话——
   谁、在哪里、发生了什么、意外、结局。". No overflow.
4. P4: TO-FILL T4/T5 present; gloss "译注｜the urn = 灰烬杯争夺的小奖杯；
   a draw = 平局；aggregate = 两场比赛的总比分。"; "提示：短句就是鲜活的
   英语". No overflow.
5. P5: gloss "译注｜a ban = 禁止某事的规定；an account = 你在网站上的
   账号；to comply = 遵守规定。"; "提示：treble 20 = 60分；三个treble 20 =
   180分，完美的一轮。"; Q80 "Young people (go) online." — no "still".
   No overflow.
6. P6: TO-FILL T6 present; "Markets: about 75% chance of a rise" kept as
   in core; gloss "译注｜a breach = 入侵计算机系统；a database = 信息库；
   the dark web = 互联网的隐秘部分。"; "提示：名字就是一个数字——直到有人
   偷走它。"; "提示：利率就是一个价格——借钱的价格。"; chart-reading bridge
   "读上面的12月图表，选出正确答案。". No overflow.
7. P7: all six grammar/words notes in Chinese ("译注｜" ×6); golden
   sentences in English with Chinese bridge "金句（原句）——学会它们，你也
   能这样写。"; drills bridge "用下列词语填空：verdict / Christmas /
   films / Adelaide / phone / mortgage / would / were。" (wraps across the
   column boundary, same flow mechanism as the core — complete text, no
   truncation); Readers' Corner promise + disclosure in Chinese with
   VOL.7→VOL.8 / VOL.8→VOL.9 rollover; example letter body stays English;
   NEXT WEEK VOL.9 in English. No overflow.
8. P8: cloze, MCQ, reading, sentences, paraphrase, matching, dialogue,
   writing all present; "选项："; model text 99 words, unchanged;
   ANSWERS "全部答案及简要注释（第1–8版）" with "— 第N版 —" separators;
   Q150 "开放题——见写作框；范文在框内 (按内容要点评分）"; last answer
   baseline y=2558.8, footer hline at 2596 — no footer intrusion.
   P8-keys flow ends y=2571 (bottom 2560) — 11 over the flow bottom, 25
   above the footer line; verified visually and by occlusion audit (0
   flags): no clipping, no overlap.

## Facts unchanged from the core

- .text.md diff core vs edition: 408 changed lines, every one an
  explanation-layer string or furniture line; no article paragraph,
  headline, caption, box body or TO-FILL line differs.
- All 6 TO-FILL boxes verbatim in the rendered product (T1 jungle,
  T2 SPOTY, T3 Strictly, T4 Ashes 3rd Test, T5 Matchweek 16,
  T6 BoE decision); no winner/result/decision stated as fact anywhere.
- P6 "about 75%" kept; Q84 key unaffected.
- F-MAIL: editor's example letter + disclosure carried over in Chinese
  framing; no reader letter invented.
- No English residue in the explanation layer (grep over the built SVGs:
  0 hits for type names, "Fill in", "Read the page", "Answers on page 8",
  "Note: ", "Page N of 8"). No Chinese in target content (no CJK line
  longer than 60 chars in any SVG; CJK appears only in glosses, bridges,
  notes, furniture, answers). No internal labels in any rendered text
  element ("SOP"/"XXX" hits are base64 image data only).

## Defects found and fixed

- **F1 (found 2026-12-07 ~14:00 UTC, fixed same day): gloss boxes printed
  "Note: " instead of "译注｜".** I had copied the W50 bslib4.py diff from a
  truncated view (head -5) and missed the gloss-prefix change. Fixed in
  bslib4.py line 197: `("Note: " + s, …)` → `("译注｜" + s, …)`.
  11 gloss boxes affected (P2–P6 ×1, P7 ×6).
- **F2 (same cause, same fix): page footer right printed "Page N of 8"
  instead of "第N版／共8版".** Fixed in bslib4.py foot(): `f"Page {n} of
  {total}"` → `f"第{n}版／共{total}版"`.
- **F3 (found ~13:45 UTC, fixed before first render): P1 kicker too narrow.**
  Spacing 18.3 (copied from W50) gave 1552.8 px vs the W51 core's 1612.0 px
  (W51's kicker text differs: "CITY · SPOTY · THE JUNGLE"). Measured with
  svglib's own width function and set spacing 19.8 → 1611.2 px. Verified in
  the rendered P1 SVG (left x 169.4, same as core 169.0).
- After the F1/F2 fix: run.py re-run rc=0, zero warnings, all flow ends
  identical to build 2 (the prefix/footer changes moved no flow end);
  registry unchanged (150 entries, same by-page/by-level/by-type counts);
  .text.md re-exported, sha256 unchanged
  (98589a629291025033cce064f12f5f25b6dc95398a16227a4afb9d3f973e7c3a).

## Verdict

Round 1 complete on the final render (15:17:59Z): all gates green,
150/150 keys verified, all 8 cards viewed, 3 defects found and fixed
(F1/F2/F3), no open findings. Ready for independent proofread.
