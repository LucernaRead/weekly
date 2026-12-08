# Self-proofread round 1 — 2026-w51-ru-ko

Edition: Russian target × Korean reader, VOL.8, week 14–20 December 2026.
Proofreader: the fan-out builder (self-proofread round 1; an independent
proofreader follows). Method: full read of `2026-w51-ru-ko.text.md`
(884 lines, all 150 exercises + the Answers appendix) and visual check
of all 8 rendered cards (final render, 2026-12-07 19:37–19:43 UTC).
Core: `core-ru/` FINAL, round 3, 0 issues.

## What was checked

- All 150 exercises read in the text export; every key cross-checked
  against the Answers appendix (spot-verified all pages; ex. 71 key
  `трилогия` unchanged from the core).
- Weekday/date pairings re-checked with `date -d` (Europe/Moscow +
  Asia/Seoul): 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun,
  30 Dec Wed, 11 Jan 2027 Mon — all claims in the edition are correct,
  including the single Korean weekday claim (ex. 113: 12월 14일, 월요일).
- TO-FILL ×10 carried over verbatim, none filled (Grand Prix Final;
  First Channel Cup ×4 in the P4 table; closing-para tournament results
  + KHL derby result; «Ёлки 13» box office; Moscow weather 14–20 Dec;
  Navka «Щелкунчик» reviews/box office).
- Korean layer: types, instructions, glosses, bridges, notes, heads,
  furniture, captions, disclosure — all in Korean; no untranslated
  explanation string remains (Fix 3 closed the head gap found on this
  read: 18 section/feature heads were Russian-only and are now glossed
  per the W50 pair precedent).
- F-MAIL: editor's examples + disclosure only; no reader letter invented.
- P2 weather TO-FILL unfilled; no invented temperatures or results.
- Cards viewed: masthead pairing badge visible (`러시아어 텍스트　한국어
  해설 — 한국어 독자를 위한 판`); P7 hline sits in the clear gap between
  the Russian and Korean disclosure lines (Fix 1, visually confirmed);
  P2 `РОЖДЕСТВО: ДАТЫ　날짜` fits its box (Fix 2, visually confirmed);
  P5-ex last ink baseline y=2552.22, ~44px clear of the footer hline;
  P8 last key baseline y=2557.45 (key 82), inside the 2560 guide, footer
  hline 2596; P8 Morozko drawn bottom-right with the Russian caption;
  chart labels 34/27/21/18% clear of the bars; no overlaps, no
  glyph-touching junctions (placement measured: 6240 adjacent pairs,
  0 placed short of `_run_w`, worst −0.63px sub-pixel rounding).

## Observations (not defects)

- `boxtitle_check.py`: 2 DEFECT, both byte-identical in the core —
  P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px. Inherited core
  geometry; observed, not fixed (same as ru-es).
- P5-ex flow cursor y=2589 vs bottom 2580 looks over, but the last ink
  baseline is y=2552.22 (ink bottom ≈2558, footer hline 2596) — the
  cursor is para-gap bookkeeping overshoot, not ink (same pattern as
  ru-es).
- P8-keys flow cursor y=2175 is NOT the last baseline; the real last
  key baseline is y=2557.45 (see above).
- P8 head D `D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ　문장 만들기` measures 421.3/422.5
  (0.3 over the nominal column width at 20pt) — kept as in W50; the
  head() check passes and the render shows no overflow.
- P6 head A `A　КАЛЕНДАРЬ И ДИАГРАММА　달력과 도표` renders at 18pt
  (20pt tripped HEAD TOO WIDE in P6-ex) — visibly slightly smaller than
  its 25pt neighbours; acceptable, and the W50 precedent also drops
  sizes for long heads.
- Print PDF 21,960,718 B (vs core 17,000,656 B): the extra ~5MB is the
  drawn P8 Morozko image (~2.6MB raw in the print PDF) + the larger
  CJK font subsets for the Korean layer. The web PDF is 3,054,911 B
  (≤7MB). Render products are not committed per the 2026-12-04 rule.
- The core changed under this build (P6 palladium sentence, fixed
  18:37 UTC by `fix-ru-palladium-dec07`, core PDFs re-rendered 18:57
  UTC). This edition matches the FINAL core as shipped (PDF SHA
  `3ef3447b…`); see FIX-LOG.md. If the parent adopts the new core as
  FINAL, this edition needs a P6-only rebuild.

## Fixes made during this build

- Fix 1: P7 hline `fy-36` → `fy-88` (occlusion 7 LINEX → 0).
- Fix 2: P2 head gloss shortened (`크리스마스 날짜` → `날짜`).
- Fix 3: 18 section/feature heads translated (see FIX-LOG.md).
- No svglib/D2 port: measured, no defect (see FIX-LOG.md).

**Verdict: FINAL — 0 issues.**
