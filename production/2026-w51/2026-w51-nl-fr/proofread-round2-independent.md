# Independent Round-2 Proofread — 2026-w51-nl-fr

**Edition:** 2026-w51-nl-fr (target nl, reader fr, VOL.8, issue week 2026-12-14 – 2026-12-20)
**Proofreader:** independent round 2 (not the builder)
**Date:** 2026-12-08 / 2026-12-09 UTC
**Build:** render 3, 2026-12-09 00:54 UTC

**Verdict: NOT FINAL — 3 issues** (1 blocking defect class with 13 instances + 2 minor items).

The builder's round-1 self-proofread was CLEAN but is not a FINAL certification; this independent conclusion governs. Per the brief, the verdict is FINAL only at 0 issues.

## Build SHAs — all four verified by sha256sum before any other work

| File | Size | SHA-256 |
|---|---|---|
| Print `Lucerna-VOL8.pdf` | 20,751,355 B | `ea4003a04527ac948b96a0d50ec8e58992cee58505cc629107f38c69c553479f` |
| Web `Lucerna-VOL8.web.pdf` | 1,580,336 B | `1dde990afaec1485664d61654d0a73775a14df9967169aa96205a81ac81fd754` |
| Text `2026-w51-nl-fr.text.md` | 43,164 B | `3a4b63606a1ee921bc941df2941d781c7aeee0a3df8a3f78bd4873e13475cef6` |
| `ABSTRACT.txt` | 292 B | `bf1db67c5f04750ef9ff8aa8f748fa054d5b4378df2e81e3185310453aefd45a` |

Filenames are UNSUFFIXED. All four match the task exactly.

## Gates re-run independently (from scratch, in my own scratch dir)

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-nl-fr-r2-dec08/` (all logs, scripts and crops there).

- **freeze.py diff --strict-cjk:** rc=0. Added CJK **0** on every page. Added Latin strings 424 total (expected translation).
- **freeze.py baseline (core re-render):** rc=0. **8/8 SVGs byte-identical**; shipped core SVGs unchanged.
- **p8.py extract --total 150:** edition **150/150**, core 150/150.
- **p8.py compare:** **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[137, 138] — expected (reader-language translation answers).
- **occlusion_audit.py:** selftest OK (all 6 planted classes fired, clean controls silent); edition **0 flags, NEW vs core: 0**.
- **boxtitle_check.py:** **0 DEFECT, 1 OBSERVE** — P4 `SPEELRONDE 16: NOG ONBEKEND` +40.5 px. Core run: same title, same +40.5 px (1 DEFECT in core itself).
- **spill_sweep.py:** **1 SPILL, 75 OBSERVE** — P2 facts-box last line `lijnnummers IC, ICD en S.` BELOW +7.77 px, box (1439.5, 644.7, 422.5, 455.0) bottom 1099.8, line y=1107.5. Core run: identical 1 SPILL at identical coordinates/box.
- **pdftotext -layout print vs web:** **byte-identical, 112,548 bytes each**; both PDFs 8 pages.
- **Own D2 eaten-space scan (`r2_d2_scan.py`):** **0 eaten adjacencies** in SVG text nodes and in both PDF text layers; 16 spaced CJK↔Latin boundaries in each PDF text layer, print/web sets identical.
- **Own P8 baseline (PyMuPDF span origins, not flow cursor):** last content baseline y_pdf=1902.98 pt → **y_svg=2537.30 px** (text `114. A — Son avis n'arrivera que vers le 15 janvier`), clearance 22.70 px to bottom 2560; footer baseline y_pdf=1968.00 pt → 2624 px; min key font size 10.125 pt. Matches the builder's measurement exactly.

## Adjudicated items — verified independently, adjudication CONFIRMED

