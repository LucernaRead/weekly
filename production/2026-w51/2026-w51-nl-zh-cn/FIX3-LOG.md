# FIX3-LOG — 2026-w51-nl-zh-cn (Q48/Q124 answer keys A→B)

Edition: Dutch target, Simplified Chinese reader (VOL.8).
Core: `core-nl` (FINAL, proofread-round3 "Verdict: FINAL — 0 issues").
Fix agent: `fix-nl-zh-cn-q48-dec08`, 2026-12-09 ~06:20–07:00 UTC.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-zh-cn-q48-dec08/`
(all logs/scripts/crops there; nothing extra in the edition dir except this
file and the rebuilt products).
Core untouched throughout; every fix below is in-map / in this edition's
build sources only. Nothing published, committed, or pushed.
No git operations, no lint --write, no index.json edits. No disk-quota
errors encountered (46 GB free at start, 45 GB at end).

## Pre-fix verification (all matched before any edit)

| File | Size | SHA-256 |
|---|---|---|
| Text `2026-w51-nl-zh-cn.text.md` | 42,602 B | `2e0e0bd35b49df7e419ea9a5fa1ebab90bf6f7bcbdc4cba614e6affcf8878155` |
| Print `Lucerna-VOL8-nl-zh-cn.pdf` | 21,735,659 B | `e160e33a607d08857beee069f3c6432646d697b90c6bf01a22c4230ee024055d` |
| Web `Lucerna-VOL8-nl-zh-cn.web.pdf` | 1,933,864 B | `c52fcadbe45625bff27e6b36db6c9e50a7a87e9c42de749d9e4803a5d77a5ef8` |
| `ABSTRACT.txt` | 381 B | `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c` |

These are exactly the FIX2 post-fix SHAs. Latest proofread is
`proofread-round3-independent.md` (Verdict: FINAL — 0 issues).
Pre-fix state as expected: Q48/Q124 keys `A` with note
`费耶诺德客场 0–1 负于威廉二世`; `Marquês` 0× / `Marques` 1× in
`content34.py`, `text.md` and all 8 SVGs (FIX2 name fix survives).

## F3 — Q48 (P4) and Q124 (P8-B) answer keys A→B (genuine error, core-nl source)

- **Issue:** both keys were `A` (0–1); the correct answer is `B` (1–0).
- **Evidence (re-verified from the edition itself before fixing):**
  - Article (text.md:435, content34.py:121): "Feyenoord verloor
    verrassend met 1–0 bij hekkensluiter Willem II" — standard
    home-first notation, i.e. Willem II 1, Feyenoord 0, Feyenoord lost.
  - Question (text.md:473 and :915, options unchanged): "Feyenoord
    verloor bij Willem II met... A. 0–1 · B. 1–0 · C. 1–1" — the
    answer matching the article is B (1–0); key A (0–1) would mean a
    Feyenoord win, contradicting "verloor".
  - Proof inside the edition alone: sibling Q47 is keyed B following
    the article's literal home-first score ("PSV won … bij AZ: 1–2",
    text.md:433/471); Q49 is likewise keyed literally ("Ajax won met
    4–0", key B). No single notation makes both Q47's key (B) and
    Q48's key (A) right — Q48 was the odd one out.
  - P8 answer-key summary lines confirmed the wrong keys pre-fix:
    text.md:1013 "47. B · 48. A · ..." and text.md:1021
    "... 124. A · ...".
- **What changed (in-map only, 2 lines of build source):**
  - `content34.py:161` (Q48): key `"A"` → `"B"`, note
    `"费耶诺德客场 0–1 负于威廉二世"` →
    `"费耶诺德客场 1–0 负于威廉二世"` (digits flipped only, wording
    and en-dash style kept — exactly the nl-zh-tw FIX3 form).
  - `content8.py:39` (Q124): same key `"A"` → `"B"` and same note
    correction.
  - Question options NOT changed: "A. 0–1 · B. 1–0 · C. 1–1" stays
    as written in both places.
  - Q47 stays B (registry + text.md + printed P8: "47. B — PSV 客场
    2–1 战胜 AZ"); home-first convention intact.
  - Q62 ("Feyenoord won met 1–0 van Willem II. Waar of niet waar?",
    key "Niet waar", note "错：费耶诺德 0–1 输了，不是赢了") NOT
    touched: its note is a subject-first reading of the same loss
    and is not wrong; out of this fix's scope.
- **Core NOT touched:** `core-nl/content34.py:161` and
  `core-nl/content8.py:39` still key these `A` with the Simplified
  note `费耶诺德客场 0–1 负于威廉二世` (verified after the fix).
  The same error therefore persists in core-nl and in the other nl
  editions; a sweep of those is for the parent/coordinator to decide —
  this fix's scope is nl-zh-cn only.
- **Rebuild impact:** `run.py` re-ran clean (TOTAL 150, 0 `!!`
  overflow; P8-keys ended y=2444 as before — no reflow). Only
  `svg/p8-toets.svg` changed (7/8 SVGs byte-identical to pre-fix).
  `registry.json` diff vs pre-fix is exactly 4 lines (Q48/Q124 keys +
  notes). `.text.md` re-exported from source + answers appended +
  validated; diff vs pre-fix is exactly 2 lines (line 1013: "48. A" →
  "48. B"; line 1021: "124. A" → "124. B"). Note: `run.py` does NOT
  write `registry.json` — it is written by `dump_reg_fix3.py` (same
  as nl-zh-tw FIX3); the fresh text.md export dropped one blank line
  before `## Answers`, restored per the FIX2 precedent so the shipped
  diff is exactly the two key lines.
