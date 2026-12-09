# FIX5-LOG — 2026-w51-nl-de (FIX5 after R4 FINAL, genuine error Q48/Q124)

Fix agent, 2026-12-09. Build 9. All work in the edition dir + scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-de-q48-dec08/`.
Core-nl untouched (verified: core SHAs re-checked after the run — see below).
Latest proofread report before this fix: `proofread-round4-independent.md`,
verdict FINAL — 0 issues.

## Starting SHAs (verified before any edit; = FIX4 build 8)

- text.md `4ab1bc703228a2c71f0d1a821e144986bc43dba9264fbd87be4c4533c3728c80` (56,568 B)
- print `723cbbee3aab457140e04ac5f0145d2a540512a0eb190004a6d13c12549030a6` (20,278,467 B)
- web `c9f94d0f852df3f956f874d29c4235fb7ce0fe3001ff97ce5d64c27216e33fe2` (435,618 B, slimmed)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4` (450 B)

## Fix — Q48 + Q124: wrong key and wrong score (content34.py:161, content8.py:39)

Genuine error, core-nl source. The Dutch article (text.md:469) says Feyenoord
"verloor … met 1–0 bij … Willem II" — lost 1–0 AT Willem II, home-first score
(Willem II 1, Feyenoord 0). The printed key A (option 0–1) and the note
"0:1" were therefore wrong in both places the question appears (P4 exercise
Q48 and its P8 repeat Q124). Fixed in-map, edition only, exactly as the
nl-zh-tw FIX3 precedent (key B, note 1–0, passed R3 FINAL):

- `content34.py:161` (Q48): key `"A"` → `"B"`;
  note `"Feyenoord verliert auswärts mit 0:1 gegen Willem II"`
  → `"Feyenoord verliert auswärts mit 1:0 gegen Willem II"` (digits only).
- `content8.py:39` (Q124): same two changes, identical strings.
- Question bodies untouched (options A. 0–1 · B. 1–0 · C. 1–1 are correct as printed).
- Q47 stays B (`PSV gewinnt auswärts mit 2:1 gegen AZ`, content34.py:160).
- Q62 untouched: its note "Feyenoord verlor mit 0:1" is a subject-first
  reading (Feyenoord lost 0:1), not wrong.

Pre-fix state verified on disk matched the brief exactly: keys A + 0:1 notes
at both lines; text.md answer lines 1151/1303 the same; `Marquês` 0× /
`Marques` 1× in text.md, content34.py:126, P4 SVG, and both PDF text layers
(no Marquês fix needed in this round).

## Re-export + rebuild