1. **P2 SPILL +7.77 px and P4 boxtitle +40.5 px are non-blocking inherited core items**, identical in FINAL core-nl. Visually verified with crops (saved in scratch as `crop-p2-factsbox.png` and `crop-p4-boxtitle.png`): the P2 line sits below the cream box bottom edge but in clear whitespace (next box `EN JIJ?` starts at y=1125.8, well below); the P4 title extends ~40 px past the cream box's right edge into blank page margin, with no content to its right. Neither overlaps any content. Adjudication stands.
2. **p8 keydiff=[137, 138] is EXPECTED** (reader-language translation answers); registry additionally lists Q150 (writing placeholder, never printed) — design, not a defect.
3. **5 TO-FILL items inherited from core KIT §8, deferred to VOL.9** — not filled, not flagged: Top 2000 top 10, Top 2000 full list, Belastingplan vote (Eerste Kamer, Tue 15 Dec), matchday-16 results, reader letters + best P8 texts. Christmas holidays from Sat 19 Dec are covered (P1/P2).
4. **Cross-page groundings Q32/Q45, Q33, Q77 are core design** — not defects.

## Full text read and answer verification (own work)

- Read all 990 lines of `2026-w51-nl-fr.text.md` in full. All 150 answers checked against stems/articles during the read-through; no answer errors found by manual review.
- Registry (`registry.json`): 150 entries, numbers 1–150 in order; levels A2 47 / B1 71 / B2 32; types: Compléter les phrases 64, Choix unique 45, Texte à trous 13, Associer les mots 8, Faire des phrases 8, Vrai ou faux 7, Traduction 4, Écriture 1; per page 10/18/18/18/18/18/12/38.
- Own registry-from-source check (`r2_keycheck.py`, AST-based, no imports): edition source yields 150 entries; **edition source vs registry.json diffs: NONE**; core source vs edition source diffs: **only Q137/Q138/Q150 keys** — Q137 core `布马赶不上 12 月 17 日的期限。` vs edition `Buma rate le délai du 17 décembre.`; Q138 core `PSV 以 35 分领跑。` vs edition `Le PSV mène avec 35 points.`; Q150 core `（开放题，范文如下）` vs edition `(exercice libre, texte modèle ci-dessous)`. All expected.
- Own token-aware key-in-article check (150, re-run from scratch, core article corpus = frozen Dutch layer): **STRICT 96, CROSS 32, INFLECT 9, COMPUTED 3 (Q46 2000−19=1981, Q85 41+29=70, Q87 41+29+18+12=100), MATCH 8, EXEMPT 1 (Q150), MISS 1**. The single MISS is Q97 `Het kabinet besloot op 4 december.` — `besloot` is a stem-supplied word; the fact is grounded in P6 (`Vrijdag 4 december hakte het kabinet de knoop door`), so this is legitimate supplied-word sentence building, not a defect. CROSS 32 includes all P8 re-test items (facts live on P1–P7 by design) plus adjudicated Q32/Q33/Q45/Q77. Do NOT trust the builder's 137/2/10/1 counts — these are my own re-run numbers.
- Answers appendix in `.text.md`: **150/150 entries, numbers in order, keys match registry exactly** (Q150 prints the ✓ note as designed).
- Model essay (P8-H): **exactly 98 words** by count from `content8.py` MODELO; matches the Q150 note `(98 mots)`.
- P7 golden sentences: 8/8 Dutch quotes verbatim from cited pages with French translations and `Pagina N` labels (verified in read-through).
- P6 chart bars [164, 116, 72, 48] for values 41/29/18/12 (chart visually verified on P6 card).
- Dates/weekdays verified with `date -d` (Europe/Amsterdam): 2026-12-14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; 2026-12-07 Mon, 2026-12-04 Fri, 2026-12-06 Sun, 2026-12-02 Wed, 2026-12-01 Tue, 2026-12-08 Tue, 2026-12-12 Sat, 2026-12-13 Sun, 2026-12-24 Thu, 2027-01-03 Sun, 2027-01-04 Mon, 2027-02-28 Sun, 1843-12-19 Tue, 2026-11-30 Mon, 2026-11-23 Mon, 2026-11-20 Fri, 2026-11-12 Thu, 2026-11-17 Tue, 2027-01-15 Fri, 2026-12-11 Fri, 2026-11-01 Sun, 2026-12-31 Thu. All weekdays stated in the edition match.

## Visual check — all 8 cards viewed in full (render 3)

