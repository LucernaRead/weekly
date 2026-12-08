# Proofread round 2 — independent — 2026-w51-es-nl (build 3)

Date: 2026-12-08. Proofreader: independent (round 2; not the builder).
Method: full SOP §8 proofread from scratch. Read the SOP, KIT, FIX-LOG and
round-1 report first, then re-verified everything independently: all SHAs
against disk, all 8 pages end-to-end (1,383-line `.text.md` + all 8 rendered
cards viewed), all 150 keys against their stems, all weekdays/dates with
`date -d` (Europe/Madrid), all arithmetic, the 3 build fixes in the render
(source + geometry + cards), keydiffs 137/138/150, Dutch and Spanish
throughout, 19 TO-FILL verbatim, all gates re-run by me, D2 junction scan,
P8 last baseline measured (PDF span origin / SVG text y), facts fresh-checked
against 2026-12-08 sources. Nothing taken from the builder's word.

## 0. Deliverables — SHAs verified against disk (all match the builder's claims)

| file | bytes | SHA-256 |
|---|---|---|
| `La-Lucerna-VOL8-es-nl.pdf` (print) | 1,558,942 | `8f2de8fb286e90107c0c1259e88bdb66773f9d48567f90a2ba47efa09b24eed4` |
| `La-Lucerna-VOL8-es-nl-web.pdf` (web) | 412,706 | `3312b4c18ba8c23813492951c0b8854ef9590873438b6060780f4c5a2eb60462` |
| `2026-w51-es-nl.text.md` | 52,667 | `a04f4c67495362019412870bf09dd2ab1d68895c77d09f8f9abd764a0ea0c3e7` |
| `ABSTRACT.txt` | 285 | `134c358f222b4fcf038624f1640a2987e543ae5a9a6190faf3001635384fb2c0` |

8 SVG hashes match KIT §9 exactly (P1 `51347e2c…`, P2 `8869db79…`,
P3 `bf1b7d72…`, P4 `92405146…`, P5 `04d608fc…`, P6 `a8c38b0d…`,
P7 `2b4c140f…`, P8 `93b85a3f…`). Core SVG hashes in KIT §5 verified
against `core-es/svg/` on disk — all 8 match. `ABSTRACT.txt` is one Dutch
line, no ASCII double quotes, names real topics (El Gordo, investituur,
Goya, Forqué, Benidorm Fest, La Liga), A2–B2, 150 exercises.

## 1. Gates re-run by me (all logs in `scratch-proof-es-nl-r2-dec08/`)

| gate | result |
|---|---|
| `checks.py` (edition-local, adapted from W51 es-en — it EXISTS in the edition dir) | **PASS, rc=0**: 8 quotes ×2 each; badge 1; footer `SPAANS WEEKBLAD VOL.8` ×8; TO-FILL 19; forbidden `2026-w51`/`W51`/`TODO`/`cover` 0; CJK-in-SVG 0; `Pagina N van 8` once per page 1–8 |
| `freeze.py baseline` (core rebuild) | **8/8** SVGs byte-identical; core SVGs unchanged by the run |
| `freeze.py diff` (core vs edition) | **rc=0**; added CJK 8, all U+3000 (furniture separators); added Latin 449 (Dutch explanation layer, expected) |
| `p8.py extract` | **150/150**, numbers 1–150 continuous, no gaps/dupes |
| `p8.py compare` | **CLEAN** (missing=[], extra_count=0, uncertain=[]), keydiff=[137, 138] — see §2 |
| `occlusion_audit.py` | selftest OK (6 planted classes fired, clean controls silent); **0 flags** |
| `spill_sweep.py` | **0 SPILL**, 77 OBSERVE |
| `boxtitle_check.py` | **0 DEFECT**, 2 OBSERVE, both inherited from core (P2 `Kerstmarkten` +132px vs core +112px; P5 `Cijfers` +46.7px vs core +17.7px) — visually confirmed on cards: overhang into blank space, no collision |
| `run.py` (in scratch copy only) | TOTAL 150; A2 48 / B1 74 / B2 28; per page 10/18/18/18/18/18/12/38; MODELO 99 words; 0 FLOW OVERFLOW / HEAD TOO WIDE. Scratch-copy SVGs byte-identical to edition SVGs; edition SVGs verified unchanged after the run (hashes re-checked) |
| print/web PDF text | byte-identical per page, total SHA `b8b0b5ff01d1f952ca07fc38fd33e72672155a073740a6147edc411fad66b591` (49,055 bytes each); TO-FILL per page 1/0/2/5/0/11/0/0 = 19 |
| P8 min font (PyMuPDF) | **10.125 pt** (≥ SOP §1.1 floor 9.75 pt) |
| P8 last baseline, MEASURED | PDF p8 span origin **y=1899.11 pt** (spans `150.` / ` ✓` / `Zie de modeltekst in deel H op deze pagina (99 woorden)`); SVG last key line **y=2532.14** (×0.75 = 1899.11). Matches the builder's claim exactly. |
| D2 junction scan (char-level, print PDF) | **0 Latin–CJK junctions; 0 U+3000 chars in the PDF text layer** (the SVG U+3000 furniture separators render as spacing; footer segments show clear gaps on all 8 cards). No eaten-space defect. (Note: my first "tight gap" metric was invalid — PyMuPDF char bbox width equals advance, so it read 0.00 everywhere — discarded; the junction scan above is the valid test.) |