- **Render:** lock claimed attempt 119 at 06:33:58Z after queueing
  behind the sibling Q48 fix agents (nl-es, nl-ru, nl-de, nl-ja in
  that order; 5 s polling, no stale handling needed; released by trap
  06:36:48Z; only `owner.txt` removed, lock directory untouched).
  Memory gate passed. `render.py` exit 0, `webpdf.py` exit 0.
  Web PDF slimmed with `tools/flate_to_jpeg.py --quality 80`: 8 images
  swapped, 0 skipped, 1,933,857 → 807,276 B (41.7%). Print PDF NOT
  slimmed.

## Deliberate keydiff [48, 124] — deviation from the brief's expectation, verified

The brief expected `p8.py compare` CLEAN with keydiff=[48,124] plus
inherited [137,138]. The actual result is **keydiff=[48, 124] only** —
and that is correct for zh-cn, not a miss. The [137,138] inheritance
comes from the nl-zh-tw precedent, where the Simplified→Traditional
conversion changed those sentence keys. For nl-zh-cn, core and edition
share the same Simplified keys: Q137/Q138/Q150 are byte-identical
between `registry.json` and the core registry (verified before the
fix), so there is nothing inherited to differ. `compare_reg_fix3.py`
likewise reports keydiff [48, 124], page/level/type diffs [].
`threeway_fix3.py` also uses an identity type map for the same reason
(core and edition types are both Simplified); the Traditional TYPEMAP
copied from zh-tw was corrected before running.

## Web PDF slim verification (pre-slim 734b85cb… vs slimmed 9eb7be91…)

- Text: `pdftotext -layout` print vs slimmed web **byte-identical**
  (113,174 bytes each); pre-slim vs slimmed web plain AND layout both
  byte-identical — the slim changed zero text. Plain (no-layout)
  print vs web differs by exactly **one `\n`** (52,198 vs 52,197
  bytes): an extraction-order artifact of the masthead furniture
  (webpdf puts "De Lucerna / 荷兰语周报 / VOL.8" first, print puts
  "VOL.8 / ELKE WEEK…" first); every character is otherwise identical.
  Same one-newline difference exists between the print and the
  pre-slim web PDF, so it is a webpdf characteristic, not a slim
  artifact. The -layout comparison is the gate (as in FIX2).
- Render diff (100 dpi, mean absolute pixel difference / 255):
  pre-slim web vs slimmed web worst **0.000337 ≤ 0.0005** (p7 worst,
  p1 0.000210, rest ≤ 0.000143). Print vs slimmed web worst 0.001142
  is the webpdf downscale effect (pre-existing: the same comparison
  against the FIX2 web PDF gives the same order), not the slim.
- P8 keys present in slimmed web text layer: "48. B — 费耶诺德客场
  1–0 负于威廉二世" 1×, "124. B — …" 1×, stale "48. A"/"124. A" 0×.
  Installed web PDF: 8 images, all DCTDecode.

## Gates (all re-run from scratch on the fix3 render)

Logs in the scratch dir (`run-fix3.log`, `dump-reg-fix3.log`,
`textmd-fix3.log`, `append-fix3.log`, `append-validate-fix3.log`,
`render-fix3.log`, `slim-fix3.log`, `run-gates-fix3.stdout.log`,
`run-fix3b.log`, `check-nl-fix3.log`, `freeze-baseline-fix3.log`,
`freeze-diff-fix3.json/.log`, `adjudicate-freeze-fix3.log`,
`p8-extract-fix3.log`, `p8-extract-core-fix3.log`,
`p8-compare-fix3.json/.log`, `occlusion-selftest-fix3.log`,
`occlusion-fix3.json/.log`, `boxtitle-fix3.log`,
`boxtitle-core-fix3.log`, `spill-fix3.log`, `spill-core-fix3.log`,
`style-fix3.log`, `edge-fix3.log`, `eaten-space-fix3.log`,
`print-final-fix3.txt` / `web-final-fix3.txt`,
`textlayer-fix3.log`, `p8-baseline-fix3.log`,
`threeway-fix3.log`, `compare-reg-fix3.log`,
`content-confirm-fix3.log`, `qc/` review images + crops).

