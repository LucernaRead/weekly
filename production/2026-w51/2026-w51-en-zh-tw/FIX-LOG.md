# FIX LOG — W51 en-zh-tw E1–E4 cascade (build 3)

Edition `2026-w51-en-zh-tw` (English target × Chinese (Traditional)
reader, VOL.8). Core `core-en` build 7 (round-4 independent proofread
FINAL, 0 issues). Cascade agent: 2026-12-08.

## What was wrong

The core's build-5/6/7 fixes had not yet been ported to this edition
(last en-* edition pending):

- **E1** — "three days" for the Dec 16 → Dec 18 film openings (two days apart).
- **E2** — Ashes team news: the old sentence said Tongue replaced Wood;
  in fact Tongue replaced Gus Atkinson, and Wood was already out of the
  rest of the series (core build-5 F2, plus build-7 "already").
- **E3** — The third Test is a day Test with a red ball, not under lights.
- **E4** — Meta's 1,536,000 removed accounts are more than double 750,000.
- **P7** — CLEAN: the 8th golden sentence + attribution are whole in the
  middle column (quote y=2349.30/2382.67, attribution y=2437.04,
  x=538.5; drills column top clean). No orphan, no spacing fix needed.

## Pre-fix inventory (recorded before editing)

- `content34.py:17`: "open three days apart" + "Two films, three days — …"
- `content34.py:106`: "Josh Tongue comes in, and Mark Wood is out with
  a knee injury."
- `content34.py:117`: "played under lights — and the evening session …"
- `content56.py:17`: "That is double the 750,000 …"
- `content7.py:52`: "Two films, three days — and one very busy cinema."
- `content7.py:69`: Q102 stem "“Two ___, three days — …”" (instr 填空)
- No other `.py` occurrence of any old wording (full-edition grep).
- `ABSTRACT.txt`: no "three days" wording at all — the zh-tw abstract
  does not list the films — so NO abstract change (unlike en-de, whose
  abstract named the films). ABSTRACT.txt unchanged, 338 B, sha256
  `8c929b66769c69647c30b563e157fe1a89b777d251d26d27d147948d993d0ef9`.

## Fixes (content files only; svglib.py untouched)

Core build 7 and published sibling en-de agree verbatim on every fix
below (verified by `cmp` before rebuilding — no disagreement, no guess).

### E1 — "three days" → "two days" (4 places in .py)

- `content34.py:17` lede: `Two of the biggest films of the year open
  three days apart.` → `... open two days apart.`
- `content34.py:17` same-paragraph closing sentence: `Two films, three
  days — and one very busy cinema.` → `Two films, two days — and one
  very busy cinema.`
- `content7.py:52` golden sentence: same `three days` → `two days`.
- `content7.py:69` Q102 stem: `“Two ___, three days — and one very busy
  cinema.”` → `“Two ___, two days — and one very busy cinema.”`
  (Q102 key `films` unchanged; `instr="填空"` kept.)

### E2 — Ashes paragraph, whole-sentence replacement (content34.py:106)

- Old: `England have made one change: Josh Tongue comes in, and Mark Wood
  is out with a knee injury.`
- New: `England have made one change: Josh Tongue comes in for Gus
  Atkinson. Mark Wood is already out of the rest of the series with a
  knee injury.`
- Per the coordinator ruling 2026-12-07 19:41–19:43 UTC: full-sentence
  replacement to core build-7 wording (including "already"), not a
  partial edit. Byte-identical to core build-7 line 106 (verified with
  `cmp`).

### E3 — WHY ADELAIDE? box (content34.py:117)

- Old: `The third Test is played under lights — and the evening session
  is the hardest time to bat.`
- New: `The third Test is played in daylight, with a red ball — and the
  first session, in the Adelaide heat, is the hardest time to bat.`
- Byte-identical to core build-7 line 117.

### E4 — ban paragraph (content56.py:17)

- Old: `That is double the 750,000 it reported at the end of June.`
- New: `That is more than double the 750,000 it reported at the end of
  June.`
- Byte-identical to core build-7 line 17.

## Dependency check (before editing)

No exercise key or stem depends on the four fixed passages: registry
re-dumped from the edited sources (150 entries, 0 differ vs the
pre-fix registry); no key or note contains "three days", "Tongue",
"Wood", "Atkinson", "under lights" or "double". Q102 key `films`
unchanged. The only other "750,000" hits are quiz options (untouched).

## Rebuild

- `run.py` (scratch copy only): rc=0, zero warnings, TOTAL 150,
  MODEL 99 words. Flow ends identical to the build (P3-main 1665,
  P4-main 1345, P5-main 1345, P7-main 1787, P8-keys 2571/2560).