- P1: clean; `NU JIJ À TOI DE JOUER` head sits directly above the Binnenhof photo (core layout, no overlap); masthead/footer render correctly; no literal `\u3000`.
- P2: clean except the adjudicated facts-box spill (whitespace only, confirmed by crop).
- P3: clean; B word list whole in col 1 (`lijst · lichtkunstwerken · tijdslot · afscheid · stembus`); no orphans.
- P4: clean except the adjudicated box-title overflow (whitespace only, confirmed by crop).
- P5: clean; B word list whole in col 1 (`dj's · line-up · streamen · reünie · doneren · overleven`); island photo + caption fine.
- P6: clean; chart bars + values + disclosure present; C word list whole in col 2 (`minimumleeftijd · identificatieplicht · helmplicht · leverancier`); cyclists photo fine.
- P7: clean; three grammar columns, PAS OP clinic, HET WOORD box, letters, books photo, 8 golden sentences in-column with `Pagina N`, VOLGENDE WEEK band fine.
- P8: clean; sections A–H all present including E VERTAAL; model essay present; pen photo placed with caption clear of the ANTWOORDEN rule; all 150 keys printed in 4 columns.

## Issue 1 (blocking, in a shipped deliverable): 13 section heads missing from `.text.md`

The shipped `.text.md` is missing **13 section heads** that exist in the printed edition (SVG/PDF), so exercises are misfiled in the site body text — worst case P8 Q137–140 (Traduction) appear under `D MAAK DE ZINNEN` instead of under `E VERTAAL`.

Missing heads: P2 `A BEGRIJPEN`, `B WOORDEN`, `C CIJFERS`, `D WOORDEN`; P3 `A BEGRIJPEN`, `D REKENEN`; P4 `A BEGRIJPEN`; P5 `A BEGRIJPEN`; P6 `B BEGRIJPEN`, `C WOORDEN`; P7 `A2 DECEMBERWOORDEN`, `B2 ALS-ZINNEN`; P8 `E VERTAAL`. Present in `.text.md`: only 18 heads (e.g. `B WOORDEN UIT DE TEKST`, `C HET PERFECTUM`, `A VUL DE KRONIEK IN` … `H SCHRIJF ZELF`).

Root cause proven: the builder's exporter `textmd_nl.py` (in `scratch-fanout-nl-fr-dec08/`) uses `is_prose()`, whose Latin branch requires an ASCII space (`" " in s.strip()`). All 13 missing heads contain only the ideographic space U+3000 as separator (e.g. `E　VERTAAL`); direct test: `is_prose("E\u3000VERTAAL") == False` while `is_prose("D\u3000MAAK DE ZINNEN") == True` (ASCII spaces inside). Heads are deduped per (page, string), so this is a filter drop, not a dedup collision.

Reproduction: re-running the builder's `textmd_nl.py` myself into my scratch reproduces the shipped file exactly (476 items, 0 VERTAAL; only diff vs shipped is 2 trailing blank lines before the `## Answers` appendix).

Cross-check: sibling `2026-w51-nl-en` `.text.md` contains all 31 corresponding heads (including `E　VERTAAL` line 1005, `A2　DECEMBERWOORDEN`, `B2　ALS-ZINNEN`), so the standard is heads present — this is edition-specific, not accepted practice.

My broader completeness script (`r2_textmd_completeness.py`, 611 expected strings, 166 "missing") mostly flags by-design omissions (P8 key notes, type labels, `e.bridge` instruction headers, f-string bridges, furniture) — triaged; the 13 heads are the real defect class. The printed PDF/SVG are unaffected (heads render; P8 SVG `E VERTAAL` confirmed present, all 8 P8 section heads A–H present in SVG).

Fix suggestion for the fix agent: patch `is_prose` to treat U+3000 as a space (or admit heads explicitly), regenerate `.text.md` + Answers appendix, re-verify SHAs. I did not fix it (out of scope for the proofreader role).

## Issue 2 (minor, reader-facing French): P1 banner missing conjunction

Source `content12.py:28`: `p.text(RIGHT - 30, 568, "Cette semaine: la liste complète du Top 2000　la 17e journée d'Eredivisie",...)` — renders on P1 as `Cette semaine: la liste complète du Top 2000 la 17e journée d'Eredivisie`, two noun phrases jammed together with no `et` or comma. Suggested fix: insert `et` (or a comma) between the two items.

