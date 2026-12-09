# FIX3-LOG — W51 nl-ru, Q48/Q124 answer keys A→B (Feyenoord lost 1–0 at Willem II)

- Agent: `fix-nl-ru-q48-dec08`
- Tijd: 2026-12-09 ~06:22–06:36 UTC
- Aanleiding: genuine error in the edition (core-nl source): Q48 and Q124 keyed
  `A` (0–1) for Feyenoord's loss at Willem II. The Dutch article says Feyenoord
  "verloor … met 1–0 bij … Willem II" — home-first score (Willem II 1,
  Feyenoord 0) — so the correct key is `B` and the correct note uses 1–0.
  Precedent: nl-zh-tw FIX3 did exactly this (key B, note 1–0) and passed R3 FINAL.
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ru-q48-dec08/`
  (`pre-fix-verify.log`, `run-fix3.log`, `dump-reg-fix3.log`,
  `dump-reg-core-fix3.log`, `textmd-fix3.log`, `append-fix3.log`,
  `append-validate-fix3.log`, `render-fix3.log`, `render_driver_fix3.sh`,
  `slim-fix3.log`, `render-diff-fix3.log`, `freeze-baseline-fix3.log`,
  `freeze-diff-fix3.json/.log`, `freeze-adjudicate-fix3.log`,
  `p8-extract-fix3.log`, `p8-extract-core-fix3.log`, `p8-compare-fix3.json/.log`,
  `occlusion-fix3.json/.log`, `boxtitle-fix3.log`, `spill-fix3.log`,
  `style-fix3.log`, `edge-fix3.log`, `eaten-space-fix3.log`,
  `p8-baseline-fix3.log`, `check_ru-fix3.log`, `compare-reg-fix3.log`,
  `print-fix3.txt`, `web-fix3.txt`, `web-preslim-fix3.txt`, `print-final.txt`,
  `web-final.txt`, `post-fix-verify.log`, `textmd-before-fix.md`,
  `registry-before-fix.json`, `textmd-new.md`, `web-preslim.pdf`,
  `web-slimmed.pdf`, `build/` — the scratch build copy, `core-copy/` —
  the scratch core copy).
- Werkwijze: two-line edit via exec-Python replacement, asserted exact 1× in
  the edition dir; `run.py`, registry dump and text.md export ran only in the
  scratch build copy; render ran under the lock in the build copy; products
  copied back into the edition dir. Core (`core-nl`) untouched — it still keys
  Q48/Q124 `A` with the Chinese note (verified after the fix). Geen commit,
  geen push, geen lint --write, geen index.json-edit.

## Pre-fix SHA verification (all 4 matched FIX2's final table before any change)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,563 B | `40ceeed11dfdbc747c1dcb726d11a3afa3e42e6d7ad6052b1905c810b529691f` |
| `Lucerna-VOL8.pdf` (print) | 20,908,292 B | `ffcae66568c6589f15e5ac5c7c2c082cf91b007156b4a2348f5499f2e78150e3` |
| `Lucerna-VOL8.web.pdf` (web, slimmed) | 591,677 B | `4f7a922ff8fdfeee528fb01bd61f398bcbfb189f96cf008597b1a4c6dd78a93a` |
| `ABSTRACT.txt` | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

Pre-fix state matched the brief exactly, verified on disk before editing:

- `content34.py:161` (Q48): key `"A"`, note `"«Фейеноорд» — 0:1 на выезде"`.
- `content8.py:39` (Q124): key `"A"`, note `"«Фейеноорд» — 0:1 на выезде"`.
- text.md:435: "Feyenoord verloor verrassend met 1–0 bij hekkensluiter Willem II."
- text.md answers: line 1012 "48. A", line 1020 "124. A"; Q47 "B" (stays).
- `Marquês` 0× / `José Marques` 1× in text.md, content34.py, all 8 SVGs,
  print PDF text layer, web PDF text layer — already fixed by FIX2, no
  re-fix needed in this round.
- Latest proofread: `proofread-round3-independent.md`, verdict FINAL — 0 issues
  (on the FIX2 build); FIX-LOG.md / FIX2-LOG.md read.
- Q62 (`content34.py:195–196`, "Feyenoord won met 1–0 van Willem II. Waar of
  niet waar?", key "Niet waar", note "«Фейеноорд» проиграл 0:1") — subject-first
  reading of the same loss, not wrong, untouched per brief.

## The fix (in-map, this edition only)

- `content34.py:161` (Q48): key `"A"` → `"B"`, note
  `"«Фейеноорд» — 0:1 на выезде"` → `"«Фейеноорд» — 1:0 на выезде"`
  (exact 1× replacement, asserted; only the score digits flipped, wording and
  colon style kept).
- `content8.py:39` (Q124): same key `"A"` → `"B"` and same note correction
  (exact 1× replacement, asserted).
- Question options NOT changed: "A. 0–1 · B. 1–0 · C. 1–1" stays as written
  in both places (P4 stem and P8 stem).
- Q47 stays B (registry + text.md + printed P8: "47. B — ПСВ выиграл на выезде
  у АЗ со счётом 2:1"); home-first convention intact.
- Q62 NOT touched (see above).
- `registry.json` regenerated from the fixed sources (`dump_reg_fix3.py`,
  same one-process dump as `run.py`): diff vs pre-fix is exactly 4 lines
  (Q48/Q124 keys + notes).
- Re-exported `2026-w51-nl-ru.text.md` from the fixed source
  (`textmd_nl.py` + `append_answers.py`, label `Страница {}`;
  `--validate` OK, 150 entries). Diff old vs new text.md: exactly 2 lines
  (line 1012: "48. A" → "48. B"; line 1020: "124. A" → "124. B").
- Rebuilt SVGs in the scratch build copy (`run.py` rc=0, TOTAL 150,
  0 `!!` overflow; A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38;
  model essay 98 words — identical distribution to FIX2/R2/R3).
  SVG compare vs shipped: 7/8 byte-identical; only `p8-toets.svg` differs
  (the answers block). New P8 SVG installed into the edition dir.

## Render (lock protocol followed)

- Lock was held in turn by sibling Q48 fix agents (`fix-nl-fr-q48-dec08`,
  then `fix-nl-es-q48-dec08`); waited with the 5 s waiter
  (`render_driver_fix3.sh`, adapted from the FIX2 driver). Claimed attempt 33
  at 2026-12-09T06:28:04Z (2,643 MB available); `render.py` exit=0
  (06:28:49Z), `webpdf.py` exit=0 (06:29:16Z); products copied to the edition
  dir; lock released via trap (deleted ONLY `owner.txt`; the lock directory
  left intact).
- `run.py` was never run in the edition dir and never while holding the lock
  (scratch build copy only, same pattern as FIX2/R3).

## Web PDF slimming (flate_to_jpeg, q80)

- Filter count in the re-rendered (pre-slim) web PDF: **DCTDecode 0,
  FlateDecode 8 image XObjects** (raw `FlateDecode` occurrences 122 overall,
  incl. content streams; `pdfimages -list` shows all 8 images `image` enc).
- `flate_to_jpeg.py --quality 80`: swapped 8/8, skipped 0, already-JPEG 0.
  1,718,287 B → **591,706 B (34.4%)**; all 8 images now DCTDecode/JPEG at
  identical pixel dimensions. Slimmed file installed as
  `Lucerna-VOL8.web.pdf`.
- Slim verification: text byte-identical to print (see below) and to the
  pre-slim web PDF; render diff pre-slim vs slimmed (fitz, 100 dpi, mean abs
  diff /255): **0.000111 overall** (per page 0.000045–0.000210), ≤ 0.0005.

## Deliberate keydiff [48, 124] (same pattern as the nl-zh-tw FIX3)

`p8.py compare` vs core is CLEAN with keydiff=[48, 124, 137, 138]:
48/124 are this fix (core still keys them A — core untouched by design);
137/138 are the inherited reader-language key conversions. Registry compare
vs core: keydiff=[48, 124, 137, 138, 150] (150 is the converted Q150 marker
key, never printed). These are deliberate, documented divergences from core —
not regressions.

## Gates re-run from scratch after the fix (all green)

- `run.py`: TOTAL 150, 0 overflow (see above).
- `freeze.py baseline`: **8/8 SVGs byte-identical** (rc=0; shipped core SVGs
  unchanged by the run).
- `freeze.py diff --strict-cjk`: rc=0, **added CJK 0** on every page.
  TOTAL added Latin 146 — identical to FIX2/R3. Per-page added strings
  identical to FIX2/R3 (p1 +146, p2 +196, p3 +101, p4 +135, p5 +211,
  p6 +156, p7 +284, p8 +970).
- Freeze adjudication: the only added/removed change vs FIX2 is the digit
  flip on P8 — ADDED '48. B — «' x1, '124. B — «' x1; REMOVED '48. A — ' x1,
  '124. A — ' x1 ('Фейеноорд' x4 added, same count as FIX2). No other
  added/removed string anywhere.
- `p8.py extract`: core 150/150, edition 150/150. `p8.py compare`: **CLEAN**,
  missing=[], extra_count=0, uncertain=[], keydiff=[48, 124, 137, 138].
- `occlusion_audit.py` (real run): selftest OK; edition **0 flags**;
  core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 32 titles, 476 body lines, **0 DEFECT, 1 OBSERVE**
  (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px).
- `spill_sweep.py`: 26 boxes, 137 candidates, **1 SPILL**, 136 OBSERVE.
  The 1 SPILL is the inherited P2 `lijnnummers IC, ICD en S.` +7.77 px.
  (Tool exits 1 when a SPILL exists; the SPILL itself is inherited, not new.)
- `pdftotext -layout` print vs web (slimmed): **byte-identical**
  (118,577 B each — same size as FIX2/R3; the fix changed only digits).
  Non-empty-line md5 identical by construction of cmp.
- `p8_baseline.py`: last content y_svg 2535.64 ≤ 2560; footer gap 88.36 px;
  answer font min 10.125 pt = 13.50 px; last keys span
  `38. stembus — stembus =` — identical to FIX2/R3.
- `eaten_space_scan.py` (D2): print 0 / web 0, sets identical,
  align ratio 1.0000, 8 intended Latin-CJK spaces. D2 fix present in
  edition `svglib.py` (line 304, `# D2 fix (2026-12-07)`).