- `export_text_fix5.py` (stub-bslib4 export, adapted from FIX4's script):
  RC=0, 150 exercises; registry keydiff vs core now `[48, 124, 137, 138, 150]`
  (the deliberate [48, 124] plus inherited [137, 138] plus Q150 reader-language
  key). `diff` old vs new text.md: exactly 2 lines changed (1151, 1303).
- `run.py`: TOTAL 150 (A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38),
  zero `!!`, no overflow; model essay 98 words. SVG diff vs build 8:
  P1–P7 byte-identical; ONLY p8-toets.svg differs, in exactly the two answer
  text nodes (401 nodes, 2 differing: Q48 and Q124, verified node-by-node).
  P4 SVG byte-identical (the key is printed only on P8, not on P4).
- Render lock: queue was running fix-nl-pt-q48-dec08 then fix-nl-ru-q48-dec08
  when this round started. Waited (5 s polling, no stale-lock action needed);
  claimed at ~06:30 UTC (pid 3314), ran `render.py`, released by deleting ONLY
  my owner.txt at 06:31:08Z. Lock directory left intact (a later agent has
  since claimed it; not mine, untouched).
- `render.py` exit 0 (8 cards + print PDF 20,278,476 B); print PDF renamed
  `De-Lucerna-VOL8.pdf` → `Lucerna-VOL8.pdf` (as build 8);
  `webpdf.py` exit 0 (1,562,205 B pre-slim); `flate_to_jpeg.py --quality 80`
  slim → 435,624 B, all 8 images now DCTDecode (verified with pypdf: one per
  page). This edition's web PDF was already slimmed in FIX4; re-slimmed as
  part of the rebuild, same quality, text byte-identical to print.

## Gates re-run from scratch (build 9)

- `run.py`: TOTAL 150, zero `!!` (see above).
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed.
- `freeze.py diff`: added CJK 6 × U+3000 only (as build 8); added Latin 449
  (was 448 — +1 from the two changed P8 answer strings).
  Word-level ⊆ check: 394 added Latin strings, 0 unknown words
  (356 pure-digit P8 key tokens excluded, as in R3/R4).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[48, 124, 137, 138]
  (deliberate [48, 124] + inherited [137, 138]; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px, 'lijnnummers IC, ICD en S.'),
  74 OBSERVE. (Tool exits RC=1 when a SPILL exists; this is the same inherited
  adjudicated spill as FIX4, nothing new.)
- `pdftotext` print vs web: byte-identical, plain 54,429 B each and
  `-layout` 116,187 B each. Both layers contain "48. B — Feyenoord verliert
  auswärts mit 1:0" and "124. B — … 1:0" 1× each; "0:1 gegen Willem II" 0×.
- D2 boundary scan: 0 Latin↔CJK adjacencies without a space on all 8 pages.
- Fullwidth audit: `：` count 0, `（）` count 0 in text.md, all
  content*.py, and all 8 SVGs.
- `Marquês` 0× / `Marques` 1× in text.md, content*.py, all 8 SVGs, and both
  PDF text layers.
- `style_check.py`: rc=0; P8 min font 10.12 pt (≥ 9.75), all other pages
  11.62 pt; paper #fbfaf6 present; badges 144, no mismatches; VOL.4/5
  count 0; CJK chars in visible text 0.
- `pdf_edge_scan.py`: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- Full 150-key token-aware key-in-article check (R3 script, re-run on the
  new text.md): 146/150 present; misses exactly the adjudicated
  exceptions Q46 `1981`, Q59 `scoorde`, Q76 `winnen`, Q79 `delen`;
  Q150 N/A (open task, printed ✓).
- P8 baseline (measured): last key baseline y=2442.24; footer rule y=2596,
  footer text y=2624; clearance 153.76 px — identical to build 8.
- Cards: P1–P7 PNGs byte-identical to build 8; P8 PNG differs (the two
  answers). All 8 cards viewed: layouts clean, no overflow/overlap.
  2× crops verified by eye: `crop-p8-q48-fix5.png` ("48. B — Feyenoord
  verliert auswärts mit 1:0 gegen Willem II", neighbours 47 B / 49 B
  correct) and `crop-p8-q124-fix5.png` ("124. B — … 1:0 …", neighbours
  123 B / 125 B correct), both in scratch.

## Inherited adjudications — untouched, stand

- P2 SPILL +7.77 px, P4 boxtitle OBSERVE +40.5 px, keydiff=[137,138],
  three-way exceptions Q46/Q59/Q76/Q79, 5 TO-FILL — none touched.
  (keydiff now also carries the deliberate [48,124] from this fix.)

## New SHAs (build 9)

- text.md: `a3f89e52945265e5a7fef06a3708d7be99cc424c2776a0c2dd5b38abd9135efc` (56,568 B)
- print: `6ba7d79b299368a3be0b23de4f942928eb16162b91fddfc21e85cb7e6331c70a` (20,278,476 B)
- web: `f3df5ef485a004597801371ac2479c719fcf9d9380487000bb363f5f593faa25` (435,624 B, slimmed)
- ABSTRACT.txt: unchanged `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4` (450 B)

Core-nl re-verified untouched after the run: text.md `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec`,
print `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43`,
web `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc`,
ABSTRACT `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296`
— all match the FIX4-recorded values.

Nothing published, committed, or pushed.
