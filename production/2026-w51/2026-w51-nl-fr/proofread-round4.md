# Independent Round-4 Proofread — 2026-w51-nl-fr

**Edition:** 2026-w51-nl-fr (target nl, reader fr, VOL.8, issue week 2026-12-14 – 2026-12-20)
**Proofreader:** independent round 4 (not the builder, not the FIX3 agent)
**Date:** 2026-12-09 UTC
**Build:** render 5 (FIX3 build, 2026-12-09 ~06:26 UTC)

**Verdict: FINAL — 0 issues.**

This round re-ran every gate from scratch on the FIX3 build and re-read the
full deliverable (1020 lines of `.text.md` + all 8 cards). The FIX3 fix
(Q48/Q124 key A→B, note 0–1→1–0) is verified present and correct in source,
registry, text.md, and both PDF text layers. The two adjudicated inherited
core items are visually re-confirmed as whitespace-only (adjudication stands,
not overturned). No new issue found.

## Build SHAs — all four verified by sha256sum before any other work

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `42af1dbd3fbd981dcd92e03e95451dc2de3391f116d12489b2f5d1c936f5a103` |
| Web `Lucerna-VOL8.web.pdf` (slimmed) | 453,762 B | `2e61f8e04b2af58b4cbc526afde28ae9326a5a6e84dd61c584cfea514157df48` |
| Text `2026-w51-nl-fr.text.md` | 43,361 B | `d5e6a53aab598f6399569ed91cc097ed71fab0de145e230ffc3de0f39ae5db07` |
| `ABSTRACT.txt` | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |

All four match the task exactly. Print and text are the same byte sizes as
pre-fix (the changes are length-preserving: A→B, 0–1→1–0); the web PDF is
the slimmed file (see slimming gate below).

## FIX3 verification (the Q48/Q124 key error — fixed, verified independently)

- **Source:** `content34.py:161` (Q48) and `content8.py:39` (Q124) both read
  key `"B"`, note `"Feyenoord perd 1–0 à l'extérieur contre Willem II"`;
  stems unchanged (`Feyenoord verloor bij Willem II met... A. 0–1 ·
  B. 1–0 · C. 1–1`).
- **Article (text.md line 435):** "Feyenoord verloor verrassend met 1–0 bij
  hekkensluiter Willem II." — home-first 1–0, so key B is correct.
- **Registry (`registry.json`, SHA `be2bd66b…`):** Q48 and Q124 both key `B`,
  note `Feyenoord perd 1–0 à l'extérieur contre Willem II`.
- **text.md answers appendix:** line 1012 `48. B`, line 1020 `124. B`;
  `47. B`, `62. Niet waar` — all as expected.
- **Both PDF text layers (`-layout` extraction):** `48. B — Feyenoord perd
  1–0 …` and `124. B — Feyenoord perd 1–0 …` each appear 2× (P4 stem area
  is separate; the P8 answer lines are the 2 hits per file).
- **Q47 stays B** (`Le PSV gagne 2–1 à l'extérieur contre l'AZ`, matches
  article "PSV won pas in de slotfase bij AZ: 1–2" — away win, correct).
- **Q62 untouched, correct as written:** stem is subject-first
  ("Feyenoord won met 1–0 van Willem II. Waar of niet waar?", key
  `Niet waar`, note `Faux : Feyenoord a perdu 0–1, pas gagné`). The note
  keeps `0–1`: checked, not an inconsistency — French sports reporting
  writes the named team's score first ("X a perdu 0–1" = X scored 0),
  while the Q48/Q124 notes use home-first with `à l'extérieur` to
  disambiguate. Both conventions are valid French; the brief directs Q62
  untouched and it is correct. Not an issue.
- **Marquês: 0× everywhere** — `content34.py`, `content8.py`, text.md,
  all 8 SVGs, both PDF text layers; `Jose Marques` 1× in text.md:445,
  P4 SVG, and each PDF layer. No reflow (P4 card viewed; darts paragraph
  wraps at the same points).

## Gates re-run independently (from scratch, in my own scratch dir)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-fr-r4-dec08/`
(all logs, scripts and the render driver there).

