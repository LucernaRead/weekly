# FIX LOG — W51 en-ru cascade fixes (core-en build 7 E1–E4 + P7 attribution)

Cascade fix agent, 2026-12-07. Source: coordinator brief (core-en build 7 FINAL
wording, verified byte-identical to the core files on disk) + the round-1
independent proofreader's known-errors section. This edition still carried the
OLD core wording (pre-build-5 E2, pre-build-6 E1, pre-build-7 E2/E3/E4) and a P7
orphan attribution. All fixed, re-rendered, re-verified. Nothing committed or
pushed. No other content changed.

## Fixes (content files only; svglib.py / bslib4.py untouched)

All replacements asserted exactly 1 occurrence in their file before writing
(exec Python replacements only — no muse.write/edit on .py sources).

### E1 — "three days" → "two days" (4 occurrences)

- `content34.py:17` — P3 lede: `open three days apart.` → `open two days apart.`
- `content34.py:17` — P3 closing sentence: `Two films, three days — and one very
  busy cinema.` → `Two films, two days — and one very busy cinema.`
- `content7.py:52` — P7 golden sentence: `Two films, three days — and one very busy
  cinema.` → `Two films, two days — and one very busy cinema.`
- `content7.py:69` — Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”` (key 102 `films`
  unchanged).
- ABSTRACT.txt: NO CHANGE NEEDED. The Russian abstract does not mention the films'
  gap at all (it says `три финала за двенадцать дней` — the F1-fixed finals wording,
  correct). Confirmed by the round-1 independent proofreader; sha unchanged
  (`8516c638…`).

### E2 — Tongue / Wood (content34.py:106, P4 "one change" paragraph)

- Old (pre-build-5 wording): `England have made one change: Josh Tongue comes in,
  and Mark Wood is out with a knee injury.`
- New (core build 7 verbatim): `England have made one change: Josh Tongue comes in
  for Gus Atkinson. Mark Wood is already out of the rest of the series with a knee
  injury.`
- Note: the round-1 independent proofreader suggested a different wording (`still
  out — he was ruled out for the rest of the series after Perth`); the cascade
  follows core build 7 verbatim per the coordinator brief, as do all other en-*
  editions.

### E3 — daylight / red ball (content34.py:117, P4 WHY ADELAIDE? box)

- Old: `The third Test is played under lights — and the evening session is the
  hardest time to bat.`
- New (core build 7 verbatim): `The third Test is played in daylight, with a red
  ball — and the first session, in the Adelaide heat, is the hardest time to bat.`
- The proofreader's suggested wording (`day Test with a red ball — play starts at
  10:30…`) was not used; core build 7 wording governs.

### E4 — "more than double" (content56.py:17, P5 ban paragraph)

- Old: `That is double the 750,000 it reported at the end of June.`
- New (core build 7 verbatim): `That is more than double the 750,000 it reported at
  the end of June.` (1,536,000 / 750,000 = 2.048, not exactly double.)

### P7 — 8th golden-sentence attribution orphan (rendering only)

- Pre-fix state (measured in the shipped `svg/p7-lang.svg`): the 8th golden sentence
  was whole in the middle column (lines at x=538.5, y=2503.92 / 2537.29) but its
  attribution `—— From page 3 of this issue.` sat ALONE at the top of the drills
  column (x=989.0, y=219.00), while the other 7 attributions were in the middle
  column (x=538.5). Same defect class as en-fr; unlike en-de, the quote itself did
  not straddle the column break.
- Fix (`content7.py:60-61`, no text changed anywhere on P7): golden-quote line
  height 1.42 → **1.32**, attribution line height 1.40 → **1.30** — the prescribed
  values, tried first in the scratch build and measured empirically SUFFICIENT for
  en-ru (no tightening to 1.22 needed, unlike en-de).
- Why 1.32/1.30 suffices here: the 8th attribution needed only ~4 px of gain (its
  flow position was ~2563.9 vs the 2560 guide); the prescribed values gain ~46 px
  on this block (q8 line 1: 2503.92 → 2457.72, measured), the same ~46 px en-de
  measured for 1.32/1.30. En-de needed ~68 px (its block runs ~95 px longer than the
  core's, q1 at y=1560.77 vs core 1465.60) and so had to go to 1.22; en-ru's block
  runs shorter than en-de's, so the prescribed values meet the criterion with margin.
- Effect (measured in the scratch SVG, confirmed in the rendered card): the 8th
  quote is whole in the middle column (y=2457.72 / 2488.74) and its attribution sits
  directly below it at x=538.5, y=2540.76 — same column, 19.24 px inside the 2560
  guide; 8/8 attributions are in the middle column; the drills column top is clean
  (THE DRILLS heading first, y=228.00). P7-main flow end 1948 → 1841. Verified in the
  SVG and by eye on the P7 card (the 1.32/1.30 quotes still read normally).
- Values tried: 1.32/1.30 only — sufficient on the first attempt; 1.22 not tried (no
  need) and not applied.

## Key / note dependency check

- Registry re-dumped from the edited sources (`dump_reg.py`, scratch copy): 150
  entries; by page 10/17/18/18/18/18/12/39; by level A2 58 / B1 68 / B2 24. Q102
  unchanged — `{"n": 102, "page": 7, "level": "A2", "type": "Fill in the golden
  sentence", "key": "films", "note": "films = в кино"}`. No key or note contains
  "three", "Tongue", "Wood", "lights" or "double". P5 MCQ keys are letters (D = the
  1,536,000 option); the E4 keys use the number, not the word "double". P4 Q53 stem
  (`Pat Cummins ___ to the side after injury.`, key `returns`) sits in the same
  paragraph as the Wood clause but its clause was not touched. No key changes, so no
  key work was needed.
- Export registry keydiff vs core: `[]`.

## Rebuild

- `run.py` run in a scratch copy only
  (`scratch-cascade-en-ru-dec07/build/`), never in the edition dir; edition SVG
  hashes verified unchanged by that run before the copy (the copy step moved only the
  4 changed SVGs). `run.py`: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODEL 99 words. Flow ends identical to the round-1 build except P7-main
  1948 → 1841 (the spacing fix) and P5-col3 1656 → 1681 (E4 re-wrap).
- Text-node diff (scratch SVGs vs pre-fix edition SVGs): ONLY p3, p4, p5, p7 changed.
  p3: the two E1 lines. p4: the E2 re-wrap (2 old lines → 4 new) + the E3 box re-wrap
  (3 old → 4 new). p5: exactly the two E4 `double` lines re-wrapped. p7: golden
  sentence + Q102 stem re-wraps. Nothing else.
- Text export re-generated (`export_text_fanout.py`, from the fixed sources):
  `2026-w51-en-ru.text.md`, 58,004 bytes (was 57,951; +53 = E2 +38, E3 +19, E4 +10,
  E1 −6, stale-caption correction −8), 150 exercises; stub-vs-real registry match
  True. Diff vs pre-fix is exactly the 6 fix lines PLUS one stale-export correction:
  line 91, the P1 SEARCHES caption — the on-disk text.md still carried the pre-build-2
  wording `Относительный интерес, а не точное число запросов.` while the live source
  (`content12.py:85`) and the shipped p1 SVG both say `Относительный интерес, не
  цифры.`; the new export now matches the shipped page. No other line changed.
- Render lock: first driver killed by a runtime restart at ~21:59Z (log stops at
  attempt 31); restarted 22:00:32Z; queued through holders (en-ja, ja-watermark,
  it-fr, en-fr-p7 — the last died with its lock stale, re-claimed by ja-es before my
  driver could act — ja-es, then ja-ko after my release); claimed the free lock
  22:30:07Z at tight-poll attempt 285 (1,490 MB available); render.py + webpdf.py
  rc=0; lock released cleanly 22:31:53Z. No other holder's lock touched; no stale-lock
  removal needed.
- Cards: 8 PNGs re-rendered; only p3/p4/p5/p7 sizes changed vs the round-1 build
  (p3 1,279,174 → 1,278,701; p4 1,117,953 → 1,127,200; p5 1,246,142 → 1,247,368;
  p7 1,150,751 → 1,148,666); the other four byte-identical in size.

## Gates (all re-run after the fixes)

- `freeze.py diff` core build 7 → edition: TOTAL added Latin strings 148, added CJK
  9× U+3000 — identical to the builder's build-2 freeze state (all Russian
  explanation layer; no article text removed).
