# FIX3-LOG — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Parent-ordered Marquês sweep (SWEEP AND FIX decision). In-map fix,
edition dir only; the core was not touched. The R3 FINAL build was the
starting point; all four R3-FINAL SHAs were verified on disk before
any work began (see §0).

## Defect

One misspelled surname in the P4 darts paragraph: `José Marquês`
(circumflex on the e). The player is José Marques — parent-verified
independently against Sportradar, the official draw coverage
(eventmasters), livescore, Wikipedia's 2027 PDC draw table, freetips,
bazeonline and dartsreport, all "Van Gerwen vs José Marques, Fri 18
Dec evening". The core-nl text is a genuine misspelling of a real
person's surname. Location: `content34.py:126`, P4 darts paragraph:
"Michael van Gerwen tegen José Marquês (vrijdag 18 december,
avondsessie)". Carried in this edition in text.md (1×), content34.py
(1×) and the P4 SVG (1×); the core carries it too (content34.py 1×,
core text.md 1×) and is untouched.

## Exact change (edition dir only)

`content34.py:126`, one word:

- before: `José Marquês`
- after: `José Marques`

No other file was edited by hand. `map.json` was NOT updated (out of
scope: exactly one fix, edition dir only). The core is untouched: core
`content34.py` and core text.md still contain `Marquês` (verified
after the fix).

Rebuilt from the fixed source: `run.py` (SVGs) → `export_text_fanout.py`
(`.text.md` re-export from the new SVGs) → `render.py` (cards + print
PDF, under the shared render lock) → `tools/webpdf.py` (web PDF) →
`tools/flate_to_jpeg.py` q80 (web PDF slim, see §Web PDF slim).

## 0. SHA verification before the fix (all 4 match the R3-FINAL build)

| File | SHA-256 | Size |
|---|---|---|
| `2026-w51-nl-es.text.md` | `45c21d70a79eb519770c111cb7d71601754e688316aa23d7c1d570f8d1c2a2f7` | 56,132 B |
| `Lucerna-VOL8.pdf` (print) | `0043adaca87ae340a1716ce8b7e97144fff48f75c33c2b42c0bb3e1fabbed6d0` | 20,274,306 B |
| `Lucerna-VOL8.web.pdf` | `2c410ed212c764c3cb5c44ed65c53a4f45b914143be55d5066d069db793c79c8` | 1,560,877 B |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B |

## Build results

- `run.py`: TOTAL 150 (A2 47 / B1 71 / B2 32; per page
  10/18/18/18/18/18/12/38), model words 98, **zero overflow
  warnings**.
- SVG SHAs vs R3-FINAL: P1–P3, P5–P8 byte-identical; only
  `p4-sport.svg` changed (`8cc7dac8…` → `037399e5…`). No reflow
  (absolutely positioned nodes; the fixed line keeps its break).
- `.text.md` re-export: 56,131 B (was 56,132 — the 1-byte delta is
  ê→e); diff vs R3-FINAL is exactly one line (line 1615:
  `tegen José Marquês (vrijdag 18` → `tegen José Marques (vrijdag 18`).
  4,176 lines, unchanged.
- Render: lock claimed after 39 attempts (~3 min queue; the lock was
  held by the nl-zh-tw fanout agent, which finished and released
  cleanly first), RENDER-CHAIN-OK 2026-12-09T02:45:21Z, lock released
  by deleting ONLY `owner.txt` (lock directory left in place, verified
  empty afterwards). `webpdf.py` reports 110 distinct chars.
- Print PDF: 8 pages, 1462.5 × 2025 pts, 20,274,256 B (was 20,274,306).

## Verification of the fix (after the re-render)

`Marquês` count is **0** in: `text.md`, `content34.py`, all 8 SVGs,
and both PDF text layers (print and web). `José Marques` appears
exactly 1× in each of text.md, the P4 SVG, the print text layer and
the web text layer. Diff of the print text layer vs the R3 text layer:
exactly one line changed (line 588, the Marques line).

## Web PDF slim (part of this round)

The R3-FINAL web PDF was unslimmed (1,560,877 B, all-FlateDecode).
After the re-render the fresh web PDF (1,560,827 B) was slimmed with
`tools/flate_to_jpeg.py --quality 80`: **8/8 images swapped** to
DCTDecode (0 already-JPEG, 0 skipped), 1,560,827 → **434,246 B**
(27.8% of input). The slimmed file was installed as
`Lucerna-VOL8.web.pdf` (preslim copy kept in scratch as
`Lucerna-VOL8.web.preslim.pdf`). Slimmed web PDF text layer is
**byte-identical to the print text layer** (53,300 bytes each);
`pdftotext -raw` print vs web (preslim) also byte-identical
(53,300 bytes each, was 53,301 — the 1-byte delta is the fix).
Web PDF: 8 pages, 1462.5 × 2025 pts.

## Gate results (all re-run after the fix, from scratch)

- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (core
  reproduction); shipped core SVGs unchanged by the run (hashes match
  the R3 baseline values).
- `tools/freeze.py diff` + adjudication: **ADJUDICATION PASS** —
  (a) edition non-U+3000 CJK = {}, added = 16 × U+3000 only (2/page);
  (b) 8 digit runs differ, each owned by a map old/new literal (same
  as R3); (c) the two F7 note-repetition drops confirmed
  (`hebben meegezongen` core 2 → edition 1;
  `identificatieplicht` core 5 → edition 4). Note: p4 added strings
  +40/−65 (was +39/−64) and total added Latin 448 (was 447) — the +1
  is the fix itself.
