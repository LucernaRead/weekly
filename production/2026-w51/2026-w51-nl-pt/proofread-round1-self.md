# Proofread — round 1 (self) — W51 nl-pt, VOL.8

- Agent: `fanout-nl-pt-dec08`
- Time: 2026-12-09 ~02:00–02:15 UTC (after final render, run5 SVGs, print PDF 01:58 UTC)
- Scope: full read-through of all 8 cards (1950×2700 PNGs rendered from the final SVGs) + text-layer checks. **NOT FINAL** — an independent round is required before certification.
- Sources: `cards/*.png`, `Lucerna-VOL8.pdf` (print, 20,279,833 B), `Lucerna-VOL8.web.pdf` (1,566,406 B), `2026-w51-nl-pt.text.md` (56,870 B), registry (150 entries).

## Method

- All 8 cards viewed at full size: overflow / overlap / truncation / orphan / wrong image / footer intrusion.
- P7 attributions checked line by line (8 golden sentences, verbatim + page refs).
- All 150 answers checked against the registry via `p8.py compare` (CLEAN, keydiff=[137, 138]) and `three_way_check.py` (see §Adjudications).
- P8 answer font measured with PyMuPDF; P8 last-line baseline measured from SVG + PDF span origins (both agree).

## Per-page findings

- **P1 — Voorpagina: CLEAN.** Top line `ELKE WEEK IN HET NEDERLANDS　NEERLANDÊS A SÉRIO` clear of the date line (occlusion 0 flags). Agenda box: `Agenda van de week　Os grandes eventos` + `Ver páginas 2–6 para a agenda desta semana` both inside the box. Stats box `DE WEEK IN CIJFERS　Números` inside its box. `HET WOORD VAN DE WEEK` gloss fits. Binnenhof photo (1934) + caption + credit correct. BLIKSEMQUIZ 7–10 all present. Footer `SEMANÁRIO NEERLANDÊS VOL.8 … Página 1 de 8` correct.
  - Observation (core design, not a defect): the headline-band second line runs two teasers together (`Esta semana: a lista completa do Top 2000　A jornada 17 da Eredivisie`) — same in core-nl.
- **P2 — Leven: CLEAN** except the inherited item below. `ZO ONTHOUD JE HET　Lembrar` title inside its box. Westertoren photo + caption + credit correct. Four word boxes fit. Exercises 11–28 all present.
  - Inherited (non-blocking, core design): WIST JE DAT? last line `lijnnummers IC, ICD en S.` spills +7.77 px below the box (spill_sweep 1 SPILL, byte-identical to core).
- **P3 — Cultuur: CLEAN.** Gracht photo + caption correct. `TOP 2000 IN CIJFERS` box fits. Exercises 29–46 all present.
  - Observation (core layout, not a defect): the B word-bank wraps so its last word `stembus` sits at the top of the next column; the bank reads `lijst · lichtkunstwerken · tijdslot · afscheid ·` + `stembus`. Same in core-nl.
- **P4 — Sport: CLEAN** except the inherited item below. Elftal 1912 photo + caption correct. `SPEELRONDE 16: NOG ONBEKEND` box body fits; exercises 47–64 all present.
  - Inherited (non-blocking, core design): the box title overhangs the box edge by +40.5 px (boxtitle_check 1 OBSERVE, byte-identical to core).
- **P5 — Jongeren: CLEAN.** `ZO DOE JE MEE`, `JONGEREN IN CIJFERS`, `EN JIJ?` boxes all fit. Strand/island photo (Robinson, Malaysia) + caption correct. Exercises 65–82 all present.
- **P6 — Verdieping: CLEAN.** Chart box `DE GRAFIEK　Gráfico (treino)` inside its box; bars + `OEFENDATA` caption + `Dados de treino` note all fit. `DE FATBIKE IN DRIE KENMERKEN` box fits. Fietsen photo + caption correct. Gloss 4 lines, fits. Exercises 83–100 all present.
  - Observation (core layout, as P3): the C word-bank wraps, last words at the top of the next column.
