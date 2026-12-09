# FIX3-LOG — 2026-w51-nl-zh-tw (Q48/Q124 answer keys A→B)

Edition: Dutch target, Traditional Chinese reader (VOL.8).
Core: `core-nl` (FINAL, proofread-round3 "Verdict: FINAL — 0 issues").
Fix agent: `fix-nl-zh-tw-q48-dec08`, 2026-12-09 ~03:03–03:20 UTC.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-zh-tw-q48-dec08/`
(all logs/scripts/crops there; nothing extra in the edition dir except this
file and the rebuilt products).
Core untouched throughout; every fix below is in-map / in this edition's
build sources only. Nothing published, committed, or pushed.

## Pre-fix verification (all matched before any edit)

- text.md `1d016efa4e8176a426db539f1bc4816355ecbd99e86cab7c4958a19730ab2f6c`
  (42,601 B)
- print `42a8b4f2fbe90063c52ea80ad6075c83b8fe2ad858630af141a4b57309841359`
  (21,796,886 B)
- web `928c460938d9ed1974ffa009e393077c649654981062933c0fad2f5dd3d0b143`
  (937,033 B, slimmed, 8 DCTDecode)
- ABSTRACT.txt `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a`
  (381 B, unchanged — still the same SHA after the fix)

## F3 — Q48 (P4) and Q124 (P8-B) answer keys A→B (R2 finding, verified)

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
    text.md:1012 "47. B · 48. A · ..." and text.md:1020
    "... 124. A · ...".
- **What changed (in-map only, 2 lines of build source):**
  - `content34.py:161` (Q48): key `"A"` → `"B"`, note
    `"費耶諾德客場 0–1 負於威廉二世"` →
    `"費耶諾德客場 1–0 負於威廉二世"`.
  - `content8.py:39` (Q124): same key `"A"` → `"B"` and same note
    correction.
  - Question options NOT changed: "A. 0–1 · B. 1–0 · C. 1–1" stays
    as written in both places.
  - Q47 stays B (registry + text.md + printed P8: "47. B — PSV 客場
    2–1 戰勝 AZ"); home-first convention intact.
  - Q62 ("Feyenoord won met 1–0 van Willem II. Waar of niet waar?",
    key "Niet waar") NOT touched: its note "費耶諾德 0–1 輸了" is a
    subject-first reading of the same loss and is not wrong; out of
    this fix's scope.
- **Core NOT touched:** `core-nl/content34.py:161` and
  `core-nl/content8.py:39` still key these `A` with the Simplified
  note `费耶诺德客场 0–1 负于威廉二世` (verified after the fix).
  The same error therefore persists in core-nl and in the other 10 nl
  editions; a sweep of those is for the parent/coordinator to decide —
  this fix's scope is nl-zh-tw only.
- **Rebuild impact:** `run.py` re-ran clean (TOTAL 150, 0 `!!`
  overflow; all 19 flow ends byte-identical to fix1, P8-keys ended
  y=2444 as before — no reflow). Only `svg/p8-toets.svg` changed
  (7/8 SVGs + registry SHA-check: only p8 differs); `registry.json`
  diff vs pre-fix is exactly 4 lines (Q48/Q124 keys + notes).
  `.text.md` re-exported from source + answers appended + validated;
  diff vs pre-fix is exactly 2 lines (line 1012: "48. A" → "48. B";
  line 1020: "124. A" → "124. B").
- **Render:** lock claimed attempt 1 at 03:09:59Z (free at claim time,
  no stale handling needed; released by trap 03:11:16Z; only
  `owner.txt` removed, lock directory untouched). Memory gate passed
  (983 MB available). `render.py` exit 0, `webpdf.py` exit 0.
  Web PDF slimmed with `flate_to_jpeg.py --quality 80`: 8 images
  swapped, 0 skipped, 2,063,606 → 937,025 B (45.4%). Print PDF NOT
  slimmed.

## Deliberate keydiff [48, 124] (same pattern as the pt Q98 fix)

`p8.py compare` vs core is CLEAN with keydiff=[48, 124, 137, 138]:
48/124 are this fix (core still keys them A — core untouched by
design); 137/138 are the inherited Simplified→Traditional Chinese-key
conversions. Registry compare vs core: keydiff=[48, 124, 137, 138,
150] (150 is the converted Q150 marker key, never printed). These are
deliberate, documented divergences from core — not regressions.

## Gates (all re-run from scratch on the fix3 render)

Logs in the scratch dir (`run-fix3.log`, `dump-reg-fix3.log`,
`textmd-fix3.log`, `append-fix3.log`, `append-validate-fix3.log`,
`render-fix3.log`, `slim-fix3.log`, `freeze-baseline-fix3.log`,
`freeze-diff-fix3.json/.log`, `adjudicate-freeze-fix3.log`,
`p8-extract-fix3.log`, `p8-extract-core-fix3.log`,
`p8-compare-fix3.json/.log`, `occlusion-selftest-fix3.log`,
`occlusion-fix3.json/.log`, `boxtitle-fix3.log`, `spill-fix3.log`,
`style-fix3.log`, `edge-fix3.log`, `eaten-space-fix3.log`,
`print-fix3.txt` / `web-fix3.txt`, `threeway-fix3.log`,
`compare-reg-fix3.log`, `check-nl-fix3.log`, `p8-baseline-fix3.log`).

- `freeze.py baseline` (core re-render): **8/8 SVGs byte-identical**.
- `freeze.py diff --strict-cjk`: exit 1 (expected for a zh-tw-reader
  edition). TOTAL added CJK characters: 996 (unchanged from fix1 —
  the note change is digits only). Added Latin strings: 12 by the
  tool's count (10 in fix1 + the 2 FIX3 key-prefix runs '48. B — ' /
  '124. B — ' on p8; the score-fragment run '1–0 ' is digit-only and
  not counted as Latin by the tool).
- Freeze adjudication (`adjudicate_freeze_fix3.py`): **PASS** — 0
  unexplained added / 0 unexplained removed. Latin pattern OK:
  8× 'LUCERNA ' footer split + Q105 merged run + P4 name-fix run +
  FIX3 runs '48. B — ' / '124. B — ' / '1–0 ' (13 strings by the
  adjudicator's own no-CJK count, the 13th being '1–0 ').
- `p8.py extract --total 150`: core 150/150 noted, edition 150/150
  noted. `p8.py compare`: **CLEAN**, missing=[] extra_count=0
  uncertain=[] keydiff=[48, 124, 137, 138].
- `occlusion_audit.py`: **0 flags, NEW vs core: 0** (selftest OK).
- `boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** — P4 "SPEELRONDE 16:
  NOG ONBEKEND" +40.5 px, inherited from core (same value in core-nl).
  Extends into blank margin; overlaps nothing.