- SVG changes vs pre-fix baseline: p3, p4, p5, p7 only; p1, p2, p6, p8
  byte-identical. Text-node diff of the changed SVGs: exactly the four
  fixes plus re-wrapping, nothing else.
- `.text.md` regenerated from the sources: diff vs pre-fix is exactly
  6 lines (E1 lede, E2, E3, E4, golden sentence, Q102 stem). Registry
  keydiff vs core [150] (unchanged — translated Q150 writing label).
- Render lock `cascade-fix-en-zh-tw-e14`, claimed 06:38:24Z
  (1,075 MB available), render.py rc=0, webpdf.py rc=0, released
  cleanly 06:39:22Z. Lock waited through 2 holders
  (fix-ru-en-palladium, ru-fr-w51-cascade-fix); no other holder's lock
  touched; no stale-lock removal needed.
- Cards: 8 PNGs re-rendered; p3/p4/p5/p7 sizes changed, the other four
  re-rendered from byte-identical SVGs.

## Gates (all re-run on the rebuilt edition)

- `freeze.py baseline` (core build 7 self-reproduction): 8/8 SVGs
  byte-identical; core integrity intact.
- `freeze.py diff` core build 7 vs edition: TOTAL added CJK 1,701
  (per page 138/164/129/118/122/132/310/588), added Latin strings 185
  — substance byte-identical to the builder's build-2 freeze-diff.json.
  ADJUDICATED PASS: the four fixes restored the build-2 freeze state.
- `p8.py extract`: noted set 100/150 (same set as the build).
  `p8.py compare`: EXTRA_ONLY, missing=[], extra 26 (same list),
  keydiff=[150] — identical to the pre-cascade baseline.
  p8-test.svg byte-identical to pre-fix.
- P8 last key baseline measured in the rendered SVG (NOT flow cursor):
  y=2558.78 — identical to the independent proofreader's 2558.78;
  last ink row 2561, footer rule 2596, footer text 2624; 37.2 px clear.
- `occlusion_audit.py`: selftest OK, 0 flags.
- `checks.py`: PASS (8 golden sentences 2× each — the one expectation
  updated in the cascade scratch copy to the corrected "two days"
  wording; badge 1, footer 8, forbidden 0, TO-FILL 6 = core 6,
  "cover" 2 = core 2, page lines 1 each).
- `boxtitle_check.py`: 22 titles, 236 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- `spill_sweep.py`: 36 boxes, 161 candidates, 0 SPILL, 161 OBSERVE.
- `pdftotext` print vs web: byte-identical, 46,512 bytes (raw) and
  100,250 bytes (-layout). Web PDF carries a real text layer.
- Three-way key check: (a) registry vs core 149/150 — only Q150;
  (b) pdftotext parse 142/150 with missing [1, 11, 28, 46, 64, 82,
  100, 112] — proven parse artifact, threeway.log byte-identical to
  the builder's; (c) key-in-article: 150 checked, 0 missing.
- D2 watch (re-run on the new cards): 330 junctions; 30 read 0px,
  9 read 1px, 60 read 2px — identical distribution to the
  round-1-independent scan. All 39 gap≤1 crops viewed: distinct,
  non-touching glyphs in every case. Only differences vs the build's
  scan are the P4 re-wrap shifts (TO-FILL T4 junction y=1427.2 →
  1463.7; "讀第|4" y=1138.4 → 1168.5; one extra gap=2 left-bracket row
  for the same T4 box). No fix needed. (No standalone D3 script exists
  for this edition; the D2 re-scan is the D3 verification pass.)
- Sorted-multiset diff of print text pre → post: only the four fixes
  plus re-wrapped line fragments and the blank-line count shift
  (780 → 776); web diff identical; print/web sorted multisets
  identical. Nothing else changed.
- Old wording grep across all `.py` + `.text.md` + print/web raw and
  -layout text layers: 0 occurrences (`three days`, `under lights`,
  `evening session`, `That is double the`, `comes in, and Mark Wood`).
  New wording present in both text layers (E2 sentence split across
  pdftotext line fragments by column interleave, as expected; verified
  in the raw text, in the SVG text nodes, and on the P4 card).

## Printed verification (rendered PDFs, pdftotext + card views)

- Print PDF: `The-Lucerna-VOL8-en-zh-tw.pdf` — 17,518,496 B, sha256
  `fa7cfe3cbbfc77da16fbf42063283d941e7b8f3e3171df8a6a7fc2b12ae4d1be`
  (was 17,518,427 B,
  `1028d39efd08ac41147c8592e80c38a03ef3bc314defb6f7ead68ea1d5fff733`).