- `p8.py extract`: noted set 74/150 (same set as core and as the pre-cascade
  baseline). `p8.py compare`: CLEAN, missing=[], extra=0, keydiff=[].
- Three-way check (registry vs printed keys in the rendered print-PDF text layer):
  150/150, zero missing.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), 0 flags.
- `boxtitle_check.py`: 22 titles, 356 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal
  (355 → 356 from the E2 re-wrap).
- `spill_sweep.py`: 36 boxes, 203 candidates, 0 SPILL, 203 OBSERVE.
- `pdftotext` print vs web: byte-identical, 51,107 bytes (raw), 105,429 bytes
  (-layout). Web PDF carries a real text layer.
- `three days` grep: 0× across all .py + ABSTRACT.txt + `.text.md` + print/web raw and
  -layout text layers. `under lights` 0×; `That is double the` 0×; `Mark Wood is out
  of the rest` (without `already`) 0×. `two days` 4× in both layers (lede, closing,
  golden sentence, Q102 stem).
- P8 last key baselines measured on the rendered SVG (NOT flow cursor): y=2558.78
  (cols 1–2) / 2556.02 (col 3) — identical to the round-1 measurement; inside the
  2560 guide, 37.2 clear of the footer rule (2596).
- TO-FILL ×6 all present and unfilled (T1–T6), verified in the printed text layer.

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: 16,788,940 bytes,
  sha256 `9595200fe06ddfe12ae79d082a4ce088f1c653ccdf833fd1b4bd30605d58d66f`
  (was 16,788,895 B, `d4899806…`)