- `spill_sweep.py`: **1 SPILL, 90 OBSERVE** — the SPILL is the P2
  facts-box last line ("lijnnummers IC, ICD en S.", +7.77 px below
  the box bottom), identical at identical coordinates in core-nl;
  lands on plain white paper, overlaps nothing (P2 card viewed in
  fix1; unchanged by this fix).
- `style_check.py` (print PDF + svg): rc 0. P8 min font 10.12 pt;
  paper #fbfaf6 present; badges 144 total, no mismatches; badge
  non-ASCII hits none. Fills outside palette are the same chart/photo
  tones as fix1.
- `pdf_edge_scan.py`: **8 pages, 0 TOUCH, 0 NEAR** (min ink distance
  to any edge ≥ 35.3 pt).
- D2 eaten-space scan (`eaten_space_fix3.py`, argv-driven copy of the
  fanout scanner — the fanout copies hardcode their edition dir, so
  this copy takes the edition dir + PDF names as argv): print
  **0 EATEN**, web **0 EATEN**, sets identical, align ratio 1.0000,
  intended Latin↔CJK spaces 324. D2 fix verified working.
- Web PDF text layer: `pdftotext -layout` print vs web
  **byte-identical** (113,174 bytes each; stripped-whitespace md5
  9e49959f5282901521d322cb85059fdd both; 792 non-empty lines each).
  Both PDFs 8 pages, 1462.5×2025 pt.
- Three-way key check (`threeway_fix3.py`): **PASS** — (a) registry
  keydiff vs core [48, 124, 137, 138, 150], type diffs [];
  (b) printed keys 1..149 in the P8 answers block 149/149
  (whitespace-insensitive: fitz no-layout text wraps the long CJK
  sentence keys Q137/Q138 mid-sentence); Q48 prints '48. B', Q124
  prints '124. B', stale '48. A' / '124. A' absent from the answers
  block; (c) key-in-article 59/64, misses {42, 45, 46, 59, 85} — all
  accounted for by check_nl.py's adjudication (Q42 INFLECTION, Q45
  cross-page, Q46/Q85 COMPUTED, Q59 SUPPLIED).
- Registry compare (`compare_reg_fix3.py`): **PASS** — page/level/
  type diffs [], keydiff [48, 124, 137, 138, 150].
- `check_nl.py` (source checks): **PASS** — entries/registry
  alignment 150/150; gloss 35/35; P7 quotes 8/8; P6 chart bars
  [164.0, 116.0, 72.0, 48.0]; key-in-article 137 PASS, 0 MISS,
  2 COMPUTED (Q46 '1981', Q85 '70'), 10 ADJUDICATED, 1 EXEMPT
  (Q150), 0 UNCERTAIN. Identical to fix1.
