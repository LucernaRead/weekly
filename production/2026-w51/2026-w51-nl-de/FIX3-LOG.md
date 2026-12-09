# FIX3-LOG — 2026-w51-nl-de (FIX3 after R2 NOT FINAL, 2 issues + 1 added in-map fix)

Fix agent, 2026-12-09. Build 7. All work in the edition dir + scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-de-r2-dec08/`.
Core-nl untouched (verified: core SHAs re-checked after the run — see below).

## Starting SHAs (verified unchanged before any edit)

- text.md `cb98781d41de3fb403250b72e7f74e5aec37628d7db49726b342266568aa2ad5` (56,557 B)
- print `2772bd5dbb2c968f8baa91427cf05f6d92a4d10840d95a73bea281297ff53bf8` (20,278,494 B)
- web `233cec853a09830e2366fedb02acacc7903fd2fd3252315530d7103769a92fe0` (1,562,220 B)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4` (450 B)

## Fix 1 — P1 numbers box: space before `(` in content12.py:45–48

Four rows rendered with German glosses glued to the Dutch words
(`niet haalt(die Frist, …)` etc.). Added one space before `(` in each row,
exactly as the earlier content56.py Fix 4 did. Wrap counts verified
unchanged: all four rows still 2 lines each (P1 SVG: first lines y=1438.38 /
1596.38 / 1675.38, second lines y=1465.38 / 1544.38 / 1623.38 / 1702.38,
all with the space). P1-headline flow ends y=1408 (bottom 1828), as build 6.

## Fix 2 — P6 gloss box: `HINWEIS` prefix restored (content56.py:137)

The P6 box was the only one of the edition's 5 gloss boxes without the
prefix (hand-rolled `f.box("", …)` instead of `f.gloss()`). Restored
following the actual nl-ja precedent (nl-ja FIX-LOG.md:20–26):

- hand-rolled box with `"HINWEIS　" + s` (fullwidth space U+3000 after
  HINWEIS, exactly as `bslib4.gloss()` renders it), size 19, fill
  `#f0eee5`, gap 12. NOT `f.gloss()` at 20.5 (that overflows P6-main by
  13 px, FIX-LOG.md Fix 1).
- Size 19 alone did NOT fit: the gloss wrapped to 5 lines, need 209 px
  vs 208 px available (pre-gloss y 1352, bottom 1560) — 1 px over.
  nl-ja solved the same problem by shortening glosses, so this box does
  the same: the article `de` before `minimumleeftijd` is dropped only
  (all 5 Dutch term + German gloss pairs kept, all 5 German glosses
  unchanged). The gloss now wraps to 4 lines (384.4 / 350.7 / 350.4 /
  335.1 px), total+gap 181.2 px — the exact nl-ja numbers — and P6-main
  ends y=1534 (bottom 1560), the same end as nl-ja build 2.

## Fix 3 (added in-map, same round) — P4 darts: `Marquês` → `Marques` (content34.py:126)

`Michael van Gerwen tegen José Marquês (vrijdag 18 december, avondsessie)`
→ `José Marques` (no circumflex). Evidence: PDC official field list
(tv.pdc.tv, 30 Nov 2026) "Jose Marques (Portugal)"; full first-round draw
and dartsnews / dartrankings / Sky Sports / Sportradar / NOS / DutchNews
all use "Marques"; only brifing.si (AI-news aggregator) uses "Marquês".
Inherited from core-nl (identical spelling at core-nl/content34.py:126);
fixed IN-MAP in this edition only, core untouched. Sibling nl-fr already
fixed it in-map in its FIX2; nl-zh-cn R2 found it independently.
Verified after re-render: `Marquês` 0× in text.md, P4 SVG, and both PDF
text layers (see gates below).

## Gates re-run from scratch (build 7)