## Issue 3 (minor, name spelling): `José Marquês` in the P4 darts article

The P4 sports article (`.text.md` line 429) names the darts opponent `José Marquês`. The PDC official schedule and Dutch sources spell the player **Jose Marques** (no circumflex). Suggested fix: `José Marques`.

## Facts spot-checked against live sources (web search, 2026-12-08/09) — all confirmed unless noted

- **Eredivisie R15**: AZ–PSV 1–2 (Mijnans 9', Meerdink 90+1, 98th-minute winner, PSV 35 pts); Willem II–Feyenoord 1–0 (Devin Haen, 39'); Ajax–Utrecht 4–0 (Arokodare ×2, 39'/45'); Telstar–Groningen 1–1, Sparta–NEC 0–3, Fortuna–PEC 0–0, Heerenveen–Cambuur 2–1, ADO–Excelsior not played; standings PSV 35, Ajax 32, Twente 30, Heerenveen 30, AZ 27, Feyenoord 26; Feyenoord 9 matches without a win. MD16 times confirmed (Utrecht–Fortuna Sat 12 Dec 16:30 CET, Heerenveen–GAE 18:45, PEC–Excelsior 21:00, PSV–Telstar Sun 12:15).
- **Jílek 10,000 m WR 12:23.47**, Thialf, World Cup 3, 2026-12-05 (Wikipedia + NOS + multiple outlets; previous record Ghiotto 12:25.69). Skating: Conijn 5000 m 6:49.92, Grevelt 1000 m 1:14.51, both first individual World Cup wins, Thialf Fri 4 Dec.
- **Kramer**: age 70; stopped Fri 2026-12-04; with Sinterklaasjournaal since 2005; `ruim twintig jaar`; three Sinterklazen (Bram van der Vlugt, Stefan de Walle, Gijs Naber); `Het is mooi geweest` + `Adios`; Merel Westrik `pepernoten-pensioen`; focusing on music. `21 jaar` (P7 + Q123 note): AD headline `na bijna 21 jaar`, Dutch Times `after 21 years` — approximately right; the article's vague `ruim twintig jaar` is the primary claim.
- **Words of the Year**: Oxford `slopaganda` announced 2026-12-01 (Tue); Cambridge `human` 2026-11-18; Collins `mogging` 2026-11-03.
- **Spotify Wrapped 2026 NL**: Lil Kleine #1, Frenna 2, Ronnie Flex 3; album `F*CK KLEINE` most-streamed; `I Just Might` (Bruno Mars) most-streamed song; `Moët Dat Nou` (Robert van Hemert & Donnie) best Dutch song, 34.7 million streams; 22 Dutch artists in top 50 (two more than last year); Michael Jackson #7 (Gen Z comeback); average user 108 min/day; released Wed 2026-12-02. `geen enkele Nederlandse vrouw haalt de top 10 van artiesten` is correct (Olivia Dean at #6 is British, not Dutch).
- **Intersolve hack**: discovered Wed evening 2026-12-02, platform offline ~22:00; Woudenberg; >80% of Dutch gift cards, >800 brands (bol, HEMA, Albert Heijn, VVV, Rituals, Hunkemöller, Wehkamp, H&M); personal data stolen, amount unknown, affected customers informed directly; balances safe per Intersolve; restart in a new shielded environment, no date; HEMA customer data leak ~500,000 via Bazaarvoice on 2026-12-01; Formitable restaurant-reservation hack on 2026-12-02.
- **Belastingplan**: Tweede Kamer adopted 2026-11-12, 76–74, VVD voted against its own cabinet plan; Eerste Kamer vote planned Tue 2026-12-15; VVD Eerste Kamer faction (9 senators) said 2026-11-17 it will vote in favour; effective 2027-01-01 if adopted; Eerste Kamer can only adopt or reject, not amend.
- **Buma/Jetten**: Jetten asked Buma for advice on 20 Nov; deadline 17 Dec not met, advice now expected ~15 Jan 2027; education minister Rianne Letschert (also informateur) also speaks with Buma.
- **NS new timetable 13 Dec**: Dienstregeling 2027 runs 13 Dec 2026 – 11 Dec 2027; line numbers IC/ICD/S; IC6 Leeuwarden–Den Haag, IC5 Groningen–Den Haag, ICD Rotterdam–Groningen via HSL; ~20,000 extra km/week. Cleaners' strike since 10 Nov, ~35% striking, ~10 trains temporarily taken out of service, cleaning kits handed out. Regional ov strikes of 14/15/18 Dec called off after provisional cao deal (1 Dec): 9.5% over two years, members still to vote.
- **Dickens Festijn**: 34th edition, 12–13 Dec, 10:00–17:00, Bergkwartier Deventer; ~950 personages; timeslots new in 2026; €7.50 online / €9 door; kids ≤7 free.
- **Amsterdam Light Festival**: 15th edition, 19 artworks, 26 Nov 2026 – 17 Jan 2027, daily 16:30–23:00; Light Nights 26 Nov, 12 & 19 Dec.
- **Top 2000**: stembus closed Mon 7 Dec 16:00; top 10 announced 17:00–18:00; 28th edition; full list Mon 14 Dec; broadcast from Thu 24 Dec 23:00 (Openingsshow, NPO 1), TV continuous on NPO 3 for the first time; Bart Arens 10th and last mash-up. `Vorig jaar stond «Bohemian Rhapsody» … voor de 22e keer bovenaan` is correct as written (2025 = 22nd time; 2026 = 23rd).
- **Serious Request**: Fri 18 – Thu 24 Dec, Glazen Huis on the Markt in Arnhem; DJs Barend van Deelen, Wijnand Speelman, Nellie Benner; 24h/day radio; Nederlandse Brandwonden Stichting, new children's burns centre in Beverwijk; first 14 artists incl. Antoon, Froukje, Jan Smit, Don Diablo.
- **Expeditie Robinson**: ep. 7 Sun 13 Dec, ep. 8 Sun 20 Dec, 20:00 RTL 4; 19 candidates from 1 Nov in Malaysia; 5 out after 6 episodes: Maxime Meiland, Eliyha Altena, Omar Souidi, Denice Dest, Pauline Slangen; finale Sun 28 Feb 2027.
- **Winter Vol Liefde S4**: from Mon 4 Jan 2027, RTL 4 Mon–Thu 20:30, a week ahead on Videoland. Gilbert (57) told in the Veronica Superguide podcast in early Dec that he learned he had cancer in late Jan, shortly after broadcasts began — hence his absence from the March reunion.
- **Fatbike**: decision Fri 4 Dec, minister Vincent Karremans; minimum age 14; separate category on tyre width, weight, saddle (fatbike if ≥2 of 3); RUG research behind the age; ID duty from 14 aids enforcement; fatbike-free zones for municipalities; law change takes 2.5–3 years; helmet duty <18 on e-bikes/fatbikes targeted 1 Sep 2027; 759 road deaths in 2025.
- **Darts WC**: 11 Dec – 3 Jan, Alexandra Palace; 18 Dutch; Littler–Kist opener Fri 11 Dec (evening); van Barneveld–Hayter Wed 16 Dec (evening); van Duijvenbode–van Staden Thu 17 Dec (afternoon); van Gerwen–Marquês Fri 18 Dec (evening). Spelling per PDC: `Jose Marques` — see Issue 3.
- **F1 Abu Dhabi**: Verstappen won Sun 6 Dec, 5th win of the season, 76th GP win; Piastri 2nd, Antonelli 3rd; Antonelli champion 442 pts, Verstappen 2nd 341.

## What the fix agent must do

1. Patch `is_prose` (treat U+3000 as a space, or admit heads explicitly), regenerate `.text.md` + Answers appendix, re-verify all four SHAs.
2. Insert `et` (or a comma) in the P1 banner French (Issue 2).
3. Correct `José Marquês` → `José Marques` (Issue 3).
4. Re-run round-2 proofread on the rebuilt deliverables; FINAL only at 0 issues.
