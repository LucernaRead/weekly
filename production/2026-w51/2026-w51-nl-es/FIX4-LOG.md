# FIX4-LOG — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Parent-ordered Q48/Q124 fix. Genuine error against the core-nl source:
the Dutch article (P4) says Feyenoord "verloor … met 1–0 bij …
Willem II" — lost 1–0 AT Willem II, home-first score (Willem II 1,
Feyenoord 0). Q48 and Q124 both had key A with a 0–1 note. Fix in-map,
edition dir only; the core was not touched. Precedent: nl-zh-tw FIX3
did exactly this (key B, note 1–0) and passed R3 FINAL. The R4 FINAL
build (FIX3 output) was the starting point; all four R4-FINAL SHAs
were verified on disk before any work began (see §0).

## Defect

- Q48 (`content34.py:161`, P4 exercise + P8 answer 48): key `"A"`,
  note `"El Feyenoord perdió 0–1 fuera contra el Willem II"`.
- Q124 (`content8.py:39`, P8 answer 124): key `"A"`, same 0–1 note.
- Both contradict the P4 article (`content34.py:121`: "Feyenoord
  verloor verrassend met 1–0 bij hekkensluiter Willem II").

## Exact change (edition dir only)

`content34.py:161` and `content8.py:39`, one line each:

- before: `"A", "El Feyenoord perdió 0–1 fuera contra el Willem II"`
- after: `"B", "El Feyenoord perdió 1–0 fuera contra el Willem II"`

Only the key letter and the score digits flipped; wording and the
en-dash style are unchanged. The option stems
("Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1")
are unchanged — they already list 1–0 as option B.

Explicitly untouched, per the brief:
- Q47 stays B ("El PSV ganó 2–1 fuera contra el AZ").
- Q62 untouched (`content34.py:195-196`, "Falso: el Feyenoord perdió
  0–1, no ganó" — subject-first reading, not wrong; the stem
  "Feyenoord won met 1–0 van Willem II" is false either way, so
  "Niet waar" stands).
- Marquês: verified 0 occurrences in text.md, content34.py,
  content8.py, all 8 SVGs and both PDF text layers; "José Marques"
  1× in each of text.md, content34.py:126, the P4 SVG and both PDF
  text layers. No Marquês fix needed in this round.
- Core-nl untouched: no core file was edited; registry dumps for the
  core were run on a scratch copy (`dump-core/`, deleted after use),
  so no core file was even re-saved.

Rebuilt from the fixed source: `run.py` (SVGs) →
`export_text_fanout.py` (`.text.md` re-export from the new SVGs; the
exporter was reimplemented in scratch and verified byte-identical
against the pre-fix text.md before the fix was applied) →
`render.py` (cards + print PDF, under the shared render lock) →
`tools/webpdf.py` (web PDF) → `tools/flate_to_jpeg.py` q80 (web PDF
slim, see §Web PDF slim).

## 0. SHA verification before the fix (all 4 match the R4-FINAL build)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-nl-es.text.md` | `5c0958d20d3c5c4b11417b7e36327b36db3e11880c5a1c4b193180193cbbcdc7` | 56,131 B |
| `Lucerna-VOL8.pdf` (print) | `b6d998e15dc4b0d16f500efc745ef52c28969ee9a15fc331b418e7f84dd413e3` | 20,274,256 B |
| `Lucerna-VOL8.web.pdf` | `c2950e94f5925cb3144f726f9ce6efbc4e63353150ffb3c861a4e3ecb174b809` | 434,246 B |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B |

Pre-fix state matched the brief exactly: Q48/Q124 keys A + 0–1
notes (content + text.md lines 3923/4085); Q47 B; Q62 note 0–1;
Marquês 0× / Marques 1×. Latest proofread report on disk:
`proofread-round4-independent.md` (FINAL — 0 issues).

## Build results

- `run.py`: TOTAL 150 (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38), model words 98, **zero overflow
  warnings**.
- SVG SHAs vs FIX3 post-run: P1–P7 byte-identical; only
  `p8-toets.svg` changed (`5d94340e…` → `825d4e2c…`). P4 SVG is
  byte-identical (`037399e5…`) — correct: the P4 exercise renders
  only the stem, and the answer note lives on P8. Text-node diff of
  P8: exactly 2 changed nodes (48 and 124, A→B and 0–1→1–0); P4: 0
  changed nodes.
- `.text.md` re-export: 56,131 B (same size — the fix swaps equal
  lengths); diff vs pre-fix is exactly two lines (3923: Q48,
  4085: Q124).
- Render: lock claimed after 23 attempts (~2 min queue; another
  agent held it first and released cleanly), RENDER-CHAIN-OK
  2026-12-09T06:28:01Z, lock released by deleting ONLY `owner.txt`
  (lock directory left in place). `webpdf.py` reports 110 distinct
  chars, 54,388 text bytes.
- Print PDF: 8 pages, 1462.5 × 2025 pts, 20,274,266 B (was
  20,274,256).

## Verification of the fix (after the re-render)

- `"perdió 1–0"` ×2 and `"perdió 0–1"` ×1 (Q62 only) in: text.md,
  the P8 SVG, and both PDF text layers. Q48/Q124 answer lines read
  `48. B — El Feyenoord perdió 1–0 fuera contra el Willem II` and
  `124. B — El Feyenoord perdió 1–0 fuera contra el Willem II`.
- 2× crops of the new P8 card around the Q48 and Q124 answer lines
  (`crop-p8-q48-2x.png`, `crop-p8-q124-2x.png` in scratch) show both
  lines clean, with correct neighbours (47 B, 49 B, 123 B, 125 B),
  no overlap, no truncation.

## Web PDF slim (part of this round)

The fresh web PDF from `webpdf.py` was unslimmed (1,560,837 B, 8/8
FlateDecode — the FIX3 slim does not survive a re-render). Slimmed
with `tools/flate_to_jpeg.py --quality 80`: **8/8 images swapped**
to DCTDecode (0 already-JPEG, 0 skipped), 1,560,837 → **434,256 B**
(27.8% of input). The slimmed file was installed as
`Lucerna-VOL8.web.pdf` (preslim copy kept in scratch as
`Lucerna-VOL8.web.preslim.pdf`). Slimmed web PDF text layer is
**byte-identical to the print text layer** (plain 54,388 bytes;
`pdftotext -raw` 53,300 bytes each). Render diff preslim vs slim
(100 dpi, mean abs diff): worst page 0.000337 (P7) ≤ 0.0005 gate —
**PASS**. Final web PDF: 8 pages, 1462.5 × 2025 pts, 8/8 DCTDecode.

## Gate results (all re-run after the fix, from scratch)

- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (core
  reproduction); shipped core SVGs unchanged by the run (hashes
  match the R3 baseline values).
- `tools/freeze.py diff` + adjudication: **ADJUDICATION PASS** —
  (a) edition non-U+3000 CJK = {}, added = 16 × U+3000 only (2/page);
  (b) per-page digit-run diffs all map-owned; (c) the two F7
  note-repetition drops confirmed (`hebben meegezongen` core 2 →
  edition 1; `identificatieplicht` core 5 → edition 4). Numbers
  identical to FIX3 (p4 +40/−65, total added Latin 448).
- `tools/p8.py extract`: noted set **150/150**. `p8.py compare` vs
  core: **CLEAN**, missing=[], extra_count=0,
  **keydiff=[48, 124, 137, 138]** — the deliberate [48, 124] plus
  inherited [137, 138].
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes
  fired, clean controls silent); real run **0 flags**.
