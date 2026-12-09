# FIX4-LOG — 2026-w51-nl-ko (Q48/Q124 Feyenoord score key + note)

Fix agent `fix-nl-ko-q48-dec08`, 2026-12-09 ~06:19–06:47 UTC. Genuine error
against the core-nl source article: Q48 and Q124 both carried key A with the
note "페예노르트는 원정에서 빌럼 II에게 0-1로 졌다", but the Dutch article
(text.md:469, content34.py:126) says Feyenoord "verloor verrassend met 1–0
bij hekkensluiter Willem II" — lost 1–0 AT Willem II, home-first score
(Willem II 1, Feyenoord 0). Correct key is B, correct note uses 1–0.
Fixed in-map, edition only. Core-nl NOT touched (verified below).
No publish/commit/push by this agent. No lint --write, no index.json edits.

## Pre-fix verification (on disk, before any edit)

All 4 SHAs matched the FIX3/R3 build exactly:
text.md `072993cf…ef711` (57,115 B), print `169a4abd…4f765`
(22,615,050 B), web `28df459e…bc37d` (1,866,075 B), ABSTRACT
`a702550b…8ea70c` (544 B). R3 FINAL (proofread-round3-independent.md,
2026-12-09 ~02:26–02:45 UTC) and FIX-LOG.md / FIX2-LOG.md / FIX3-LOG.md
all present and read.

- Q48: content34.py:161 key `"A"`, note `0-1로 졌다` — to fix. Q47 stays B.
- Q124: content8.py:39 key `"A"`, note `0-1로 졌다` — to fix.
- Q62 untouched: content34.py:195 note `틀림: 페예노르트는 0-1로 졌지 이긴 게
  아니다` is a subject-first reading, per brief; left exactly as-is.
- Marquês: already fixed in FIX3 — `Marquês` 0× / `Marques` 1× in text.md,
  all 8 SVGs, both content .py files, and both PDF text layers. Nothing to
  do on this in this round.
- Web PDF was UNSLIMMED: 102 FlateDecode, 0 DCTDecode (all 8 images raw).

## Fix — Q48 + Q124: key A→B, note 0-1 → 1-0

Applied by a Python replacement script (`fix_q48_q124.py` in scratch) that
asserted exactly 1 occurrence of the target string in each file before
writing. Only the score digits flipped; wording and hyphen style kept:

- `content34.py:161` (Q48):
  `e.ex("B1", "객관식", "A", "페예노르트는 원정에서 빌럼 II에게 0-1로 졌다",`
  → `e.ex("B1", "객관식", "B", "페예노르트는 원정에서 빌럼 II에게 1-0으로 졌다",`
- `content8.py:39` (Q124): same change, `f.ex(...)` form, same line.
- The stem is unchanged in both (`Feyenoord verloor bij Willem II met...
  A. 0–1 · B. 1–0 · C. 1–1`), so only the P8 answers page changes.
- No other file changed by hand. Q47 (PSV, key B) and Q62 untouched.

Note on the particle: the brief's exact note string uses `1-0으로` (not
`1-0로`); that is why text.md grows by 6 bytes (2 × `으`, +3 B each).
Precedent: nl-zh-tw FIX3 did exactly this (key B, note 1–0) and passed
R3 FINAL.

## Rebuild

- `run.py`: rc=0, **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. (One service restart hit mid-run during the first
  attempt: run-fix4.log was left 0 bytes with only P1 rewritten — P1 was
  verified byte-identical to pre-fix, and run.py was re-run clean
  afterwards; the clean run is what shipped.)
- SVG hash delta vs pre-fix: **only P8 changed**
  (`dd6d45e5…` → `b44b9d9c…`); P1–P7 byte-identical.
- `export_text_fanout.py`: text.md re-exported. Diff vs pre-fix text.md is
  exactly two lines: line 1151 (Q48) and line 1303 (Q124), each
  `A (… 0-1로 졌다)` → `B (… 1-0으로 졌다)`. Size 57,115 → 57,121 B (+6,
  the two `으`). The export script's keydiff assertion was updated in my
  scratch copy from `[137, 138, 150]` to `[48, 124, 137, 138, 150]`
  (48/124 are the deliberate fix); export rc=0.
- Render (lock `fix-nl-ko-q48-dec08`, claimed 06:36:48Z at attempt 170
  after sibling Q48 fix agents pt/fr/es/ru/de/ja/zh-cn rendered in turn;
  memory available 2814 MB, gate ≥500 MB; released 06:39:03Z by deleting
  ONLY `owner.txt`, lock directory left intact): `render.py` rc=0 (all 8
  cards + print PDF), print PDF renamed `De-Lucerna-VOL8.pdf` →
  `Lucerna-VOL8.pdf`, `webpdf.py` rc=0 (1,866,099 B, 55,639 text bytes).

