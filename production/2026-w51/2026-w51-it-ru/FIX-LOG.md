# FIX-LOG — 2026-w51-it-ru (Italian target, Russian explanations)

Source core: `production/2026-w51/core-it/` (FINAL).
Fan-out: `scratch-fanout-it-ru-dec08/apply_fanout.py` (asserted replacements;
W50 it-ru + W51 it-es precedents).

## Build 1 (2026-12-08 ~07:57–08:04 UTC)

- `run_build.py --steps run` → TOTAL 150, 0 HEAD TOO WIDE, types/levels/pages
  match core. Two defects:
  1. **P7 MANZONI NOSPACE** — B1 flow ended y=1151.19 (core 1121.47): the
     Russian B1 bridge wrapped to 4 lines (core Italian: 3). Slot needs
     dy0 ≤ 1140. Fix: shorten the bridge to
     `Примечание — после «è bello che», «spero che», «penso che» —
     congiuntivo presente: sia, porti, vinca.` (3 lines, same as core;
     the Italian grammar term `congiuntivo presente` is kept per the
     grammar-term convention used in the P7 ex notes).
  2. **P8-keys FLOW OVERFLOW** — ended col 3/3 y=2580 (bottom 2552), 28 px
     over, despite the ported W50 lh clamp (1.14 → 1.08). Root cause
     (measured, not guessed): `Flow.para(split=False)` measures height as
     `lines × size × lh` but renders `size + lines × size × lh` — a +13 px
     per-entry undercount in `_fit` (150 entries ≈ +1950 px). W50's notes
     fit inside the clamp; W51's longer Russian notes do not. Fix: keys
     `gap 0.5 → 0` in `content8.py` (saves 75 px; baseline-to-baseline
     between entries goes 27.5 → 27.0 px, visually unchanged; line
     spacing stays at the W50 1.08 clamp). No note text was shortened.

## Build 2 (2026-12-08 ~08:10–08:17 UTC, final)

- `run_build.py --steps run` → TOTAL 150, **0 FLOW OVERFLOW, 0 HEAD TOO
  WIDE, 0 NOSPACE**. P7 B1 flow ends y=1121.47, Manzoni slot y0=1137.47
  (image placed). P8-keys ends col 3/3 y=2536 (bottom 2552, 16 px spare).
  P8 exercises flow ends y=950; lettera image at y=960.
- SVGs copied from `build2/build-copy/svg/` into the edition `svg/`
  (hashes in WEEKLY-KIT.md §5).

## Decisions (translation)

- `etvous` uniformly `Напишите…` in all 4 boxes (formal -te, per the
  coordinator's latest specified form for P5 in W50; W50 used informal
  `Напиши` on P1/P3/P4 and `Напишите` on P5).
- P8 `Scrittura` check changed to `== "Письмо"` (as in W51 it-es), so
  key 150 prints the ✓ form; p8 compare CLEAN, keydiff=[].
- Grammar-formula notes stay Italian (`è probabile che + congiuntivo: …`,
  `se + congiuntivo → condizionale…`, `Soggetto + verbo…`, arithmetic
  `36 − 33 = 3`, `33 + 33 = 66`); 38/150 notes identical to core, 112
  translated to Russian.
- `svglib.py`: ported W50 it-ru verbatim (`_D5_READER = "ru"`, `_run_w`
  unkerned advances); byte-identical to W50 it-ru `svglib.py`.
- `bslib4.py`: ported W50 it-ru verbatim (P8-keys lh clamp 1.08,
  `match_set` instr wrapping); differs from W50 only in the VOL.8 footer.

