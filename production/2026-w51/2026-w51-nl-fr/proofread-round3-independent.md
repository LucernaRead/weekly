# Independent Round-3 Proofread — 2026-w51-nl-fr

**Edition:** 2026-w51-nl-fr (target nl, reader fr, VOL.8, issue week 2026-12-14 – 2026-12-20)
**Proofreader:** independent round 3 (not the builder, not the fix agent)
**Date:** 2026-12-09 UTC
**Build:** render 4 (FIX2 build, 2026-12-09 ~01:21 UTC)

**Verdict: FINAL — 0 issues.**

This round re-ran every gate from scratch on the FIX2 build and re-read the full
deliverable (1021 lines of `.text.md` + all 8 cards). The three R2 issues are
verified fixed; the two adjudicated inherited core items are visually re-confirmed
as whitespace-only (adjudication stands, not overturned). No new issue found.

## Build SHAs — all four verified by sha256sum before any other work

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `683dd67da773486686528069c4ad72b79c897568a2e53acca3a02bac8efe79a1` |
| Web `Lucerna-VOL8.web.pdf` | 1,580,333 B | `34a6b8ed23d6808841d564f7193dcba1b936fd2c94f78c5a215eacb2040a2218` |
| Text `2026-w51-nl-fr.text.md` | 43,361 B | `cc3482172503a96c7f6f0b0855c05b4f68ab58cbba723957399ef027e468daac` |
| `ABSTRACT.txt` | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |

All four match the task exactly. Filenames are UNSUFFIXED.

## Gates re-run independently (from scratch, in my own scratch dir)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-fr-r3-dec08/`
(all logs, scripts and crops there).

- **freeze.py diff --strict-cjk:** rc=0. Added CJK **0** on every page.
  Added Latin strings 424 total (same total as R2 — expected translation).
- **freeze.py baseline (core re-render, under the shared render lock, claimed
  as `proof-nl-fr-r3-dec08` and released):** rc=0. **8/8 SVGs byte-identical**;
  shipped core SVGs unchanged.
- **p8.py extract --total 150:** edition **150/150**, core 150/150.
- **p8.py compare:** **CLEAN**, missing=[] extra_count=0 uncertain=[]
  keydiff=[137, 138] — expected (reader-language translation answers).
- **occlusion_audit.py:** selftest OK (all 6 planted classes fired, clean
  controls silent); edition **0 flags, NEW vs core: 0**.
- **boxtitle_check.py:** **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND`
  +40.5 px. Core run: same title, same +40.5 px (1 DEFECT in core itself).
- **spill_sweep.py:** **1 SPILL, 74 OBSERVE** — P2 facts-box last line
  `lijnnummers IC, ICD en S.` BELOW +7.77 px, box (1439.5, 644.7, 422.5, 455.0)
  bottom 1099.8, line y=1107.5. Core run: identical 1 SPILL at identical
  coordinates/box. OBSERVE 75→74 vs R2 is exactly the vanished P1 banner
  second-line candidate (Fix 2 made the banner one node).
- **pdftotext -layout print vs web:** **byte-identical, 112,584 bytes each**;
  both PDFs 8 pages.
- **run.py (in a scratch build copy, under the render lock; shipped files
  untouched):** rc=0, **0 `!!` overflow markers, TOTAL 150, ALL DONE**.
  All 8 regenerated SVGs byte-identical to the shipped SVGs — the shipped
  build is reproducible.
- **Own D2 eaten-space scan (`r3_d2_scan.py`, re-pointed at the new files):**
  **0 eaten adjacencies** in SVG text nodes and in both PDF text layers;
  16 spaced CJK↔Latin boundaries in each PDF layer, print/web sets identical.
- **Own P8 baseline (PyMuPDF span origins, not flow cursor):** last content
  baseline y_pdf=1902.98 pt → **y_svg=2537.30 px** (text `114. A — Son avis
  n'arrivera que vers le 15 janvier`), clearance 22.70 px to bottom 2560;
  footer baseline y_pdf=1968.00 pt → 2624 px; min key font size 10.125 pt.
  Identical to R2.

## FIX2 verification (the three R2 issues — all fixed)