- `style_check.py` (print PDF + svg): rc 0. P1–P7 min font 11.62 pt, P8 10.12 pt;
  paper #fbfaf6 present; VOL.4/VOL.5 count 0; CJK visible text 5 chars
  (`荷兰语周报` — masthead furniture); badges 144 total
  (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35 — identical to
  core-nl; badge mismatches none; badge non-ASCII none.
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt).
- `check_ru.py` (full 150-key token-aware check, build copy):
  **CHECKS: PASS** — 137 PASS / 2 COMPUTED (Q46, Q85) /
  10 ADJUDICATED (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122) /
  1 EXEMPT (Q150) / 0 MISS / 0 UNCERTAIN. Reproduces the builder's
  `check_ru5.log`, FIX2's and R3's independent check exactly (same 10
  adjudicated keys, same cross-page grounded [32, 33, 45, 77]).
  `compare_reg_fix3.py`: REGISTRY COMPARE PASS, keydiff [48, 124, 137, 138, 150].

## Visual verification (all 8 cards viewed)

- P1 — clean. Masthead, headline, article, boxes, agenda, contents, word of
  week, Binnenhof photo + caption, IN HET KORT, quiz Q7–10. No
  overflow/overlap.
- P2 — clean. Spill line verified on white paper; exercises Q11–28 present;
  Westertoren photo + caption.