- `tools/boxtitle_check.py`: 21 titles, 238 body lines, **0 DEFECT,
  1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` over=+40.5px,
  identical to core (inherited, unchanged).
- `tools/spill_sweep.py`: 26 boxes, 75 candidates, **1 SPILL,
  74 OBSERVE** — the SPILL is the known inherited core item (P2
  `WIST JE DAT?`, line `lijnnummers IC, ICD en S.` +7.77px below the
  box bottom; identical in FIX3). Exit code 1 is that tool's SPILL
  signal, not a new defect.
- `pdftotext` print vs installed web: **byte-identical** (plain
  54,388 bytes; `-raw` 53,300 bytes).
- `style_check.py` (print PDF + svg dir): rc=0. P8 min font
  **10.12pt ≥ 9.75pt** (P1–P7 min 11.62pt); paper `#fbfaf6` present;
  VOL.4/VOL.5 counts 0; **CJK chars in visible text: 0**; badges 144
  (A2 44 / B1 71 / B2 29), **no mismatches**, badge non-ASCII hits
  none. Fills outside the palette are chart/photo colours only.
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** — all pages clean
  (min distances ≥ 35.3 pt).
- D2 eaten-space scan (own `d2_scan.py`): **0 leading-space word
  runs** (2078 runs scanned) — PASS. 14 trailing-space word runs,
  all structural (word-order fragments with `/` separators,
  sentence fragments whose continuation is absolutely positioned,
  the `150. ` key run); no true defect. Pure-whitespace spacer runs
  (e.g. P8 Q150 ` ` between `✓` and the note) are not word runs.
- Full 150-key token-aware key-in-article check (fresh registry dumps
  + fresh p8 extract + fresh `.text.md`, `keycheck_fix4.py`):
  **76 ok + 60 letter-key + 11 MISSING (same adjudicated 11 as R3)
  + 2 translation-redirected + 1 writing-note = 150**; stem_only 0;
  printed-vs-registry **149/150** (mismatch only Q150, the expected
  printed note); registry-vs-core diffs exactly {48, 124, 137, 138,
  150}.
