# Proofread — round 4 (INDEPENDENT, build 4)

Independent proofreader, 2026-12-07. I did not build or fix this edition.
Scope: the shipped build-4 files (`The-Lucerna-VOL8-en-es.pdf`,
`The-Lucerna-VOL8-en-es.web.pdf`, `2026-w51-en-es.text.md`, `ABSTRACT.txt`,
`WEEKLY-KIT.md`), all 8 rendered cards (viewed one by one), the P7 SVG +
rendered-PDF geometry measured myself, the exercise registry re-dumped in
scratch, all gates re-run with `tools/venv/bin/python`, and the E1–E4 facts
checked against core-en build 7. No edition source was edited; the only
file written in the edition dir is this one. Reproduction run lived in
`scratch-proof-en-es-r4-dec07/build/` (all 8 regenerated SVGs byte-identical
to the shipped ones). Render lock was held by another agent
(`fix-en-fr-p7-dec07`, pid 102149) throughout — not touched, no re-render
needed.

## 1. SHAs / sizes — match the build-4 claim exactly

| file | sha256 (first 16) | bytes | claim |
|---|---|---|---|
| print PDF | `7f1b8e4a9f09f92a…` | 16,618,157 | match |
| web PDF | `3fdae311fe1a5532…` | 1,844,706 | match |
| text.md | `f28ff55258b8c808…` | 52,588 | match |
| ABSTRACT.txt | `e900b0f825ee047b…` | 488 | match |

Full SHAs verified: print `7f1b8e4a9f09f92aa80c1cc8baa940fb82f54954ac81cf87294b187c1a310b79`,
web `3fdae311fe1a553221b8de95e853a55b48ab4c2a1e3f38dad1425fca5f4f6d4f`,
text.md `f28ff55258b8c80811eb75891ba5e0df76e49f5f4c70e4400ceb56c63e16307c`,
ABSTRACT `e900b0f825ee047b1351212a0f4d3a0f1baca620986cddd98e739c6eedece87b`.
KIT:48 reads "ABSTRACT.txt: Spanish, one line, practice framing, 488 bytes" — confirmed.

## 2. P7 orphan fix — VERIFIED on the rendered card, SVG and print PDF

Measured myself from `svg/p7-lang.svg` (all 8 quotes and all 8 attributions
at x=538.5, one-to-one, attribution directly under its quote):

| # | quote lines (y) | attribution (y) |
|---|---|---|
| 1 | 1560.77 / 1589.44 | 1639.11 |
| 2 | 1689.31 / 1717.98 | 1767.65 |
| 3 | 1817.85 / 1846.52 | 1896.19 |
| 4 | 1946.39 / 1975.06 | 2024.73 |
| 5 | 2074.92 / 2103.60 | 2153.27 |
| 6 | 2203.46 / 2232.13 | 2281.81 |
| 7 | 2332.00 / 2360.67 | 2410.35 |
| 8 | **2460.54 / 2489.21** | **2538.88** |

Cross-check on the rendered print PDF (span origins, ÷0.75 scale):
8th quote (538.5, 2460.55 / 2489.21), attribution (538.5, 2538.89). Matches
the SVG to 0.01. The 8th attribution sits 21.1 units below the 2560 guide
top edge — inside the page, 57 units above the footer rule at 2596.
Drills column top is clean: first body text "THE DRILLS" at (989.0, 228.00);
no golden-sentence or attribution text exists at x>900 anywhere in the
golden block's y-range (the only x>900 text there is drills Q100–111,
ERROR CLINIC, and the Readers' Corner column). The viewed P7 card confirms
it visually: all 8 quotes + 8 attributions in the middle column, drills
column starting cleanly with Q100. Quotes read normally at line-height 1.22
— even 28.67-unit line spacing, no clipping, no overlap, no crowding.
`content7.py:60-61` carries 1.22 / 1.30 as claimed. The build-3 orphan
(quote line 2 + attribution at x=989) is gone.

## 3. All 8 cards viewed