## Web PDF slim (this round — was unslimmed)

- `tools/flate_to_jpeg.py Lucerna-VOL8.web.pdf <slim> --quality 80`:
  rc=0, **8/8 images swapped, 0 already-JPEG, 0 skipped**;
  1,866,099 → **739,518 B (39.6%)**. Unslimmed copy preserved in scratch
  (`Lucerna-VOL8.web.unslimmed-fix4.pdf`); slimmed file is the shipped
  `Lucerna-VOL8.web.pdf`.
- Slim verification (before replacing the shipped file):
  - pdftotext plain: slim **byte-identical to print** (55,639 B each).
  - pdftotext `-layout`: slim byte-identical to print AND to the unslimmed web.
  - Render diff (72 dpi, per-page mean abs diff, unslimmed vs slimmed):
    worst **0.000338** (P7), gate ≤0.0005. Per page: P1 0.000210, P2
    0.000071, P3 0.000112, P4 0.000092, P5 0.000105, P6 0.000142,
    P7 0.000338, P8 0.000064.
  - P8 keys in slimmed web text layer: **150/150 present**, none missing;
    Q48/Q124 lines read `B — 페예노르트는 원정에서 빌럼 II에게 1-0으로 졌다`.

## Gates (all re-run on the fixed build)

| Gate | Result |
|---|---|
| `freeze.py baseline` (edition self-reproduction) | **8/8 SVGs byte-identical**; P8 produced `b44b9d9c…` (the fixed one) |
| `freeze.py diff` core vs edition | rc=0; added CJK **3662** (was 3660 — +2 is exactly the two `으` in `1-0으로`); added Latin **128** (was 126 — +2 is exactly the two changed P8 answer-note strings). Adjudication vs FIX3 diff JSON: page 8 differs ONLY by `48. A — `→`48. B — `, `124. A — `→`124. B — `, `1-0` ×2 added, `0-1` 3→1 (Q62's `0-1` remains). All other pages identical |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=**[48, 124, 137, 138]** (48/124 deliberate fix + inherited 137/138) |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** |
| `boxtitle_check.py` | 39 titles, 512 body lines, **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core (unchanged) |
| `spill_sweep.py` | 26 boxes, 147 candidates, **1 SPILL, 146 OBSERVE** — the SPILL is the inherited P2 `'lijnnummers IC, ICD en S.'` BELOW +7.77 px (identical to FIX3 and core) |
| `pdftotext` print vs web (slimmed, shipped) | **byte-identical** (default 55,639 B each; `-raw` 54,568 B each — +6 vs FIX3, exactly the two `으`) |
| D2 `eaten_space_scan.py` | print align **1.0000**, **215** intended Latin↔CJK spaces, **0 EATEN**; web identical; sets identical. Script run with ED passed as argv[1] (my scratch copy was patched to argv-driven ED; default is this edition, never a sibling path) |
| P8 baseline (real PDF span origins) | last content baseline y_svg **2551.30**, footer 2624.00, gap 72.70; min answer font 10.125 pt; bottom check True (2551.30 ≤ 2560). Keys-region spans 637 (unchanged from FIX3) |
| Three-way 150-key check | (a) registry vs core **145/150**, diffs only Q48/Q124 (B vs A — the fix) + Q137/Q138/Q150 (expected); (b) registry vs printed keys **149/150**, only Q150 `✓` by design; (c) **150/150 accounted** (missing only Q46 `1981` and Q59 `scoorde`, both adjudicated in round 1) |
| `style_check.py` (print PDF vs svg) | rc=0; pages 8; min fonts P1–P7 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; badges 144, **no mismatches**; badge non-ASCII hits none. "Fills outside palette" lists the same 9 pre-existing chart/photo colours as FIX3 |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt) |
| Full non-ASCII scan (8 SVGs + text.md + .py) | U+FF1A **0** visible, 0 raw-file. Visible CJK/fullwidth outside U+3000: only map-allowed `『』` ×1, `｜` ×1, plus U+3000 separator ×117 (same as FIX3). `으` count 11 → 13 (the fix). Raw-file-only: `三色蛾` ×1 in the P1 image `<title>` (pre-existing, not rendered text). The one remaining `ê` in visible text is the legitimate Dutch word `enquête` |
| `Marquês` sweep (final, shipped files) | `Marquês` **0×** in text.md, all 8 SVGs, all `.py`, both PDF text layers; `Marques` 1× in each of text.md / P4 SVG / content34.py / both PDF layers |