- `run.py` in a scratch copy of the edition dir: exit 0,
  **TOTAL 150**, 0 `!!`; all 8 regenerated SVGs **byte-identical**
  to the edition SVGs.
- `check_nl.py` (source checks): **PASS** — entries/registry
  alignment 150/150; gloss 35/35; P7 quotes 8/8; P6 chart bars
  [164.0, 116.0, 72.0, 48.0]; key-in-article 137 PASS, 0 MISS,
  2 COMPUTED (Q46 '1981', Q85 '70'), 10 ADJUDICATED, 1 EXEMPT
  (Q150), 0 UNCERTAIN; cross-page items [32, 33, 45, 77] as R1/R2.
- `freeze.py baseline` (core re-render): **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged.
- `freeze.py diff --strict-cjk`: exit 1 (expected for a zh-cn-reader
  edition). TOTAL added CJK characters: 144 = 18/page × 8, all the
  footer map rule, 0 unexplained. Added Latin strings: 12 by the
  tool's count (10 in FIX2 + the 2 FIX3 key-prefix runs '48. B — ' /
  '124. B — '; the score-fragment run '1–0 ' is digit-only and not
  counted as Latin by the tool).
- Freeze adjudication (`adjudicate_freeze_fix3.py`): **PASS** — 0
  unexplained added / 0 unexplained removed. Latin pattern OK:
  8× 'LUCERNA ' footer split + Q105 merged run + P4 name-fix run +
  FIX3 runs '48. B — ' / '124. B — ' / '1–0 ' (13 strings by the
  adjudicator's own no-CJK count). Two adaptations from the zh-tw
  copy were needed and are documented in the script: the zh-cn
  fanout `map.json` is a bare list of `[file, old, new, count]`
  records (zh-tw's was a dict), and the FIX2 P4 name-fix runs are
  allowed explicitly because the fanout map predates FIX2 (the
  rename itself is verified independently: Marquês 0× / Marques 1×
  everywhere, FIX2-LOG + R3 FINAL).
- `p8.py extract --total 150`: core 150/150 noted, edition 150/150
  noted. `p8.py compare`: **CLEAN**, missing=[] extra_count=0
  uncertain=[] keydiff=[48, 124].
- `occlusion_audit.py`: **0 flags, NEW vs core: 0** (selftest OK).
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4 "SPEELRONDE 16:
  NOG ONBEKEND" +40.5 px, inherited from core (core-nl itself
  reports the same item as 1 DEFECT — the DEFECT/OBSERVE difference
  is the known tool-baseline artifact, not a page difference).
  Extends into blank margin; overlaps nothing.
- `spill_sweep.py`: **1 SPILL, 90 OBSERVE** — the SPILL is the P2
  facts-box last line ("lijnnummers IC, ICD en S.", +7.77 px below
  the box bottom), identical at identical coordinates in core-nl;
  lands on plain white paper, overlaps nothing (P2 card viewed in
  this round; unchanged by this fix).
- `style_check.py` (print PDF + svg): rc 0. P8 min font 10.12 pt;
  paper #fbfaf6 present; badges 144 total, no mismatches; badge
  non-ASCII hits none. Fills outside palette are the same chart/photo
  tones as FIX2.
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** (min ink distance
  to any edge ≥ 35.3 pt).
- D2 eaten-space scan (`eaten_space_fix3.py`): print **0 EATEN**, web
  **0 EATEN**, sets identical, align ratio 1.0000, intended
  Latin↔CJK spaces 324. D2 fix verified working.
- Web PDF text layer: `pdftotext -layout` print vs web
  **byte-identical** (113,174 bytes each). Both PDFs 8 pages,
  1462.5×2025 pt. (Plain-text note: see "Web PDF slim verification"
  above — one-newline extraction-order difference only.)
- Three-way key check (`threeway_fix3.py`): **PASS** — (a) registry
  keydiff vs core [48, 124], type diffs []; (b) printed keys 1..149
  in the P8 answers block 149/149; Q48 prints '48. B', Q124 prints
  '124. B', stale '48. A' / '124. A' absent from the answers block;
  (c) key-in-article 59/64, misses {42, 45, 46, 59, 85} — all
  accounted for by check_nl.py's adjudication (Q42 INFLECTION, Q45
  cross-page, Q46/Q85 COMPUTED, Q59 SUPPLIED).
- Registry compare (`compare_reg_fix3.py`): **PASS** — page/level/
  type diffs [], keydiff [48, 124].
