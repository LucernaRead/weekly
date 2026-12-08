# Independent proofread — round 2 — 2026-w51-es-pt (build 6)

- Edition: **2026-w51-es-pt** (Spanish target text, Portuguese explanations), build 6, new fan-out.
- Proofreader: independent round 2, from scratch. Builder's claims were not taken on trust; every gate below was re-run by me.
- Date: 2026-12-08.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-pt`
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-pt-r2-dec08`
- SOP: `SOP-2026-w51.md`, read in full at the start. Python only `tools/venv/bin/python`. No git touched; no other edition/week/core touched; no Discord.
- Cards viewed: all 8 (`cards/p1-portada.png` … `cards/p8-ejercicios.png`), plus crops `d1-wordbank.png`, `d2-gloss.png`, `d3-golden.png`, `d4-col3band.png`, `d5-breves.png`, `p8-bottom.png` in my scratch `qc/`. No overflow, overlap, or footer intrusion seen on any page.

## 1. Verified hashes (all match the KIT §5 claims)

| Artifact | SHA-256 | Size |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-pt.pdf` | `950b23a25e8cf0e8181d0cb96414f2659a8fa698704e63e209268ff95fb1318e` | 1,558,808 B, 8 pages, 1462.5×2025 pt |
| Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` | `c851e9177b19a8284c89224af1c5987cf0c8840a93426e29acfdc5b7c31e2915` | 412,572 B, text layer 50,430 B |
| Text export `2026-w51-es-pt.text.md` | `5a191836d6f7f34adefca3c96684018ffb2da6849abcd1c1004e0c3e388e95b2` | 53,413 B, 1,383 lines |
| `ABSTRACT.txt` | `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f` | 294 B |

SVG sha256 (first 16 chars, all match KIT §5): p1 `3b845b1214f1c902`, p2 `d3ff71be986416a6`, p3 `812ca874910dcb16`, p4 `9e6c205ef33410ca`, p5 `86e49211fd9cd0b8`, p6 `51a5219d754f3a0e`, p7 `6a1d0f2d3df9de8f`, p8 `b531927d6fb6d7f5`. Edition SVG hashes re-verified unchanged after every `run.py` invocation.

## 2. Check tools actually run (by me, in my scratch dir)

**No edition-local `checks.py` exists for this edition** (confirmed by `ls` and `find`; the edition holds only `run.py`, `dump_reg.py`, `render.py` plus content files). There is therefore no "checks.py PASS" to report. The tools I actually ran, and what each returned:

