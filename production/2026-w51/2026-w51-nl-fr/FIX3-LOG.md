# FIX3-LOG — 2026-w51-nl-fr (round-3 fix, 2026-12-09)

Fix agent for the Q48/Q124 key error found after the R3 FINAL (0 issues).
Genuine error, core-nl source: the Dutch article says Feyenoord lost 1–0
AT Willem II (home-first score), so the correct key is B with a 1–0 note.
Fixed in-map, edition dir only. No git commands run, nothing published,
nothing deleted outside the fix scratch dir.

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-fr-q48-dec08/`
(all logs, scripts, before/after copies there).

## Pre-fix verification (on disk, before any edit)

All four SHAs matched the R3 report exactly (render 4, FIX2 build):

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `683dd67da773486686528069c4ad72b79c897568a2e53acca3a02bac8efe79a1` |
| Web `Lucerna-VOL8.web.pdf` | 1,580,333 B | `34a6b8ed23d6808841d564f7193dcba1b936fd2c94f78c5a215eacb2040a2218` |
| Text `2026-w51-nl-fr.text.md` | 43,361 B | `cc3482172503a96c7f6f0b0855c05b4f68ab58cbba723957399ef027e468daac` |
| `ABSTRACT.txt` | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |

(Note: the task brief says "text.md"; the file on disk is
`2026-w51-nl-fr.text.md`. Same file, unsuffixed name as in R3.)

- Q48 (`content34.py:161`) and Q124 (`content8.py:39`): key `"A"`, note
  `"Feyenoord perd 0–1 à l'extérieur contre Willem II"` — as expected, to fix.
- Article (`content34.py:126` area, text.md line 435): "Feyenoord verloor
  verrassend met 1–0 bij hekkensluiter Willem II." — home-first 1–0, so
  key B / note 1–0 is correct. Q47 stays B (`"Le PSV gagne 2–1 …"`),
  Q49 stays B. Q62 untouched: stem is subject-first ("Feyenoord won met
  1–0 van Willem II. Waar of niet waar?"), key `Niet waar`, note
  `"Faux : Feyenoord a perdu 0–1, pas gagné"` — correct as written.
- Marquês: already fixed in FIX2 — 0 occurrences of `Marquês` in
  `content34.py`, text.md, all 8 SVGs, both PDF text layers; `Jose Marques`
  1× in each (text.md:445, P4 SVG, both PDF layers). No further fix needed.
- Web PDF confirmed UNSLIMMED before this round: all 8 images FlateDecode.

## The fix (exact lines changed)

`content34.py:161` (Q48):
- `e.ex("B1", "Choix unique", "A", "Feyenoord perd 0–1 à l'extérieur contre Willem II",`
+ `e.ex("B1", "Choix unique", "B", "Feyenoord perd 1–0 à l'extérieur contre Willem II",`

`content8.py:39` (Q124):
- `f.ex("B1", "Choix unique", "A", "Feyenoord perd 0–1 à l'extérieur contre Willem II",`
+ `f.ex("B1", "Choix unique", "B", "Feyenoord perd 1–0 à l'extérieur contre Willem II",`

Only the key letter and the two score digits flipped; wording, en-dash style,
and both stems (`Feyenoord verloor bij Willem II met... A. 0–1 · B. 1–0 ·
C. 1–1`) unchanged. Core-nl NOT touched.

## Re-render (render 5)

- Waited for the shared render lock (held by `fix-nl-pt-q48-dec08` until
  06:23:53Z), claimed it as `fix-nl-fr-q48-dec08`, rendered in the builder's
  build copy (`scratch-fanout-nl-fr-dec08/build`, synced with the two fixed
  content files), copied svg/cards/both PDFs back to the edition dir,
  released the lock. Driver: `render_driver_fix3.sh`, log `render-fix3.log`.
- `run.py`: exit 0, **0 `!!` overflow markers, TOTAL 150, ALL DONE**.
- `render.py`: exit 0. `webpdf.py`: exit 0.
- Pre-slim products: print `42af1dbd…`, web `851b29c5…` (1,580,343 B).

## registry.json

The fix changes two `.ex` keys, so the registry (dumped from source by
`build/dump_reg.py`, same as the fan-out) was regenerated and copied to the
edition dir. Diff vs pre-fix registry: exactly two entries —
Q48 key A→B + note 0–1→1–0; Q124 key A→B + note 0–1→1–0. Nothing else.
Post-fix registry SHA `be2bd66bb761815ebac45e7bbf83f7f55b1dc01f3cf8fa756e0d2028a327898b`.

## text.md re-export

- Patched exporter `textmd_nl.py` (FIX2 version, in the fan-out scratch):
  491 items, same as FIX2.
- Answers appendix rebuilt from the NEW registry (`append_answers.py`,
  label `"Page {}"`) — `--validate` → **VALIDATE OK (2273 chars, 150 entries)**.
- Diff of regenerated text.md vs pre-fix file: exactly 2 lines —
  `48. A` → `48. B` (Page 4 line) and `124. A` → `124. B` (Page 8 line).
  Line count unchanged (1020). Stems, notes and all other lines identical.

## Web PDF slimming (this round)

- `tools/flate_to_jpeg.py Lucerna-VOL8.web.pdf Lucerna-VOL8.web.slim.pdf
  --quality 80`: **8 images swapped, 0 already-JPEG, 0 skipped**;
  1,580,343 B → 453,762 B (28.7% of input). Installed as the edition web PDF.
- Verification (before install):
  - pdftotext `-layout` print vs slimmed web: **byte-identical, 112,584 bytes
    each**, both PDFs 8 pages.
  - pdftotext plain print vs slimmed web: differs by exactly one blank line
    (line 8) — **pre-existing in the unslimmed web PDF** (print-vs-unslimmed
    diff is the same single blank line; unslimmed-vs-slimmed plain diff is
    empty, rc=0). Slimming changed nothing in the text layer.
  - Render diff (PyMuPDF 72 dpi, mean abs diff per page): P1 0.000210,
    P2 0.000071, P3 0.000112, P4 0.000092, P5 0.000106, P6 0.000142,
    P7 0.000338, P8 0.000064 — **worst 0.000338 ≤ 0.0005, PASS**.
  - P8 keys present in slimmed web text: `48. B — Feyenoord perd 1–0 …` and
    `124. B — Feyenoord perd 1–0 …` both found (2 hits for the 1–0 note).

## Gates re-run after the fix (all in fix scratch, `gates-fix3.log`)

| Gate | Result |
|---|---|
| freeze baseline (core re-render, under lock — waited on `fix-nl-ru-q48-dec08`, claimed attempt 9) | **8/8 SVGs byte-identical**, rc=0; shipped core SVGs unchanged |
| freeze diff `--strict-cjk` | rc=0; **added CJK 0** on every page; added Latin 424 total (same as R2/R3 — the note swap is 1-for-1). Freeze-diff JSON contains the new `Feyenoord perd 1–0` strings |
| p8 extract (core + edition) | **150/150 both**, rc=0 |
| p8 compare | **CLEAN**, missing=[] extra_count=0 uncertain=[] **keydiff=[48, 124, 137, 138]** — the deliberate [48, 124] plus inherited [137, 138] |
| occlusion selftest | OK (all 6 planted classes fired, clean controls silent) |
| occlusion real run | **0 flags, NEW vs core: 0** |
| boxtitle_check | **0 DEFECT, 1 OBSERVE** — inherited P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px, identical in core |
| spill_sweep | **1 SPILL, 74 OBSERVE** (rc=1 from the inherited SPILL alone) — the SPILL is the adjudicated P2 facts-box `lijnnummers IC, ICD en S.` +7.77 px, identical in core |
| pdf_edge_scan (print PDF) | **8 pages, 0 TOUCH, 0 NEAR** |
| style_check | **rc 0** — P1–P7 min font 11.62 pt, P8 min 10.12 pt; paper #fbfaf6 present; VOL.4/VOL.5 counts 0; badges 144, mismatches none; badge non-ASCII none. (Fills outside palette are the P6 chart colours, as in R2/R3.) |
| pdftotext `-layout` print vs web (final files) | **byte-identical, 112,584 bytes each** |
| pdftotext plain print vs web | differs by exactly the one pre-existing blank line at line 8 (see slimming § above); layout identical |
| D2 eaten-space scan (`fix3_d2_scan.py`, R3 script re-pointed) | **0 eaten adjacencies** in SVG text nodes and in both PDF text layers; 16 spaced CJK↔Latin boundaries in each PDF layer, print/web sets identical |
| full 150-key check (`fix3_keycheck.py`, R3 script re-run) | **150/150 accounted: STRICT 96, CROSS 32, INFLECT 9, COMPUTED 3 (Q46/Q85/Q87), MATCH 8, EXEMPT 1 (Q150), MISS 1** — the MISS is Q97 `Het kabinet besloot op 4 december.` (`besloot` is a stem-supplied word; fact grounded in P6), same adjudicated case as R2/R3. Edition source vs registry.json diffs: NONE; core vs edition diffs: only Q48/Q124 keys (this fix) + Q137/Q138/Q150 (expected reader-language) |
| p8 baseline (PyMuPDF span origins) | last content baseline y_pdf=1902.98 pt → **y_svg=2537.30 px** (clearance 22.70 px to bottom 2560), footer 2624 px, min key font 10.125 pt — identical to R2/R3 |
| visual check | **All 8 cards viewed in full** (see below) |

## Visual check — all 8 cards viewed (render 5)

- P1: clean; banner one line with `et`, no collision; Binnenhof photo + caption fine.
- P2: clean except the adjudicated facts-box spill (whitespace only).
- P3: clean; B word list whole in col 1; canal photo + caption fine.
- P4: clean except the adjudicated box-title overflow (whitespace only);
  article reads "Feyenoord verloor verrassend met 1–0 bij hekkensluiter
  Willem II"; Q48 stem unchanged (`A. 0–1 · B. 1–0 · C. 1–1`); darts
  paragraph still `Jose Marques`, no reflow.
- P5: clean; island photo + caption fine.
- P6: clean; chart bars [164, 116, 72, 48] + values + OEFENDATA disclosure;
  cyclists photo fine.
- P7: clean; three grammar columns, PAS OP clinic, HET WOORD box, letters,
  books photo, 8 golden sentences, VOLGENDE WEEK band fine.
- P8: clean; **answer keys read `48. B — Feyenoord perd 1–0 à l'extérieur
  contre Willem II` and `124. B — Feyenoord perd 1–0 à l'extérieur contre
  Willem II`**; Q124 stem unchanged; Q62 note intact
  (`62. Niet waar – Faux : Feyenoord a perdu 0–1, pas gagné`); model essay
  present; last content baseline clear of the footer.

## Post-fix SHAs

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `42af1dbd3fbd981dcd92e03e95451dc2de3391f116d12489b2f5d1c936f5a103` |
| Web `Lucerna-VOL8.web.pdf` (slimmed) | 453,762 B | `2e61f8e04b2af58b4cbc526afde28ae9326a5a6e84dd61c584cfea514157df48` |
| Web pre-slim (for the record) | 1,580,343 B | `851b29c511376f57ff96106fe65f67a739fef8846c26b32673dbdc192c1ca6e7` |
| Text `2026-w51-nl-fr.text.md` | 43,361 B | `d5e6a53aab598f6399569ed91cc097ed71fab0de145e230ffc3de0f39ae5db07` |
| `ABSTRACT.txt` | 292 B (unchanged) | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |
| `registry.json` | (updated, keys only) | `be2bd66bb761815ebac45e7bbf83f7f55b1dc01f3cf8fa756e0d2028a327898b` |

Print PDF is the same byte size as before (20,751,355) with a different SHA —
the two key-note changes are tiny against the embedded images. Text file is
the same byte size (A→B and 0–1→1–0 are length-preserving).

## Changed files (edition dir)
`content34.py` (Q48 key+note), `content8.py` (Q124 key+note),
`registry.json` (Q48/Q124 keys+notes only),
`2026-w51-nl-fr.text.md` (re-exported; 2 answer tokens changed),
`svg/*.svg` + `cards/*.png` (re-rendered; only P8 key notes changed —
verified via freeze diff and SVG text), `Lucerna-VOL8.pdf`,
`Lucerna-VOL8.web.pdf` (re-rendered + slimmed), this log.
`ABSTRACT.txt`, core-nl: untouched. No git operations, no commit, no push,
no lint, no index.json edits. No disk-quota errors encountered (46 GB free
at render time).