- P1: clean. Masthead + pairing badge ("SEMANARIO INGLÉS · VOL.8 ·
  CITY · SPOTY · THE JUNGLE", "TEXTO EN INGLÉS / EXPLICACIONES EN ESPAÑOL —
  LA EDICIÓN PARA LOS LECTORES HISPANOHABLANTES"). TO-FILL T1/T2 boxes
  present and unfilled, as designed. Wembley photo + caption correct.
- P2: clean. Exercises 11–27, calendar box, Mill Stream photo. No overflow.
- P3: clean. E1 article reads correctly (see §4). Rialto photo correct.
- P4: clean. E2/E3 article reads correctly. Ashes urn photo correct.
- P5: clean. E4 article reads correctly. Ally Pally photo correct.
- P6: clean. Chart figures agree with the article (14m / 10.3m / 4% /
  64 of 65 / £2,166 / £443 / £100). No photo on this page by design.
- P7: clean — see §2. Johnson portrait + caption correct.
- P8: clean. Cloze, MCQ, reading, sentences, paraphrase, words, dialogue,
  writing model + Library of Congress photo, full ANSWERS block 1–150.
  No clipping, no footer intrusion.

P8 last keys baseline measured from the rendered print PDF span origins
(NOT flow cursor, NOT bbox): last answers-zone span origin 1919.09 pt ÷
0.75 = **2558.79 SVG units**, inside the 2560 guide (1.2 units clear;
footer rule 2596, footer text 2624). Matches the claimed 2558.78.

## 4. Fresh fact check vs core-en build 7 — E1–E4 all verbatim

Checked in core `2026-w51-en.text.md` (build 7, KIT line 148) and in this
edition's text.md + rendered cards:

- E1 "two days": core line 333 — "Two of the biggest films of the year open
  two days apart. Avengers: Doomsday opens in cinemas on Wednesday,
  December 16… Dune: Part Three opens on Friday, December 18… Two films,
  two days — and one very busy cinema." Identical in the edition (line 335,
  P3 card). "three days" 0×.
- E2 full sentence: core line 449 — "Josh Tongue comes in for Gus Atkinson.
  Mark Wood is already out of the rest of the series with a knee injury."
  Identical in the edition (line 451, P4 card).
- E3 daylight/red ball: core line 467 — "The third Test is played in
  daylight, with a red ball". Identical in the edition (line 469, P4 card).
- E4 "more than double": core line 561 — "That is more than double the
  750,000 it reported at the end of June." Identical in the edition
  (line 563, P5 card). Arithmetic: 1,536,000 ÷ 750,000 = 2.048× — "more
  than double" is correct.

Weekday/date pairings verified with `date -d` (America/Toronto), all 21
used dates: Dec 1 Tue, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 10 Thu,
Dec 11 Fri, Dec 12 Sat, Dec 13 Sun, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri,
Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Jan 3 Sun, Jan 4 Mon,
Jan 5 Tue, Jan 6 Wed, Nov 5 Thu, Nov 19 Thu. Every weekday named in the
edition matches its date (verdict Sun Dec 6, jungle final Mon Dec 7,
Avengers Wed Dec 16, Dune Fri Dec 18, Strictly final Sat Dec 19, solstice
Mon Dec 21, Christmas Fri Dec 25, Buffett Tue Dec 1, darts Fri Dec 11 /
Sat Dec 19 / Sun Dec 20 / Sun Jan 3, schools back Mon Jan 4, Scotland
Tue Jan 5 / Wed Jan 6, GTA VI Thu Nov 19).

## 5. Gates re-run by me (tools/venv/bin/python only)

- `run.py` (scratch copy): TOTAL **150**, zero FLOW OVERFLOW / HEAD TOO
  WIDE / BOX TITLE TOO WIDE. Flow ends match KIT except P7-main (see
  observation O1 — log value only, rendered SVG byte-identical).
- `dump_reg.py` (scratch copy): registry **150**; by page 10/17/18/18/18/
  18/12/39; by level A2 58 / B1 68 / B2 24 — identical to KIT.
- `freeze.py diff` core vs edition SVG: rc=0; added CJK 9 (all U+3000
  full-width spaces); added Latin strings 271 — identical to KIT.
