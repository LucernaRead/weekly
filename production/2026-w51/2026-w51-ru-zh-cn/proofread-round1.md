# Self-proofread round 1 — 2026-w51-ru-zh-cn (2026-12-07)

Russian target, Simplified Chinese reader explanations. Built from core-ru
(FINAL round 3, 0 issues) by translating only the explanation layer.
8 pages, 150 exercises (A2 41 / B1 84 / B2 25). No commit, no push.

## Method

- Read the full `.text.md` export (65,602 B, 288 blocks, 150 exercises)
  end to end, P1–P8, against the core text export: every edition-side
  changed line carries CJK except the English title line — Russian body
  byte-identical to the core (diff check: 758 changed lines, 1 non-CJK =
  the title).
- Viewed all 8 rendered cards (1950×2700 PNGs) personally.
- Gates re-run on the final artifacts after the render (see WEEKLY-KIT.md
  §Gates): run.py TOTAL 150, check_core rc=0, checks.py PASS, freeze
  baseline 8/8, freeze diff adjudicated, p8 extract 150/150 + compare
  CLEAN, occlusion 0, boxtitle 0 new, spill 0, print=web text
  byte-identical, P8 min font 9.75 pt, D2 0 defects, three-way (a) 149/150
  (b) 150/150 parsed (c) 150/150.

## Per-page read

**P1 — Front page.** Masthead, banner, headline, 3 columns, numbers box,
blitz quiz Q7–10, Red Square photo + caption. All Chinese appends read
correctly （头条/媒体热议/本期内容/本周生词/简讯/快问快答/轮到你了/本
周数字）. Gloss `译注｜冠军——主要赛事·…` correct. TO-FILL weather box
verbatim. Footer `Lucerna 俄语周报 VOL.8 正文俄语 讲解简体中文` +
`第1版／共8版`. No overflow, no overlap. The P1 `2026 ` boxtitle +16.7 px
is inherited core geometry (see below).

**P2 — Life.** 3 columns, gloss boxes, dates box, «А ВЫ?» box, Bolotnaya
rink photo + caption, 4 word cards with Chinese glosses （马涅什广场免费
明信片/严寒老人的列车/寒假从 12 月 31 日开始/院子里的雪堆）. Exercises
A–D (11–28). Section D header lands at the bottom of column 3 with items
25–28 in column 4 — same flow as the core. `11 дней` in the article
paragraph is Russian body text, untouched (correct); the ex. 15 note now
reads `11 天` (post-build fix, verified in print). No overflow.

**P3 — Culture.** 3 columns, gloss boxes, side boxes (ГЛАВНОЕ – КОРОТКО,
КАК ПРОВЕСТИ ВЕЧЕР), exercises A–D (29–46). No poster/still, as in core.
No overflow, no overlap.

**P4 — Sport.** Article columns, two stat boxes, gloss box, two tables
(First Channel Cup 9–13 Dec, KHL 15–17 Dec) with TO-FILL scores verbatim,
exercises A–D (47–64). Tables render cleanly. No overflow.

