# FIX2-LOG — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Round-2 fix for the single R2 issue
(`proofread-round2-independent.md` §6 Issue 1). In-map fix, edition dir
only; the core was not touched.

## Defect

One leftover Chinese punctuation mark in the P8 Q105 answer note: a
fullwidth colon U+FF1A, rendered in `Noto Serif CJK SC` with visibly
wider spacing than the ASCII colons in the neighbouring notes
(Q104/Q106/Q107). Location: `svg/p8-toets.svg`, text node
`x=1142.7 y=2222.46`: `105. zullen — wij + zullen ： zullen horen`.
Also present in the print and web PDFs' text layers and visible on the
P8 card. Source: the Q105 registry note itself (`content7.py:37`:
`b.ex("B1", "Completar frases", "zullen", "wij + zullen：zullen horen",
…)`; identical in the core registry), so the translation map never
covered it — the core has 44 fullwidth colons, the map translated 43.
The freeze CJK gate missed it because its regex covers only
`[\u4e00-\u9fff\u3000]` and fullwidth punctuation (U+FF00–U+FFEF) is
outside that range.

## Exact change (edition dir only)

`content7.py:37`, one character:

- before: `"wij + zullen：zullen horen"` (U+FF1A)
- after: `"wij + zullen: zullen horen"` (U+003A ASCII, Newsreader)

No other file was edited by hand. The core is untouched: core
`content7.py` still contains 12 fullwidth colons (verified after the
fix), and the core registry note is unchanged. `map.json` was NOT
updated (out of scope: exactly one fix, edition dir only).

Rebuilt from the fixed source: `run.py` (SVGs) → `render.py` (cards +
print PDF, under the shared render lock) → `tools/webpdf.py` (web PDF)
→ `export_text_fanout.py` (`.text.md` re-export from the new SVGs).

## Build results

- `run.py`: TOTAL 150 (A2 47 / B1 71 / B2 32), model words 98,
  **zero overflow warnings**. All flows identical to build 5
  (P8-ex 940 photo placed, P8-keys 2460).
- SVG SHAs vs build 5: P1–P7 byte-identical; only `p8-toets.svg`
  changed (`d7e083f7…` → `5d94340e…`). The Q105 note is now a single
  Newsreader 13.5px node at the same position:
  `105. zullen — wij + zullen: zullen horen` (x=989.0, y=2222.46).
  No reflow (absolutely positioned nodes).
- Fresh registry dump (`reg-es-fix2.json`) vs build-5 dump: 150 entries,
  exactly 1 differing entry — Q105's note, fullwidth → ASCII colon.
  Key `zullen` unchanged.
- `.text.md` re-export: 56,132 B (was 56,137); diff vs build 5 is
  exactly the Q105 note — the old 3-line split (`105. zullen — wij +
  zullen` / `：` / `zullen horen`) is now one line
  (`105. zullen — wij + zullen: zullen horen`). 4,176 lines (was 4,180).
- Render: lock claimed after 209 attempts (~18 min queue),
  RENDER-CHAIN-OK 2026-12-09T01:43:09Z, lock released cleanly.
  `webpdf.py` now reports 110 distinct chars (was 111 — the fullwidth
  colon no longer needs its own font-subset char).

## Full non-ASCII scan of all 8 SVGs (own script, `nonascii_scan.py`)

Scanned the concatenated `<text>`-element content (visible text) of
every page, flagging ANY char in the CJK/fullwidth/kana ranges
(U+2E80–U+31EF, U+3400–U+4DBF, U+4E00–U+9FFF, U+F900–U+FAFF,
U+FF00–U+FFEF, U+3040–U+30FF, U+20000–U+2A6DF), plus a raw-file scan to
catch non-text elements. Full inventory in `nonascii-fix2.log`.

- Visible text, per page: U+FF1A = **0 on all 8 pages**;
  CJK/fullwidth (excluding U+3000) = **0 on all 8 pages**;
  U+3000 ideographic-space separator = 125 total (19/18/14/14/15/15/14/16
  per page — the documented separator, unchanged from R2).
- All other visible non-ASCII chars are legitimate Dutch/Spanish
  diacritics and Latin punctuation (á é í ó ú ñ ü ë ä ö ê ï « » · — –
  … → − ✓ ª ¡ ¿ ě), inventoried with counts in the log.