- **`run.py`** in a scratch copy (`scratch-proof-es-pt-r2-dec08/runcopy`, `assets/` copied in after a first run failed on the missing moth SVG): rc=0, **TOTAL 150**; levels/pages/types exactly as KIT (by page 10/18/18/18/18/18/12/38; A2 48 / B1 74 / B2 28); 0 FLOW OVERFLOW / HEAD TOO WIDE. Scratch rebuild SVGs byte-identical to the edition SVGs (`SVG REBUILD IDENTICAL`).
- **Core registry regenerated independently** in `scratch-proof-es-pt-r2-dec08/corecopy` (own `dump_reg_core.py`); core rebuild SVGs byte-identical to shipped core SVGs (`CORE REBUILD IDENTICAL`).
- **`freeze.py baseline`** (core self-reproduction): rc=0, **8/8 SVGs byte-identical**; core integrity intact.
- **`freeze.py diff`** (core vs edition SVG): rc=0. Added CJK chars 6, all U+3000 full-width spaces. Added Latin strings 451 (p1 39, p2 49, p3 33, p4 37, p5 49, p6 17, p7 52, p8 175) — matches KIT. Removed strings adjudicated with my own `removed_check.py`: 1,116 removed strings total; all are re-split fragments whose words survive in the edition, except the footer tagline `LUCERNA SPANISH WEEKLY`, correctly replaced by the Portuguese footer per `tables.json`. Individually resolved: `40`→`400.000`, `12.5`→`125.000`, `28.7`→`2.870`, `9800`→`98`, `1807`→`1.807` (P1 "100.000 números; 1.807 prémios" present), `–1`→"6 de janeiro", `12`/`11`→"novembro"/"dezembro", `AI`→"IA", `40` (P7)→`400.000`. P5 "17 de dezembro" is split across two SVG text lines ("17 de" / "dezembro)") — present.
- **`p8.py extract`**: noted set **150/150**. **`p8.py compare`** vs freeze-baseline core P8: **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (adjudicated in §4).
- **`occlusion_audit.py`**: selftest OK (all 6 planted classes fired), **0 flags**.
- **`boxtitle_check.py`**: 31 titles, 286 body lines, **0 DEFECT, 1 OBSERVE, 0 marginal** — the OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right vs core +112 px); adjudicated in §7, not a defect.
- **`spill_sweep.py`**: 30 boxes, 78 candidates, **0 SPILL, 78 OBSERVE**.
- **`pdftotext` print vs web**: byte-identical, 50,430 B raw; `-layout` also byte-identical, 114,734 B.
- **`style_check.py <print-pdf> <svg-dir>`** (takes 2 args; first attempt with 1 arg failed with IndexError, then re-ran correctly): rc=0; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical to core); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches none; badge non-ASCII none; fills outside palette 11 colours (moth SVG colours + #cac8ba + #f4efe0/#efe8d2), same list as core.
- **`keycheck_es_pt.py`** (builder's script, copied to my scratch and patched to run against my runcopy, not the edition dir): REG total 150, printed answers 150, **KEY DIFFS 0**, quotes census 8/8 (each golden sentence once in P1–P6 body and once on P7).
- **My own `three_way_r2.py`** (adapted from the builder's `three_way_check.py`, using my own registry + core registry + my own `print-r2.txt`): (a) registry vs core 147/150, diff [137, 138, 150]; (b) registry vs printed PDF keys 150/150; (c) key-in-article (Completar frases first word) 32 checked, 0 missing.
- Matching-letter assignments verified against the SVG lettering (not just the registry): P2 D 25=c, 26=a, 27=d, 28=b; P3 B 34=d, 35=c, 36=a, 37=b; P4 B 52=b, 53=d, 54=a, 55=c; P8 F 141=c, 142=a, 143=b, 144=d. All correct.
- Model text counted independently: **99 words**.
- TO-FILL count in edition SVGs = 19; in core SVGs = 19.
- Text export: 0 Chinese ideographs; 98 U+3000 furniture separators.
- Full text read: all 1,383 lines of `2026-w51-es-pt.text.md` end to end (P1–P8, articles, boxes, all exercises, all 150 answers with notes). Portuguese notes read as correct Portuguese; Spanish target text read as correct Spanish (see §7 for adjudicated items).

## 3. D1–D5 verification (geometry measured from the SVGs + visual crops)

- **D1 (40万 → 400.000) — fixed.** P1 word bank reads `400.000 — euros por décimo, El Gordo(400.000 euros por décimo)` (SVG y=1373); P8 key 3 reads `3. 400.000 — 400.000 euros por décimo` (SVG y=1433.06). Both visually confirmed in crops.
- **D2 (P1 word gloss 1 line) — fixed.** Gloss `décimo = bilhete (um décimo), 20 euros.` is a single SVG text line at y=1830, visually one line and clear. **D2 junction scan:** full-width fine rule at y=1844 (stroke 1.2, #d8d2c4) — gloss descenders end ~y=1835, ~9 px clear; BREVES rect top at y=1874, ~39 px clear; occlusion LINEX 0 flags. Pass.
- **D3 (P7 golden-sentence translations 1 line each) — form fixed, content broken.** All 8 translations are single `<text>` lines (e.g. y=2114.56, 2252.23, 2330.56, 2438.56 left column; 2114.56, 2252.23, 2360.23, 2468.23 right column), each followed by the next quote with ~58 px gap; crop visually confirms no overlap. But the one-line constraint was met by dropping content words in 3 of the 4 shortened items — see Issues 1–3 below.
- **D4 (P7 col-3 line counts match core) — fixed.** Clinic note `cuando + futuro = subjuntivo.` 1 line (core 1 line); corazonada gloss 3 lines (core 3 lines, y=1410.07/1438.47/1466.87); letters-box note 2 lines (core 2 lines, y=1927.27/1955.67). P7 col-3 ends 1963.89, exactly the core's value; LA PRÓXIMA SEMANA band at y=2523, band rect bottom 2578.89, footer rule 2596 — clear. Crop of the band/footer confirms clearance.
- **D5 (P1 BREVES rect 416→434) — fixed, 434 is correct here.** Rect x=1439.5, y=1874, height=434 → bottom 2308; quiz rule line at y=2312 → 4 px clear; last line `bajo la lluvia.` baseline y=2300, inside the box; crop visually confirms the last line sits inside the cream box with margin. (Sibling es-it/es-de used 432 for the same spill; 432 would give bottom 2306, also covering descenders to ~2305, but 434 gives the correct margin for this edition's baseline.) Pass.

## 4. Keydiff adjudication

- **P8 compare keydiff [137, 138] — legitimate.** The two ES→PT translation exercises; keys are Portuguese sentences by design (same as W50 es-pt). Q137: stem `El martes es El Gordo.` (identical in core P8 — inherited elliptical Spanish, not a fan-out error) → key `Terça-feira é o dia do sorteio de Natal.`; Q138: stem `El jueves suenan las canciones.` → key `Na quinta-feira saem as canções.`
- **Registry keydiff 150 — legitimate.** Redação note `(questão aberta; texto modelo abaixo)` vs core Chinese note — legitimate Portuguese translation of the open-writing pointer.

## 5. P8 last baseline (measured, not flow cursor)

Last answer text baseline in the SVG: **y=2555.36** (`72. semifinales — semifinal = semifinal (plural)`, x=538, col 2). Footer rule: `<line y1=2596 y2=2596>`; clearance 2596 − 2555.36 = **40.64 px** (SVG px on the 1950×2700 canvas). Footer text at y=2624, below the rule. The flow cursor y=2562 (2 px past nominal bottom 2560) is the flow cursor, not ink. Builder's claim verified exactly. P8 bottom crop visually confirms the keys end well above the footer rule.

## 6. Facts fresh-checked against 2026-12-08 sources

All dates/weekdays re-checked with `date -d` (Europe/Lisbon and Europe/Madrid): Dec 14 Mon, 15 Tue, 17 Thu, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 25 Fri, 31 Thu; Jan 26 Tue / Jan 28 Thu / Jan 30 Sat 2027; Feb 6 Sat 2027; Nov 29 2026 Sun; Dec 11 Fri, Dec 8 Tue, Dec 9 Wed, Nov 27 Fri, Nov 21 Sat, Nov 14 Sat, Dec 3 Thu, Dec 10 Thu. Day counts: Nov 29 → Dec 23 = 24 days; Nov 29 → Jan 15–20 = 47–52 days. All match the text.

Confirmed against 2026-12-08 sources: El Gordo Tue Dec 22, Teatro Real, 9:00; 2,870M € prizes, 98M more than 2025; décimo 20 €; El Gordo 400,000 €/décimo; second 125,000; third 50,000; 205 series; 100,000 numbers, 1,807 prize balls, all new; campaign «Corazonada». Goya nominations Tue Dec 15, 11:00, Irene Escolar and Ricardo Gómez, via Academia YouTube; 232 Spanish features; 41st edition; gala Sat Feb 6, 2027, Navarra Arena, Pamplona. Forqué Sat Dec 19, 32nd edition, Palacio Municipal IFEMA Madrid; Gorka Otxoa and Rocío Muñoz; César Benítez Medalla de Oro. Granada 2031 announced Thu Dec 3 by Tanja Mlaker at the Museo Arqueológico Nacional, Madrid; beat Cáceres, Las Palmas de Gran Canaria, Oviedo; shares title with Victoria, Gozo (Malta); motto «Una llave para Europa». Benidorm Fest 2027: 18 artists presented Oct 14, chosen from 896 songs; songs revealed Thu Dec 17; semi-finals Tue Jan 26 / Thu Jan 28, 2027, final Sat Jan 30, Palau d'Esports L'Illa de Benidorm. Oxford word of the year 2026 «slopaganda», announced Tue Dec 1, 2026; usage up 1,300% in 12 months. Stranger Things 5: Vol 1 Thu Nov 26 (4 episodes); Vol 2 Fri Dec 25; finale Thu Dec 31, also in 500+ US cinemas (one search result wrongly called Dec 31 a Wednesday; `date -d` confirms Thursday; the edition's "jueves 31" is correct). Cambridge «human» Nov 18, 2026; Collins «mogging» Nov 3, 2026; Dictionary.com «maxxing» Oct 25, 2026. OCU Christmas basket up 8.6% year-on-year (17 fresh foods), highest since 2018; November CPI flash 4.1%. 29-N election: Feijóo (PP) won Sun Nov 29, 2026 (PP 132, PSOE 116, Vox 52; PP+Vox 184 of 350); PP–Vox coalition talks; Cortes constituted Wed Dec 23, 2026, 10:00; PSOE gestora of 22 members chaired by Francina Armengol (Rebeca Torró coordinator), approved Dec 5; Sánchez resigned as PSOE secretary general. Senate president Pedro Rollán (Dec 3, Onda Madrid) expects the investiture between Fri Jan 15 and Wed Jan 20, 2027 ("un timing ambicioso"); no official convocation yet — the edition attributes it correctly as his expectation. Electoral calendar: escrutinio general Dec 4–7, 2026; proclamation of electos Dec 7–16 (edition says 8–16 DIC, consistent). LaLiga matchday 17: Sat Dec 19 Sevilla–Racing 14:00, Valencia–Espanyol 16:15, Osasuna–Villarreal 18:30, Barcelona–Real Sociedad 21:00; Sun Dec 20 Rayo–Málaga 14:00, Celta–Atlético 16:15, Alavés–Elche 18:30, Deportivo–Real Madrid 21:00; Mon Dec 21 Athletic–Betis 21:00; matchday 16 closes Mon Dec 14, 21:00, Espanyol–Celta. Champions League matchday 6: Tue Dec 8 Villarreal–Sabah 18:45, Barcelona–Manchester City 21:00 (Camp Nou); Wed Dec 9 Betis–Como 18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00. Copa del Rey round of 32: Tue Dec 15 Zamora–Betis 19:00, Real Zaragoza–Barcelona 21:00, Cartagena–Sevilla 21:00; Wed Dec 16 Reus–Real Sociedad 19:00, Arosa–Atlético 21:00, Sant Andreu–Valencia 21:00; Thu Dec 17 Granada–Athletic 21:00, Real Ávila–Real Madrid 21:00; single leg at the modest team's ground. RAE: second vote Thu Dec 10, Fernández-Ordóñez (15 votes) vs Cebrián (10), first round Thu Dec 3; if elected she would be the first woman to direct the RAE. DANA Sun Dec 6: Valencia city (Viveros observatory) 81.2 l/m² — the wettest December day since 1892; over 100 l/m² at provincial points including Gandía 110, Benimaclet 107, Tavernes 101 (Benimaclet is within the Valencia municipality); marathon run under rain, ~30,000–36,000 runners, start 8:15, ~11 °C. The P1 brief "La DANA del domingo 6 deja más de 100 litros por metro cuadrado" is therefore defensible as written (provincial record points), not counted as an issue. Tourists: 89.97M (~90M) international visitors Jan–Oct 2026, +4.9%, spending €127.524bn, +7.5% (INE, Dec 2). Eurovision: RTVE president José Pablo López announced Sep 22 he would propose to the board keeping Spain out of Eurovision 2027; decision undecided; Benidorm Fest winner represents Spain only if RTVE participates. La bola negra: 10 Feroz nominations (announced Nov 27), Spain's Oscar candidate, gala Fri Jan 23, 2027, Pontevedra. FundéuRAE word of 2025 «arancel», announced Wed Dec 17, 2025. RAG Palabra do Ano 2026 popular vote closes Wed Dec 16, 2026, 23:59, via Portal das Palabras (six finalists: andrómena, bocarribeira, canteirán/-á, eclipse, pasmar, teito). Films: «Vengadores: Doomsday» Thu Dec 17, «Dune: Parte tres» Fri Dec 18, «Puedes verlo todo» Fri Dec 25 (Spain). Pensions: contributory pensions up ~3.5% from Jan 2027 (provisional, IPC mean 3.525%); definitive figure published Tue Dec 15 — the edition's "en torno al 3,5 %" plus TO-FILL for the definitive figure is exactly right; retirement age 67 from Jan 1, 2027 (38.5 years cotizados → 65). Randstad: 588,365 Christmas contracts, +9.1% vs 539,210 in 2025; registered unemployment −4,234 in November to 2,418,399 (~2.4M).

Not re-verified by search in this round: the Christmas-market dates (Plaza Mayor Nov 27–Dec 31, 104 stalls; Fira de Santa Llúcia since 1786; Feria del Belén to Dec 22; Madrid lights Nov 21–Jan 6; Vigo from Nov 14; La Navideña ice rink to Jan 7; Santo Tomás fair Mon Dec 21). Recorded as not re-verified; not counted as issues.

## 7. Adjudicated, not issues

- P2 box-title OBSERVE (+215 px overhang): visually confirmed — the title overhangs its tinted box into the empty gutter, ends well before the `¿SABÍAS QUE…?` box, hits nothing, is not clipped. Same layout pattern as the core. Not a defect.
- Freeze-diff tagline replacement (`LUCERNA SPANISH WEEKLY` → Portuguese footer per `tables.json`): correct.
- P8-keys flow cursor 2 px past nominal bottom (2562 vs 2560): no ink past y=2580; measured baseline clear. Not a defect.
- P8 Q64 `El Real Madrid ha terminado primero la jornada 5.` — slightly awkward Spanish, inherited from core, transformation itself correct. Not counted.
- P1 word-bank gloss attached without a space before `(` (e.g. `El Gordo(400.000 euros por décimo)`) — house style, same pattern in P2 and in the core. Not counted.
- P7 golden translation #8 uses "lugares" for "escaños" — acceptable Portuguese. Not counted.
- The Goya-gala golden translation adds "dos Goya" (not in the Spanish) — harmless clarification, not counted.

## 8. Issues

The section header reads `FRASES DE LA SEMANA　Frases da semana (palavra por palavra, deste número)` ("word for word"). The core's Chinese glosses keep all content words; the Portuguese translations drop content words in 3 of the 4 D3-shortened items. Width measured with PIL, Newsreader-Regular at 19.5 pt, column limit ~857 px: the current lines measure 769–839 px; the full translations would measure ~934–1016 px and genuinely do not fit on one line at 19.5 pt — so the fix is not trivial re-addition; it needs rewording or a layout change (builder's job). The other 4 translations are complete.

**Issue 1 — San Ildefonso golden translation drops "uno a uno, en directo" (one by one, live).**
Spanish: `«Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.»` → Portuguese: `As crianças de San Ildefonso cantam os números e os prémios, na televisão e na rádio. (Página 1)` — drops "uno a uno, en directo". Core Chinese gloss keeps both ("一个一个…电视和广播直播").
Evidence: `content7.py:120`; `svg/p7-lengua.svg:1` (translation `<text>` y=2252.23, left column).

**Issue 2 — Jornada 17 golden translation drops "el fin de semana" (the weekend).**
Spanish: `«La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre.»` → Portuguese: `A jornada 17, a última antes da pausa de Natal, joga-se a 19 e 20 de dezembro. (Página 4)` — drops "el fin de semana". Core Chinese keeps "周末".
Evidence: `content7.py:124`; `svg/p7-lengua.svg:1` (translation `<text>` y=2252.23, right column).

**Issue 3 — Benidorm Fest golden translation drops "candidatas" (candidate).**
Spanish: `«El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027.»` → Portuguese: `Na quinta-feira, 17 de dezembro, conhecem-se as 18 canções do Benidorm Fest 2027. (Página 5)` — drops "candidatas". Core Chinese keeps "参赛".
Evidence: `content7.py:125`; `svg/p7-lengua.svg:1` (translation `<text>` y=2360.23, right column).

**Verdict: NOT FINAL — 3 issues.**
