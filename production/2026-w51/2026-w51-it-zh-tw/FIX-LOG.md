# FIX-LOG — 2026-w51-it-zh-tw

Fan-out build of core-it (Italian target, Traditional Chinese explanations).
Each entry: what was found, what was changed, and the re-verification.

## 1. 2026-12-08 — Build 1: P1 word-of-week gloss overflow (LINEX)

- **Found:** build 1 occlusion audit flagged 1 LINEX: the P1 word-of-week
  Traditional gloss wrapped to 3 lines; its last line (`週五。`,
  baseline 1867.5) was crossed by the row-B divider hline at y=1864.
- **Fix:** shortened the gloss in `content12.py` to
  `「il Dunesday」：Dune與Avengers同日上映。義大利12月16日週三，美國12月18日週五。`
  (verified 2 lines with `wrap()` at 19 pt in CW 422.5).
  The apply script's SPEC entry was updated to match.
- **Re-verified:** build 2 — 0 FLOW OVERFLOW, 0 HEAD TOO WIDE,
  occlusion audit 0 flags; only the p1 SVG hash changed vs build 1.

## 2. 2026-12-08 — P2 E TU? box follow-up

- **Found:** the P2 E TU? box (`__ETU_P2__` marker) was missing from the
  first apply script, so the box was not translated in the first pass.
- **Fix:** `fix_etu_p2.py` applied the Traditional Chinese E TU? text to
  the P2 box (scratch dir).
- **Re-verified:** all 9 edition `.py` files parse; diff vs core shows only
  explanation-layer lines changed; gates on build 2 all PASS
  (checks.py, freeze baseline 8/8 + adjudicated diff, p8 150/150 CLEAN,
  occlusion 0, boxtitle 0 DEFECT, spill 0 SPILL).

## 3. 2026-12-08 — D2 cross-script junctions: swallowed spaces on P8 (build 3)

- **Found (build 2 D2 scan):** true ink-gap measurement on the rendered
  cards found 27 space-boundary Latin↔CJK junctions at ≤1 px.
  Crop-viewed to separate real defects from scan artifacts:
  - The 20 `gap=0` band/masthead rows (e.g. `LA NOTIZIA　頭條`,
    `VITA　生活`) are **artifacts, not defects**: crops show a clear
    full-width gap — the leading U+3000 renders correctly (same as the
    sibling it-zh-cn card). The scan band catches the divider rule above
    the head text.
  - **Genuine:** 7 P8 key-note junctions at 0–1 px, all trailing-space
    runs ending `— ` (e.g. P8 y=1590.9, key 44: `—主語` touching,
    crop-verified; also keys at y=1449.3, 1619.2, 1647.6, 2044.0,
    2504.4, 2532.8). Cause (same as it-zh-cn build 1): CairoSVG strips
    the trailing whitespace of a `<text>` element and draws without the
    raqm kerning PIL measured with, so the next run starts too far left.
  - No-space abutments (e.g. `Avengers同日上映`, `（passato prossimo）`)
    touch by design (no space in the source); same strings and same
    rendering in the sibling it-zh-cn FINAL build — not gated, not fixed.
- **Fix:** ported the ko D2 pattern into the edition's `svglib.py` only
  (`Page.text()`: runs ending with a space advance by unkerned width),
  including the it-zh-cn build-3 extension (+0.05 px/char, covering the
  measured ~0.04 px/char raster surplus on the 50-char key-44 run).
  No content touched. (`scratch-fanout-it-zh-tw-dec08/apply_d2.py`.)
- **Re-verified (build 3):** `run.py` TOTAL 150, 0 FLOW OVERFLOW,
  0 HEAD TOO WIDE; col ends identical to build 2 (P2 1329.75, P3 1319.9,
  P4 1112.95, P8 2484) — x-shifts only, no reflow. All gates re-green:
  checks.py PASS, freeze diff adjudicated PASS (added CJK 2562 / Latin
  272, same totals as build 2), p8 150/150 CLEAN, occlusion 0 flags,
  boxtitle 0 DEFECT, spill 0 SPILL, head check PASS.
- **Re-rendered (build 3):** first driver run was SIGTERMed while polling
  (29 min, lock never claimed); re-run claimed the lock in 6 polls and
  rendered rc=0. Fat print 12,303,405 B → slim 1,657,370 B → font-dedup
  644,963 B; text byte-identical (dedup vs fat / pre-dedup, print vs web,
  plain + layout). D2 re-measured on the new cards: 98 space junctions
  (excl. U+3000 heads), min 3 px, 0 at ≤1 px; key 44 crop-verified
  `— 主語` properly spaced. All gates re-green on build 3 (see WEEKLY-KIT.md).
  KIT + ABSTRACT + proofread-round1 finalized.