## Gates (final build 2)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE (`build2.log`)
- `head_check.py`: PASS, 0 defects
- `checks.py`: PASS (via `run_build.py`)
- Freeze baseline: 8/8 SVGs byte-identical; core integrity confirmed
- Freeze diff: added CJK 36 (all U+3000 furniture separators), added
  Latin 199 — adjudicated: removed strings are all Italian explanation
  layer (labels, instrs, Nota bridges, quiz lines, footers, IN BREVE
  summaries); added Latin fragments are re-wrap splits of kept-Italian
  text + Latin words inside Russian sentences; blob reconstruction with
  the apply table: 0.92–0.98 similarity, all residuals are reconstruction
  artifacts (blanket `Pagina` rule vs kept `(Pagina N)`; gloss-prefix
  code change; REPALL note strings that also occur as article text —
  verified in source: article instances stay Italian, note instances
  translated). No target text changed.
- Registry three-way check: page/level/key identical to core except
  ex. 150 (parenthetical key translated, never printed as a key);
  types match the rename map; notes translated in 112/150.
- `p8.py` extract: 150/150; compare vs core: CLEAN, keydiff=[]
- Occlusion audit: 0 flags (selftest OK)
- Boxtitle check: 0 DEFECT, 0 OBSERVE, 0 marginal (32 titles, 334 body lines)
- Spill sweep: 0 SPILL (29 boxes, 133 candidates, 133 OBSERVE)
- Text layers: print == web (plain + layout), slim == fat (plain + layout),
  all byte-identical (see render section below)

## Render (2026-12-08 08:51:52–08:55:45 UTC)

- Render lock claimed 08:51:52Z after ~23 min queued (5 prior holders:
  zh-tw-ja cascade, zh-tw-nl cascade, es-it, zh-tw-ko cascade, es-de,
  it-zh-cn); memory available at claim 1303 MB. Released 08:55:45Z.
- `render.py` rc=0. Fat print PDF 11,150,542 B → jpeg_passthrough slim
  504,506 B (4.5%). Web PDF 1,107,557 B. Cards 8/8 rendered.
- Text layers: print == web (plain + layout), slim == fat (plain +
  layout), all byte-identical (`cmp`).
- Edition SVG SHAs re-verified after render: unchanged, identical to
  build-2 copies (§5 of WEEKLY-KIT.md).
- **P8 last key baseline MEASURED:** PDF span origin 1905.69 pt =
  2540.92 SVG units, inside the 2560 guide (margin 14.31 pt / 19.08
  units). Last key: 73. tesoretti. SVG text-y agrees: 2540.90.
  (Flow-cursor value 2536 NOT used.)
- SHAs: print
  `f9c7b9c54b2efe52c986259e3270d5bc9dde2051dae32762abb5a6dafaf50373`
  (504,506 B); web
  `8ca4429eb883a7829c8b695789718011f283ae0a851e9802d4b9964869583ef2`
  (1,107,557 B); text
  `7c994a7bb4c85be6096b95a156a3ce42d42bea5eaf9c6cf878a8fef32bf5a7ea`
  (57,745 B); ABSTRACT
  `1f4d2255759c76ebf8fef7118ffc54f1d214d2e4f7ccc90f54553e73910cfd7d`
  (407 B).

## Proofread round 1 (self, 2026-12-08)

- Read all visible text on all 8 pages from the build-2 SVGs
  (`scratch-fanout-it-ru-dec08/page{1..8}.txt`); checked Italian
  spelling/accents, Russian explanations, answers, numbering,
  dates/weekdays (all `date -d` verified, Europe/Rome: 3 Dec Thu,
  5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 11 Dec Fri, 16 Dec Wed, 25 Dec Fri,
  7 Jan 2027 Thu), facts (36−33=3, 33+33=66, Lazio 36 pts, 6.558
  emendamenti, 144.028 presenze).
- **0 issues found.** No source changes from proofread.
- Cards (`cards/*.png`) visually inspected after render, all 8 pages
  viewed: P1 kicker (34 pt Russian, fits with margin), P2 match_set
  instr wrap (2 lines, no overlap), P3–P6 clean, P7 Manzoni portrait
  placed cleanly below ex. 108 with caption (the build-1 NOSPACE fix
  verified on the real card), P8 keys bottom (last baseline 2540.92
  SVG units, clear gap to footer; key 150 ✓ visible). **0 visual
  defects.**
