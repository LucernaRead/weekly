# Proofread round 1 (builder self-proofread) — W53 zh-tw-de VOL.10 (2026-12-28–2027-01-03)

Builder finishing pass after the previous builder was terminated in a
runtime restart. Not self-certified FINAL; independent proofread to be
assigned by coordinator.

## Audit of the inherited half-finished state

- Sources, SVGs, text.md, cards and both PDFs existed, but no
  WEEKLY-KIT.md / SYNC-LOG.md / self-proofread report.
- Defect found: `content8.py` was edited 13:46 UTC and `run.py` re-run
  13:47 (SVGs + text.md regenerated), but cards (13:41) and both PDFs
  (13:43) predated that edit — the PDFs were stale relative to source.
  Whole issue therefore re-rendered from current source under the render
  lock; nothing was trusted blindly and nothing rebuilt from scratch.
- Core baseline verified FINAL: core-zh-tw independent round 4 verdict
  FINAL, four SHA match its KIT (text c9fc505a… 48,810 B; print
  ff50ce79… 1,193,368 B; web 77853000… 957,561 B; ABSTRACT c087605b…
  494 B).

## Findings (fixed, then whole issue re-rendered)

1. P4 gloss German case error: "Basketball gehört das
   Ferienwochenende" → "Das Ferienwochenende gehört dem Basketball"
   (content34.py, one literal replacement, count-checked).
2. Stale PDFs/cards (above) regenerated; text.md re-exported with a
   German H1 ("Lucerna — Traditionelle chinesische Wochenzeitung,
   VOL.10") replacing the inherited English H1.

No other findings in the full round below.

## Full-round checks

- All visible text read page by page on the 8 rendered cards:
  Traditional Chinese core unchanged, explanation layer fully German
  (glosses, word lists, instruction labels, answer notes, captions,
  bands, footers "Seite N von 8"). Residual-English scan over text.md
  and sources: only a source code comment mentions English; nothing
  printed. Glossed terms occur in the body.
- Source diff vs core-zh-tw (bslib4/content12/34/56/7/8/render):
  every changed line is explanation-layer/furniture only; no core
  article, stem, option or key line altered.
- All 150 answers re-derived against stems/articles/charts:
  numbering 1–150 continuous, page order, levels as badged
  (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; MCQ keys
  A 27 / B 29 / C 23 inherited from core, p8 compare keydiff=[]).
  Arithmetic: 10−3=7; 360 s=6 min; 999−360=639; 13 min 14 s=794 s;
  Dec 30→Jan 3=4; 106 min=1 h 46 min; Dec 28→Jan 22=25;
  30,900−29,500=1,400; 30,900−20,008=10,892; Dec 31→Jan 3=3.
  Writing model 136 chars (120–180).
- Dates/weekdays with `date -d` Asia/Taipei: Dec 25 Fri, Dec 28 Mon,
  Dec 30 Wed, Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon,
  Jan 5 Tue, Jan 21 Thu, Jan 22 Fri, Jan 24 Sun, Feb 4 Thu,
  Feb 10 Wed, Feb 25 Thu, Mar 27 Sat — all as printed.
- 8 cards viewed: no overflow, overlap, footer intrusion or clipped
  German furniture; captions match pictures and credit lines.
- TO-FILL: 24 markers, P1×2 P2×2 P3×1 P4×13 P5×6, exactly as core;
  nothing result-type pre-written.
- ABSTRACT.txt: German, single line, no ASCII double quotes, real
  topics + A2–B2 + 150 exercises.
- Outward content: no internal semantics printed; TO-FILL is the
  by-design marker only.

## Mechanical gates (this round, tools/venv python)

- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE.
- checks.py PASS (8 golden quotes exactly 2×, SIMP_ONLY_HITS [],
  P4 dots [582.5, 977.0, 1371.5], P6 bars [548.0, 634.6, 935.6, 980.0]).
- freeze.py baseline 8/8 byte-identical; diff: added CJK only
  德/語 (18 chars = 8 footers + P1 subline, furniture "德語講解"
  replacing core "英文講解"; removed CJK only that furniture plus
  footer 第/版/共）. No core CJK added or lost — see KIT exception.
- p8.py compare CLEAN (150/150 noted, missing=[] extra=0 keydiff=[]).
- occlusion_audit 0 flags (positive control fired); boxtitle_check
  46 titles 0 DEFECT/OBSERVE/marginal; spill_sweep 0 SPILL
  (147 OBSERVE); style_check P8 min font 9.75 pt, badges 138
  mismatches none, palette extras identical to core (chart/moth).
- PDFs 8 pages 1462.5×2025 pts; pdftotext -layout print = web =
  raw stages, byte-identical 104,077 B; JPEG q80 + font_dedup render
  diff ≤0.00015 sampled mean (gate ≤0.0005); pdffonts TC faces only
  (NotoSerifCJKtc/NotoSansCJKtc print, LucernaNoto*TC web), no SC/JP.
- P8 last answer baseline y=2542.16 (footer band 2580), min answer
  size 13.0 px = 9.75 pt, same as core.

Verdict: self-proofread round 1 complete, 2 findings fixed and
re-rendered. Not FINAL — independent round required.
