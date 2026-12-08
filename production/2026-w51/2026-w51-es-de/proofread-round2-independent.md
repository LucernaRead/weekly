# Independent Proofread — Round 2 — 2026-w51-es-de (build 3)

- Edition: 2026-w51-es-de (Spanish target text, German explanations)
- Build: 3 (new fan-out)
- Proofreader: independent round 2, 2026-12-08 (SOP §8, from scratch; builder's claims not taken on trust)
- SOP: `hidden_files/w51/SOP-2026-w51.md` (read in full)
- Scratch (all logs, crops, adapted check scripts):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-de-r2-dec08`
- Builder scratch: `hidden_files/w51/scratch-fanout-es-de-dec08`; core: `production/2026-w51/core-es`

## 1. Claimed SHAs verified against disk — all 4 match exactly

| File | SHA-256 (verified 2026-12-08) | Size |
|---|---|---|
| `La-Lucerna-VOL8-es-de.pdf` (print) | `c3581a754fa928e9d50d80bfa6d0cca258f6bfd8a8eebed471cba69d8c71a953` | 1,561,217 B |
| `La-Lucerna-VOL8-es-de-web.pdf` (web) | `5c7400721df233f5bb5f9ca783ed8c806518addbba51f23144ea03cbd0f4638e` | 415,027 B |
| `2026-w51-es-de.text.md` (text) | `29d7202132de727e8d18c6513c24095b27f5457f24ae78073738965cdbc6168b` | 53,227 B |
| `ABSTRACT.txt` | `2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe` | 378 B |

All four match the builder's claims exactly. All 8 SVG hashes match KIT §5 exactly, unchanged after my `run.py` invocation (scratch copy only; regeneration byte-identical to the edition SVGs).

## 2. Gates re-run independently — results

| Gate | Tool / method | Result |
|---|---|---|
| run.py (scratch copy) | `tools/run.py` on a scratch copy of the edition | **TOTAL 150**, zero FLOW OVERFLOW / HEAD TOO WIDE. By level: A2 48 / B1 74 / B2 28. By page: 10/18/18/18/18/18/12/38. MODELO 99 words. Flow ends match KIT (P7 col-3 1934.89, P8-keys 2502/2560). |
| freeze baseline | `tools/freeze.py` | **8/8 SVGs byte-identical**, core integrity intact. |
| freeze diff (build 3, my run) | `tools/freeze.py` diff vs core-es | **445 added Latin strings, 14 added CJK chars (all U+3000)**. See §7 for the KIT correction (KIT says 446 — stale build-2 data). |
| p8 extract | `tools/p8.py` extract | **150/150** noted. |
| p8 compare vs core | `tools/p8.py` compare | **CLEAN** — missing=[], extra_count=0, keydiff=[137, 138] (see §5). |
| occlusion audit | `tools/occlusion_audit.py` | Selftest OK (all 6 planted classes fired); **0 flags**. |
| boxtitle | `tools/boxtitle_check.py` | **34 titles, 290 body lines, 0 DEFECT, 1 OBSERVE, 1 marginal** (see §4a). |
| spill sweep | `tools/spill_sweep.py` | **30 boxes, 78 candidates, 1 SPILL, 77 OBSERVE** (see §4b — the one issue). |
| style check | `tools/style_check.py` | **PASS** — min fonts p1 11.62, p2 12.75, p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt (floor 9.75 pt); paper #fbfaf6 present; VOL.4/5 counts 0; CJK in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), no mismatches; fills outside palette are raster-image colours. |
| print vs web PDF text | `pdftotext` both PDFs, byte compare | **Byte-identical, 50,005 bytes**, matches builder's print.txt. |
| checks | adapted `checks_esde_r2.py` (see §6) | **CHECKS PASS, rc=0**. |
| keycheck | adapted `keycheck_esde_r2.py` (scratch copy) | **REG 150; printed answers 150, pages 1–8; KEY DIFFS 0; REG vs CORE keys 147/150, diff=[137, 138, 150]; quotes census 0 defective** (all 8 golden sentences body=1, p7=1). |
| D2 junction scan | occlusion + spill + boxtitle + visual junction checks | Occlusion 0 flags; spill 1 (P1, §4b); boxtitle 0 DEFECT; box-bottom/next-text junctions visually checked: P7 col-3 → quotes → next-week band → footer all clear; P1 BREVES box → quiz header 42 px clear to next text (y=2348); P8 keys → footer rule clear (see §8). No literal "junction" tool exists in `tools/` or the SOP; "D2" is the core's proofread-round-1 §D2 geometry audit (7 flags, fixed in core), so this scan is the geometry-junction equivalent. |

## 3. The three build fixes (F1–F3) — genuinely fixed in the render

All three were checked on the rendered cards, not just in source:

- **F1 (P7 col-3 overflow → next-week band into footer): FIXED.** P7 col-3 ends at 1934.89 with a clean error clinic / word gloss / letters box; the next-week band "LA PRÓXIMA SEMANA Nächste Woche (VOL.9)" sits well clear of the footer rule/text. Visually confirmed on the P7 card (`crop-p7-col3.png` in scratch).
- **F2 (P7 quotes duplicated "(Página N)"): FIXED.** All 8 P7 quotes have single-line German paragraphs with a single "(Página N)" each, no duplicates, no wrapping into the next quote. Visually confirmed (`crop-p7-quotes-band.png`). My build-3 freeze diff shows the 8 quotes with single attributions; the builder's `freeze-diff.json` still contains the duplicated `"(Página N) (Página N)"` strings and a `'pro Los.'` fragment — it is stale build-2 data (see §7).
- **F3 (P1 décimo gloss 2 lines crossing the row-B rule): FIXED.** The gloss is 1 line — "„décimo“ = Lotterielos (ein Zehntel), 20 Euro", y=1830.2 — clear of the row-B rule (y=1844). Visually confirmed (`crop-p1-decimo-breves.png`).

## 4. The two open gate items — adjudicated independently

### (a) Boxtitle P2 +58.0 px — PASS as observation, not a blocking issue

- My own run: `P2 [TITLE] observe over=+58.0px (right) … 'Märkte'`; tool verdict **0 DEFECT, 1 OBSERVE** (KIT's "1 DEFECT" label misquotes the tool output — see §7).
- Visually confirmed on the P2 card (`crop-p2-boxtitle.png`): "Märkte" overhangs the beige box's right edge by 58 px into empty gutter/column space — no overlap, no clipping, fully legible.
- My own core run confirms the core is worse on the same title: **+112.0 px** (core run: 2 DEFECT — P2 +112.0 px, P5 +17.7 px). The edition improved on the core. Sibling es-it shows the same pattern at +204 px (P2) and +53.7 px (P5), accepted as "empty-space overhang" observations.
- Fixing it would require changing frozen Spanish target text or diverging from the core layout. **Adjudication: PASS as an observation.**

### (b) Spill P1 BREVES "bajo la lluvia." +10.40 px — FAIL, blocking issue

- My own run: `P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0` / `BELOW +10.40px x=1461.5 y=2300.4 [SPILL] 'bajo la lluvia.'` (`spill-r2.log:60–61`).
- Visually confirmed on the P1 card (`crop-p1-decimo-breves.png`): the VALENCIA brief's last line sits clearly **below the beige BREVES box's bottom edge, on white paper**. This is a visible defect in the printed page, not a measurement artefact.
- My own core run confirms the identical spill exists in the core (1 SPILL, same box/line/y) — but "inherited from core" does not excuse leaving it: the sibling es-it edition **fixed this same spill in its build 4** by changing the box height 416→432 in `content12.py` (no target-text change, only the p1 SVG changed, TOTAL 150 maintained, spill re-run 0 SPILL).
- **Adjudication: FAIL — must be fixed.** See Issue 1 (§9).

## 5. Keys 137/138 — verified correct

Both are E-section (TRADUCE) items whose keys are the reader-language source sentences (Spanish→German, as in W50 es-de):

- **137** — stem "El martes es El Gordo." → key "Dienstag ist der Tag der El-Gordo-Ziehung." Correct idiomatic German.
- **138** — stem "El jueves suenan las canciones." → key "Am Donnerstag erklingen die Lieder." Correct.
- 139/140 are German→Spanish, unchanged from core. 150 is the writing-item registry key, never printed.
- All 150 answer keys were cross-checked against stems/articles (matching, dates, comparatives, pretérito perfecto, gerunds, vocab matching all correct). Full text.md read end-to-end (1,385 lines).

## 6. Check tools actually run (no unsupported "checks.py PASS")

The builder's claim "no checks.py exists for es editions" is wrong in the broad sense: **`2026-w51-es-en/checks.py` exists** (same es target family). No `checks.py` exists in the es-de dir itself, nor in core-es, nor in W50 es-de (verified by repo-wide find). I adapted the es-en script for German (`checks_esde_r2.py` in scratch): **CHECKS PASS, rc=0** — 8 quotes ×2 each, badge 1, footer "SPANISCHE WOCHENZEITUNG VOL.8" ×8, TO-FILL 19, forbidden "2026-w51"/"W51"/"TODO"/"cover" all 0, CJK-in-SVG 0, page lines "Seite N von 8" once each for N=1–8.

## 7. KIT corrections (for the builder's KIT, not edition defects)

1. **Freeze-diff total 446 is stale build-2 data.** My build-3 run: **445 added Latin strings**. The builder's `freeze-diff.json` contains the duplicated `"(Página N) (Página N)"` strings and a `'pro Los.'` fragment, i.e. pre-F2 data.
2. **"0 removed non-CJK strings" is imprecise.** My analysis found **389 removed strings without CJK**, but all are tspan-split fragments / numbers / furniture artefacts, not removed Spanish sentences (verified via keycheck + registry comparison).
3. **Boxtitle "1 DEFECT" misquotes the tool.** The tool output is **0 DEFECT, 1 OBSERVE, 1 marginal** (marginal: P1 "KURZNACHRICHTEN" +0.7 px, negligible).

## 8. P8 last baseline — MEASURED (not flow cursor)

- SVG text y=**2485.9** for "150. ✓ Siehe den Mustertext in Abschnitt H (99 Wörter)" (`svg/p8-ejercicios.svg`).
- PDF span origin **(1111.58, 1864.43)** at 10.125 pt for the note text; KIT's (1079.625, 1864.43) is the "150." number span — same baseline, consistent (2485.9 × 2025/2700 = 1864.4).
- Footer rule SVG y=2596 / PDF y=1947; footer text baseline PDF y=1968.0.
- Last answer sits **110 SVG units above the footer rule**. Visually confirmed (`crop-p8-keys-bottom.png`).
- Model text independently counted: **99 words**, matching run.py and the "(99 Wörter)" label.

## 9. Issue

### Issue 1 — P1 BREVES box: VALENCIA brief's last line spills below the box (BLOCKING)

- **Evidence:**
  - `svg/p1-portada.svg` (single-line file): text element "bajo la lluvia." at x=1461.5, y=2300.4 — **10.40 px below** the BREVES box bottom edge (box bottom y=2290.0).
  - `content12.py:145`: `p.rect(bx, 1874, CW, 416, fill=BOX)` — box height 416.
  - `content12.py:150`: `("VALENCIA", "La DANA del domingo 6 deja más de 100 litros por metro cuadrado; el Maratón, bajo la lluvia.")` — the brief whose last line spills.
  - `scratch-proof-es-de-r2-dec08/spill-r2.log:60–61`: `P1 box=(1439.5,1874.0,422.5,416.0) bottom=2290.0` / `BELOW +10.40px x=1461.5 y=2300.4 [SPILL] 'bajo la lluvia.'`
  - Visual: P1 card, `crop-p1-decimo-breves.png` in scratch — the line sits on white paper below the beige box.
- **Fix precedent:** sibling es-it FIX-LOG Pass 3 — box height 416→432 in `content12.py`, no target-text change, only the p1 SVG changed, TOTAL 150 maintained, spill re-run 0 SPILL.
- **Why it blocks:** a line of body text outside its box on the printed page is a visible layout defect; the SOP geometry gate (spill sweep) flags it, and the identical defect was fixable without touching frozen text.

## 10. TO-FILL — 19 spots, verbatim and unfilled

- **19 occurrences across 13 lines** in `2026-w51-es-de.text.md` (and 19 in the SVGs: P1 1, P3 2, P4 5, P6 11; P2/P5/P7/P8 0) — matches the 19 code spots.
- Labels: CHAMPIONS JORNADA 6 (×2), DIRECTOR DE LA RAE, JORNADA 16 (×2), PENSIONES DATO DEFINITIVO 15 DIC, RESULTADO OFICIAL DEL 29-N, martes 15 11:00, sábado 19.
- All 19 are legitimate pending items (post-publication results / official sources), correctly left unfilled. Observation (not an issue): several of them were independently confirmed by this round's fact-checking and are ready to fill in a later build — Goya nominations Tue 15 Dec 11:00, Forqué Sat 19 Dec, the 29-N official result, the pensions definitive date (Tue 15 Dec), the RAE second vote (Thu 10 Dec).

## 11. Fact-check summary (fresh-checked against 2026-12-08 sources)

All facts in the paper checked out; **no factual errors found**. Highlights (sources: EFE/ABC/20minutos/El País/RFEF/INE/AEMET/Oxford/Cambridge/Collins/Dictionary.com/Academia de Cine/Randstad/OCU):

- **El Gordo:** Tue 22 Dec 2026, 9:00, Teatro Real; 2.870M € prizes (+98M vs 2025); 400,000/125,000/50,000 € per décimo; 20 € per décimo; 205 series; 100,000 numbers; 1,807 prizes; "Corazonada" campaign.
- **Goya:** nominations Tue 15 Dec 11:00, Irene Escolar & Ricardo Gómez, YouTube; 232 largometrajes (139 fiction / 85 documentary / 8 animation); 41st edition; gala Sat 6 Feb 2027, Navarra Arena, Pamplona.
- **Forqué:** 32nd edition Sat 19 Dec, Palacio Municipal IFEMA; presenters Gorka Otxoa & Rocío Muñoz; La bola negra 5 nominations; series nominees incl. Celeste T2, El castillo, Ravalear, Se tiene que morir mucha gente.
- **Granada:** Capital Europea de la Cultura 2031, announced Thu 3 Dec at Museo Arqueológico Nacional; beat Cáceres, Las Palmas de Gran Canaria, Oviedo; shared with Victoria, Gozo (Malta); motto "Una llave para Europa".
- **Benidorm Fest:** 18 songs unveiled Thu 17 Dec; 896 songs received; semifinals Tue 26 + Thu 28 Jan 2027, final Sat 30 Jan, Palau d'Esports L'Illa de Benidorm.
- **Stranger Things:** vol 2 Fri 25 Dec, 3 episodes ("Shock Jock", "Escape from Camazotz", "The Bridge"); vol 1 26 Nov, 4 episodes; final chapter Thu 31 Dec, also in US cinemas. Platform-collapse claim **confirmed**: Netflix spokesperson — "Some members briefly experienced an issue streaming on TV devices, but service recovered for all accounts within five minutes" (Vol 1 premiere, 26 Nov).
- **Champions League J6:** Tue 8 Dec Villarreal–Sabah 18:45, Barça–Man City 21:00 Camp Nou; Wed 9 Dec Betis–Como 18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00. After J5: Real Madrid 15 pts, only team 5/5 wins; Barça 12 pts.
- **LaLiga J16/J17 and Copa del Rey dieciseisavos:** all dates/times match (incl. Zaragoza–Barça Tue 21:00, Zamora–Betis Tue 19:00, Cartagena–Sevilla Tue 21:00, Reus–Real Sociedad Wed 19:00, Arosa–Atlético Wed 21:00, Sant Andreu–Valencia Wed 21:00, Real Ávila–Real Madrid Thu 21:00, Granada–Athletic Thu 21:00; single-leg at the modest team's ground; four Supercopa teams enter here).
- **OCU cesta:** +8.6% (17 fresh foods, highest since 2018); inflation Nov 4.1% (IPC advance).
- **Election/investiture scenario:** PP (Feijóo) won Sun 29 Nov 2026 — PP 132 seats (32.5%), PSOE 116 (28.9%), Vox 52 (16.1%), UPN–PP 2; PP+Vox 184 (186 with UPN), absolute majority 176; escrutinio general 4–7 Dec; Cortes constitute Wed 23 Dec 10:00 (Real Decreto 806/2026); Senate president Pedro Rollán expects investiture 15–20 Jan; PSOE gestora **22 integrantes**, chaired by Francina Armengol; pensions +~3.5% from Jan 2027; retirement age 67 from 2027.
- **Tourism:** INE Frontur/Egatur (2026-12-02) — Jan–Oct 2026: 89.97M international tourists (+4.9%), spend 127,524M € (+7.5%), both records.
- **Valencia DANA:** Sun 6 Dec, small DANA; >100 l/m² at points in the province (Gandía 110, Benimaclet 107, Tavernes 101; city observatory 81.2 l/m², wettest December day since 1892); marathon ran in rain. The paper's "más de 100 litros por metro cuadrado" is defensible as written (provincial stations exceeded 100).
- **Randstad / labour:** 588,365 Christmas contracts, +9.1% vs 2025; paro down 4,234 in Nov to 2,418,399.
- **Pensions TO-FILL date confirmed:** definitive Nov IPC published Tue 15 Dec 2026 — the date in the TO-FILL is correct; only the figure is pending.
- **RAE TO-FILL confirmed:** second vote Thu 10 Dec (1st round Thu 3 Dec: Fernández-Ordóñez 15, Cebrián 10, no absolute majority) — the date is correct; only the result is pending.
- **Words of the year:** Oxford "slopaganda" 1 Dec (+1,300% usage); Cambridge "human" 18 Nov; Collins "mogging" 3 Nov; Dictionary.com "maxxing" 25 Oct; FundéuRAE 2025 "arancel" 17 Dec 2025; Real Academia Galega vote closes Wed 16 Dec 23:59. (Minor note: one secondary source lists Dictionary.com's announcement as 26 Oct; Dictionary.com's own announcement and the trackers say 25 Oct — the paper follows the majority.)
- **Christmas markets/lights:** Plaza Mayor 27 Nov–31 Dec, 104 casetas; Fira de Santa Llúcia 27 Nov–23 Dec, since 1786; Feria del Belén Sevilla 7 Nov–22 Dec; Madrid lights 21 Nov–6 Jan; Vigo lights from 14 Nov; La Navideña (Plaza de España) 21 Nov–7 Jan with 600 m² ice rink; Feria de Santo Tomás Bilbao Mon 21 Dec, single day.
- **Cinema:** "Vengadores: Doomsday" Thu 17 Dec (Spain), "Dune: Parte tres" Fri 18 Dec (Spain), "Puedes verlo todo" (You Can See Everything, Fielder/Oppenheim, Elizabeth Holmes doc) 25 Dec.
- **Calendar/arithmetic:** all weekdays/dates verified against the calendar via `date -d` (Europe/Madrid): Mon 14, Tue 15, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22, Wed 23, Fri 25, Thu 31 Dec 2026; Thu 10 Dec; Tue 8/Wed 9/Fri 11 Dec; Sun 29 Nov; Fri 27 Nov; Sat 21 Nov; Sat 14 Nov; Wed 6 Jan, Tue 26/Thu 28/Sat 30 Jan, Sat 6 Feb 2027; Fri 1 Jan, Fri 15/Wed 20 Jan 2027. Arithmetic verified: 29 Nov→23 Dec = 24 days; 29 Nov→15–20 Jan = 47–52 days; 176+174=350; escrutinio 4–7 Dec = 4 days.

## 12. Observations (not issues)

- Marta's letter says "estudio español en Pekín" — kept verbatim from core per W50 precedent (target content, not the explanation layer).
- Forqué series nominee spelled "Ravalear" in the paper; one source (cinerama.es) spells "Ravalejar", others (vanidad.es, 35milimetros.es) spell "Ravalear" — the paper matches the latter sources.
- German explanations read as correct German throughout; Spanish target text reads as correct Spanish throughout (full end-to-end read of text.md).
- All 8 cards viewed (full pages + detail crops in scratch).

**Verdict: NOT FINAL — 1 issue.**