- P8 last-line baseline (real PDF span origins): last content
  baseline y_pdf=1913.48 pt → y_svg=2551.30 px, text '115. A —',
  ≤2560 (8.7 px clearance); footer baseline y_svg=2624.00 px;
  gap footer−last = 72.70 px. Answer font min 10.125 pt = 13.50 px.
  Identical to fix1 — the key change moved nothing.

## Content confirmations

- Key change in every layer: registry.json (Q48/Q124 key B, new
  note), `.text.md` appendix (lines 1012/1020), P8 SVG (p8 extract
  keydiff), print PDF answers block ("48. B — 費耶諾德客場 1–0
  負於威廉二世", "124. B — ..."), web PDF (byte-identical text to
  print). P4 question stems unchanged (options A. 0–1 · B. 1–0 ·
  C. 1–1 as written).
- F2 Marquês fix survives: `Marquês` 0× / `José Marques` 1× in
  text.md, content34.py, P4 SVG, print PDF text layer, web PDF text
  layer.
- 5 TO-FILL preview items (KIT §TO-FILL) all still present as
  previews: Top 2000 top-10 preview ("De top 10 zelf stond bij het
  ter perse gaan nog niet vast…"), full-list Mon 14 Dec preview,
  Belastingplan Tue 15 Dec preview, matchday-16 box ("SPEELRONDE 16:
  NOG ONBEKEND"), reader-letters example (Joris) + disclosure. (The
  literal string "TO-FILL" never appears in edition content — 0 in
  the pre-fix text.md too; only a code comment in content34.py:131
  uses it.)
- Zero Simplified leakage: 0 non-identity map old sides remain in
  `.text.md` or any SVG (255 rules; the 24 identity rules where
  old == new are not leakage).
- Q105 ASCII colon: P8 answers print "105. zullen — wij + zullen:
  zullen horen" (ASCII colon) in both PDFs and the P8 SVG. The 15
  fullwidth colons in `.text.md` are all legitimate Traditional
  Chinese punctuation inside Chinese prose; every fullwidth-colon run
  in all 8 SVGs was inventoried — all Chinese prose, zero inside any
  Dutch fragment.
- Visual proofread (2× PIL crops, `qc/` in scratch): P8 "48. B —
  費耶諾德客場 1–0 負於威廉二世" and "124. B — ..." render cleanly
  with correct keys/notes and no reflow damage (neighbours 47/49/50
  and 123/125/126 all clean); P4 Q48 stem renders cleanly with
  options unchanged. (No `convert`/`magick` on this VM — PIL used
  for crops; nothing installed.)

## Files (SHA-256, lowercase) — FIX3 final

This edition (rendered 2026-12-09 03:10–03:11 UTC, web slimmed after):

- Print `Lucerna-VOL8-nl-zh-tw.pdf` (21,796,880 B):
  `f12dc45f7beabbe81f2359682e2fa1d6656c6a9002f8863a0d7a14f4996a0d34`
- Web `Lucerna-VOL8-nl-zh-tw.web.pdf` (937,025 B, slimmed, 8 DCTDecode):
  `728a5793b284e904d61957a176917b1c0cc367ad2c8d617bfd7acef41fdfb8ca`
  (pre-slim: 2,063,606 B,
  `2c0ab05894b0cf54750838114c0321aacec3768c38d626aba05b84d41474b4e8`)
- Text `2026-w51-nl-zh-tw.text.md` (42,601 B):
  `700caee7bf69b5a750cd31b3ca9a96dfc2d84d48ef2b8ff9f52fe4e4bfad7842`
- ABSTRACT `ABSTRACT.txt` (381 B, unchanged):
  `0d94c8a563e464b5e17f29ac95ab63aa752a26fc7281e691499e9706c76b692a`

Superseded fix1 render (do not ship): print 21,796,886 B
`42a8b4f2fbe90063c52ea80ad6075c83b8fe2ad858630af141a4b57309841359`,
web (slimmed) 937,033 B
`928c460938d9ed1974ffa009e393077c649654981062933c0fad2f5dd3d0b143`,
text 42,601 B
`1d016efa4e8176a426db539f1bc4816355ecbd99e86cab7c4958a19730ab2f6c`.

Other files changed in the edition dir: `content34.py` (1 line),
`content8.py` (1 line), `registry.json` (Q48/Q124 keys + notes),
`svg/p8-toets.svg` (only SVG changed), `cards/*.png` (re-rendered;
only p8 content differs), this file. Nothing else modified:
FIX-LOG.md, WEEKLY-KIT.md (fix1 record — its SHAs are superseded by
this file), ABSTRACT.txt, proofreads, build sources otherwise
untouched. WEEKLY-KIT.md was deliberately NOT updated (task: nothing
else in the edition dir modified).