**P5 — Young people.** Article columns, gloss boxes, three side boxes,
exercises A–D (65–82). The box title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`
ink runs +40.3 px past its cream box edge — inherited core geometry,
identical in the core-only boxtitle run; not fixed. Last exercise line
(ex. 82) bottom 2563.08 px, footer clearance ~41 px — no intrusion.

**P6 — In depth.** Palladium article prints the CORRECT dates:
«О работе сообщили 2 декабря: она вышла в журнале Nature Communications
11 сентября» (see "Known core error" below). DNA paragraph, day cells
14–20 (14–18 pale, 19–20 yellow), practice-data chart (34/27/21/18%)
with the disclaimer in Russian + Chinese
（这是编辑部为练习做的调查，不是真实统计数据。）, exercises A–C
(83–100). No overflow.

**P7 — Language.** Three level columns (A2/B1/B2), error clinic (4 items,
Chinese notes correct: `日期 «17 декабря» 用第二格。`, `«на каток»
是去哪儿？«на катке»是在哪儿？`, `要用 «на коньках»，不是 «на коньки»。`,
`«чемпионат»是主语，在句首。`), word box «метель» with etymology note
（雪像用扫帚扫一样飞扬。), letters box = editor's examples + disclosure
（没有收到真正的读者来信，这里是编辑部的示例。承诺留到 VOL.9。) —
no invented letter. Pushkin portrait + caption, 8 phrases of the week
(verbatim quotes ×2, Chinese glosses, `(Страница N)` kept), VOL.9
preview band. Exercises 101–112. No overflow.

**P8 — Test and answers.** Sections A–H (113–150), model essay 86 words
(byte-identical to core), answers appendix 1–150 in 3 columns, Morozko
image (Bilibin 1932) drawn bottom-right with Russian caption. Legend
`每道题都有简短解析；✓ 表示作文题` — no `=` sign, no gap issue.
Last key baseline 2561.26 px (guide 2560; +1.26 px), footer clearance
43.1 px (footer top 2604.27 px) — no intrusion. Min font 9.75 pt.
Ex. 15 answer reads `15. B — 11 天` in print (the fix landed).

## Checks done

- Weekdays re-checked with `date -d` (Asia/Shanghai): 14 Dec Mon,
  10 Dec Thu, 11 Dec Fri, 12 Dec Sat, 13 Dec Sun, 17 Dec Thu, 18 Dec Fri,
  20 Dec Sun, 30 Dec Wed, 11 Jan 2027 Mon — all consistent with content.
- TO-FILL ×10 carried verbatim (print text count 10). Model essay
  byte-identical to core. Ex. 71 key `трилогия` unchanged.
- Three-way (b): printed keys parsed 150/150, missing=[]. Registry vs
  printed 146/149 — the 3 mismatches (137/138/139) are the E-section
  paraphrase keys, where the registry key itself contains ` — ` and the
  parser truncates at the first dash; the printed lines carry the full
  sentences (verified in text + on the P8 card). Identical mismatches in
  the ru-de sibling's three-way log — a known parser artifact, not a
  content error.
- D2: 24 Cyrillic↔CJK junctions measured, min space 2.64 pt, 0 BAD,
  0 MARGINAL. The d2_scan_v2.py "DIFFERENT-FONT gap<1pt" count (1324)
  is P1 Russian font-run boundaries only (0 entries with CJK context,
  all 40 listed on page 1) — same class as ru-de's 1082, first entry
  identical. No glyph touching anywhere.
- P8 legend line checked for the zh-tw-ja 0px-gap lesson: no `=` in the
  line, no junction issue.

## Known core error — RESOLVED IN SOURCE BEFORE THIS BUILD (no cascade patch needed for this edition)

The brief's known error: the P6 palladium paragraph saying the paper came
out on 2 December 2026 in Nature Communications. Correct: published
11 September 2026 (DOI 10.1038/s41467-026-77431-1); 2 December is the
Skoltech press-announcement date.

What I found: the core source copied for this build (content56.py mtime
2026-12-07 18:37 UTC, 5 minutes before this task started) already reads
«О работе сообщили 2 декабря: она вышла в журнале Nature Communications
11 сентября» — the correct dates. I built on it byte-identical, so this
edition prints the correct dates (verified on the rendered P6 card and in
the print PDF text). No cascade patch is needed for this edition's
paragraph.

Still stale (core-side, not mine to fix): the shipped core PDFs (built
13:33 UTC) still print the old wrong sentence; the core WEEKLY-KIT.md
§2/§3 still cites «опубликовано 2 Dec 2026». The ru-de sibling (built
before the core source fix) prints the old wrong sentence — a ru-de
matter.

## Inherited items (observed, not fixed)

- P5 boxtitle `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` +40.3 px past its cream
  box edge; P1 `2026 ` +16.7 px. Both byte-identical in the FINAL core
  (core-only boxtitle run: identical). W50 precedent: observed, not fixed.
- check_core orphans: 28 line-starts with Chinese punctuation after a
  Russian headword (P7: 4, P8: 24). Same class as W50 ru-zh-cn's 37;
  rc=0; lines read fine.
- P7 Pushkin portrait band-crop (top of head cut) — inherited from W50.
- P5 flow cursor y=2594 (bottom 2580) — cursor, not ink; last content
  bottom 2563.08 px, footer clearance ~41 px.

## Issues found in this round

None. One post-build fix applied before render (ex. 15 note `11 дней` →
`11 天`, the one ru-en-map entry ru-de missed); rebuilt, re-gated, and
the fix is verified in the printed P8 answers.

**Verdict: FINAL — 0 issues.**