- **freeze.py diff --strict-cjk:** rc=0. Added CJK **0** on every page.
  Added Latin strings 424 total (same total as R2/R3 — expected
  translation; the note swap is 1-for-1).
- **freeze.py baseline (core re-render, under the shared render lock,
  claimed as `proof-nl-fr-r4-dec08` and released):** rc=0. **8/8 SVGs
  byte-identical**; shipped core SVGs unchanged (re-hashed before/after).
- **run.py (in a scratch build copy, under the render lock; shipped files
  untouched):** rc=0, **0 `!!` overflow markers, TOTAL 150, ALL DONE**.
  All 8 regenerated SVGs byte-identical to the shipped SVGs — the shipped
  build is reproducible.
- **p8.py extract --total 150:** edition **150/150**, core 150/150.
- **p8.py compare:** **CLEAN**, missing=[] extra_count=0 uncertain=[]
  keydiff=[48, 124, 137, 138] — the deliberate [48, 124] plus inherited
  [137, 138] (reader-language translation answers).
- **occlusion_audit.py:** selftest OK (all 6 planted classes fired, clean
  controls silent); edition **0 flags, NEW vs core: 0**; core 0 flags.
- **boxtitle_check.py:** **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG
  ONBEKEND` +40.5 px. Core run: same title, same +40.5 px (1 DEFECT in
  core itself).
- **spill_sweep.py:** **1 SPILL, 74 OBSERVE** — P2 facts-box last line
  `lijnnummers IC, ICD en S.` BELOW +7.77 px, box (1439.5, 644.7, 422.5,
  455.0) bottom 1099.8, line y=1107.5. Core run: identical 1 SPILL at
  identical coordinates/box.
- **style_check.py:** **rc 0** — P1–P7 min font 11.62 pt, P8 min 10.12 pt;
  paper #fbfaf6 present; VOL.4/VOL.5 counts 0; badges 144, mismatches
  none; badge non-ASCII none. (Fills outside palette are the P6 chart
  colours, as in R2/R3.)
- **pdf_edge_scan.py (print PDF):** **8 pages, 0 TOUCH, 0 NEAR**.
- **pdftotext `-layout` print vs web:** **byte-identical, 112,584 bytes
  each**; both PDFs 8 pages.
- **pdftotext plain print vs web:** differs by exactly one blank line
  (line 8) — see judgment below.
- **Own D2 eaten-space scan (`r4_d2_scan.py`, fresh script for R4):**
  **0 eaten adjacencies** in SVG text nodes and in both PDF text layers;
  18 spaced CJK↔Latin boundaries in each PDF layer; the print/web sets
  differ only in that one boundary (`a\n\n荷` vs `a\n荷`) — the same
  single blank line at line 8.
- **Own P8 baseline (PyMuPDF span origins):** last content baseline
  y_pdf=1902.98 pt → **y_svg=2537.30 px** (text `114. A — Son avis
  n'arrivera que vers le 15 janvier`), clearance 22.70 px to bottom 2560;
  footer baseline y_pdf=1968.00 pt → 2624 px; min key font 10.125 pt.
  Identical to R2/R3.
- **Web PDF slimming (own check):** `pdfimages -list` — **all 8 images
  `jpeg` (DCTDecode), 0 Flate**; file 453,762 B. Print PDF images remain
  Flate, as expected (print is not slimmed).

## Judgment: the one-blank-line plain-text difference is NOT a defect

It is a pre-existing pdftotext plain-mode extraction artifact, not a
content difference:

1. Layout extraction (which preserves reading order) is byte-identical
   between print and web, 112,584 bytes each — the content is the same.
2. My D2 scan localises the difference to a single boundary in the
   masthead block: print has `a\n\n荷`, web has `a\n荷` — one extra
   newline between "De Lucerna" and the CJK masthead line. Plain-mode
   pdftotext inserts block breaks differently for the two files' text
   streams; the masthead is the first block, hence line 8.
3. Slimming cannot cause it: `flate_to_jpeg` only swaps image XObjects;
   it does not touch any text stream. The difference sits in the
   masthead text, far from any image.