- **P7 — Taal: CLEAN.** A2 Decemberwoorden, B1 zullen + infinitief, B2 als-zinnen, PAS OP! (3 errors, all with corrections), HET WOORD `Palavra da semana` (fits), BRIEVEN VAN LEZERS (Joris example letter + disclosure + VOL.9 promise), boeken photo + caption. Golden sentences all fully visible with free space above the VOLGENDE WEEK box. Exercises 101–112 all present.
  - **Attributions checked line by line (all verbatim, all pages correct):**
    1. «Sybrand Buma haalt de deadline van donderdag 17 december niet.» (Pagina 1) — P1 headline ✓
    2. «Het kabinet van D66, VVD en CDA heeft geen meerderheid in de Tweede Kamer.» (Pagina 1) — P1 article ✓
    3. «Zaterdag 19 december begint de kerstvakantie.» (Pagina 2) — P2 article ✓
    4. «Zondag 13 december gaat de nieuwe dienstregeling van NS in.» (Pagina 2) — P2 article ✓
    5. «Maandag 14 december is het zover: dan hoor je de hele Top 2000-lijst – alle 2000 liedjes.» (Pagina 3) — P3 article ✓
    6. «Speelronde 17 is volgend weekend, van vrijdag 18 tot zondag 20 december – de laatste volledige ronde vóór de winterstop.» (Pagina 4) — P4 article ✓
    7. «Vrijdag 18 december begint het: 3FM Serious Request.» (Pagina 5) — P5 lead ✓
    8. «De Eerste Kamer kan een wetsvoorstel alleen aannemen of verwerpen – niet wijzigen.» (Pagina 6) — P6 article ✓
- **P8 — Toets: CLEAN.** Sections A–H all present; H writing task + model essay (98 words) + pen photo + caption, photo placed, caption ends 1253.8, no overlap with the ANTWOORDEN hline at 1264. Answers block: all 150 keys present (150. ✓ note only, by design). Last keys baseline 2551.3 (bottom 2560, 8.7 px spare). Min answer font 10.12 pt (floor 9.75 pt). Footer `Página 8 de 8` correct.

## Answers verification (all 150)

- `p8.py extract`: noted set 150/150. `p8.py compare`: CLEAN, keydiff=[137, 138] (expected).
- Registry keydiff vs core: [137, 138, 150] (expected: 137/138 translated keys + 150 registry-only placeholder).
- Three-way check: (a) keydiff [137, 138, 150] PASS; (b) printed keys 149/149 on re-verification (see adjudication); (c) key-in-article 60/64 with 4 adjudicated exceptions (see below).

## Adjudications (all core design, none fixed in-map)

1. **Q140 printed key (three-way (b) initial miss): CHECK ARTIFACT, not a missing key.** The key wraps across two lines in the answers column, and pdftotext `-layout` interleaves the neighbouring column's text between the halves, so the normalised-block search missed it. Re-verified in the no-layout extraction: `140. De Eerste Kamer kan het Belastingplan alleen aannemen of verwerpen, niet wijzigen.` is present in full. Printed: YES.
2. **Q45 key `34` (cross-page grounding):** the Dickens Festijn 34th edition is a P2 fact (`de 34e editie`, P2 article); the exercise sits on P3. Brief lists Q45 among the core-design cross-page groundings (Q32/Q45/Q33/Q77). Not a defect.
3. **Q46 key `1981` (arithmetic):** note reads `2000 menos 19 é 1981` — computed, not quoted. Adjudicated exception per the check's own rule.
4. **Q59 key `scoorde` (grammar form):** the article says `twee doelpunten van Tolu Arokodare`; the exercise asks for the past tense of `scoren`. The key is the required verb form, not a verbatim article quote. Not a defect.
5. **Q85 key `70` (arithmetic):** note reads `41 + 29 = 70` — computed, not quoted. Adjudicated exception.

## D2

- Ported into svglib.py (trailing-space runs advance by unkerned width). Gap check (`d2_gap_check.py`, SVG-based — the U+3000 separator renders as positioning only, no glyph reaches the PDF text layer, so a PDF char-gap check cannot see the junction): 9/9 junctions measure exactly 1em (17/19/23/24/25 SVG units), 0 defects. P1 top line gap 64.64 (wider than 1em because of the 1.7 letter-spacing across the centred line — not eaten, not a defect).

## Coordinator follow-up (2026-12-09)

- Stray core copy `2026-w51-nl-nl.text.md` cmp-verified byte-identical to core-nl's copy and deleted from the edition dir.
- Q105 note `wij + zullen: zullen horen` (content7.py:37) uses ASCII `:`; fullwidth colon `：` count is 0 in all 7 build sources and in the final text.md (re-verified on the final build: 0).

## Verdict

**Self-proofread CLEAN — no open findings.** All 8 cards viewed; all gates green (see FIX-LOG.md); the only remaining flags are the two inherited non-blocking core items (P2 SPILL +7.77 px, P4 boxtitle OBSERVE +40.5 px) and the four adjudicated three-way exceptions above, all core design. **NOT FINAL** — an independent proofread round is still required.