- `tools/p8.py extract`: noted set **150/150**. `p8.py compare` vs
  core: **CLEAN**, missing=[], extra_count=0, **keydiff=[137, 138]**
  only (unchanged, inherited adjudication stands).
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
- `pdftotext -raw` print vs web: **byte-identical, 53,300 bytes each**.
- `style_check.py` (print PDF + svg dir): rc=0. P8 min font
  **10.12pt ≥ 9.75pt** (P1–P7 min 11.62pt); paper `#fbfaf6` present;
  VOL.4/VOL.5 counts 0; **CJK chars in visible text: 0**; badges 144
  (A2 44 / B1 71 / B2 29), **no mismatches**, badge non-ASCII hits
  none. Fills outside the palette are chart/photo colours only.
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** — all pages clean
  (min distances ≥ 53.6 pt).
- Full 150-key token-aware key-in-article check (fresh registry dumps
  + fresh p8 extract + fresh `.text.md`, `keycheck_fix3.py`):
  **76 ok + 60 letter-key + 11 MISSING (same adjudicated 11 as R3) +
  2 translation-redirected + 1 writing-note = 150**; stem_only 0;
  printed-vs-registry **149/150** (mismatch only Q150, the expected
  printed note); registry-vs-core diffs exactly {137, 138, 150}.
- `checks.py` (edition self-checks): **PASS** — kicker, masthead,
  footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 10 golden
  Spanish sentences verbatim, forbidden-label scan OK, TO-FILL
  edition 0, core 0.
- Three-way check: **THREE_WAY PASS** — (a) registry vs core 147/150,
  diffs exactly {137, 138, 150}; (b) printed keys 150/150, mismatch
  only at 150 (Q150 note, expected); (c) key-in-article 43/44, missing
  only Q59 `scoorde` — CORE_DESIGN.
- `verify_map.py`: 4 literal pairs differ from core+map expectation —
  the fix itself (`José Marques` vs `José Marquês`) + the 2
  pre-existing documented F7 exceptions (`S + V + tiempo` /
  `S + V + tiempo + objeto`) + the FIX2 Q105 pair (`wij + zullen:
  zullen horen` vs fullwidth colon). The 3 non-fix pairs are proven
  pre-existing by re-running against a prefix-copy with only the
  Marques change reverted (`verify-map-prefix.log` shows exactly
  those 3 pairs).
- Full non-ASCII scan of all 8 SVGs (`nonascii_scan.py`): visible
  U+FF1A = **0**; CJK/fullwidth (excluding U+3000) = **0**; U+3000
  separator = 125 total (unchanged). Raw-file-only chars are the 3
  ideographs `三色蛾` in the P1 moth's non-rendered `<title>`,
  inherited byte-identical from the core.
- D2 visual: 2× crop of the new P4 card around the darts paragraph
  (`crop-p4-marques-2x.png` in scratch) shows `tegen José Marques
  (vrijdag 18 december, avondsessie).` clean, no overlap, line breaks
  unchanged. The P4 boxtitle OBSERVE is visually unchanged (title
  reaches the box's right edge, stays inside).

## Inherited adjudications — untouched

P2 SPILL, P4 boxtitle OBSERVE, keydiff=[137,138], Q105 spaced colon:
all re-verified present-and-unchanged, none "fixed".

## Note

`dump_reg.py` was run with the core dir as its working directory to
produce the fresh core registry dump; it re-saved the core SVGs in
place. The re-saved core SVGs are **byte-identical** to the shipped
ones (hashes match the R3 freeze-baseline values: p1 `27735b43…`,
p2 `26584c5c…`, p3 `02d6929e…`, p4 `4366f750…`, p5 `c52310e9…`,
p6 `7c73db94…`, p7 `5e38be21…`, p8 `bf19aa8e…`); only their mtimes
changed. No core content was altered.

## Final files (SHA-256, byte sizes)

| File | SHA-256 | Size | vs R3-FINAL |
|---|---|---|---|
| `2026-w51-nl-es.text.md` | `5c0958d20d3c5c4b11417b7e36327b36db3e11880c5a1c4b193180193cbbcdc7` | 56,131 B | changed (Marques line only) |
| `Lucerna-VOL8.pdf` (print) | `b6d998e15dc4b0d16f500efc745ef52c28969ee9a15fc331b418e7f84dd413e3` | 20,274,256 B | changed (Marques node only) |
| `Lucerna-VOL8.web.pdf` | `c2950e94f5925cb3144f726f9ce6efbc4e63353150ffb3c861a4e3ecb174b809` | 434,246 B | changed (Marques node + q80 slim) |
| `ABSTRACT.txt` | `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` | 228 B | unchanged |

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-es-marques-dec08/`
(build-fix3.log, render.log, render_driver_fix3.sh, export-fix3.log,
sha-before.txt, sha-after-run.txt, sha-after-dump.txt,
text-before-fix3.md, p4-before-fix3.svg, freeze-baseline.log,
freeze-diff.log/.json, adjudicate-fix3.log, p8-extract/compare
(.log/.json), occlusion(-selftest).log, occlusion.json,
boxtitle.log, spill.log, nonascii-fix3.log, dump-reg-es/core.log,
reg-es-fix3.json, reg-core-fix3.json, keycheck-fix3.log,
checks-fix3.log, threeway-fix3.log, verify-map-fix3.log,
verify-map-prefix.log, style-fix3.log, edge-fix3.log,
print-raw.txt, web-raw-preslim.txt, web-raw-slim.txt,
web-raw-final.txt, slim.log, Lucerna-VOL8.web.preslim.pdf,
crop-p4-marques-2x.png, dump_reg.py, keycheck_fix3.py,
nonascii_scan.py, checks.py, three_way_check.py, verify_map.py,
verify_map_prefix.py, adjudicate_fix3.py, map.json, prefix-copy/)