4. FIX3's log records the identical single blank line already present in
   the unslimmed web PDF (print-vs-unslimmed diff = same line;
   unslimmed-vs-slimmed plain diff empty). I could not re-verify that
   fourth point directly because the unslimmed file was replaced by the
   slimmed one — points 1–3 above are my own verification and are
   sufficient: the web text layer is byte-identical to print in layout
   mode, which is the SOP's acceptance criterion.

## Render-diff note (print vs slimmed web, own measurement)

My own 72 dpi PyMuPDF full-frame mean-abs-diff print-vs-web: P1 0.001099,
P2 0.000354, P3 0.000574, P4 0.000270, P5 0.000373, P6 0.000765,
P7 0.000989, P8 0.000237. These are higher than the 0.000210–0.000338
figures quoted in FIX3-LOG — but those figures sit in the slimming
section and are consistent with an unslimmed-vs-slimmed comparison (same
web-resolution images, JPEG artifacts only), which can no longer be
re-run since the unslimmed file was replaced. My figures measure
print-vs-web, which includes the intended webpdf image downsampling
(print images up to 582 ppi vs web 69 ppi); only ~4% of pixels differ at
all, with a mean of ~0.026 over the differing pixels — image resampling,
not content. The text layer is byte-identical, so this is not a defect.

## Full 150-key check (own script `r4_keycheck.py`, fresh for R4)

- AST-parsed edition source (`.ex` + `match_set` expanded): **150
  entries**; core-nl source also 150.
- **Edition source vs registry.json:** keys match on all 150. The only
  note diffs are representation artifacts of my own parser: Q25–28 and
  Q141–144 (`match_set` items — registry stores the rendered
  `word=gloss key` form, e.g. `kerstvakantie=les vacances de Noël b`,
  while the source holds the raw definition; keys b/a/d/c and c/a/d/b
  match) and Q150 (registry note is the rendered French text, source
  note is None). No content discrepancy.
- **Core vs edition:** 141 entries differ only in the note language
  (Chinese → French explanation layer, expected). Key differences:
  exactly **Q48 (A→B), Q124 (A→B), Q137, Q138, Q150** — the last three
  are reader-language re-aims (translation sentences / writing
  placeholder), as in R3.
- **Grounding, 150/150 accounted:** STRICT 127, MATCH 18 (includes the
  numeric keys Q46/Q85/Q87 and stem-grounded items), CROSS 4
  (translation items), EXEMPT 1 (Q150), **MISS 0**. Verified by hand:
  Q46 2000−19=1981, Q85 41+29=70, Q87 41+29+18+12=100 (chart values
  41/29/18/12 confirmed on the P6 card); Q97 `Het kabinet besloot op
  4 december.` — `besloot` is a stem-supplied word (exercise D gives
  the words `het kabinet / besloot / op 4 december`), fact grounded in
  P6 ("Vrijdag 4 december hakte het kabinet de knoop door"). Same
  adjudicated case as R2/R3, confirmed legitimate.
- Answers appendix in text.md: **150/150 entries**, numbers 1–150 all
  present, `**Page 1**`–`**Page 8**` lines present, keys match registry.
- Model essay (P8-H): **exactly 98 words** by count — matches the Q150
  note `(98 mots)`.
- P7 golden sentences: 8/8 Dutch quotes verbatim from cited pages with
  French translations and `Pagina N` labels (verified in read-through).
- P6 chart bars [164, 116, 72, 48] for values 41/29/18/12, with the
  `OEFENDATA — verzonnen cijfers` disclosure present.
- Dates/weekdays re-checked with `date -d` (Europe/Amsterdam): 7 Dec
  Monday, 12 Dec Saturday, 13 Dec Sunday, 14 Dec Monday, 15 Dec
  Tuesday, 17 Dec Thursday, 18 Dec Friday, 19 Dec Saturday, 20 Dec
  Sunday — all consistent with the articles.

## Adjudicated items — verified independently, adjudication CONFIRMED (not overturned)

1. **P2 SPILL +7.77 px and P4 boxtitle +40.5 px are non-blocking inherited
   core items**, byte-identical in core-nl. Visually re-confirmed on the
   rendered cards: the P2 line sits below the cream box bottom edge but
   fully legible in clear whitespace (next box `EN JIJ?` starts well
   below with a gap); the P4 title extends ~40 px past the cream box's
   right edge into blank page margin, with no content to its right.
   Neither overlaps any content. Adjudication stands.
