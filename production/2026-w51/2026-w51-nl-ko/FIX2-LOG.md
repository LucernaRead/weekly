# FIX2-LOG — 2026-w51-nl-ko (Q105 fullwidth-colon fix)

Fix agent `fix-nl-ko-dec08`, 2026-12-09 ~01:41–01:53 UTC. Coordinator
adjudication round 1 dispatched this fix; the defect was verified on disk
by the coordinator (same defect class nl-es R2 found). Core-nl untouched
(all 4 core fingerprints re-verified identical to WEEKLY-KIT.md after the
fix — see §5). No publish/commit/push by this agent.

## Defect

P8 Q105 answer note carried a leftover Chinese fullwidth colon U+FF1A in
the Dutch example fragment: `wij + zullen：zullen horen`
(`content7.py:37`, `text.md:1265`, `p8-toets.svg` 1×). It was the ONLY
fullwidth colon in the edition (Korean reader layer has no legitimate
fullwidth punctuation).

## Fix (one character)

- `content7.py:37`: `wij + zullen：zullen horen` → `wij + zullen:zullen horen`
  (U+FF1A → ASCII `:`, Newsreader). Applied by a Python replacement script
  (`fix_colon.py` in scratch) that asserted exactly 1 occurrence before
  writing. No other file changed by hand.
- After the fix, fullwidth-colon count is 0 in all 7 edition `.py` sources.

## Rebuild

- `run.py`: rc=0, **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. All flow end positions identical to build 4
  (P1-headline 1408, P8-ex 884, P8-keys 2444/2560, P7 col3 1918.0).
- `export_text_fanout.py`: text.md re-exported. Diff vs pre-fix text.md is
  exactly one line: line 1265, the Q105 note, `：` → `:`.
  57,117 B → 57,115 B (−2 B: 3-byte U+FF1A → 1-byte ASCII).
- Render (lock `fix-nl-ko-dec08`, claimed 01:48:08Z, released 01:50:04Z;
  memory available 1437 MB, gate ≥500 MB): `render.py` rc=0 (all 8 cards +
  print PDF), print PDF renamed `De-Lucerna-VOL8.pdf` →
  `Lucerna-VOL8.pdf`, `webpdf.py` rc=0.

## Gates (all re-run on the fixed build)

| Gate | Result |
|---|---|
| `freeze.py baseline` (edition self-reproduction) | **8/8 SVGs byte-identical**. P7 hash unchanged (`fd7d1807812cc023`); P8 hash changed (`17a3f8e4…` → `bf94fe51…`); P1–P6 hashes identical to build 4 |
| `freeze.py diff` core vs edition | rc=0; added CJK **3660** (unchanged from build 4); added Latin 124 → **125**. Adjudicated: added CJK ⊆ map, NONE bad; the +1 Latin string is exactly the fixed Q105 note `'105. zullen — wij + zullen:zullen horen'` (it cannot be a wrap fragment of a core node because the core node carries the fullwidth colon — the string IS the fix). Removed strings vs build 4 are exactly the 3 old fragments: `'105. zullen — wij + zullen'`, `'zullen horen'`, `'：'` |
| `p8.py extract` | noted set **150/150** |
| `p8.py compare` vs core | **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=**[137, 138]** (expected) |
| `occlusion_audit.py` | selftest OK, **0 flags** |
| `boxtitle_check.py` | 39 titles, 512 body lines, **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, inherited from core (unchanged) |
| `spill_sweep.py` | 26 boxes, 147 candidates, **1 SPILL, 146 OBSERVE** — the SPILL is the inherited P2 `'lijnnummers IC, ICD en S.'` BELOW +7.77 px (identical to build 4 and core) |
| `pdftotext` print vs web | **byte-identical** (default mode 55,633 B each; `-raw` 54,562 B each). Against build-4 `-raw` extraction (54,564 B): exactly **1 differing character position** in the whole text — the Q105 colon, `：` → `:`; −2 B total |
| P8 baseline (real PDF span origins) | last content baseline y_svg **2551.30**, footer 2624.00, gap 72.70; min answer font 10.125 pt; bottom check True. Keys-region spans 637 (was 639 — the colon is no longer its own run) |
| D2 `eaten_space_scan.py` | print align ratio **1.0000**, 8 intended Latin↔CJK spaces, **0 EATEN**; web identical; sets identical |
| Three-way 150-key check | (a) registry vs core **147/150**, diffs only Q137/Q138/Q150 (expected); (b) registry vs printed keys **149/150**, only Q150 `✓` by design; (c) **150/150 accounted** (missing only Q46 `1981` and Q59 `scoorde`, both adjudicated in round 1) |
| Full non-ASCII scan (8 SVGs + text.md + .py) | **Edition-wide U+FF1A total: 0** — visible SVG text 0, raw SVG files 0, text.md 0, .py sources 0. Visible BAD (non-Hangul CJK outside the map) **0**. Only map-allowed non-Hangul CJK in visible text: `『』` ×1, `｜` ×1, plus U+3000 separator ×117. Raw-file-only: `三色蛾` ×1 in the P1 image `<title>` (pre-existing image metadata, not rendered text, not a colon — same as nl-es) |
| Visual check | P8 card crop at the Q105 line viewed: `105. zullen — wij + zullen:zullen horen` on one clean line, ASCII colon, no overlap/truncation, aligned with Q104/Q106/Q107 |

## SHAs (new build; ABSTRACT.txt unchanged)

| File | SHA-256 | Bytes | Build-4 SHA-256 |
|---|---|---|---|
| `2026-w51-nl-ko.text.md` | `4e3bc018cc9341c556c4528010d45229ffb3f6eec9fa6e25b2d842977e1ac35e` | 57,115 | `c9c2f44e…fb03` (57,117) |
| `Lucerna-VOL8.pdf` (print) | `7f369bf2f1fbae24a90b5bc393c5ea022567106476d8f9c8a7471dc3cd22817d` | 22,615,111 | `c90200aa…f0ea26` (22,615,164) |
| `Lucerna-VOL8.web.pdf` (web) | `6147cbabf993ac6ebf89b1a474d01da5dbf01dd82482ccae21e0cc67db915a85` | 1,866,136 | `3517ed67…2ac1` (1,866,251) |
| `ABSTRACT.txt` | `a702550bafd10e697aa9ce3d90c6ed635715dc001a1e4873bceb9609988ea70c` | 544 | unchanged |

## Notes for R2

- R2 must verify `：` count is 0 in the fixed build and that the Q105 note
  reads `wij + zullen: zullen horen` (adjudication round 1). Both hold:
  the note renders as `105. zullen — wij + zullen:zullen horen` in the P8
  SVG, both PDFs' text layers, and text.md:1265.
- The freeze-diff +1 Latin string (`'105. zullen — wij + zullen:zullen horen'`)
  is the fix itself, not a new defect — see the table above.
- Working notes, scripts and logs:
  `hidden_files/w51/scratch-fix-nl-ko-dec08/` (fix_colon.py, run-fix2.log,
  freeze-baseline/diff logs + JSON, p8-extract/compare logs + JSON,
  occlusion/boxtitle/spill logs, nonascii-fix2.log, render-fix2.log,
  print/web.txt, three-way-fix2.log, p8-baseline/eaten-space logs,
  q105-crop2.png, sha-before/after).
