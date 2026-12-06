# Proofread Round 2 — 2026-w50-es-en (es core × English readers)

- **Edition:** 2026-w50, issue 2026-12-07–2026-12-13, VOL 7
- **Round:** 2 (from scratch, after fix1)
- **Date:** 2026-12-01 UTC
- **Fix1 baseline:** FIX1-LOG 2026-12-01 02:47 UTC — B-1 banner gap fixed (note 27→24pt), re-rendered 02:44, print SHA `1ffcd881…` (2,094,727 B)
- **Conclusion: 未定稿 — 1 issue found (C-1, factual).** SOP §8 requires a zero-problem round for 定稿; this round is not zero-problem. Fix C-1, re-render, and run a fresh full round 3.

---

## 1. Fix1 verification (landed ✓)

- Print PDF SHA matches KIT §9 exactly: `1ffcd881a6e4c2af5de4e459477746bfb6e554fbc94670d7a64bfdfd2b77ba87` (2,094,727 B).
- Web PDF SHA: `b8d0cf9bb58400a6cb0d8b0ca5fe5ba7217bcbf2b10138d4be86b6683c13accb` (399,860 B).
- `.text.md` SHA: `6100b5405a85e3c4968ab6eda4a46bbbe19fe4bd6900a9987b56fbcf377f6023`.
- All 8 SVG SHAs match KIT §9 (p1 `7bcf8263…`, p2 `26926e52…`, p3 `688f2d2f…`, p4 `022c0f79…`, p5 `5ea09f5c…`, p6 `db0d74ee…`, p7 `fc3a4c31…`, p8 `eb75d6d6…`).
- Banner gap re-measured independently: slogan `¡EL RESULTADO OFICIAL LLEGA ESTA SEMANA!` 46pt/700, x=118.0, width 1175.4px, right edge 1293.4; note `COUNT WEEK　RESULT TO FOLLOW` now 24pt at x=1365.4 (SVG) / 1366.0 (font-measured); gap ≈72–72.6px (requirement ≥60px) ✓. Visually confirmed on the P1 card: the two strings are clearly separated.
- Q75 `jugar`: 4 total in SVG (P5 3 + P8 1), 4 in `.text.md`, 4 in print text layer, 4 in web text layer; `jugando` 0 hits everywhere ✓. P8 prints `75. jugar — dejar de + infinitivo`.
- TO-FILL: 22 in all four places (SVG: P1 7, P4 3, P6 12; `.text.md` 22; print 22; web 22) ✓.

## 2. Mechanical gates (all re-run read-only, all green)

| Gate | Result |
|---|---|
| `tools/freeze.py diff` core-es vs edition | rc=0; +427 Latin strings (reader-language explanations, expected), +8 CJK (all U+3000 separators) |
| `tools/p8.py extract` | 150/150 |
| `tools/p8.py compare` vs in-repo core P8 | **CLEAN**, missing=[], extra_count=0, keydiff=[137, 138] (expected: translation-item notes redirected to reader language) |
| `tools/occlusion_audit.py` | self-test OK (6 planted classes fired, clean controls silent); **0 flags** |
| Header-overflow sweep (right>1890 or y>2690) | **0 flags** for es-en (de/fr/it also 0) |
| print/web `pdftotext` | 47,903 bytes each, diff 0 lines, page-by-page identical |
| P8 minimum font size (PyMuPDF, P8 y>600pt region) | **10.125 pt** ≥ SOP §1.1 floor 9.75 pt |
| CJK check | only the invisible moth `<title>Lucerna 三色蛾</title>` in P1 plus U+3000 separators; `.text.md` has no CJK except U+3000 |

## 3. 150 questions (fully re-derived)