- Web PDF: 1,950,792 bytes (< 7 MB),
  sha256 `60ed374e1f7ca4f360fce93a4dc6f7143cfdd97e8308d37bc09d481dc0cb81be`
  (was 1,950,736 B, `8be07072…`)
- `.text.md`: 58,004 bytes,
  sha256 `730c20e12d44ab170db8af398d2f032bb55d30bb05f44b2df695d21019f35e50`
  (was 57,951 B, `7cda9408…`)
- ABSTRACT.txt: 566 B, sha256 `8516c63887003bc15466eda94a6ed4abb4639a9f1aeae49792de91ec57ee8491`
  (unchanged)
- P3 card viewed: `open two days apart` in the lede; closing `Two films, two days —
  and one very busy cinema.` reads in full; no overflow/overlap; footer clean.
- P4 card viewed: fixed Ashes sentence reads in full (`…Mark Wood is already out of
  the rest of the series with a knee injury.`); WHY ADELAIDE? box reads in full
  (`…played in daylight, with a red ball — and the first session, in the Adelaide
  heat, is the hardest time to bat.`), fits inside the box; TO-FILL T4/T5 boxes
  intact; no overflow.
- P5 card viewed: `That is more than double the 750,000 it reported at the end of
  June.` reads in full, fits in the column; no overflow.
- P7 card viewed: golden sentence + Q102 with `two days` read in full; 8th quote
  whole in the middle column with its attribution directly below it in the same
  column; drills column top clean; quotes read normally at 1.32/1.30.
- P1/P2/P6/P8 cards viewed (spot check): SVGs byte-identical to the round-1 build, so
  the pages are unchanged from the round-1 viewing except for the re-render; P1
  `THREE FINALS, TWELVE DAYS` and SEARCHES caption intact; P8 keys end above the
  footer (`102. films`, Q80 `Young people are going online.`, no `still`).

## Status

All four core fixes + the P7 attribution fix applied and verified in the printed
output. All gates green. Builder-side self-proofread round 2: FINAL — 0 issues
(`proofread-round2.md`). A fresh independent round still follows per SOP §8.
WEEKLY-KIT.md measurements refreshed to the post-cascade SHAs/sizes. No commit, no
push.

## Files

- Cascade logs: `goals/lucernaread-social-media-operations/hidden_files/w51/
  scratch-cascade-en-ru-dec07/` (build/ scratch copy with run-cascade.log,
  dump-cascade.log, export-cascade.log, export_text_fanout.py, render_driver.sh,
  render.log, render-driver.out, render-driver2.out, freeze.log, freeze-diff.json,
  p8-extract.log/json, p8-compare.log/json, occlusion.log, spill.log, boxtitle.log,
  print.txt, web.txt, print-layout.txt, web-layout.txt, threeway.py, threeway.log,
  sha256-pre.txt, sha256-post.txt, svg-pre.sha, svg-new.sha, svg-post.sha,
  text-pre.md, p2-andyou-crop.png)
