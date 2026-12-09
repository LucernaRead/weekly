# FIX2-LOG — W51 nl-ru, Marquês → Marques (parent-ordered sweep)

- Agent: `fix-nl-ru-marques-dec08`
- Tijd: 2026-12-09 ~02:41–02:55 UTC
- Aanleiding: R2 issue 1 (`proofread-round2-independent.md` §10) — P4 darts paragraph
  spelled the player `José Marquês`; correct is `José Marques` (PDC official
  schedule: `(6) Michael van Gerwen v Jose Marques`, Friday 18 December,
  Evening Session, Alexandra Palace). Pairing, date and session were already
  correct; only the spelling was wrong.
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-ru-marques-dec08/`
  (`run-fix2.log`, `textmd-fix2.log`, `append-fix2.log`, `p4-svg-diff.txt`,
  `freeze-baseline-fix2.log`, `freeze-diff-fix2.log`, `p8-extract-fix2.log`,
  `p8-compare-fix2.log`, `occlusion-fix2.log`, `boxtitle-fix2.log`,
  `spill-fix2.log`, `check_ru-fix2.log`, `compare_reg-fix2.log`,
  `style_check-fix2.log`, `edge_scan-fix2.log`, `p8-baseline-fix2.log`,
  `eaten-space-fix2.log`, `render-fix2.log`, `render_driver-fix2.sh`,
  `slim-fix2.log`, `print-fix2.txt`, `web-fix2.txt`, `web-slim-fix2.txt`,
  `p6-clist-2x.png`, `p4-darts-2x.png`, `textmd-before-fix.md`,
  `textmd-new.md`, `build/` — the scratch build copy).
- Werkwijze: one-word edit via exec-Python-replacement, asserted exact 1× in
  the edition dir (then copied into the scratch build copy); `run.py` and
  render ran only in the scratch build copy; products copied back into the
  edition dir. Core (`core-nl`) untouched — it still reads `Marquês`
  (verified 1× after the fix). Geen commit, geen push, geen index.json-edit.

## Pre-fix SHA verification (all 4 matched before any change)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,564 B | `88a211392af119be6acc464ef7f5a1104fcc4c3ed500003cb7762279790385f2` |
| `Lucerna-VOL8.pdf` (print) | 20,908,345 B | `ae9c6ac5c8c5aab29228fae717fa0e68756919e14ff1c50593729f9a9a3a4c23` |
| `Lucerna-VOL8.web.pdf` (web) | 1,718,309 B | `7e0e3567e433eb5069cf0d198796e0bc23960df3e053afba2baaed749d4254df` |
| `ABSTRACT.txt` | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

## The fix (in-map, this edition only)

- `content34.py:126`: `José Marquês` → `José Marques` (exact 1× replacement,
  asserted; `Marquês` 0× / `Marques` 1× in the file afterwards).
- Re-exported `2026-w51-nl-ru.text.md` from the fixed source
  (`textmd_nl.py` + `append_answers.py`, label `Страница {}`;
  `--validate` OK, 150 entries). Diff old vs new text.md: exactly one line
  (line 445, the darts paragraph) changed.
- Rebuilt SVGs in the scratch build copy (`run.py` rc=0, TOTAL 150,
  0 `!!`; A2 47 / B1 71 / B2 32; per page 10/18/18/18/18/18/12/38; model
  essay 98 words — identical distribution to run5). SVG compare vs shipped:
  7/8 byte-identical; only `p4-sport.svg` differs, and its char-level diff
  is exactly one character (`ê` → `e` at offset 13740, same file length
  401,687). New P4 SVG installed into the edition dir.

## Render (lock protocol followed)

- Lock was held in turn by sibling sweep agents (`fix-nl-en-marques-dec08`,
  then `fix-nl-es-marques-dec08`, then `fix-nl-de-r3-dec08`); waited with
  the 5 s waiter (`render_driver-fix2.sh`, adapted from the builder's
  driver). Claimed attempt 6 at 2026-12-09T02:47:42Z (967 MB available);
  `render.py` exit=0 (02:49:26Z), `webpdf.py` exit=0 (02:50:42Z); products
  copied to the edition dir; lock released via trap (deleted ONLY
  `owner.txt`; the lock directory left intact).
- `run.py` was never run in the edition dir and never while holding the lock
  (scratch build copy only, same pattern as R2).

## Web PDF slimming (flate_to_jpeg, q80)

- Filter count in the re-rendered (pre-slim) web PDF: **DCTDecode 0,
  FlateDecode 8 image XObjects** (raw `FlateDecode` occurrences 122 overall,
  incl. content streams; `pdfimages -list` shows all 8 images `enc image`).
- `flate_to_jpeg.py --quality 80`: swapped 8/8, skipped 0, already-JPEG 0.
  1,718,258 B → **591,677 B (34.4%)**; all 8 images now DCTDecode/JPEG at
  identical pixel dimensions. Slimmed file installed as
  `Lucerna-VOL8.web.pdf`. Text byte-identical to print (see below).

## Gates re-run from scratch after the fix (all green)

- `run.py`: TOTAL 150, 0 overflow (see above).
- `freeze.py baseline`: **8/8 SVGs byte-identical** (rc=0; shipped core SVGs
  unchanged by the run).
- `freeze.py diff --strict-cjk`: rc=0, **added CJK 0** on every page.
  TOTAL added Latin 146 (was 145): the +1 is exactly the fixed string
  `tegen José Marques (vrijdag 18` — the old `Marquês` string was identical
  to core, the new `Marques` string differs from core by design. Per-page
  added strings otherwise identical to the builder's final2/final3 run
  (p2 +196, p3 +101, p5 +211, p6 +156, p7 +284, p8 +970; p4 +135 vs +134
  for the same one-string reason).
- `p8.py extract`: 150/150. `p8.py compare`: **CLEAN**, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138] (inherited).
- `occlusion_audit.py` (real run): selftest OK; edition **0 flags**;
  core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 32 titles, 476 body lines, **0 DEFECT, 1 OBSERVE**
  (P4 inherited `SPEELRONDE 16: NOG ONBEKEND` +40.5 px).
- `spill_sweep.py`: 26 boxes, 137 candidates, **1 SPILL**, 136 OBSERVE.
  The 1 SPILL is the inherited P2 `lijnnummers IC, ICD en S.` +7.77 px.
  (Tool exits 1 when a SPILL exists; the SPILL itself is inherited, not new.)
- `pdftotext -layout` print vs web (slimmed): **byte-identical**
  (118,577 B each; 1 byte less than R2's 118,578 B — exactly the ê→e
  UTF-8 saving). Non-empty-line md5 identical by construction of cmp.
- `p8_baseline.py`: last content y_svg 2535.64 ≤ 2560; footer gap 88.36 px;
  answer font min 10.125 pt = 13.50 px; last keys span
  `38. stembus — stembus =`.
- `eaten_space_scan.py` (D2): print 0 / web 0, sets identical,
  align ratio 1.0000, 8 intended Latin-CJK spaces. D2 fix present in
  edition `svglib.py` (line 304, `# D2 fix (2026-12-07)`).
- `style_check.py` (print PDF + svg): P1–P7 min font 11.62 pt, P8 10.12 pt;
  paper #fbfaf6 present; VOL.4/VOL.5 count 0; CJK visible text 5 chars
  (`荷兰语周报` — masthead furniture); badges 144 total
  (A2 44 / B1 71 / B2 29), per page 10/15/18/18/18/18/12/35 — identical to
  core-nl; badge mismatches none; badge non-ASCII none.
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥35.3 pt).
- `check_ru.py` (full 150-key token-aware check, build copy):
  **CHECKS: PASS** — 137 PASS / 2 COMPUTED (Q46, Q85) /
  10 ADJUDICATED (Q31, Q39, Q40, Q41, Q42, Q59, Q76, Q79, Q97, Q122) /
  1 EXEMPT (Q150) / 0 MISS / 0 UNCERTAIN. Reproduces the builder's
  `check_ru5.log` and R2's independent check exactly (same 10 adjudicated
  keys, same cross-page grounded [32, 33, 45, 77]). `compare_reg.py`:
  REGISTRY COMPARE PASS, keydiff [137, 138, 150] as expected.

