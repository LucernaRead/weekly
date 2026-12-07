# WEEKLY-KIT — 2026-w51-en-zh-cn

Edition: English target × Chinese (Simplified) reader, VOL.8, week
14–20 December 2026. Slug `2026-w51-en-zh-cn`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-en/`
  (build 4, 2026-12-07 13:12 UTC). Independent proofread round 3:
  **Verdict: FINAL — 0 issues.** Core print PDF 16,610,773 B, sha256
  `70037e1d4d51f89da240c097c807522fb81c5b7eef8dfaaf0856db6181773783`;
  core web PDF 1,837,288 B, sha256
  `9884573bce1250382ffc38ef54c402bde00baeb7f467689131d74ab34e9f7b9c`.
- Reference: W50 en-zh-cn fan-out (its KIT, content*.py, proofreads) —
  the pair precedent for which strings are translated.
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build): `hidden_files/w51/scratch-fanout-en-zh-cn-dec07/`
  (map.json, apply_map.py, build*.log, render.log, registry.json,
  export_text_fanout.py, three_way_check.py, p8-extract.json,
  freeze1, print.txt, web.txt).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, dump_reg.py, assets/) unchanged, then
  applied a 162-entry literal translation map (scratch `map.json`,
  applied by `apply_map.py` with per-entry count verification; the
  applier aborts without writing on any count mismatch and checks for
  U+FFFD). Diff vs core is symmetric per file (content12 53/53,
  content34 60/60, content56 60/60, content7 34/34, content8 46/46,
  bslib4 1/1 + 2 lines fixed in round 1, render.py 1/1,
  dump_reg.py 1/1): only explanation-layer lines changed.
- run.py: rc=0, zero warnings, TOTAL 150 exercises, MODEL 99 words.
  Flow ends (build 3): P1-headline 1756/1828; P1-countries 2264/2300;
  P1-quiz 2487/2560; P2-feature 358/1540; P2-ex 2231/2560; P3-main
  1665/2560; P3-col3 1594/2560; P4-main 1345/2560; P4-col3 1535/2560;
  P5-main 1345/2560; P5-col3 1656/2560; P6-main 2287/2560; P6-col3
  1199/2560; P7-main 1787/2560; P7-col3 1877/2560; P8-battery
  1269/1555; P8-keys 2571/2560 (11 over the flow bottom, last baseline
  y=2558.8, footer hline 2596 — verified clear by eye and by occlusion
  audit).
- 150 exercises; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 /
  B2 24. Types (translated names): 完成句子 33, 选择题 45, 改写 20
  (Rewrite 16 + Paraphrase 4), 词语配对 20, 读图表 6, 补全金句 6,
  条件句 1, 被动语态 1, 改正错误 4, 完形填空 8, 对话 5, 写作 1.
- Print PDF: `The-Lucerna-VOL8-en-zh-cn.pdf` — 17,480,798 B, sha256
  `f24b71fca918de41cfba69cde67fc4695db5c73e8120e7d33760376ffffd3049`.
- Web PDF: `The-Lucerna-VOL8-en-zh-cn.web.pdf` — 2,065,294 B, sha256
  `21505834fc9954650caa0942a948caba339560a231d42a2ed1df1fd03f64c328`
  (via `tools/webpdf.py svg/ …`; 494 distinct chars; Noto Sans/Serif
  CJK SC subset fonts embedded).
- Text export: `2026-w51-en-zh-cn.text.md`, 50,369 B, sha256
  `98589a629291025033cce064f12f5f25b6dc95398a16227a4afb9d3f973e7c3a`
  (exported from the build sources, not from the PDF).
- ABSTRACT.txt: Simplified Chinese, one line, practice framing, no
  masthead name (331 B).

## Gates (final render, 2026-12-07 15:17:59Z)

- run.py: zero warnings.
- freeze.py baseline (core self-reproduction): 8/8 byte-identical.
- p8.py extract: 100/150 noted; compare vs core EXTRA_ONLY,
  missing=[], extra 26 (all adjudicated acceptance per DECISION.md —
  Chinese notes that fit the ≤12-char print rule), keydiff=[150]
  (translated Q150 label).
- occlusion_audit.py: 0 flags (selftest OK).
- pdftotext print vs web: byte-identical (46,430 B).
- Three-way key check: registry vs core keys 149/150 (only Q150
  translated label); registry vs P8-SVG printed keys 150/150 exact;
  key-in-article 150 checked, 0 missing.

## Translation decisions

Translated into Simplified Chinese (W50 pair precedent): masthead
furniture lines ("WEEKLY IN ENGLISH 每周一期 读英语世界正在谈的事";
kicker "英语周报 · VOL.8 · CITY · SPOTY · THE JUNGLE", spacing
measured 19.8 to match the core kicker width 1612.0 px; learners' line
"英语正文 简体中文讲解 — 为中文读者编写的版本"), gloss/bridge
strings, exercise type names + registry notes, `instr` values, match-set
label lists, quiz instructions, the TO-FILL-adjacent furniture line
("获奖者将于付印前补填"), P7 glosses/bridges/drills/clinic notes,
Readers' Corner promise + disclosure paras (VOL.7→VOL.8 / VOL.8→VOL.9
rollover), P8 ANSWERS header / page separators / "选项：", footer left
("The Lucerna 英语周报 VOL.8 正文英语 讲解简体中文"), footer right
page ("第N版／共8版"), gloss prefix ("译注｜"), kicker line, P1
word-of-the-week headword gloss ("裁决。").

Kept English (byte-identical to core): section heads, band subtitles,
box titles, article paras, captions + credits, TO-FILL box bodies, P7
language-column paras, golden-sentence attributions, example letter
body, model text, cloze/dialogue passages, writing instruction,
"Note: " is NOT kept — gloss prefix is "译注｜" (round-1 fix F1).

Type names: Complete the sentence→完成句子, Multiple choice→选择题,
Rewrite→改写, Match the words→词语配对, Chart reading→读图表,
Fill in the golden sentence→补全金句, Conditional→条件句,
Passive→被动语态, Correct the mistake→改正错误, Cloze→完形填空,
Paraphrase→改写, Dialogue→对话, Writing→写作. instr: Fill in→填空,
Rewrite→改写, Match the words→词语配对, Correct it→改正它.
content8.py type-check tuple updated to `("改正错误", "读图表")`.

## TO-FILL T1–T6 (carried over verbatim, none filled)

- T1 I'm a Celebrity winner (final Mon Dec 7, 9 p.m. ITV1).
- T2 SPOTY winner (announced Sun Dec 13, Salford).
- T3 Strictly winner (final Sat Dec 19, 6:30 p.m. BBC One).
- T4 Ashes 3rd Test result (Thu Dec 17–Mon Dec 21, Adelaide).
- T5 PL Matchweek 16 results (Sat Dec 19–Mon Dec 21).
- T6 Bank of England decision (Thu Dec 17, 12:00 noon).

## Standing rules honoured

- P6 "about 75%" market figure kept as in the core (round-3
  proofreader verified it as a fair approximation; Q84 key unaffected).
- F-MAIL: no real letter arrived; the editor's example letter +
  disclosure are printed, in Chinese framing; no reader letter invented.
- EN story mix (non-US preference) unchanged — translation did not
  alter the mix.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  Defects found and fixed: F1 gloss prefix "Note: " → "译注｜";
  F2 footer page "Page N of 8" → "第N版／共8版"; F3 kicker spacing
  18.3 → 19.8. Both F1/F2 came from reading the W50 bslib4.py diff
  truncated (head -5); the full W50 diff was re-checked line by line
  afterwards and the inventory is now complete.
- Independent proofread: pending (this edition is ready for it once
  the final gate re-run lands).