- Registry: 150 entries via AST extraction of `e.ex()`/`match_set()` from content12/34/56/7/8.py.
- P8 printed keys = registry keys for all 150. (Q150 is the expected open-question placeholder `✓ See the model text…`; Q62's note `empezar → ha empezado` wraps to the next line, same as core; the 8 apparent mismatches in the first comparison script were artifacts of my joiner picking up `— PÁGINA N —` headers and Q150's line — keys and notes all match.)
- All 150 answers verified correct by re-derivation against the article text, including: Q1–6 dates (7/23/16/22/350/176); present perfect Q16–20/60–64/101–103; comparatives Q56–59; gerunds Q75–78 (jugar exception, estudiando, cantando, viajando); P6 chart reading Q83–100 (176/350/3%/4 days/24 days/68.2%/+15 pts/provisional/8–16 Dec); Q109–112 words of the year (human/mogging/arancel/1 Dec); P8 Q113–150 (reading Q129–132, translations Q137–140, matching Q141–144 b/c/d/a, dialogue Q145–149 all A).
- Model text: **99 words** exactly (counted from `MODELO` in content8.py), present in print text layer.
- Golden sentences (SOP §4): each of the 8 appears verbatim in its source article page (P1: 1–2; P2: 3–4; P3: 5; P4: 6; P5: 7; P6: 8) and all 8 in P7 (verified by joining SVG text nodes per page and normalising whitespace).
- Dates/weekdays: all verified with `TZ='Europe/Madrid' date -d` — 2026-10-25 Sun, 10-30 Fri, 11-03 Tue, 11-14 Sat, 11-16 Mon, 11-19 Thu, 11-21 Sat, 11-26 Thu, 11-27 Fri, 11-29 Sun, 11-30 Mon, 12-01 Tue, 12-03 Thu, 12-04 Fri, 12-05 Sat, 12-06 Sun, 12-07 Mon, 12-08 Tue, 12-09 Wed, 12-10 Thu, 12-11 Fri, 12-12 Sat, 12-13 Sun, 12-14 Mon, 12-16 Wed, 12-17 Thu, 12-22 Tue, 12-23 Wed, 2027-01-06 Wed, 2027-01-10 Sun. Every weekday claim in the edition matches.

## 4. Facts checked against public sources (2026-12-01)

All confirmed unless noted:

- **29-N general election:** Sun 2026-11-29; PP won; Sánchez called Feijóo to congratulate (Wikipedia / el nuevo día). Provisional seat numbers vary across sources (PP 132/133/134; PP+Vox 184/186; FA 9/10/11) — confirms the KIT's decision to write no seat numbers and leave TO-FILL slots.
- **Turnout:** 18:00 68.15% (sources range 68.02–68.16%), vs 53.13% in 2023 = +15.02 pts — paper's "68,2%" and "unos 15 puntos más" are correct roundings.
- **Electoral census:** 38,728,356 = 35,958,711 residents in Spain + 2,769,645 abroad (CERA), per INE note of 2026-10-09 ✓ (arithmetic verified).
- **LaLiga J16:** all 10 fixtures + times confirmed (besoccer / EFE): Fri 11 Elche–Sevilla 21:00; Sat 12 Levante–Alavés 14:00, Villarreal–Rayo 16:15, Málaga–Barcelona 18:30, Betis–Racing 21:00; Sun 13 Atlético–Valencia 14:00, Deportivo–Athletic 16:15, Real Sociedad–Getafe 18:30, Real Madrid–Osasuna 21:00; Mon 14 Espanyol–Celta 21:00.
- **Champions League J6:** all 5 Spanish fixtures confirmed (UEFA): Tue 8 Villarreal–Sabah 18:45, Barcelona–Man City 21:00; Wed 9 Betis–Como 18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00.
- **DLE 24th edition:** presented Fri 2026-10-30, 99,990 articles, ~209,000 senses; new words turistificación, basuraleza, influencer confirmed (RAE).
- **Words of the year:** Cambridge "human" 2026-11-18; Collins "mogging" 2026-11-03; Dictionary.com "maxxing" — dictionary.com's own article dated 2026-10-25 (press release dated 2026-10-26; timezone artifact; paper's "25 de octubre" matches the article date); Oxford shortlist doomerism/microdrama/post-literate/slopaganda, winner announced 2026-12-01 ("slopaganda" — announced after the edition was built 2026-11-30; the paper correctly names no winner, only "Oxford anuncia la suya el 1 de diciembre").
- **GTA VI:** released 2026-11-19; Cocoteo FM hosted by Bad Bunny + RaiNao; Rosalía "Candy", Judeline "Besito", Bb trickz "Malvada" confirmed. TikTok: #gta6 103.8M views in Spain in the week of Nov 16 (Ignix Social, via influyentes.es) ✓ exactly as stated.
- **El Gordo:** Tue 2026-12-22, 9:00, Teatro Real; €2,870M prizes (+€98M vs 2025); 205 series; 100,000 numbers; décimo €20; Gordo €400,000/décimo; net €328,000 (20% withholding on amount above €40,000) — all confirmed.
- **RAE director vote:** Thu 2026-12-03, secret ballot, two-thirds required for third term, new process 2026-12-10 if not; Álex Grijelmo takes his seat 2026-12-13 — confirmed.
- **Madrid Christmas lights:** Sat 2026-11-21 switch-on, 14M+ LED, 250+ locations; Sol tree ~35m, almost 37m with star (paper says "casi 37 metros" ✓); Cibeles fir 22.2m; Plaza Mayor market 2026-11-27–12-31, 104 stalls; Belén del Palacio Real 2026-12-04–2027-01-10; Belén Comunidad de Madrid (Real Casa de Correos) 2026-11-26–2027-01-06, 500+ figures, 128 m² (paper says "casi 130 metros cuadrados" ✓); Cibeles ice rink 2026-12-13–2027-01-06 ✓.
- **December bridge:** exactly 9 regions + Melilla off Mon 7 (Andalucía, Aragón, Asturias, Cantabria, Castilla y León, Extremadura, Madrid, Murcia, La Rioja + Melilla); laborable in Baleares, Canarias, Castilla-La Mancha, Cataluña, Comunidad Valenciana, Galicia, Navarra, País Vasco, Ceuta; Navarra has San Francisco Javier Thu 3; 4-day puente Dec 5–8 — all confirmed (BOE calendar).
- **Copa del Rey 2nd round:** Dec 1–3, 28 single ties, lower-league side at home; Sestao River–Villarreal Wed 2026-12-02 21:00 confirmed (Q63's pairing is real); 4 Supercup teams (Real Madrid, Barcelona, Atlético, Real Sociedad) enter at round of 32.
- **Films:** Dec 4 — Dune + Dune: Parte Dos re-release, Ray Gunn, Noche de paz 2, Trinidad (Paz Vega western) ✓; Dec 11 — Jasmine & Jambo, En nombre de otro (Oriol Paulo, Netflix) ✓; Vengadores: Doomsday correctly given no date in the paper (now known Thu 2026-12-17).
- **FundéuRAE 2025 word:** "arancel" announced 2025-12-17 ✓.
- **Sensormatic Christmas 2026:** households expect to spend €482.90 average (+4.5%); 31% will use AI tools for Christmas shopping ✓.
- **Advent 2026:** Sundays 11-29, 12-06, 12-13, 12-20 — paper's Nov 29 start, Dec 6 second candle, Dec 13 third candle ✓.

**Not independently re-verified (trend-pool / forecast sources, noted as cited, not findings):** #huelga 96.6M and #mercadona 85.3M (same Ignix measurement as the confirmed #gta6 103.8M figure; appear only as Q65 distractors); "GTA 6 Car Wash" template from Nov 14; AEMET early-December forecast (stable, milder than usual, dense morning fog inland, little rain).

## 5. Visual inspection (8 cards, actually opened and read)

- **P1:** banner fix visually confirmed (clear gap between slogan and note); no overflow/overlap; footer clean. BREVES box carries C-1 (see §6).
- **P2:** clean; week table weekdays all correct (lunes 7 – domingo 13); no overflow.
- **P3:** clean; Teatro Real 1853 photo with caption + public-domain credit; exercises clean.
- **P4:** clean; fixture table all correct; middle column carries C-1 (see §6).
- **P5:** clean; TikTok figures box and exercises clean.
- **P6:** clean; charts correct (176/174, 1/4/24 days); timeline box correct.
- **P7:** clean; golden sentences all present; reader-letter box transparently labelled as an editorial example with a note that no real letters had arrived.
- **P8:** clean; answer key complete, last line ends well above the footer; model text + swan-quill photo with public-domain credit.

## 6. Issue list

### C-1 — Copa del Rey round of 32 dates: "el 16 y el 17" omits Dec 15 (factual, minor)

- **Location (2 occurrences):**
  - P1 BREVES — LA COPA: "La segunda ronda es del 1 al 3 de diciembre. Los dieciseisavos, el 16 y el 17. (Página 4)"
  - P4 article body: "Los dieciseisavos son el 16 y el 17 de diciembre, ya con los cuatro equipos de la Supercopa: Real Madrid, Barcelona, Atlético y Real Sociedad."
- **Evidence:** RFEF (2026-12-01): "los 1/16 de final a disputar entre el 15 y el 17 de diciembre"; Eurosport: "se jugarán el martes 15, el miércoles 16 y el jueves 17 de diciembre"; mundobetis: "ventana de dieciseisavos de Copa, del martes 15 al jueves 17 de diciembre"; futbolhorarios: "Dieciseisavos de final: 15, 16 y 17 de diciembre de 2026". Four independent sources agree on a three-day window Dec 15–17. The paper states a two-day window, omitting Tuesday 15.
- **Severity:** C (minor factual imprecision). No exercise key depends on it (Q50/Q51 ask about Champions J6 and the 2nd round, not the round of 32 dates; Q63's Sestao–Villarreal pairing is real and unaffected). But the statement as printed is wrong, it appears twice, and readers will be reading it during the round-of-32 window (Dec 15–17), so it is a live, checkable error — not a stale trend-pool figure.
- **Fix direction:** change both occurrences to the three-day window:
  - P1 BREVES: "Los dieciseisavos, del 15 al 17."
  - P4: "Los dieciseisavos son del 15 al 17 de diciembre, …"
  - (Both are in the Spanish core text; the English explanation layer is unaffected.)
  - Then re-render, and run a fresh full round 3 from scratch per SOP §8.

## 7. Other checks

- **ABSTRACT.txt:** single line, English, no ASCII double quotes, contains masthead (La Lucerna), target (Spanish), 150 exercises, levels A2–B2, facts from this issue ✓.
- **production/volumes.json:** 2026-W50 → 7, matches printed VOL.7 ✓.
- **Masthead:** VOL. 7 / SÉPTIMA EDICIÓN / SEMANA DEL 7 AL 13 DE DICIEMBRE DE 2026 ✓.
- **P6 winner statement consistency (KIT §6):** "el presidente Sánchez llamó a Feijóo para felicitarle por la victoria" — consistent with the filled results (PP/Feijóo as winner) and with public sources ✓.
- **Round 1 issue B-1:** fixed by fix1 and re-verified above; no recurrence.

## 8. Working files

Scratch dir: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-es-en-proof2/` — `banner_gap.py`, `print.txt`, `web.txt`, `print-web.diff`, `freeze-diff-en.log`, `p8-extract-en.json`, `p8-compare-en.json`, `p8-compare-en.log`, `occlusion-en.json/.log`, `sweep_text_overflow_proof2.py`, `sweep-proof2.log`, `extract_registry.py`, `registry-en.txt`, `p8_vs_registry.py`, `p8_vs_registry2.py`, `p8-printed.json`.
