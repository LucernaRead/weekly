# SYNC-LOG — 2026-w53-nl-ko (builder, 2026-12-22)

- Core core-nl FINAL verified (round6 zero findings; four SHA match KIT).
- Edition sources = core sources + map exactly: trans.py/map.json
  257 literal rules (494 replacements, length-descending, two-phase
  count-verified against AST literal census) + 1 footer f-string
  special; Han literals after apply: 0. Dutch/plain literals identical
  to core except tagline (replaced by Korean badge) and footer " / ".
- svglib.py from W53 de-ko (KR face only, _D5_READER=cjk, D2/D2d),
  one change: D2/D2c advance unrounded (W52 nl-ko form). Reason:
  de-ko per-glyph rounding undershot; seam scan found 2 P8 answer
  junctions at negative ink gap (beginnen notes 79/109). After the
  change: 613 junctions, min ink gap 1.11 units (0.83 pt), none
  below the 0.5 pt gate. Rebuilt + re-rendered + all gates re-run.
- Fix round 1 (build 1 gates): boxtitle 1 DEFECT on P1 figures box
  title (숫자로 보는 이번 주 over +34.9px) -> shortened to 이번 주 숫자;
  P6 chart caption gained 유로 units. Rebuilt, re-rendered, boxtitle
  0 DEFECT / 0 OBSERVE.
- Renders under tools/render.lock.d (atomic mkdir + owner.txt,
  MemAvailable 992MB / 1,717MB / 1,725MB at claims, own lock only
  released). Print flate q80 + font_dedup; web flate q80; pdftotext
  print == web 55,270 B; render diffs <= 0.000303.
- Gates final: freeze baseline 8/8, freeze diff added CJK 3,344
  (Hangul 3,336 + U+3000x8), p8 CLEAN keydiff [137, 138], occlusion
  0 flags NEW 0, boxtitle 0/0, spill 0 SPILL, seam min 1.11 units,
  text.md internal-semantics grep 0 in all classes, TO-FILL 8 in
  text.md/print/web. 8 cards viewed; P8 answers crop viewed.
- No git operations; index.json and weekly-direct untouched; not
  published. Independent proofread still required (not FINAL).