## Visual verification (rendered cards)

- P4 darts paragraph, 2× crop (`p4-darts-2x.png`): reads
  `... en Michael van Gerwen tegen José Marques (vrijdag 18 december,
  avondsessie).` — no circumflex, line breaks unchanged, no reflow.
- P6 F9 repair survives the re-render, 2× crop (`p6-clist-2x.png`):
  the C-list `minimumleeftijd · identificatieplicht · helmplicht ·
  leverancier` sits whole (2 lines) at the top of the col-3 flow,
  followed by Q93–96 — no orphan, no split list.

## `Marquês` / `Marques` final counts

| Location | `Marquês` | `José Marques` |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 0 | 1 |
| `svg/p4-sport.svg` | 0 | 1 |
| all 8 SVGs | 0 | 1 (P4 only) |
| print PDF text layer (`pdftotext`) | 0 | 1 (line 332) |
| web PDF text layer (`pdftotext`, slimmed) | 0 | 1 (line 332) |
| `content34.py` | 0 | 1 (line 126) |
| `core-nl/content34.py` (untouched, for reference) | 1 | 0 |

## Inherited items — verified still standing, NOT touched

- P2 spill +7.77 px (inherited; lands on plain white paper).
- P4 boxtitle OBSERVE +40.5 px (inherited).
- p8 keydiff [137, 138] (reader-language keys, inherited).
- 10 adjudicated keys (Q31, Q39–Q42, Q59, Q76, Q79, Q97, Q122) — evidence
  re-verified by `check_ru.py`, same set as builder + R2.
