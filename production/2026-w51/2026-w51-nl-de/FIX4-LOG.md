# FIX4-LOG — 2026-w51-nl-de (FIX4 after R3 NOT FINAL, 1 issue)

Fix agent, 2026-12-09. Build 8. All work in the edition dir + scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-de-r3-dec08/`.
Core-nl untouched (verified: core SHAs re-checked after the run — see below).

## Starting SHAs (verified unchanged before any edit)

- text.md `e0fa4b1a0c61e581321838fb12ab148c04aa21021ddd82c7523c8eb834b74576` (56,567 B)
- print `126989c5ff38b5196c9166b38def124684aef60130cc3d4b565142b5b730fbf7` (20,278,458 B)
- web `ba82ecdf020d43b0a1263696c857a516c5b38524827203a5e09d1820117be05c` (435,602 B, slimmed)
- ABSTRACT.txt `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4` (450 B)

## Fix — P8 answer note Q42: `haben` → `hebben` (content34.py:95)

The P8 answer note for Q42 read `42. hebben meegezongen — zingen im
Perfekt: haben meegezongen` — the note used the German auxiliary `haben`
in a Dutch example. The key itself was correct (`hebben`); only the note
was wrong. One-word in-map fix in this edition only:

`zingen im Perfekt: haben meegezongen` → `zingen im Perfekt: hebben meegezongen`

Core-nl `content34.py:95` already has the correct Dutch note
(`zingen 的完成时：hebben meegezongen`), so the typo was introduced in
the fan-out, not inherited. Core untouched.

Effect of the fix: the note is one character longer, so it now wraps to
2 lines on the P8 card (`... zingen im Perfekt: hebben` /
`meegezongen`). The wrap pushes the 37 nodes after Q42 in the keys
column 1 (x=538.5, Q43–Q77) down by exactly one line (15.66 px); columns
2 and 3 are unchanged, Q150 stays at y=2442.24, flow end unchanged
(P8-keys col 3/3 y=2458, bottom 2560), 0 `!!` in run.py. Lowest key is
now Q77 at y=2548.72 — 11.28 px above the column bottom (2560),
47.3 px clear of the footer rule (2596); was 58.7 px in build 7.

## Gates re-run from scratch (build 8)

- `run.py` (scratch build-copy first, then promoted): TOTAL 150
  (A2 47 / B1 71 / B2 32; by page 10/18/18/18/18/18/12/38), zero `!!`;
  model essay 98 words. SVG diff vs FIX3 build: ONLY p8-toets.svg
  differs; P1–P7 byte-identical. text.md diff vs FIX3 build: exactly
  line 1139, the one word.
- `freeze.py baseline`: 8/8 SVGs byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- `freeze.py diff`: added CJK 6 × U+3000 only (as build 7); added Latin
  449 (was 448: +1 is the new wrapped `meegezongen` node on P8).
  Word-level ⊆ check over all 394 added Latin strings: **0 unknown
  words** (356 pure-digit tokens are P8 key numbers, render-time
  compositions, excluded as in R2/R3).
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, keydiff=[137, 138]
  (expected translation keys; Q150 prints ✓ in both).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real run **0 flags, 0 NEW vs core**.
- `boxtitle_check.py`: 0 DEFECT, 1 OBSERVE (P4 inherited, +40.5 px).
- `spill_sweep.py`: 1 SPILL (P2 inherited, +7.77 px), 74 OBSERVE.
- `pdftotext` print vs web: byte-identical, plain 54,429 B each and
  `-layout` 116,187 B each. Word-multiset diff build 7 → build 8 on
  BOTH layers: only `haben` 1× → 0× and `hebben` 1× → 2×; no other
  token changed. (The plain/layout byte totals moved vs build 7
  because pdftotext reorders the P8 keys blocks after the reflow;
  content is identical apart from the one word.)
- D2 boundary scan: 0 Latin↔CJK adjacencies without a space on all 8 pages.
- `style_check.py`: rc=0; P8 min font 10.12 pt (≥ 9.75), all other pages
  11.62 pt; paper #fbfaf6 present; badges 144, no mismatches; VOL.4/5
  count 0; CJK chars in visible text 0.
- `pdf_edge_scan.py`: rc=0; 8 pages, 0 TOUCH, 0 NEAR.
- Full 150-key token-aware key-in-article check (R3's script, re-run on
  the new text.md): 146/150 present; misses exactly the adjudicated
  exceptions Q46 `1981`, Q59 `scoorde`, Q76 `winnen`, Q79 `delen`;
  Q150 N/A (open task, printed ✓).
- Fullwidth audit: `：` count 0, `（）` count 0 in text.md, all
  content*.py, and all 8 SVGs.
- `haben` sweep after re-render: 0× in text.md, 0× in all 8 SVGs, 0× in
  all content*.py, 0× in both PDF text layers. `hebben meegezongen`
  reads correctly on the P8 card (2× crop `crop-p8-q42-fix4.png` in
  scratch: note correct, clean 2-line wrap, no overlap with Q43).
- P8 baseline (measured): last key in document order Q150 y=2442.24;
  max-y key Q77 y=2548.72; footer rule y=2596, footer text y=2624;
  clearance 47.3 px (build 7: 58.7 px — see wrap note above).

## FIX3 fixes — all verified surviving intact

1. P1 numbers box: all four rows spaced before `(` in the P1 SVG
   (`niet haalt (die Frist`, `januari (der Rat`, `CDA (drei Parteien)`,
   `advies (Jetten` — each 1×); P1 SVG byte-identical to build 7.
2. P6 gloss box: `HINWEIS` node at x=1007.0 y=1389.48, separate U+3000
   node at x=1096.2, gloss baselines y=1389.48 / 1417.03 / 1444.58 /
   1472.13 (4 lines, the exact R3 numbers); P6-main ends y=1534
   (bottom 1560); P6 SVG byte-identical to build 7. The `de` drop
   before `minimumleeftijd` stands as R3 judged ACCEPTABLE — not re-added.
3. `Marquês` 0× in text.md, all content*.py, all 8 SVGs, and both PDF
   text layers; `José Marques` 1× in text.md.

## Render + web PDF

- Render lock: the queue was running fix-nl-en-marques-dec08 then
  fix-nl-es-marques-dec08 when this round started. Waited; the es
  holder finished and released at ~02:45:21Z. Claimed normally at
  02:45:37Z (pid 10130), ran `render.py`, released by deleting ONLY
  my owner.txt at 02:47:42Z. Lock directory left intact and empty
  (never removed).
- `render.py` exit 0 (8 cards + print PDF 20,278,467 B); print PDF
  renamed `De-Lucerna-VOL8.pdf` → `Lucerna-VOL8.pdf` (as build 7);
  `webpdf.py` exit 0 (1,562,199 B pre-slim); `flate_to_jpeg.py --quality
  80` slim → 435,618 B, all 8 images now DCTDecode (verified with
  pypdf: one per page), text byte-identical to print.
- Note: `convert`/`magick` is currently missing from this VM (ImageMagick
  wiped by a VM replacement); the P8 crop was made with PIL instead.

## Inherited adjudications — untouched, stand

- P2 SPILL +7.77 px, P4 boxtitle OBSERVE +40.5 px, keydiff=[137,138],
  three-way exceptions Q46/Q59/Q76/Q79, 5 TO-FILL — none touched.

## New SHAs (build 8)

- text.md: `4ab1bc703228a2c71f0d1a821e144986bc43dba9264fbd87be4c4533c3728c80` (56,568 B)
- print: `723cbbee3aab457140e04ac5f0145d2a540512a0eb190004a6d13c12549030a6` (20,278,467 B)
- web: `c9f94d0f852df3f956f874d29c4235fb7ce0fe3001ff97ce5d64c27216e33fe2` (435,618 B, slimmed)
- ABSTRACT.txt: unchanged `887f66700183a2baaff1a6e4d50cb8134cdd916d8df02417633123528f496bf4` (450 B)

Core-nl re-verified untouched after the run: text.md `aca27485…`,
print `d6ae1870…`, web `85b62728…`, ABSTRACT `ecbe357b…` — all match the
KIT-recorded values; core SVGs match the freeze baseline hashes.

Nothing published, committed, or pushed.