- `check_nl.py` (source checks): **PASS** (see above).
- P8 last-line baseline (real PDF span origins): last content
  baseline y_pdf=1913.48 pt → y_svg=2551.30 px, text '115. A —',
  ≤2560 (8.7 px clearance); footer baseline y_svg=2624.00 px;
  gap footer−last = 72.70 px. Answer font min 10.125 pt = 13.50 px.
  Identical to FIX2 — the key change moved nothing.

## Content confirmations

- Key change in every layer: registry.json (Q48/Q124 key B, new
  note), `.text.md` appendix (lines 1013/1021), P8 SVG (p8 extract
  keydiff), print PDF answers block ("48. B — 费耶诺德客场 1–0
  负于威廉二世", "124. B — ..."), web PDF (byte-identical text to
  print). P4 question stems unchanged (options A. 0–1 · B. 1–0 ·
  C. 1–1 as written).
- F2 Marquês fix survives: `Marquês` 0× / `José Marques` 1× in
  text.md, content34.py, P4 SVG, print PDF text layer, web PDF text
  layer.
- Q105 ASCII colon: P8 answers print "105. zullen — wij + zullen:
  zullen horen" (ASCII colon) in both PDFs and the P8 SVG.
- Q150 appendix: text.md:1021 ends `150. ✓ 范文见本版 H 区（98 词）`.
- Q47 stays B; Q62 stays "Niet waar" with its subject-first note.
- Visual proofread (all 8 cards viewed at review scale, `qc/` in
  scratch): no overflow, no overlap, no clipped footer on any page.
  P8 2× crops: "48. B — 费耶诺德客场1–0 负于威廉二世" and "124. B —
  …" render cleanly with correct keys/notes and no reflow damage
  (neighbours 47/49/50 and 123/125/126 all clean); P4 Q48 stem
  renders cleanly with options unchanged. Note (pre-existing, not
  introduced by this fix): in the P8 answers the space between a CJK
  run and a following digit run renders ~0 px wide ("客场1–0",
  "阿贾克斯4–0", "年龄14 岁") — the space character is present in
  the SVG/text layer (pdftotext shows "客场 1–0", D2 scan 0 EATEN)
  and the same junction appears in the untouched Q47/Q49/Q62 notes
  and in the pre-fix render; it is the P8 layout's normal
  run-joining, not a missing character.
- A `__pycache__` created in the edition dir by gate-tool imports
  was removed again afterwards; the 4 SHAs were re-verified after
  removal and still match §0 below.

## Files (SHA-256, lowercase) — FIX3 final

This edition (rendered 2026-12-09 06:34–06:36 UTC, web slimmed after):

- Print `Lucerna-VOL8-nl-zh-cn.pdf` (21,735,652 B):
  `215226737aba6182c259d6d9dbd426dd1417af463091c3ccdfe145eac44cc11c`
- Web `Lucerna-VOL8-nl-zh-cn.web.pdf` (807,276 B, slimmed, 8 DCTDecode):
  `9eb7be91dbcfeecac64baea40f8bdb5eba50fd95260ecc35abd7782655ce9b3e`
  (pre-slim: 1,933,857 B,
  `734b85cbff01fc366900d043c37968523a02ef3ce4d049401d93570df1b6b015`)
- Text `2026-w51-nl-zh-cn.text.md` (42,602 B):
  `7cd633be0efc0b13b82f14a7210476990ad9738d75b2188f984821635a80048b`
- ABSTRACT `ABSTRACT.txt` (381 B, unchanged):
  `077f5d73fb40fdb546e64b1ca75e2910e68c3538f61aac337213e28a5243371c`

Superseded FIX2 render (do not ship): print 21,735,659 B
`e160e33a607d08857beee069f3c6432646d697b90c6bf01a22c4230ee024055d`,
web (unslimmed) 1,933,864 B
`c52fcadbe45625bff27e6b36db6c9e50a7a87e9c42de749d9e4803a5d77a5ef8`,
text 42,602 B
`2e0e0bd35b49df7e419ea9a5fa1ebab90bf6f7bcbdc4cba614e6affcf8878155`.

Other files changed in the edition dir: `content34.py` (1 line),
`content8.py` (1 line), `registry.json` (Q48/Q124 keys + notes),
`svg/p8-toets.svg` (only SVG changed), `cards/*.png` (re-rendered;
p8 content differs by 29 bytes, the other 7 verified byte-identical
via a deterministic re-render check of p1), this file. Nothing else
modified: FIX-LOG.md, FIX2-LOG.md, WEEKLY-KIT.md (FIX2 record — its
SHAs are superseded by this file), ABSTRACT.txt, proofreads, build
sources otherwise untouched. WEEKLY-KIT.md was deliberately NOT
updated (task: nothing else in the edition dir modified).