- `p8.py extract`: noted set **76/150** (core 74). `p8.py compare`:
  **EXTRA_ONLY**, missing=[], extra=[38, 41], keydiff=[150] — identical to
  KIT. Extra 38/41 are the Spanish answer notes ("taquillazo b" /
  "latiguillo c", 12 chars, print) vs the core's 13-char English notes
  (do not print) — the adjudicated acceptance stands.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: 22 titles, 195 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**.
- `spill_sweep.py`: 36 boxes, 155 candidates, **0 SPILL** (155 OBSERVE).
- `pdftotext` print vs web: **byte-identical**, 46,824 B raw / 100,745 B
  `-layout`. Web PDF has a text layer.
- SVG hashes (first 16): p1 6f36d36522f0fae8, p2 d9fcd1f5feb251d2,
  p3 be065ba0c0a5b2a1, p4 6386b8a499cf19e7, p5 00e32e91410d1813,
  p6 93dc35936f1de321, p7 b2efc708c86d083f, p8 b3a28babb4ebee9c — all match
  KIT; fresh scratch re-run regenerates all 8 byte-identical.

## 6. Content checks

- 150 exercises: registry 150, `EXERCISE` stems in text.md, P8 keys 1–150
  all present in the ANSWERS section (150 unique numbered keys, none
  missing; Q150 open-writing label translated, as KIT notes).
- Answers distinct in text.md: all 150 answer numbers present exactly
  once as keys; p8 compare finds all 150 keys present with correct values,
  0 mismatches vs the registry.
- ABSTRACT.txt: Spanish, one line, practice framing, 488 bytes.
- Excerpt pattern: excerpt lives in ABSTRACT.txt; the frontmatter excerpt
  field is an insert-time check (noted — not verifiable from the build
  dir alone).
- Title: the insert-time title is derived from the lead headline at
  insert; the text.md export header ("# The Lucerna · VOL.8 — 14–20
  December 2026") is export metadata, not the reader-facing title.
  No masthead name appears in any article headline.
- No internal labels on reader-facing pages: no "2026-w51" or "en-es"
  string anywhere in the 8 SVGs; the "W51" grep hits are inside base64
  image data only, not visible text. "VOL.8"/"VOL.9" in the masthead,
  footer and NEXT WEEK teaser are the publication's volume identity, not
  internal codes. TO-FILL T1–T6 boxes are the designed pre-press
  placeholders, present and unfilled.
- Pairing badge visible: P1 masthead (SEMANARIO INGLÉS · VOL.8 · CITY ·
  SPOTY · THE JUNGLE; TEXTO EN INGLÉS / EXPLICACIONES EN ESPAÑOL) and the
  same footer line on all 8 pages.
- Explanations fully in Spanish: all Nota boxes, exercise instructions
  (Completa / Reescribir / Relacionar las palabras / Lee el artículo… /
  Corrige), section labels and answer notes are Spanish; no English leaks
  in the explanation layer. Gloss content is present in text.md (the
  export drops the "Nota —" label prefix on most boxes but keeps every
  gloss body — same export pattern as the core's "Note:" lines).
- Spanish read-through: no typos found; glosses read correctly
  ("la decisión de un tribunal", "una entrada no autorizada",
  "el préstamo para comprar una casa", "el tipo es un precio").

## Observations (non-blocking — not edition issues)

- O1. KIT "Measurements" says "P7-main 1977/2560 (core 1871, +106…)".
  The actual P7-main flow end is **1871** in every build-4 run log —
  the builder's own `scratch-fix-en-es-p7-dec07/run-122.log`,
  `dump.log`, `run-verify.log`, and my fresh scratch re-run all print
  `flow[P7-main] ended col 2/2 y=1871`. The rendered SVG is byte-identical
  and the geometry is verified directly (§2), so this is a transcription
  slip in WEEKLY-KIT.md only. Suggested fix: correct the KIT line to 1871
  (and drop the "+106" claim). No product impact; not counted as an issue.

## Issues

None. 0 issues found.

**Verdict: FINAL — 0 issues.**