## 2. Keydiff adjudication (137 / 138 / 150) — all legitimate

- **137**: core key `周二是圣诞彩票开奖日。` (Chinese: "Tuesday is El Gordo
  draw day"); edition key `Dinsdag is het El Gordo.` The key IS the
  translation answer (ES→NL exercise, stem `El martes es El Gordo.`).
  Correct Dutch translation of the stem. Legitimate.
- **138**: core key `周四歌曲亮相。`; edition key `Donderdag klinken de
  liedjes.` Correct Dutch translation of `El jueves suenan las canciones.`
  Legitimate.
- **139/140** (control): Spanish keys byte-identical to core
  (`La cesta de Navidad sube un 8,6 %.` / `Sin la mayoría absoluta, hay que
  pactar.`), as expected for NL→ES items.
- **150** (registry-level only): core registry key `（开放题，范文如下）`,
  edition `(Open vraag; modeltekst hieronder)` — reader-language pointer,
  same class as 137/138. Printed P8 line is `150. ✓ Zie de modeltekst in
  deel H op deze pagina (99 woorden)` in both editions (`p8.py` extracts
  key `✓` for both, hence not in the SVG-level keydiff). Legitimate.

All 150 keys re-verified against their stems by hand: matching sets
25–28 (a/b/c/d order cross-checked), 34–37, 52–55, 141–144; comparatives
56–59 (`más importante`, `muchísimos`, `peor`, `mejor`); pretérito perfecto
60–64; gerunds 75–78; V/F 79–82; chart reading 83–88; translations
137–140; dialogue 145–149; word order 133–136; P8 A–H 113–150. All correct.
MODELO counted by hand = 99 words, matching `run.py`.

## 3. The 3 build fixes — verified in the render, not just the source

- **Fix A (P8 notes ×20)**: all 20 "after" strings present in the printed
  P8 SVG text; all 20 "before" strings absent. Meanings checked against the
  core registry notes (Chinese) — 19/20 preserve meaning exactly. See
  **Issue 1** for the one exception.
- **Fix B (P7)**: all 8 quote translations are single `<text>` elements
  (one line each, incl. the `(Pagina N)` suffix); word-box
  (`...de kerstloterijcampagne heet Corazonada.`) and letters-box
  (`Geen echte brieven binnen: een voorbeeldbrief. De belofte gaat mee naar
  VOL.9.`) shortened paragraphs present. Band rect y=2482.89, height 96 →
  bottom 2578.89; footer rule y=2596 → **17.11 px clear**, confirmed
  visually on the P7 card. `occlusion_audit.py` 0 flags confirms no
  residual overlap.
- **Fix C (P1 BREVES)**: box rect height 432 at y=1874 → bottom 2306; last
  line `bajo la lluvia.` baseline y=2300.4, inside the box; quiz rule
  y=2312 → **6 px clear**, confirmed visually on the P1 card.
  `spill_sweep.py` 0 SPILL.

## 4. Dates / weekdays (all `date -d`, Europe/Madrid) and arithmetic

14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun Dec 2026; 21 Mon,
22 Tue, 23 Wed, 25 Fri, 26 Sat, 31 Thu Dec; 6 Wed / 7 Thu Jan 2027;
15 Fri / 20 Wed Jan; 26 Tue / 28 Thu / 30 Sat Jan; 1 Fri Jan 2027;
3 Thu / 10 Thu / 6 Sun / 1 Tue Dec; 18 Wed Nov, 3 Tue Nov, 25 Sun Oct,
17 Wed Dec 2025, 14 Wed Oct. All weekdays stated in the edition match.
Day counts: 29 Nov → 23 Dec = **24**; → 15 Jan = **47**; → 20 Jan = **52**;
escrutinio 4–7 Dec = 4 days; Congress 176/350, remainder 174; P6 bars
proportional (176 vs 174; 1/4/24/47–52 days). All correct.

## 5. Facts fresh-checked against 2026-12-08 sources (web search)

- **El Gordo**: Tue 22 Dec 2026, 9:00, Teatro Real; 2.870M € (+98M vs
  2025); 205 series; 100.000 numbers / 1.807 prizes; Gordo 400.000,
  2nd 125.000, 3rd 50.000 per décimo; décimo 20 €. All confirmed (SELAE
  via press).
- **Goya 2027**: nominations Tue 15 Dec 11:00, Irene Escolar & Ricardo
  Gómez, Academia YouTube channel; 232 films; 41st edition; gala Sat 6 Feb
  2027, Navarra Arena, Pamplona. Confirmed.
- **Forqué**: 32nd edition, Sat 19 Dec, Palacio Municipal IFEMA Madrid;
  Gorka Otxoa & Rocío Muñoz presenting; fiction nominees `El ser querido`,
  `La bola negra`, `Tres adioses`, `Yo no moriré de amor`; series
  `Celeste T2`, `El castillo`, `Ravalear`, `Se tiene que morir mucha gente`;
  César Benítez Medalla de Oro. Confirmed.
- **Benidorm Fest 2027**: 18 songs, 896 received, artists presented
  14 Oct (Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi
  ex-Dvicio, Pipiolas all on the confirmed list); songs 17 Dec; semis Tue
  26 / Thu 28 Jan, final Sat 30 Jan 2027, Palau d'Esports L'Illa. Confirmed.
- **Stranger Things 5**: vol. 1 26 Nov (4 eps, platform briefly crashed);
  vol. 2 Fri 25 Dec (3 eps: `Shock Jock`, `Escape from Camazotz`,
  `The Bridge`); finale Thu 31 Dec, also in US cinemas. Confirmed.
- **29-N election**: PP won (132 seats, 32.53%), PSOE 116, Vox 52,
  UPN-PP 2; 176 needed for absolute majority; escrutinio general 4–7 Dec;
  Cortes constitute Wed 23 Dec 10:00; investiture expected mid-January;
  Feijóo–Abascal negotiating; PSOE gestora 22 members, Francina Armengol
  president (proposed 4 Dec). Confirmed. Results correctly left TO-FILL.
- **Words of the year**: Oxford `slopaganda` announced 1 Dec, usage
  +1,300%; Cambridge `human` 18 Nov; Collins `mogging` 3 Nov;
  Dictionary.com `maxxing` 25 Oct; FundéuRAE 2025 `arancel` 17 Dec.
  Confirmed.
- **Granada 2031**: Thu 3 Dec, Museo Arqueológico Nacional, Tanja Mlaker;
  beat Cáceres, Las Palmas de Gran Canaria, Oviedo; process began with
  9 cities; shares title with Victoria (Gozo). Motto `Una llave para
  Europa` confirmed against the official candidacy site
  (2031granada.org, mayor's greeting) — the `hacia Europa` wording in
  some secondary press is a paraphrase.
- **Tourism**: 89.97M international tourists Jan–Oct 2026, spend
  €127.524B (INE, 2 Dec 2026). Confirmed.
- **OCU basket**: +8.6% (17 fresh foods, highest since 2018); Nov CPI
  4.1%. Confirmed.
- **RAE**: 2nd vote Thu 10 Dec (1st vote 3 Dec: Fernández-Ordóñez 15,
  Cebrián 10). Confirmed; result correctly TO-FILL.
- **DANA Valencia Sun 6 Dec**: >100 l/m² in the province (Gandía
  109–110, Tavernes 101; Valencia city 81.2 l/m²); marathon run under
  persistent rain. Confirmed.
- **Football**: Espanyol–Celta Mon 14 Dec (J16) confirmed;
  `Vengadores: Doomsday` Thu 17 Dec / `Dune: Parte tres` Fri 18 Dec in
  Spain confirmed.
- Not independently re-verified (no contradiction found, core claims):
  `La bola negra` 5 Forqué nominations / 10 Feroz nominations; market
  and lights dates (Plaza Mayor 27 Nov–31 Dec, 104 casetas; Fira since
  1786); pensions ~3.5% / Randstad 588,365 contracts / unemployment
  −4,234 to 2.4M (stated as forecasts/press figures in the core).

## 6. Spanish and Dutch

- **Spanish target text**: frozen to core (freeze diff rc=0, only U+3000
  added); spelling/accents, agreement, conjugations, punctuation read
  end-to-end — no errors found.
- **Dutch explanation layer**: read in full against the Spanish text —
  correct Dutch throughout (glosses, instructions, box notes, P7 columns,
  error clinic, P8 notes), with the **two exceptions in §8** below.
- **TO-FILL**: 19 places verbatim and unfilled — SVG 19, `.text.md` 19
  (10 bare + 9 labelled), print/web PDF 19 (P1 RAE 1; P3 Goya/Forqué 2;
  P4 J16 3 + Champions 2; P6 result box 10 + pensions 1). All boxed and
  visible on the cards; no fill data invented.

## 7. Cards — all 8 viewed

P1–P8 all viewed at full resolution. No overflow, overlap, truncation,
text-into-footer, or image/caption defect. P1 BREVES fix and P7 band gap
confirmed visually (see §3). P2 `Kerstmarkten` and P5 `Cijfers` box-title
overhangs sit in blank space with no collision (inherited from core,
0 DEFECT). P8 answers 1–150 all legible; last line 150 clear of the
footer. P6 charts read correctly (176 vs 174 bars; 1/4/24/47–52 day bars).

## 8. Issues

### Issue 1 — P8 note 103 drops the future marker (Fix A #15 did not preserve meaning)

- `content7.py:27`: `a.ex("A2", "Zinnen aanvullen", "escucharemos", "escuchar → escucharemos (wij luisteren)", ...)`
- Printed P8 line: `103. escucharemos – escuchar → escucharemos (wij luisteren)`.
- Core registry note for 103: `escuchar → escucharemos（我们将听）` — "we
  WILL listen". The builder's own Fix A log claims all 20 shortenings
  preserve meaning; for this one the future marker was dropped: the
  original Dutch note was `(wij zullen luisteren)`, shortened to
  `(wij luisteren)` — present tense glossing a future form, in the very
  exercise column (P7 A2, EL FUTURO SIMPLE) teaching the future simple.
  The two sibling notes keep the marker: 101
  `sortear → sorteará (zal worden getrokken)` and 102
  `comprar → compraré (ik zal kopen)`.
- Fix: `(wij zullen luisteren)`. Caution: P8-keys flow ends y=2548
  (bottom 2560) — only 12 px slack; re-run `run.py` + all gates after any
  reflow.

### Issue 2 — P8 note 110: Dutch possessive missing -s

- `content7.py:57`: `c.ex("B2", "Zinnen aanvullen", "human", "Cambridge’ woord van het jaar: human", ...)`
- Printed P8 line: `110. human – Cambridge’ woord van het jaar: human`.
- Bare-apostrophe possessive (`Cambridge’`) is only correct for names
  ending in s/x/z. `Cambridge` takes -s: `Cambridges woord van het jaar`
  (or English-style `Cambridge's ...`). The sibling notes carry the -s:
  109 `Oxfords woord van het jaar: slopaganda` and 111
  `FundéuRAE’s woord van 2025: arancel`.

## 9. Notes (not defects)

- P3 `¿Y TÚ?` renders the film titles in Dutch (`Avengers: Doomsday` /
  `Dune: Deel drie`) in the reader-layer question while the Spanish text
  keeps the originals — deliberate, consistent within the question.
- P2 `¿SABÍAS QUE…?` repeats two facts already in the P2 article —
  inherited core design.
- `checks.py` PASS is real: the edition-local script exists and I ran it
  myself (rc=0); the builder's "checks.py PASS" line is supported.

**Verdict: NOT FINAL — 2 issues.**