- `run.py`: TOTAL 150 (A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38),
  zero `!!`; model essay 98 words. All flows within bounds; P6-main ends
  1534 (bottom 1560). SVG diff vs build 6: ONLY P1, P4, P6 differ;
  P2/P3/P5/P7/P8 byte-identical.
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff`: added CJK 6 × U+3000 only (was 5 — the restored
  `HINWEIS　` prefix adds one U+3000 on P6); added Latin 448 (was 446:
  P4 +1 changed darts string, P6 +2 reflowed gloss lines).
  Word-level ⊆ check over all 393 added Latin strings (578 distinct
  words) against map NEWs + core + edition sources + tables.json
  furniture: **0 unknown words** (50 pure-digit tokens are P8 key
  numbers, render-time compositions, excluded as in R2).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[137, 138]
  (expected translation keys; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- `pdftotext` print vs web: byte-identical, plain 54,487 B each and
  `-layout` 112,635 B each (build 6: 54,478 — +9 B exactly accounts for
  the 4 added spaces, the `HINWEIS　` prefix, and the dropped `de`).
- D2 boundary scan: 0 Latin↔CJK adjacencies without a space on all 8 pages.
- `style_check.py`: rc=0; P8 min font 10.12 pt (≥ 9.75), all other pages
  11.62 pt; paper #fbfaf6 present; badges 144, no mismatches; VOL.4/5
  count 0; CJK chars in visible text 0.
- `pdf_edge_scan.py`: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- Full 150-key token-aware key-in-article check (R2's script, re-run on
  the new text.md): 146/150 present; misses exactly the adjudicated
  exceptions Q46 `1981`, Q59 `scoorde`, Q76 `winnen`, Q79 `delen`;
  Q150 N/A (open task, printed ✓).
- Fullwidth audit: `：` count 0, `（）` count 0 in text.md, all
  content*.py, and all 8 SVGs.
- P8 baseline (measured): last key baseline y=2537.3; footer rule y=2596,
  footer text y=2624; clearance 58.7 px — identical to build 6.

## Render + web PDF

- Render lock: the queue ran fanout-nl-zh-tw → fix-nl-zh-cn-r2 →
  fanout-nl-it-resume. The it holder's driver (pid 93658) died in the
  ~02:21 UTC runtime restart before releasing: its render had completed
  (render.py rc=0, print + web PDFs written 02:20–02:21) and no render
  process was alive, so the lock was stale-ownerless. Removed ONLY its
  owner.txt, claimed normally at 02:23:58Z (pid 2032), ran `render.py`,
  released by deleting ONLY my owner.txt at 02:26:35Z. Lock directory
  left intact and empty (never removed).
- `render.py` exit 0 (8 cards + print PDF 20,278,458 B); print PDF
  renamed `De-Lucerna-VOL8.pdf` → `Lucerna-VOL8.pdf` (as build 6);
  `webpdf.py` exit 0 (1,562,183 B pre-slim); `flate_to_jpeg.py --quality
  80` slim → 435,602 B, all 8 images now DCTDecode (build 6 shipped
  UNSLIMMED — all 8 FlateDecode at 1,562,220 B, verified with pypdf;
  nl-ja likewise unslimmed, nl-en slimmed; build 7 ships slimmed per
  the brief).
- 2× crops verified by eye: P1 numbers box — all four rows spaced before
  `(`, 2 lines each, clean; P6 gloss box — `HINWEIS　` prefix present,
  4 clean lines, box ends inside the page (`crop-p1-numbers-fix3.png`,
  `crop-p6-gloss-fix3.png` in scratch).

## Inherited adjudications — untouched, stand

- P2 SPILL +7.77 px, P4 boxtitle OBSERVE +40.5 px, keydiff=[137,138],
  three-way exceptions Q46/Q59/Q76/Q79, 5 TO-FILL — none touched.

## New SHAs (build 7)

- text.md: `e0fa4b1a0c61e581321838fb12ab148c04aa21021ddd82c7523c8eb834b74576` (56,567 B)
- print: `126989c5ff38b5196c9166b38def124684aef60130cc3d4b565142b5b730fbf7` (20,278,458 B)
- web: `ba82ecdf020d43b0a1263696c857a516c5b38524827203a5e09d1820117be05c` (435,602 B, slimmed)
- ABSTRACT.txt: unchanged `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4` (450 B)

Core-nl re-verified untouched after the run: text.md `aca27485…`,
print `d6ae1870…`, web `85b62728…`, ABSTRACT `ecbe357b…` — all match the
KIT-recorded values; core SVGs match the freeze baseline hashes.