## Visual checks (2× crops + all 8 cards viewed)

- P8 Q48 crop (`q48-crop2.png`): `48. B — 페예노르트는 원정에서 빌럼 II에게
  1-0으로 졌다` on one clean line, aligned with Q47 (B, PSV 2-1) above and
  Q49 (B, Ajax 4-0) below; no overlap/truncation.
- P8 Q124 crop (`q124-crop2.png`): `124. B — 페예노르트는 원정에서 빌럼 II에게
  1-0으로 졌다` on one clean line, aligned with Q123/Q125; no
  overlap/truncation.
- All 8 cards viewed (P1–P8): no overflow, overlap, footer intrusion, or
  missing credit. P4 shows the source article (`Feyenoord verloor
  verrassend met 1–0 bij hekkensluiter Willem II`, `tegen José Marques`)
  and the unchanged Q48 stem (`A. 0–1 · B. 1–0 · C. 1–1`); P8 answers
  block ends well above the footer. Q62's note on P8 still reads
  `틀림: 페예노르트는 0-1로 졌지 이긴 게 아니다` (untouched, as specified).

## Inherited adjudications — stand, not touched

P2 SPILL +7.77 px; P4 boxtitle OBSERVE +40.5 px; keydiff=[137, 138]
(inherited) + [48, 124] (this fix); Q46/Q59; 5 TO-FILL deferred to VOL.9.
None re-litigated, none "fixed".

## SHAs (new build; ABSTRACT.txt unchanged)

| File | SHA-256 | Bytes | FIX3 SHA-256 |
|---|---|---|---|
| `2026-w51-nl-ko.text.md` | `2ded511780b11cf70e4314833eba027c7d3b85741abf5981dbe293aba56bf411` | 57,121 | `072993cf…ef711` (57,115) |
| `Lucerna-VOL8.pdf` (print) | `741f4e6ece79c2a645e0b20dbd1c2042edca693d8571b1c646eebd2dce3cb3eb` | 22,615,054 | `169a4abd…4f765` (22,615,050) |
| `Lucerna-VOL8.web.pdf` (web, SLIMMED) | `ea80c8b2121bcc526c7fab737d6a4c9c6866539c4309d150ca8e9f6a99c69f17` | 739,518 | `28df459e…bc37d` (1,866,075) |
| `Lucerna-VOL8.web.pdf` (web, UNSLIMMED pre-slim) | `88bf85bc5ee3ec65261609bee68b2ec170d13ba922e5ce02b5841a258cbd6a0d` | 1,866,099 | — |
| `ABSTRACT.txt` | `a702550bafd10e697aa9ce3d90c6ed635715dc001a1e4873bceb9609988ea70c` | 544 | unchanged |

Core-nl untouched: core content34.py:126 still reads `Marquês`, core
content7.py:37 still carries the fullwidth colon (U+FF1A ×12 in the file);
both core files still dated Dec 7 15:27.

## Notes

- One service restart hit mid-run during the first run.py attempt (log left
  0 bytes, only P1 rewritten — verified byte-identical, re-ran clean).
- One backgrounded verification command was killed by me after it hung on
  a mistaken `p8.py extract --p8 /dev/stdin` (no stdin attached); the
  slim-text and render-diff results had already printed clean, and the P8
  keys check was re-run properly afterwards (150/150).
- Working notes, scripts and logs:
  `hidden_files/w51/scratch-fix-nl-ko-q48-dec08/` (fix_q48_q124.py,
  run-fix4.log, export-fix4.log, export_text_fanout.py, render_driver_fix4.sh,
  render-fix4.log, freeze-baseline/diff logs + JSON, p8-extract/compare
  logs + JSON, occlusion-selftest/occlusion logs + JSON, boxtitle/spill
  logs, nonascii-fix4.log, print/web/print-raw/web-raw.txt,
  web-slim.txt, web-slim-layout.txt, print-layout.txt, web-layout.txt,
  render-diff-fix4.log, render_diff.py, slim-fix4.log,
  Lucerna-VOL8.web.slim.pdf, Lucerna-VOL8.web.unslimmed-fix4.pdf,
  three-way-fix4.log, dump-fix4.log, registry.json, core-registry.json
  (copied from FIX3 scratch; core unchanged), p8-baseline-fix4.log,
  eaten-space-fix4.log, eaten_space_scan.py, style-check-fix4.log,
  pdf-edge-fix4.log, q48-crop2.png, q124-crop2.png, sha-before-fix4.txt,
  svg-before-fix4.sha256, svg-after-run-fix4.sha256, text-before-fix4.md).