- Q105 spaced colon: `content7.py:37` still reads
  `wij + zullen: zullen horen` (ASCII colon with a space); fullwidth colon
  U+FF1A count = 0 in text.md; fullwidth range U+FF00–U+FFEF count = 0.
- Q150: text.md Answers renders
  `150. ✓ См. образец текста в части H (98 слов)`; printed P8 matches.
- `afscheid` spelled correctly everywhere in the edition (text.md 2×,
  `afsheid` 0× in text.md). The typo `afsheid` remains only in the prose
  of `FIX-LOG.md` and the R1 self-proofread — log-file typos, left as they
  are per brief.

## Artifacts (final, FIX2)

| Bestand | Grootte | SHA-256 |
|---|---|---|
| `2026-w51-nl-ru.text.md` | 45,563 B | `40ceeed11dfdbc747c1dcb726d11a3afa3e42e6d7ad6052b1905c810b529691f` |
| `Lucerna-VOL8.pdf` (print) | 20,908,292 B | `ffcae66568c6589f15e5ac5c7c2c082cf91b007156b4a2348f5499f2e78150e3` |
| `Lucerna-VOL8.web.pdf` (web, slimmed q80) | 591,677 B | `4f7a922ff8fdfeee528fb01bd61f398bcbfb189f96cf008597b1a4c6dd78a93a` |
| `ABSTRACT.txt` (unchanged) | 495 B | `9823c544375cbb1967243730cfa7c307d68609ced3ccd320b56d45d7b5b85495` |

Pre-slim web PDF (for reference only, not shipped):
`3dd1f78d1ec1155679c4faa50105b95ad652a6b3b6d4664f99da058a10db7c73`
(1,718,258 B; text byte-identical to the slimmed file and to print).

## What was NOT changed

Nothing in the edition dir was modified except: `content34.py:126`
(one word), `2026-w51-nl-ru.text.md` (one line), `svg/p4-sport.svg`
(one character), `cards/` + both PDFs (re-rendered products), and this
new file `FIX2-LOG.md`. `FIX-LOG.md` was not rewritten. Core untouched.
Nothing published, committed, or pushed.