1. **BLOCKING, FIXED — all 13 section heads present in `.text.md`, on the
   right pages:** P2 `A BEGRIJPEN` (line 269), `B WOORDEN` (281), `C CIJFERS`
   (293), `D WOORDEN` (303); P3 `A BEGRIJPEN` (377), `D REKENEN` (413);
   P4 `A BEGRIJPEN` (469); P5 `A BEGRIJPEN` (571); P6 `B BEGRIJPEN` (701),
   `C WOORDEN` (713); P7 `A2 DECEMBERWOORDEN` (741), `B2 ALS-ZINNEN` (773);
   P8 `E VERTAAL` (947). The two restored band titles are also present
   (`CULTUUR　CULTURE` P3, `SPORT　SPORT` P4). **Q137–140 file under
   `E VERTAAL`** (lines 949–955, stems match registry Q137–Q140 keys);
   the P8 `D MAAK DE ZINNEN` block holds only its 4 word-order items.
   **Answers appendix intact: 150/150 entries**, numbers 1–150 all present,
   `**Page 1**`–`**Page 8**` lines present, keys match registry.
2. **FIXED — P1 banner reads `…Top 2000 et la 17e journée d'Eredivisie`:**
   verified as one SVG text node (`p1-voorpagina.svg`) and on the rendered
   P1 card — one clean line inside the dark band, no collision.