- P3 — clean. B word list `lijst · lichtkunstwerken · tijdslot · afscheid ·
  stembus` wholly in col 1; `afscheid` spelled correctly. Exercises Q29–46
  present. Boat photo + caption.
- P4 — clean visually. Q48 stem unchanged ("Feyenoord verloor bij Willem II
  met... A. 0–1 · B. 1–0 · C. 1–1"); Q62 stem unchanged; darts paragraph
  reads `José Marques`; article reads "Feyenoord verloor verrassend met 1–0
  bij hekkensluiter Willem II". `SPEELRONDE 16: NOG ONBEKEND` title extends
  into blank margin (boxtitle OBSERVE, inherited, non-blocking). Exercises
  Q47–64 present. 1912 team photo + caption.
- P5 — clean. Island photo + caption, ZO DOE JE MEE box, gloss box,
  exercises Q65–82 present. B list `dj's · line-up · streamen · reünie ·
  doneren · overleven` whole in col 1.
- P6 — clean. Chart bars 41/29/18/12 with correct widths; cyclists photo +
  caption; `DE FATBIKE IN DRIE KENMERKEN` box; gloss box. F9 repair verified:
  the C-list `minimumleeftijd · identificatieplicht · helmplicht ·
  leverancier` sits whole (2 lines) at the top of the col-3 flow, followed by
  Q93–96 — no orphan, no split list.
- P7 — clean. All 3 levels, PAS OP! clinic (3 items), HET WOORD, BRIEVEN VAN
  LEZERS (Joris letter + disclosure), book photo + caption, ZINNEN VAN DE WEEK
  (8 quotes with Russian translations and page refs, all tight), VOLGENDE WEEK
  box. Q101–112 present.
- P8 — clean. All sections A–H, Q113–150. Answers block: "48. B —
  «Фейеноорд» — 1:0 на выезде" and "124. B — «Фейеноорд» — 1:0 на выезде"
  (verified in the card and in the print PDF text layer; zero stale "48. A" /
  "124. A" anywhere in print text). Q47 "47. B — ПСВ выиграл на выезде у АЗ
  со счётом 2:1", Q62 "62. Niet waar — «Фейеноорд» проиграл 0:1" both
  unchanged. No reflow: last content line still `38. stembus — stembus =`,
  footer clear. Pen/notebook photo above the ANTWOORDEN rule.

## `Marquês` / `Marques` final counts (FIX2 fix survives)

| Location | `Marquês` | `José Marques` |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 0 | 1 |
| `content34.py` | 0 | 1 (line 126) |
| all 8 SVGs | 0 | 1 (P4 only) |
| print PDF text layer (`pdftotext`) | 0 | 1 |
| web PDF text layer (`pdftotext`, slimmed) | 0 | 1 |
| `core-nl/content34.py` (untouched, for reference) | 1 | 0 |

## Inherited items — verified still standing, NOT touched

- P2 spill +7.77 px (inherited; lands on plain white paper).
- P4 boxtitle OBSERVE +40.5 px (inherited).
- p8 keydiff [137, 138] (reader-language keys, inherited).
- 10 adjudicated keys (Q31, Q39–Q42, Q59, Q76, Q79, Q97, Q122) — evidence
  re-verified by `check_ru.py`, same set as builder + FIX2 + R3.
- Q105 spaced colon: `content7.py:37` still reads
  `wij + zullen: zullen horen` (ASCII colon with a space); fullwidth colon
  U+FF1A count = 0 in text.md; fullwidth range U+FF00–U+FFEF count = 0.
- Q150: text.md Answers renders
  `150. ✓ См. образец текста в части H (98 слов)`; printed P8 matches.
- `afscheid` spelled correctly everywhere in the edition (text.md 6×,
  `afsheid` 0× in text.md). The typo `afsheid` remains only in the prose
  of `FIX-LOG.md` and the R1 self-proofread — log-file typos, left as they
  are per brief.

## Artifacts (final, FIX3)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,563 B | `4c63445302e97d708534df2a7fde96e6664993e95d0a8e699441d234e5b62ffb` |
| `Lucerna-VOL8.pdf` (print) | 20,908,302 B | `93c019e156081ae11a08b5a4ca48a77316b89bc01bf4937741bcc73b6a7507e6` |
| `Lucerna-VOL8.web.pdf` (web, slimmed q80) | 591,706 B | `30240546e847282b8484b637f490422cb7a142a3a4ccec0a95d87ddc0f10f398` |
| `ABSTRACT.txt` (unchanged) | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

Pre-slim web PDF (for reference only, not shipped):
`51fb9d3c4927cc2ce55ee092ddec37bdaad52da2136e69f5d5ad99d3104de2ec`
(1,718,287 B; text byte-identical to the slimmed file and to print).

## What was NOT changed

Nothing in the edition dir was modified except: `content34.py:161`
(one line: Q48 key + note), `content8.py:39` (one line: Q124 key + note),
`registry.json` (Q48/Q124 keys + notes), `2026-w51-nl-ru.text.md`
(two answer lines), `svg/p8-toets.svg` (only SVG changed),
`cards/` + both PDFs (re-rendered products), and this new file
`FIX3-LOG.md`. `FIX-LOG.md`, `FIX2-LOG.md`, `WEEKLY-KIT.md` were not
rewritten. Core untouched. Nothing published, committed, or pushed.