- `checks.py` (edition self-checks): **PASS** — kicker, masthead,
  footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 10 golden
  Spanish sentences verbatim, forbidden-label scan OK, TO-FILL
  edition 0, core 0.
- Three-way check: **THREE_WAY PASS** — (a) registry vs core 145/150,
  diffs exactly {48, 124, 137, 138, 150}; (b) printed keys 150/150,
  mismatch only at 150 (Q150 note, expected); (c) key-in-article
  43/44, missing only Q59 `scoorde` — CORE_DESIGN. (Note: the
  three-way script's EXPECT_A was updated from {137, 138, 150} to
  {48, 124, 137, 138, 150} for this fix, and its print-text input
  was the `-raw` extraction, as in FIX3.)
- `verify_map.py`: 8 literal pairs differ from core+map expectation —
  the fix itself (2× key `B` vs `A`, 2× note `1–0` vs `0–1`) + the 4
  pre-existing documented pairs (Marques/Marquês, 2 F7 exceptions,
  FIX2 Q105 spaced colon). The 4 non-fix pairs are proven
  pre-existing by re-running against a prefix-copy with only the
  FIX4 change reverted (`verify-map-prefix.log` shows exactly those
  4 pairs).
- Full non-ASCII scan of all 8 SVGs (`nonascii_scan.py`): visible
  U+FF1A = **0**; CJK/fullwidth (excluding U+3000) = **0**; U+3000
  separator = 125 total (unchanged). Raw-file-only chars are the 3
  ideographs `三色蛾` in the P1 moth's non-rendered `<title>`,
  inherited byte-identical from the core.
- All 8 cards viewed: P1–P8 clean, no overflow/overlap. P4 shows
  the article "verloor verrassend met 1–0 bij hekkensluiter
  Willem II", "José Marques", the Q48 stem (options A. 0–1 ·
  B. 1–0 · C. 1–1) and the untouched Q62 stem. P8 shows the fixed
  answers 48/124 (B, 1–0), Q47 (B), Q62 (Niet waar, 0–1 note
  untouched).

## Inherited adjudications — untouched

P2 SPILL, P4 boxtitle OBSERVE, keydiff=[137,138], Q105 spaced colon,
Q59 `scoorde` CORE_DESIGN, the 11 adjudicated MISSING keys, Q150
printed-note mismatch: all re-verified present-and-unchanged, none
"fixed".

## Final files (SHA-256, byte sizes)

| File | SHA-256 | Size | vs R4-FINAL (FIX3) |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `1c3f38ae98083c341bf3804048d8bb26e7df2908e915bb5d68feb62c18f83af1` | 56,131 B | changed (Q48/Q124 lines only) |
| `Lucerna-VOL8.pdf` (print) | `52ec9e0cc236e20b15b0543d12d422c1a21704552dddb85080f34c7e8c41ed39` | 20,274,266 B | changed (P8 answers only) |
| `Lucerna-VOL8.web.pdf` | `6515f8d1126e9309fbe0f56d9ad32c51daab1c1dc35d29a76f023ca091d8813e` | 434,256 B | changed (P8 answers + q80 slim) |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | unchanged |

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-es-q48-dec08/`
(build-fix4.log, render.log, render_driver_fix4.sh, export-fix4.log,
export_text_fanout.py, sha-before.txt, sha-after-render.txt,
sha-after.txt, text-before-fix4.md, text-repro.md/.diff,
content34-before-fix4.py, content8-before-fix4.py,
p4-before-fix4.svg, p8-before-fix4.svg, svg-diff-fix4.log,
freeze-baseline.log, freeze-diff.log/.json, adjudicate-fix4.log,
p8-extract/compare (.log/.json), occlusion(-selftest).log,
occlusion.json, boxtitle.log, spill.log, nonascii-fix4.log,
dump-reg-es/core.log, reg-es-fix4.json, reg-core-fix4.json,
keycheck-fix4.log, checks-fix4.log, threeway-fix4.log,
verify-map-fix4.log, verify-map-prefix.log, style-fix4.log,
edge-fix4.log, d2-fix4.log, print-raw.txt, print-raw2.txt,
web-raw-preslim.txt, web-raw-slim.txt, web-raw2-slim.txt,
print-final.txt, web-final.txt, print-final-raw.txt,
web-final-raw.txt, slim.log, render-diff-fix4.log,
Lucerna-VOL8.web.preslim.pdf, Lucerna-VOL8.web.slim.pdf,
crop-p8-q48-2x.png, crop-p8-q124-2x.png, crop-p8-q62-2x.png,
dump_reg.py, keycheck_fix4.py, nonascii_scan.py, checks.py,
three_way_check.py, verify_map.py, verify_map_prefix.py,
adjudicate_fix4.py, d2_scan.py, render_diff.py, map.json,
prefix-copy/)
