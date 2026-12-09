# FIX3-LOG — 2026-w51-nl-ko (R2 issue: Q105 colon spacing + P4 Marques spelling)

Fix agent `fix-nl-ko-r2-dec08`, 2026-12-09 ~02:10–02:25 UTC. R2 verdict was
NOT FINAL with 1 issue (Q105 colon spacing); the coordinator then added a
second in-map fix to the same round (P4 darts surname `Marquês` →
`Marques`). Both fixed here, in-map, edition only. Core-nl untouched
(core files still dated Dec 7 15:27; core content7.py:37 still carries the
fullwidth colon, core content34.py:126 still reads `Marquês`).
No publish/commit/push by this agent.

## Pre-fix verification

All 4 SHAs verified on disk before starting, matching the brief exactly:
text.md `4e3bc018…ac35e` (57,115 B), print `7f369bf2…2817d`
(22,615,111 B), web `6147cbab…15a85` (1,866,136 B), ABSTRACT
`a702550b…8ea70c` (544 B).

## Fix 1 — Q105 note: one space after the ASCII colon

- `content7.py:37`: `wij + zullen:zullen horen` → `wij + zullen: zullen horen`
  (one space added after the colon). Applied by a Python replacement script
  (`fix_space.py` in scratch) that asserted exactly 1 occurrence before
  writing. R2's evidence stands: the R1 adjudication itself specified the
  expected string with the space; Dutch typography puts a space after a
  colon; sibling notes Q106/Q107 in the same column already use `: `.
- No other file changed by hand.

## Fix 2 — P4 darts paragraph: `José Marquês` → `José Marques`

- `content34.py:126`: `Michael van Gerwen tegen José Marquês (vrijdag
  18 december, avondsessie)` → `… José Marques …` (circumflex removed).
  Applied by a Python replacement script (`fix_marques.py` in scratch)
  that asserted exactly 1 occurrence before writing. Evidence per the
  follow-up brief: the PDC's own official field list (tv.pdc.tv, 30 Nov
  2026) says "Jose Marques (Portugal)"; the full first-round draw and
  dartsnews / dartrankings / Sky Sports / Sportradar / NOS / DutchNews all
  use "Marques"; only brifing.si (an AI-news aggregator) uses "Marquês".
  Inherited from core-nl (identical spelling at core-nl/content34.py:126)
  — fixed IN-MAP in this edition only, core untouched. Same fix already
  made in-map by sibling nl-fr in its FIX2; nl-zh-cn R2 found it
  independently in the same sentence.
- No other file changed by hand.

## Rebuild

- `run.py` (re-run after BOTH fixes; first run covered only Fix 1, then
  re-run with Fix 2 included): rc=0, **TOTAL 150**, 0 FLOW OVERFLOW /
  HEAD TOO WIDE / BOX TITLE TOO WIDE. All flow end positions identical to
  FIX2 (P1-headline 1408, P8-ex 884, P8-keys 2444/2560, P7 col3 1918.0).
- `export_text_fanout.py`: text.md re-exported. Diff vs pre-fix3 text.md
  is exactly two lines: line 479 (Marques) and line 1265 (colon space).
  Size stays 57,115 B (Marquês ê 2 B → e 1 B = −1; colon space = +1).
- Render (lock `fix-nl-ko-r2-dec08`, claimed 02:13:59Z at first attempt —
  the previous holder `fanout-nl-zh-tw-dec08` had released; memory
  available 1542 MB, gate ≥500 MB; released 02:15:50Z by deleting ONLY
  `owner.txt`, lock directory left intact): `render.py` rc=0 (all 8 cards
  + print PDF), print PDF renamed `De-Lucerna-VOL8.pdf` →
  `Lucerna-VOL8.pdf`, `webpdf.py` rc=0 (1,866,075 B, 55,633 text bytes).
  The lock was later claimed by `fix-nl-de-r2-dec08` (02:23:58Z) — not
  mine, not touched.

## Gates (all re-run on the fixed build)

