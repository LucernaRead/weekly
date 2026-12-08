# FIX-LOG — 2026-w51-es-it (fan-out build, 2026-12-08)

## Pass 0 — translation map application (build 1)
- Extracted CJK inventory from the unmodified core copy: 255 distinct
  literals, 468 occurrences (`cjk-literals.json` / `.txt` in scratch).
- `translations.py` (252 bare-literal entries + EXTRA context entries)
  → `build_map.py` → `map.json`: 260 entries, 472 replacements.
  One subtlety: the extractor's `[\u4e00-\u9fff]` misses literals whose
  only CJK char is 。 (U+3002) — exactly one, `"entre el 15 y el 20。"`
  (content7.py:74 clinic note), added as EXTRA with count 1.
- `apply_map.py`: verified every count on a scratch copy before writing,
  checked for U+FFFD, compile-checked each file. 260 entries applied,
  0 remaining CJK in code lines (only svglib.py:341 docstring "for 重阳"
  remains, not rendered).
- Build 1: run.py exit 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE,
  MODELO 99 words. But P7 col3 ended 2050.89 (core 1963.89): the LA
  PRÓXIMA SEMANA box sat at y=2569.89, bottom 2665.89, crossing the
  footer hline (2596) and footer text (2624). Root cause: Italian ldcn
  4 wrap lines (core Chinese 2) + corazonada note 4 lines (core 3).

## Pass 1 — fix2.py (P7 col3 geometry)
- corazonada note → "corazonada = presentimento, intuizione: la
  campagna si chiama «Corazonada»." (4 → 2 wrap lines, saves 58 px).
- ldcn → "Nota della redazione: nessuna lettera vera; pubblichiamo un
  esempio. La promessa passa al VOL.9!" (4 → 3 lines, saves 29 px).
- `translations.py` + `map.json` updated to match. Build 2: TOTAL 150,
  0 overflow; P7 col3 ends 1963.89, box y=2482.89 as in the core.
- P8-keys flow cursor 2564 vs bottom 2560 (4 px over): measured last
  printed baseline is SVG y=2551.3 (PDF span origin 1913.5 pt), 44.7 px
  above the footer hline — inside, no fix needed.

## Pass 2 — fix3.py (occlusion audit, build 2: 2 flags)
- [LINEX] P1: word-of-week Italian note wrapped to 2 lines; 2nd line
  (baseline y=1855.8) struck by the row-B hline at y=1844. Shortened
  to 1 line: "décimo = biglietto della lotteria: 20 euro." (the
  400.000 euro value is in the Spanish definition above it).
- [TEXTX] P7: quote 6 gloss wrapped to 2 lines, cell 132 px vs the
  fixed 108 px slot; "(Página 4)" overlapped quote 7. Shortened to
  1 line: "L'ultima giornata prima della pausa di Natale: 19–20
  dicembre."
- `translations.py` + `map.json` updated to match. Build 3: TOTAL 150,
  0 overflow; occlusion re-run: 0 flags; only p1/p7 SVGs changed.

## Pass 3 — fix4 (spill sweep, build 3: 1 SPILL)
- P1 BREVES box: "bajo la lluvia." 10.40 px below the drawn box
  (bottom 2290). Verified the SAME spill exists in the core (core spill
  sweep also 1 SPILL, identical box/line) — inherited, not a fan-out
  regression. Fixed in this edition only (core untouched):
  content12.py:144 box height 416 → 432 (bottom 2306; next text at
  y=2348, 42 px clear). Build 4: TOTAL 150, 0 overflow; spill re-run:
  0 SPILL; only p1 SVG changed.

## Pass 4 — export tooling fixes (no content change)
- `export_text_fanout.py` (adapted from en-it): es content files import
  only `from bslib4 import *`, and bslib4 re-exports svglib names — so
  the stub bslib4 (not the stub svglib) needed `text_w`, `GUT`,
  `CONTENT_BOTTOM`, `LV_COLOR`, `Flow.y`, and no-op `illus_cine` /
  `illus_micro`. Fixed iteratively; export now produces
  `2026-w51-es-it.text.md` (53,334 bytes, 150 exercises).
- `three_way_check.py`: es P8 keys are one entry per Flow line, not
  " · "-joined runs (unlike en-it) — rewrote the (b) parse to group
  <text> elements by baseline and split entries on the "N. " prefix.
  Result: (a) 147/150 (diffs 137, 138, 150 — all explanation-layer),
  (b) printed 150/150, registry vs printed 150/150, (c) key-in-article
  150 checked, 0 missing.

## No other changes
- No git operations; no commits/pushes; no other edition/week/core
  touched (core-es/svg was re-rendered 08:03–08:05 UTC by a concurrent
  process — deterministic reproduction, Chinese content intact, freeze
  8/8 proves byte-identity; not by this builder).
- No Discord.