- Web PDF: `The-Lucerna-VOL8-en-zh-tw.web.pdf` — 2,127,148 B (< 7 MB),
  sha256 `22dad1fb10c6a3278bf39b137b3705262233dd22405232aebea83b275e1e9467`
  (was 2,127,078 B,
  `5c4307ef4edb8250735d16e0a33a7bdabd47567b9853992d194d7a40b5d01b90`).
- Text export: `2026-w51-en-zh-tw.text.md` — 50,457 B, sha256
  `4f2a3c74f53064347761eb4126a3178a77e88911d21ade407b75f95b84dd90e6`
  (was 50,371 B,
  `123fb4dfdc9e962fb43f7bf62565381eb6d696b386b0aef9f41178cda1f9aaf3`).
- ABSTRACT.txt: unchanged (see above).
- SVG sha256 (first 16 chars): p1 f6452927b33cc47a, p2 7f8879936384f958,
  p3 edb130465d386d49, p4 81bf82711f747786, p5 3e9b4b8da11aee34,
  p6 0f8413570b8b3d70, p7 bfa3f4cd809cb31c, p8 96141c3defd2ff939.
- P3 card viewed: "open two days apart" in the lede; closing "Two
  films, two days — and one very busy cinema." intact; TO-FILL T3
  intact; no overflow/overlap; footer clean.
- P4 card viewed: fixed Ashes sentence reads in full, reflow fits
  inside the column; WHY ADELAIDE? box reads in full and fits;
  TO-FILL T4/T5 intact; no overflow/overlap; footer clean.
- P5 card viewed: "That is more than double the 750,000 it reported
  at the end of June." reads in full, fits in the column; no
  overflow/overlap; footer clean.
- P7 card viewed: golden sentence "Two films, two days — and one very
  busy cinema." and Q102 "“Two ___, two days — and one very busy
  cinema.”" both read in full; 8th quote + attribution whole in the
  middle column; no overflow/overlap; footer clean.
- P8 card viewed: keys end clear of the footer ("102. films" in the
  P7 key list; Q80 "Young people are going online.", no "still").
  P8 SVG is byte-identical to pre-fix, so the card is unchanged from
  the round-1-independent viewing except for the re-render.
- TO-FILL ×6 all present and unfilled (T1–T6, incl. P2 weather).

## Note on the slim-print gate (flagged for the coordinator)

The brief's gate line names a slim print PDF (JPEG passthrough +
A4×150 q80, < 1 MB). No W51 production print PDF is slimmed — the
core build 7 (16,610,833 B) and every published en-* cascade
(including en-de, 16,618,039 B) ship the fat render.py output, and
the brief's own named step alone does NOT reach < 1 MB for this CJK
edition. Measured on a scratch copy of the rebuilt print PDF
(edition artifact untouched, text layer byte-identical in both cases):
jpeg passthrough → 1,428,782 B; passthrough + font_dedup →
679,121 B (< 1 MB). The edition's print PDF is left fat per the
uniform W51 pattern; the slim numbers above are recorded so the
coordinator can slim at insert time if desired.

## Status

All gates green. Rendered 2026-12-08 06:38–06:39Z. No commit, no push,
no change to the core. Ready for a FRESH full independent proofread —
round 2 (SOP §8 rule 4). Handoff to the coordinator.

## Files

- Cascade logs:
  `hidden_files/w51/scratch-fix-en-zh-tw-e14/` (apply_e14.py,
  svg-pre.sha, svg-post.sha, svg-post-edition.sha, svg-post-final.sha,
  svg-textdiff.txt, run-cascade.log, dump-cascade.log,
  registry-post.json, registry-pre.json, export_text.py,
  export-cascade.log, text-pre.md, print-pre.txt, web-pre.txt,
  print-pre-layout.txt, web-pre-layout.txt, render_driver.sh,
  render.log, freeze-base/, freeze-baseline.log, freeze-diff.json,
  freeze-diff.log, p8-extract.json/.log, p8-compare.json/.log,
  occlusion.log, checks.py, checks.log, boxtitle.log, spill.log,
  print.txt, web.txt, print-layout.txt, web-layout.txt,
  pre-sorted.txt, post-sorted.txt, web-pre-sorted.txt,
  web-post-sorted.txt, three_way_check.py, threeway.log,
  registry.json, d2_scan2.py, d2_scan.log, d2_small.json,
  d2_tight.json, d2_crops.py, d2_crops_tight.py, d2_crops.png,
  print-fat.pdf, print-slim.pdf, print-slim.txt, slim.log,
  print-slim-dedup.pdf, print-slim-dedup.txt, dedup.log,
  prefix-check/, build/)
- WEEKLY-KIT.md §3 refreshed to the post-cascade SHAs/sizes.