| Gate | Result |
|---|---|
| `freeze.py baseline` (edition self-reproduction) | **8/8 SVGs byte-identical** |
| SVG hash delta vs FIX2 build | Only P4 (`d6228c2a…` → `40452cb7…`) and P8 (`bf94fe51…` → `dd6d45e5…`) changed; P1–P3, P5–P7 byte-identical to FIX2 |
| `freeze.py diff` core vs edition | rc=0; added CJK **3660** (unchanged); added Latin 125 → **126**. The +1 is the P4 Marques string (p4 added Latin 4 → 5; the edition string now differs from the core's `Marquês` string, so it counts as added — it IS the fix). P8 added Latin unchanged in count; the Q105 string is the FIX2 +1 |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=**[137, 138]** (expected) |
| `occlusion_audit.py` | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** |
| `boxtitle_check.py` | 39 titles, 512 body lines, **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core (unchanged) |
| `spill_sweep.py` | 26 boxes, 147 candidates, **1 SPILL, 146 OBSERVE** — the SPILL is the inherited P2 `'lijnnummers IC, ICD en S.'` BELOW +7.77 px (identical to FIX2 and core) |
| `pdftotext` print vs web | **byte-identical** (default 55,633 B each; `-raw` 54,562 B each — same sizes as FIX2: −1 B Marques, +1 B colon space, net 0) |
| D2 `eaten_space_scan.py` | print align **1.0000**, **215** intended Latin↔CJK spaces, **0 EATEN**; web identical; sets identical. NOTE: FIX2/R2 reported "8 intended" — that was the count for nl-fr, not nl-ko. The script they ran hardcodes `ED=…/2026-w51-nl-fr`; a recount confirms nl-fr has 8 intended spaces and nl-ko has 215. This run used a copy with ED corrected to nl-ko, so 215 is the genuine nl-ko count. The gate criterion (0 EATEN, align 1.0, sets identical) passes either way |
| P8 baseline (real PDF span origins) | last content baseline y_svg **2551.30**, footer 2624.00, gap 72.70; min answer font 10.125 pt; bottom check True (2551.30 ≤ 2560). Keys-region spans 637 (unchanged from FIX2) |
| Three-way 150-key check | (a) registry vs core **147/150**, diffs only Q137/Q138/Q150 (expected); (b) registry vs printed keys **149/150**, only Q150 `✓` by design; (c) **150/150 accounted** (missing only Q46 `1981` and Q59 `scoorde`, both adjudicated in round 1) |
| `style_check.py` (print PDF vs svg) | pages 8; min fonts P1–P7 11.62 pt, P8 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 count 0; badges 144, **no mismatches**; badge non-ASCII hits none. "Fills outside palette" lists 9 pre-existing chart/photo colours (unchanged by these text fixes — only P4/P8 text strings changed) |
| `pdf_edge_scan.py` | 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt) |
| Full non-ASCII scan (8 SVGs + text.md + .py) | **U+FF1A total: 0** visible, 0 raw-file. Visible CJK/fullwidth outside U+3000: only map-allowed `『』` ×1, `｜` ×1, plus U+3000 separator ×117 (same as FIX2). Raw-file-only: `三色蛾` ×1 in the P1 image `<title>` (pre-existing, not rendered text). The one remaining `ê` in visible text is the legitimate Dutch word `enquête` |
| `Marquês` / jammed-colon sweep | `Marquês` **0×** in text.md, P4 SVG, P8 SVG, both content .py files, and both PDF text layers (default + `-raw`); `Marques` 1× in each of text.md / P4 SVG / content34.py / both PDF layers. Jammed `zullen:zullen` occurs in **0** sources — the only 2 files containing that string are FIX2-LOG.md and the R2 report, which quote the old defect as history |

## Visual checks (2× crops, viewed)

- P8 Q105 line (`q105-crop2.png`): `105. zullen — wij + zullen: zullen horen`
  on one clean line, space after the colon clearly visible, aligned with
  Q106/Q107 (`: zal …`) directly below; no overlap/truncation.
- P4 darts paragraph (`marques-crop2.png`): `tegen José Marques (vrijdag 18
  december, avondsessie).` — no circumflex, clean lines, no reflow; the
  paragraph still ends on `december, avondsessie).` as before. The crop
  also shows the inherited P4 boxtitle extending into the margin (the
  +40.5 px OBSERVE, untouched).

## Inherited adjudications — stand, not touched

P2 SPILL +7.77 px; P4 boxtitle OBSERVE +40.5 px; keydiff=[137, 138];
Q46/Q59; 5 TO-FILL deferred to VOL.9. None re-litigated, none "fixed".

## SHAs (new build; ABSTRACT.txt unchanged)

| File | SHA-256 | Bytes | FIX2 SHA-256 |
|---|---|---|---|
| `2026-w51-nl-ko.text.md` | `072993cf8ffc506c7cb2e1deb66068c61f655dc74b329947422e713fabcef711` | 57,115 | `4e3bc018…ac35e` (57,115) |
| `Lucerna-VOL8.pdf` (print) | `169a4abd3b95360fecb2f6b114346518991322aa28d417f94a8e93a3a4a4f765` | 22,615,050 | `7f369bf2…2817d` (22,615,111) |
| `Lucerna-VOL8.web.pdf` (web) | `28df459ed11152d5971ee701e365660f9f98398f258d4a5edf7687ee773bc37d` | 1,866,075 | `6147cbab…15a85` (1,866,136) |
| `ABSTRACT.txt` | `a702550bafd10e697aa9ce3d90c6ed635715dc001a1e4873bceb9609988ea70c` | 544 | unchanged |

## Notes

- A service restart hit mid-run while `style_check.py` / `pdf_edge_scan.py`
  were executing: the edge-scan log was left 0 bytes, so it was re-run
  clean afterwards (8 pages, 0 TOUCH, 0 NEAR). All three SHAs were
  re-verified unchanged after the restart; no rebuild was needed.
- The backgrounded verification run of the old (nl-fr-hardcoded) D2 script
  was killed by the same restart before producing output; the 8-vs-215
  question was instead settled by a direct recount (nl-fr: 8, nl-ko: 215)
  — see the D2 row above.
- Working notes, scripts and logs:
  `hidden_files/w51/scratch-fix-nl-ko-r2-dec08/` (fix_space.py,
  fix_marques.py, run-fix3.log, export-fix3.log, render_driver_fix3.sh,
  render-fix3.log, freeze-baseline/diff logs + JSON, p8-extract/compare
  logs + JSON, occlusion/boxtitle/spill logs, nonascii-fix3.log,
  print/web.txt, print/web-raw.txt, three-way-fix3.log, p8-baseline /
  eaten-space / style-check / pdf-edge logs, q105-crop2.png,
  marques-crop2.png, sha-before (svg hashes), text-before-fix3.md,
  p8-before-fix3.svg).
