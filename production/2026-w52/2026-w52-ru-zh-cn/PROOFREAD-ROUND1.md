# Independent proofread round 1 — 2026-w52-ru-zh-cn (ru × zh-cn, VOL.9)

Verdict: **FINAL** — one full independent round, zero findings.

Scope: SOP (/home/hatch/workspace/weekly-direct/SOP.md), proofreader brief,
repo AGENTS.md, edition WEEKLY-KIT.md + builder self-check, core-ru KIT.
Full read of all visible text (text.md 910 lines, all 150 exercises + keys),
8 cards viewed in full plus enlarged crops (P1 masthead/badge, P7 clinic/word/
letters boxes), mechanical gates re-run by me. Read-only; nothing modified
except this report.

## Four SHA (recomputed, all match builder/KIT)
- text 2026-w52-ru-zh-cn.text.md — 68,941 B — 7cfdc6f076ad3eaa28c35549b5a555a6b2816176beb380a756c488cdc5cb7282
- print Lucerna-VOL9-ru-zh-cn.pdf — 1,044,674 B — 88502e768be97370cda200759369bd3f0e1751839f83523028a2344ba273793d
  (above 1 MB guide, Cyrillic+CJK subsets, recorded in KIT; not a defect)
- web Lucerna-VOL9-ru-zh-cn.web.pdf — 957,003 B — 60752bfdb131350286ce7f1c7907d658160f84b7368b9453b3475a7fbc7e99e7
- ABSTRACT.txt — 511 B — 18664fa231fbec0f85820b9e1f3ba7dcc3b614a1168f844173e1d8e928352980
  (single line, Simplified Chinese, no ASCII double quotes; facts match issue:
  main tree decoration done 22 Dec, Kremlin children's tree opens 25 Dec,
  28–30 Dec work/school, 11-day holidays from 31 Dec)

## Gates re-run (all green, KIT numbers reproduce)
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 97 titles, 822 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 39 boxes, 0 SPILL / 187 OBSERVE.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[] extra=0 keydiff=[].
- freeze.py diff core→edition: added CJK 2,398 (Simplified explanation layer),
  added Latin 73 strings (furniture/answer labels); Russian body frozen —
  removed strings are the Russian explanation layer only.
- check_core: golden 8 (×2, 8th P7 only), BAD 0, gloss fails 0,
  same-baseline collisions 0; orphan scan 6, all closing-punctuation run
  boundaries mid-line (verified on cards), not line starts.
- pdftotext print vs web byte-identical, 63,635 B each. Both PDFs 8 pages,
  1462.5×2025 pt. P8 min font 9.75 pt (re-measured).
- pdffonts: Chinese only NotoSerifCJKsc / NotoSansCJKsc (SC face, no TC/JP/KR);
  Cyrillic Noto Serif/Sans, Latin Newsreader, UnifrakturMaguntia masthead;
  all embedded/subset/unicode.
- Seam scan (my char-bbox method, web PDF): min gap −0.07 pt at digit→日
  boundaries (bbox rounding, cf. KIT −0.06 pt); enlarged crops show no ink
  overlap at CJK↔Cyrillic seams. Cyrillic word spacing normal in Noto Serif.

## Content checks
- Exercises: 150, numbering 1–150 continuous, answers 150; by page
  10/18/18/18/18/18/12/38, levels A2 41 / B1 84 / B2 25 — all as KIT.
  Every key re-checked against stem/article/chart (incl. 610−357=253,
  olivier 357/458/610/811 chart vs text, matching sets 25–28/39–42/57–60/
  75–78/141–144).
- TO-FILL: 19 occurrences, verbatim identical to core (list-compared),
  in text.md, SVG (19) and pdftotext (19).
- Explanation layer native Simplified Chinese throughout; no Traditional
  characters, no residual other-language explanation; glossed words occur
  in the body (incl. торжественный via торжественнее, as core).
- Qualifiers kept in shortened strings/golden phrases/And-you/preview:
  只能实名， 400多场活动， 约1300, 从9:00起， 自2027年2月6日起，
  到1月10日（含当日）, 从第20名升到第9名， 两个月走65座城市，
  装饰将于12月22日完成； chart note keeps methodology split
  （官方统计平均价格；第一行是大型连锁店的低价）. Person consistent
  (imperative notes 命令式， verb notes infinitive→form).
- Weekdays verified with date -d (Europe/Moscow): 21 Dec Mon, 22 Tue,
  25 Fri, 28 Mon, 30 Wed, 31 Thu; 1 Jan Fri, 7 Jan Thu, 10 Jan Sun,
  11 Jan Mon; 6 Feb 2027 Sat — all printed weekdays correct.
- Cards: badge 正文俄语　讲解简体中文 on P1 strip; footer pairing +
  第N版／共8版 on all 8 pages; VOL.9/VOL.10 never broken across lines
  (VOL.10 intact ×4: P2/P5/P7 letters + P7 preview); no box-edge crowding,
  overflow, overlap or footer intrusion; images credited as core
  (P1/P2 Retired electrician CC0, P7 Bilibin 1932 PD), captions match images.
- text.md first line carries Lucerna / 俄语周报 / VOL.9 / theme / pairing;
  box titles present throughout. Reader-letter disclosure complete on P7
  （还没有收到真正的来信：这里是编辑部的示例。承诺顺延到VOL.10。),
  both letters labelled editorial examples.
- KIT measured numbers all reproduce (above); no discrepancy found.

Findings: none. FINAL.