- Raw-file-only chars (not in any `<text>` element): 3 CJK ideographs
  `三色蛾` ×1 each, in the P1 masthead moth's `<title>Lucerna 三色蛾
  </title>` — non-rendered SVG metadata, inherited byte-identical from
  the core (core-nl `p1-voorpagina.svg` has the same occurrence). Not
  visible text, not a defect, out of scope for this in-map fix.
- Raw-file U+FF1A total: **0**.

## Gate results (all re-run after the fix)

- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (core
  reproduction); shipped core SVGs unchanged by the run.
- `tools/freeze.py diff` + adjudication: **ADJUDICATION PASS** —
  (a) edition non-U+3000 CJK = {}, added = 16 × U+3000 only (2/page);
  (b) 8 digit runs differ, each owned by a map-old/map-new literal
  (same as R2); (c) pure-content literals 396, exactly the same 2
  explained mismatches as R2 (`hebben meegezongen`, `identificatieplicht`
  — F7 note shortenings). Note: p8 added strings +194/−799 (was
  +193/−796) and added Latin 185 (was 184) — the +1 is the Q105 note
  merging from 3 nodes into 1.
- `tools/p8.py extract`: noted set **150/150**. `p8.py compare` vs
  core: **CLEAN**, missing=[], extra_count=0, **keydiff=[137, 138]**
  only (unchanged).
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes
  fired, clean controls silent); real run **0 flags**.
- `tools/boxtitle_check.py`: 21 titles, 238 body lines, **0 DEFECT,
  1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` over=+40.5px,
  identical to core (inherited, unchanged).
- `tools/spill_sweep.py`: 26 boxes, 75 candidates, **1 SPILL,
  74 OBSERVE** — the SPILL is the known inherited core item (P2
  `WIST JE DAT?`, line `lijnnummers IC, ICD en S.` +7.77px below the
  box bottom; identical in core). Exit code 1 is that tool's SPILL
  signal, not a new defect.
- `pdftotext -raw` print vs web: **byte-identical, 53,301 bytes each**
  (was 53,302 — the 1-byte delta is the fix). Diff vs build-5 text
  layers: exactly one line changed in each PDF (line 1455, the Q105
  note). U+FF1A count in both PDFs' text layers: **0**.
- Print PDF: 8 pages, 1462.5 × 2025 pts. Web PDF: 8 pages, same size.
- Full 150-key token-aware key-in-article check (fresh registry dump
  + fresh p8 extract + fresh `.text.md`, `keycheck_fix2.py`):
  **76 ok + 60 letter-key + 11 MISSING (same adjudicated 11 as R2) +
  2 translation-redirected + 1 writing-note = 150**; stem_only 0;
  printed-vs-registry **149/150** (mismatch only Q150, the expected
  printed note). No partial/vacuous count.
- `checks.py` (edition self-checks): **PASS** — kicker, masthead,
  footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 8 golden
  Spanish sentences verbatim (each 1×), forbidden-label scan OK,
  TO-FILL edition 0, core 0.
- Three-way check: **THREE_WAY PASS** — (a) registry vs core 147/150,
  diffs exactly {137, 138, 150}; (b) printed keys 150/150, mismatch
  only at 150 (Q150 note, expected); (c) key-in-article 43/44, missing
  only Q59 `scoorde` — CORE_DESIGN.
- `verify_map.py`: 3 literal pairs differ from core+map expectation —
  2 are the pre-existing documented F7 exceptions (`S + V + tiempo` /
  `S + V + tiempo + objeto`, abbreviated from `Sujeto + verbo + …`;
  FIX-LOG build 2: "the two shared map entries were NOT updated"),
  proven pre-existing by re-running against a copy with only the Q105
  change reverted (that run shows exactly those 2 pairs); the 3rd pair
  is the fix itself (`wij + zullen: zullen horen` vs core
  `wij + zullen：zullen horen`). Note: the build-5 FIX-LOG "Gates"
  section claims verify_map PASS, but the pre-FIX2 multiset already
  fails it on the 2 F7 pairs — that claim is not reproducible; the
  pairs themselves are documented and unchanged by FIX2.
- Visual: 2× crop of the new P8 card around Q105
  (`crop-p8-q105-2x.png` in scratch) shows the colon now narrow like
  its neighbours Q106/Q107 (`en singular: zal stemmen`,
  `en singular: zal beginnen`); single line, no overlap.

## Final files (SHA-256, byte sizes)

| File | SHA-256 | Size | vs build 5 |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `45c21d70a79eb519770c111cb7d71601754e688316aa23d7c1d570f8d1c2a2f7` | 56,132 B | changed (Q105 line only) |
| `Lucerna-VOL8.pdf` (print) | `0043adaca87ae340a1716ce8b7e97144fff48f75c33c2b42c0bb3e1fabbed6d0` | 20,274,306 B | changed (Q105 node only) |
| `Lucerna-VOL8.web.pdf` | `2c410ed212c764c3cb5c44ed65c53a4f45b914143be55d5066d069db793c79c8` | 1,560,877 B | changed (Q105 node only) |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | unchanged |

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-es-r2-dec08/`
(build-fix2.log, render.log, nonascii-fix2.log, freeze-baseline.log,
freeze-diff.log/.json, adjudicate-fix2.log, p8-extract/compare,
occlusion-fix2.log, boxtitle-fix2.log, spill-fix2.log, checks-fix2.log,
threeway-fix2.log, verify-map-fix2.log, keycheck-fix2.log,
reg-es-fix2.json, print-raw.txt, web-raw.txt, crop-p8-q105-2x.png,
sha-before.txt, text-before-fix2.md, nonascii_scan.py, keycheck_fix2.py,
render_driver_fix2.sh, verify_map_prefix.py, prefix-copy/)