2. **p8 keydiff=[48, 124, 137, 138]** — [48, 124] is this round's
   deliberate fix; [137, 138] is EXPECTED (reader-language translation
   answers); Q150 (writing placeholder, never printed) — design, not a
   defect.
3. **5 TO-FILL items inherited from core KIT §8, deferred to VOL.9** — not
   filled, not flagged: Top 2000 top 10, Top 2000 full list, Belastingplan
   vote (Eerste Kamer, Tue 15 Dec), matchday-16 results, reader letters +
   best P8 texts. Christmas holidays from Sat 19 Dec are covered (P1/P2).
   The VOL.9 promises are restated on P7 (`VOLGENDE WEEK` band) and P2/P3/P4.
4. **Cross-page groundings Q32/Q45, Q33, Q77 are core design** — not defects.

## Full text read (own work)

- Read all 1020 lines of `2026-w51-nl-fr.text.md` in full. No spelling,
  agreement, punctuation, or explanation-layer errors found; every French
  note/gloss corresponds to a Dutch word that occurs in the article.
- All 13 section heads present on the right pages (R2 fix still in
  place); P8 section E VERTAAL holds Q137–140; D MAAK DE ZINNEN holds
  only its 4 word-order items.
- Spot-verified answer keys against stems/articles during the read-through
  (Q7–Q10, Q46, Q47/Q48/Q49, Q62, Q85, Q87, Q113–Q120, Q121–Q132,
  Q141–Q144): all correct.
- ABSTRACT.txt (292 B, SHA unchanged from R3): French, names the real
  topics (Buma 17 Dec, Top 2000 14 Dec, 17e journée, Serious Request
  Arnhem, fatbike dès 14 ans, vote 15 Dec), A2–B2, 150 exercices.

## Visual check — all 8 cards viewed in full (render 5)

- P1: clean; banner one line with `et`, no collision; Binnenhof photo +
  caption fine; masthead/footer correct.
- P2: clean except the adjudicated facts-box spill (whitespace only).
- P3: clean; B word list whole in col 1; canal photo + caption fine.
- P4: clean except the adjudicated box-title overflow (whitespace only);
  article reads "Feyenoord verloor verrassend met 1–0 bij hekkensluiter
  Willem II"; Q48 stem unchanged (`A. 0–1 · B. 1–0 · C. 1–1`); Q62 stem
  unchanged (subject-first); darts paragraph still `Jose Marques`, no
  reflow.
- P5: clean; island photo + caption fine.
- P6: clean; chart bars + values + disclosure present; cyclists photo fine.
- P7: clean; three grammar columns, PAS OP clinic, HET WOORD box, letters,
  books photo, 8 golden sentences, VOLGENDE WEEK band fine.
- P8: clean; sections A–H all present including E VERTAAL with Q137–140;
  **answer keys read `48. B — Feyenoord perd 1–0 à l'extérieur contre
  Willem II` and `124. B — Feyenoord perd 1–0 à l'extérieur contre
  Willem II`**; Q124 stem unchanged; Q62 note intact
  (`62. Niet waar – Faux : Feyenoord a perdu 0–1, pas gagné`); model
  essay present; pen photo placed with caption clear of the ANTWOORDEN
  rule; all 150 keys printed in 4 columns, last content baseline clear
  of the footer.

## Notes for the coordinator

- Render-lock note: during this round the lock was held in turn by
  `fix-nl-ja-q48-dec08`, `fix-nl-zh-cn-q48-dec08`, `fix-nl-ko-q48-dec08`,
  `fix-nl-it-q48-dec08`, and `fix-nl-en-q48-dec08`; my driver waited
  (5 s foreground poll, attempts 1–63), claimed as `proof-nl-fr-r4-dec08`
  at 06:43:25Z, ran the two render steps, and released the lock at
  06:44:53Z. No other agent's owner.txt was touched; the lock dir was
  empty afterwards.
- No files in the edition dir were modified except this report. Core-nl
  untouched. No git commands run, nothing committed or pushed, no
  index.json edits. No disk-quota errors encountered.

**Verdict: FINAL — 0 issues.**