3. **FIXED — P4 darts name is `Jose Marques`:** verified independently with
   my own web search (not the fix agent's): PDC draw listings and Sky Sports,
   Flashscore, dartsnews, live-darts, Sporting Life all spell the player
   **Jose Marques** (no accents); `(6) Michael van Gerwen v Jose Marques`,
   Friday 18 December evening session. (One outlet, eventmasters.co.uk,
   writes `José Marques`; the PDC form is unaccented and the article reports
   the PDC draw, so `Jose Marques` is correct.) Verified on the rendered P4
   card — `…en Michael van Gerwen tegen Jose Marques (vrijdag 18 december,
   avondsessie).` — paragraph wraps at the same points, no reflow (freeze
   diff shows exactly the renamed node on P4).

## Adjudicated items — verified independently, adjudication CONFIRMED (not overturned)

1. **P2 SPILL +7.77 px and P4 boxtitle +40.5 px are non-blocking inherited
   core items**, byte-identical in FINAL core-nl. Visually verified with
   fresh 2× crops (saved in scratch as `crop-p2-factsbox-2x.png` and
   `crop-p4-boxtitle-2x.png`): the P2 line sits below the cream box bottom
   edge but fully legible in clear whitespace (next box `EN JIJ?` starts
   well below with a gap); the P4 title extends ~40 px past the cream box's
   right edge into blank page margin, with no content to its right. Neither
   overlaps any content. Adjudication stands.
2. **p8 keydiff=[137, 138] is EXPECTED** (reader-language translation
   answers); registry additionally lists Q150 (writing placeholder, never
   printed) — design, not a defect.
3. **5 TO-FILL items inherited from core KIT §8, deferred to VOL.9** — not
   filled, not flagged: Top 2000 top 10, Top 2000 full list, Belastingplan
   vote (Eerste Kamer, Tue 15 Dec), matchday-16 results, reader letters +
   best P8 texts. Christmas holidays from Sat 19 Dec are covered (P1/P2).
   The VOL.9 promises are restated on P7 (`VOLGENDE WEEK` band) and P2/P3/P4.
4. **Cross-page groundings Q32/Q45, Q33, Q77 are core design** — not defects.

## Full text read and answer verification (own work)

- Read all 1021 lines of `2026-w51-nl-fr.text.md` in full. No spelling,
  agreement, punctuation, or explanation-layer errors found; every French
  note/gloss corresponds to a Dutch word that occurs in the article.
- Registry (`registry.json`): 150 entries, numbers 1–150 in order.
- Own registry-from-source check (`r3_keycheck.py`, AST-based, no imports):
  edition source yields 150 entries; **edition source vs registry.json
  diffs: NONE**; core source vs edition source diffs: **only Q137/Q138/Q150
  keys** — Q137 core `布马赶不上 12 月 17 日的期限。` vs edition
  `Buma rate le délai du 17 décembre.`; Q138 core `PSV 以 35 分领跑。` vs
  edition `Le PSV mène avec 35 points.`; Q150 core `（开放题，范文如下）`
  vs edition `(exercice libre, texte modèle ci-dessous)`. All expected.
- Own token-aware key-in-article check (full 150, re-run from scratch, core
  article corpus = frozen Dutch layer): **STRICT 96, CROSS 32, INFLECT 9,
  COMPUTED 3 (Q46 2000−19=1981, Q85 41+29=70, Q87 41+29+18+12=100), MATCH 8,
  EXEMPT 1 (Q150), MISS 1**. The single MISS is Q97
  `Het kabinet besloot op 4 december.` — `besloot` is a stem-supplied word;
  the fact is grounded in P6 (`Vrijdag 4 december hakte het kabinet de
  knoop door`), so this is legitimate supplied-word sentence building, not
  a defect. CROSS 32 includes all P8 re-test items (facts live on P1–P7 by
  design) plus adjudicated Q32/Q33/Q45/Q77. Total accounted: **150/150**.
- Spot-verified answer keys against stems/articles during the read-through
  (Q7–Q10, Q46, Q85, Q87, Q113–Q120, Q121–Q132, Q141–Q144): all correct.
- Model essay (P8-H): **exactly 98 words** by count from the `.text.md`
  text — matches the Q150 note `(98 mots)`.
- P7 golden sentences: 8/8 Dutch quotes verbatim from cited pages with
  French translations and `Pagina N` labels (verified in read-through).
- P6 chart bars [164, 116, 72, 48] for values 41/29/18/12, with the
  `OEFENDATA — verzonnen cijfers` disclosure present.
- Dates/weekdays: R2 verified the full set with `date -d`
  (Europe/Amsterdam); no date or weekday changed in FIX2 (the two changed
  lines are the banner conjunction and the darts name, neither a date).
  Re-checked in this read: 17 Dec = Thursday (Buma deadline, Eerste Kamer
  vote Tue 15 Dec, Serious Request Fri 18 Dec, Christmas holidays Sat 19 Dec)
  — all consistent with the articles.

## Visual check — all 8 cards viewed in full (render 4)

- P1: clean; banner one line with `et`, no collision; `NU JIJ À TOI DE JOUER`
  head above the Binnenhof photo (core layout, no overlap); masthead/footer
  correct; no literal U+3000 visible.
- P2: clean except the adjudicated facts-box spill (whitespace only,
  confirmed by 2× crop).
- P3: clean; B word list whole in col 1
  (`lijst · lichtkunstwerken · tijdslot · afscheid · stembus`); no orphans.
- P4: clean except the adjudicated box-title overflow (whitespace only,
  confirmed by 2× crop); darts paragraph with `Jose Marques`, no reflow.
- P5: clean; B word list whole in col 1
  (`dj's · line-up · streamen · reünie · doneren · overleven`); island photo
  + caption fine.
- P6: clean; chart bars + values + disclosure present; C word list whole in
  col 2 (`minimumleeftijd · identificatieplicht · helmplicht · leverancier`);
  cyclists photo fine.
- P7: clean; three grammar columns, PAS OP clinic, HET WOORD box, letters,
  books photo, 8 golden sentences in-column with `Pagina N`, VOLGENDE WEEK
  band fine.
- P8: clean; sections A–H all present including E VERTAAL with Q137–140;
  model essay present; pen photo placed with caption clear of the
  ANTWOORDEN rule; all 150 keys printed in 4 columns, last content baseline
  clear of the footer.

## Notes for the coordinator

- Render-lock note: during this round the lock directory
  `tools/render.lock.d/` was found present but empty (owner.txt gone, holder
  pid dead) at ~01:30Z; I verified no live holder/render process, then
  claimed and released normally for the two render steps (freeze baseline,
  run.py in scratch copy). No other agent's lock was touched.
- No files in the edition dir were modified except this report. Core-nl
  untouched. No git commands run, nothing published, nothing deleted outside
  my scratch dir.

**Verdict: FINAL — 0 issues.**
