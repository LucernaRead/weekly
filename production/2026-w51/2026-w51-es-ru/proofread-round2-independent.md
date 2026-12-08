# Independent proofread — round 2 — 2026-w51-es-ru (build 4)

- Edition: 2026-w51-es-ru (Spanish target, Russian reader-native), build 4
- Proofreader: independent subagent (did not build this edition), session b5387c59
- Date: 2026-12-08
- Builder round 1 (`proofread-round1.md`, 2026-12-08): PASS, zero findings — NOT relied on; every gate below was re-run from scratch and every page re-read.
- Scope additions verified in this round: P8 note 135 (coordinator, es-nl sibling finding) and P8 note 45 (coordinator, es-pt all-"objeto" sweep) — both checked on the rendered card and in the text; both are issues (F4, F5). Note 14 is clean (names no square) and was not touched.
- Scratch/logs: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ru-r2-dec08/`

## 1. Build-4 claims — all re-measured

| Artifact | Claim | Re-measured |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-ru.pdf` | 521,142 B, SHA-256 `42f06c9d…93326e4` | 521,142 B, SHA-256 `42f06c9ddae83a4c445f34f5e82b02eb3cb6a2494c018629fe158069f93326e4` — match |
| Web PDF `La-Lucerna-VOL8-es-ru-web.pdf` | 429,516 B, SHA-256 `d37c7bf4…8ab7c73` | 429,516 B, SHA-256 `d37c7bf43fb7078bcda507db40bf21ae0a872c130f9ea939b38ef8d8a8ab7c73` — match |
| Text `2026-w51-es-ru.text.md` | 61,981 B, SHA-256 `c3d87008…099eeec`, 150 exercises | 61,981 B, SHA-256 `c3d870081b7648abc349b25e27a43789bf4bce3c3a36f75c476df3acc099eeec`, 150 exercises — match |
| `ABSTRACT.txt` | 445 B, SHA-256 `5d1eac78…c93d5`, single line, no ASCII double quotes | 445 B, SHA-256 `5d1eac786ab5df900e93875c4ef6cc19f662159cfc352a08984e19b8399c93d5`, 1 newline, 0 ASCII double quotes — match. Content matches the edition (14–20 Dec 2026, El Gordo 22 Dec, Goya/Forqué, J16/Copa, Benidorm Fest/investidura, 150 exercises A2–B2, Russian explanations). |
| SVGs vs `edition-svg-final.sha256` | 8/8 | 8/8 byte-identical. p1 `4bd19dc37a061acc9bb98ab8696f9d0cc83f24bfc2636262d3498a6404624778`, p2 `c762b1da6578d4adae4c29a2e7a490a3972e59994a68f3614a09f69bea87824e`, p3 `69ade7ef233943206e84f899637ec024ccdf6653384fbdc39638a5afabdc49c2`, p4 `31f78e16416a70db9446870639716da67e7736fffeafdb5a8fc43d709167fb65`, p5 `fc70e40397b9e7c75763f0681ec8d5067fdabc733525473247291dc1dcf3ef04`, p6 `cdeafc0b61931af75ca370461a03c494a89ba98f10b810d7ffa37d99a3ba9599`, p7 `3e57fe2e25aa443d3928900a4ff427920a90a9713b1d280b5bb10a6a13c5bec0`, p8 `396169643eb700f6ffbb2ec0312c8d2b1ab627a5da91092aa0a504de39d53d05`. |

## 2. Gates re-run independently (scratch dir)

`run.py` on a scratch copy only (`$S/runcopy`, log `$S/run.log`; SVGs re-verified byte-identical to `edition-svg-final.sha256` after the run): **TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.** Levels A2 48 / B1 74 / B2 28. By page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38. By type: Дополнить предложения 47, Выбрать ответ 52, Подобрать пары 16, Составить предложения 7, Преобразовать предложения 6, Верно или неверно 4, Заполнить пропуски 13, Перевести 4, Сочинение 1. MODELO words 99. Flow ends: P1-quiz 2491/2560, P2-ex 2492/2580, P3-ex 2495/2580, P4-ex 2219/2580, P5-ex 2406/2580, P6-ex 2458/2580, P7 col3 1963.89 (= core), P8-ex 1054/1252, P8-keys 2550/2560.

- `freeze.py baseline` (`$S/gates1.log`, `$S/freeze-baseline.json`): 8/8 SVGs byte-identical, core integrity confirmed.
- `freeze.py diff` (`$S/freeze-diff-r2.json`): added CJK 13, all U+3000; added Latin strings **137** (claimed 136 — see F3). Per-page added/removed (mine vs builder's stale log): p1 +190/+70 vs +192/+70; p2 +240/+95 identical; p3 +181/+42 identical; p4 +192/+53 vs +197/+53; p5 +208/+76 vs +210/+76; p6 +85/+20 identical; p7 +277/+115 vs +300/+114; p8 +997/+448 identical.
- `p8.py extract` (edition and core): 150/150 noted each. `p8.py compare`: CLEAN, missing=[], extra=0, keydiff=[137, 138] — verified legitimate (A2 Перевести items with Russian keys).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls silent); edition 0 flags, core 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 0 DEFECT, 2 OBSERVE, both inherited in class from core: P2 `Рождественские` +175.0 px (core +112.0), P5 `Цифры` +58.7 px (core +17.7). 39 titles, 578 body lines. Both titles fit on one line on the rendered cards (P2, P5 viewed).
- `spill_sweep.py`: 0 SPILL, 136 OBSERVE (30 boxes, 136 candidates).
- `style_check.py` (print PDF + svg dir): rc=0; 8 pages; P8 min font 10.12 pt; badges 138 total (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 0; paper #fbfaf6 present.
- `three_way_check.py` (builder script, re-run as-is, `$S/gates3.log`): (a) registry vs core 147/150, diff only [137, 138, 150] — 150 is the Сочинение registry key, an explanation-layer label; (b) printed keys from P8 SVG 150/150, registry vs printed 150/150, Q150 prints "✓ См. образец в разделе H на этой странице (99 слов)"; (c) vacuous — see F2.
- `pdf_edge_scan.py` (`$S/edge-r2`): 8 pages, 0 TOUCH, 0 NEAR; min distances top ~54–57.6 pt, bottom 53.6 pt, left ~65.9 pt, right ~64–66 pt.
- PDF text identity: plain `pdftotext` (no `-layout`) gives 57,555 bytes each for print, web, print-fat, web-fat — all four byte-identical (print vs web, fat vs slim). With `-layout` all four are 120,546 bytes and identical.
- `checks.py`: **there is NO edition-local checks.py for es-ru and none in `tools/`** (only `cover_check.py`, `keycheck_ed.py`, `style_check.py`, `head_check.py`, `boxtitle_check.py`). Builder scratch contains no checks script (only `three_way_check.py` + `style_check.log` matched "check"). WEEKLY-KIT.md does NOT cite a checks.py. No checks.py PASS is claimed. No record defect on this point.

## 3. P8 last baseline — measured from PDF span origins (never a flow cursor)

PyMuPDF on the print PDF, page 8: last baseline **1904.8 pt = SVG y 2539.7 px**, last spans "73. favorito — favorito = фаворит". Footer text at 1968.0 pt; footer hline at SVG y 2596 px = 1947.0 pt; **clearance 56.3 px**. Matches the builder claim exactly. Flow cursor 2550 is past the last baseline by design. Answers end above the footer — confirmed visually on the P8 card (last line "150. ✓ См. образец в разделе H на этой странице (99 слов)").

## 4. Cards viewed in full (1950×2700 each)

All 8 cards (`cards/p1-portada.png` … `cards/p8-ejercicios.png`) viewed in full on 2026-12-08. No overflow, overlap, truncation, or footer intrusion on any page. Footer "Страница N из 8" present on all pages.

- P1: fix4 title "EL SORTEO EN CIFRAS　Цифры" present; BREVES box ends inside the page (bottom 2306); QUIZ RELÁMPAGO all 4 items visible. Banner "ДО РОЗЫГРЫША 8 ДНЕЙ" correct (14 → 22 Dec = 8 days).
- P2: LOS DÍAS box dates/times all correct; exercises 11–28 present, no truncation.
- P3: main flow ends mid-page ("Su lema: «Una llave para Europa»."); the `flow[P3-main]` end y=1581 vs bottom 1560 is a silent splitter overshoot in the last column only — visually no text enters the exercises area; the rule line and exercises start cleanly below. No defect.
- P4: fixture band complete (8 ties, times match RFEF); ¿Y TÚ? prompt 4 lines (fix4), col3 ends 1134.0, 22 px clear of the band at 1156.
- P5: "BENIDORM FEST, EN CIFRAS　Цифры" box clean; exercises 65–82 present.
- P6: charts render correctly (176 vs 174 bars; timeline 1 day / 4 days / 24 days / 47–52 days); exercises 83–100 present.
- P7: fix2 col3 reflow and fix4 quote glosses verified — all 4 quote corrections fit their 108 px slots on one line each; col3 ends 1963.89; FRASES DE LA SEMANA + LA PRÓXIMA SEMANA clean.
- P8: exercises 113–150 + model essay (99 words) + all 150 answer notes, one line each; answers end above the footer (see §3). Notes 45 and 135 visible as printed (see F4, F5).

Fix2/fix3/fix4 changes verified on the rendered cards as listed above.

## 5. Full end-to-end read of `2026-w51-es-ru.text.md` (1383 lines)

All 150 keys checked against stems/articles; arithmetic re-checked (24 days 29 Nov→23 Dec; 47–52 days 29 Nov→15–20 Jan; model text 99 words counted by hand); match-letter keys verified (Q25–28, Q34–37, Q52–55, Q141–144 all correct); Q56–64, Q65–96, Q97–150 spot-verified correct. CJK chars in text.md: 0. No "cover"/SOP/proofread mentions in text.md (0 hits); ASCII double quotes 0.

Weekday pairs verified with `date -d` (Europe/Madrid): Thu 3 Dec, Sun 6 Dec, Thu 10 Dec, Fri 11 Dec, Mon 14 Dec, Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec, Mon 21 Dec, Tue 22 Dec, Wed 23 Dec, Fri 25 Dec, Sat 26 Dec, Thu 31 Dec, Tue 26 Jan 2027, Thu 28 Jan 2027, Sat 30 Jan 2027, Sat 6 Feb 2027; also Thu 26 Nov, Sun 29 Nov, Wed 18 Nov, Tue 3 Nov, Sun 25 Oct, Tue 1 Dec, Wed 17 Dec 2025, Sat 14 Nov, Wed 14 Oct 2026. All match the edition.

Facts fresh-checked against 2026-12-08 sources (not the builder's or core's citations): El Gordo (Tue 22 Dec 9:00, Teatro Real; 2,870M prizes, +98M vs 2025, 400k/125k/50k per décimo, 20€, 205 series, 100,000 numbers, 1,807 prize balls, all balls new, "Corazonada" organ-donor campaign); Granada 2031 (Thu 3 Dec, Tanja Mlaker, Museo Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo, 9 starting cities, shared with Victoria, Gozo, motto "Una llave para Europa"); Goya (Tue 15 Dec 11:00, Irene Escolar & Ricardo Gómez, YouTube, 232 films, gala Sat 6 Feb 2027 Navarra Arena Pamplona, 41st edition); Forqué (Sat 19 Dec, IFEMA, 32nd edition, Gorka Otxoa & Rocío Muñoz, "La bola negra" 5 nominations, 4 fiction films + 4 series as listed, César Benítez Medalla de Oro); Benidorm Fest (18 artists presented 14 Oct, 896 songs, songs 17 Dec, semis Tue 26 / Thu 28 Jan, final Sat 30 Jan 2027, Palau d'Esports L'Illa; artist names incl. Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi ex-Dvicio, Pipiolas); Stranger Things (vol 2 Fri 25 Dec, eps "Shock Jock"/"Escape from Camazotz"/"The Bridge"; vol 1 26 Nov, 4 eps; finale Thu 31 Dec "The Rightside Up", also in US cinemas); Words of the Year (Oxford "slopaganda" 1 Dec, +1,300%; Cambridge "human" 18 Nov; Collins "mogging" 3 Nov; Dictionary.com "maxxing" 25 Oct; Fundéu 2025 "arancel" 17 Dec 2025); RAG word-of-the-year vote closes Wed 16 Dec 23:59, six finalists (andrómena, bocarribeira, canteirán/canteirá, eclipse, pasmar, teito); investidura (Feijóo/PP won 29 Nov — 132 + 2 UPN, Vox 52, together 186 > 176; Cortes constitute 23 Dec; investidura mid-January/after Reyes; PSOE gestora presided by Francina Armengol; first vote absolute majority 176/350; second vote 48 h later simple majority; 2 months → new elections; escrutinio general 4–7 Dec; pensions +3.5%, definitive figure 15 Dec); RAE (first vote Thu 3 Dec, no absolute majority; second vote Thu 10 Dec, Fernández-Ordóñez vs Cebrián); tourism (89.9M ≈ "roza los 90 millones", +4.9%, spending 127,524M €, +7.5%, INE Frontur/Egatur, published 2 Dec 2026); DANA Valencia (Sun 6 Dec, >100 l/m² at province points — Gandía 110, Benimaclet 107, Tavernes 101; Valencia city 81.2 l/m²; Maratón Valencia ran in rain that Sunday); OCU cesta +8.6% (17 fresh foods, highest since 2018), inflation Nov 4.1%, pensions +3.5% in 2027, retirement 67 from 1 Jan 2027, Randstad 588,365 contracts +9.1%; paro Nov 2026 down 4,234 to 2,418,399 (SEPE, 2 Dec 2026); Champions J6 (Tue 8–Wed 9 Dec: Villarreal–Sabah 18:45, Barça–City 21:00, Betis–Como 18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00; J7 19–20 Jan 2027) and J5 table (Real Madrid 15 pts, only team with 5 wins, 1st; Barça 4th, 12 pts); LaLiga J16 (Fri 11–Mon 14 Dec, closes Mon 14 21:00 Espanyol–Celta) and J17 (Sat 19: Sevilla–Racing 14:00, Valencia–Espanyol 16:15, Osasuna–Villarreal 18:30, Barça–Real Sociedad 21:00; Sun 20: Rayo–Málaga 14:00, Celta–Atlético 16:15, Alavés–Elche 18:30, Deportivo–Real Madrid 21:00 Riazor; Mon 21: Athletic–Betis 21:00); Copa dieciseisavos 15–17 Dec, all ties and times as printed (RFEF); Christmas markets (Plaza Mayor 104 casetas, 27 Nov–31 Dec; Fira de Santa Llúcia since 1786, 240th edition, 27 Nov–23 Dec; Feria del Belén Sevilla 7 Nov–22 Dec; Madrid lights 21 Nov–6 Jan; Vigo from 14 Nov; Santo Tomás Bilbao Mon 21 Dec, 77th edition); "La bola negra" 10 Feroz nominations, 5 Forqué, Spain's Oscar candidate for Best International Feature. All confirmed.

TO-FILL: 19 occurrences, verified verbatim and unfilled (`2026-w51-es-ru.text.md` lines 171, 379, 381, 463, 469, 475, 479, 521, 711, 713, 715×5, 717×3, 737). Result box = 10 places (711 header + 713 + 715×5 + 717×3).

D2 eaten-space scan: PDF text layer shows 0 cross-script letter adjacencies; one digit/Cyrillic hit "18песен" (key 79 note, "18 песен объявят…"). Char-level gap scan (`$S/d2-scan.log`): many SVG runs end with a trailing space and the next run sits 0.6–1.5 pt after the last glyph (space advance ≈ 3.3 px ≈ 2.5 pt; standalone " " runs preserve the space) — the known CairoSVG trailing-space behaviour, present in the same construction in the core. Visual check on rendered card crops (viewed 2026-12-08): `$S/d2-key79.png` shows "79. Verdadero – 18 песен объявят…" with a readable space; `$S/d2-key1.png` shows "1. 22 – El Gordo разыгрывается…" with clear spaces; `$S/d2-key4.png` shows "4. 20 – Один билет стоит 20 евро" with clear spaces. The pdftotext "18песен" is an extraction artifact, not a visual gluing. No D2 defect. Source text was not changed for D2.

## 6. Issues

### F1 — Internal production language in the shipped reader-facing `.text.md`

`2026-w51-es-ru.text.md` line 3: "Edition `2026-w51-es-ru` — Spanish text with Russian explanations. Exported from the production source manuscript (build-dir sources)…"; line 5: "Target: Spanish. Reader language: Russian (ru). Levels A2–B2. 150 exercises."; line 7: "Source manuscript export: … exported from the build source files (content12.py, content34.py, content56.py, content7.py, content8.py). Answers appended from the exercise registry."; line 1083: "## Answers (Page 8, from the exercise registry)". Headings "## Page P1"–"## Page P8" (lines 9, 193, 339, 451, 585, 691, 825, 963) vs the core's Spanish page names ("## Portada", "## Vida", "## Cultura", "## Deporte", "## Juventud", "## A fondo", "## Lengua", "## Ejercicios y respuestas") and W50 es-ru's shipped format ("# 2026-w50-es-ru", "## Portada", …). `insert.py` copies the `.text.md` verbatim into `issues/` and pins bytes+SHA, so this ships to readers as the site body. The same header pattern is in es-it (shared `export_text_fanout.py`), so it is systemic, but it is present in this edition's artifact and violates the 2026-10-28 no-internal-labels rule (no week/language codes, no production-process sentences, no "cover"/SOP/proofread mentions on public pages). The core's own H1 "# 2026-w51-es-es" also contains a slug, so the slug alone is not the violation — the production-process sentences are.

Evidence: `2026-w51-es-ru.text.md:3`, `:5`, `:7`, `:1083`; headings `:9`, `:193`, `:339`, `:451`, `:585`, `:691`, `:825`, `:963`.

### F2 — `three_way_check.py` check (c) is vacuous (checker defect; substance passes on corrected re-run)

The script tests `e["type"] == "Completare frasi"`, but the es-ru registry types are Russian ("Дополнить предложения", 47 items), so check (c) matched 0 items while printing "150 checked, missing=[]". Corrected re-run (2026-12-08, `$S/three_way2.log`): 47 Дополнить предложения items, 32 with alpha first word, 0 missing; all types first-word 0 missing. The note-strip fix itself is verified correct: 35 registry notes contain " — " (counted), the old `rsplit(" — ", 1)` mis-parsed them, the fix strips the known registry note from the end (exact; fallback reported), and three_way (b) gives 150/150. The check as shipped cannot be trusted for (c); it must be fixed to test the Russian type string.

Evidence: `three_way_check.py` (builder scratch `scratch-fanout-es-ru-dec08/three_way_check.py`), check (c) `"150 checked, missing=[]"` output in `$S/gates3.log` with 0 items actually matched.

### F3 — KIT §3 freeze-diff "added Latin strings 136" is stale (record defect; substance adjudicated clean)

The builder's `freeze-diff.log`/`freeze-diff.json` are build-3 (differences are exactly on the four fix4 pages p1/p4/p5/p7). My build-4 run (`$S/freeze-diff-r2.json`): **137** total; the extra is p7 `'350. (Página 6)'`, a re-split after the quote-7 shortening. Word-level adjudication on build-4 SVGs (core words 1157, edition 1153): only 4 words lost — `AI`, `LUCERNA`, `SPANISH`, `WEEKLY` (English furniture footer replaced by the Russian footer; `AI` is a citation inside a Chinese note, now `ИИ`). No Spanish target word lost. (KIT's claim that `RESPUESTAS` was removed-only is inaccurate in the safe direction — it still appears in "EJERCICIOS Y RESPUESTAS".)

Evidence: `$S/freeze-diff-r2.json` (137 added Latin strings) vs builder `freeze-diff.json` (136); KIT §3.

### F4 — P8 note 135 has a wrong grammatical analysis

`2026-w51-es-ru.text.md:1353`: "135. [B1] Составить предложения — El sábado es la gala de los Forqué. (Подлежащее + глагол + дополнение)". Registry note 135: 'Подлежащее + глагол + дополнение'; core note 135: '主语 + 动词 + 宾语' — core-inherited. Wrong because "es" is copular (no direct object / дополнение), and "El sábado" is a time adverbial, not the subject; "la gala" is the subject/predicative complement. The key sentence itself is correct. Verified on the rendered card: P8 answers, "135. El sábado es la gala de los Forqué. – Подлежащее + глагол + дополнение" (crop `$S/d2-note135.png` viewed 2026-12-08; full P8 card viewed).

Evidence: `2026-w51-es-ru.text.md:1353`; `cards/p8-ejercicios.png` (answers section, PÁGINA 7 column, note 135).

### F5 — P8 note 45, same defect class as F4

`2026-w51-es-ru.text.md:1173`: "45. [B1] Составить предложения — Granada será Capital Europea de la Cultura en 2031. (Подлежащее + глагол + дополнение + время)". Registry note 45: 'Подлежащее + глагол + дополнение + время'; core note 45: '主语 + 动词 + 宾语 + 时间'. "será" is copular; "Capital Europea de la Cultura" is the predicative (именная часть сказуемого), not a direct object. Only two notes in the registry contain "дополнение": 45 and 135. Notes 43/44 ("Подлежащее + глагол + время") are correct (passive-reflexive / intransitive + time). Notes 133/134/136 use the correct "time first" phrasing. Verified on the rendered card: P8 answers, "45. Granada será Capital Europea de la Cultura en 2031. – Подлежащее + глагол + дополнение + время" (full P8 card viewed 2026-12-08).

Evidence: `2026-w51-es-ru.text.md:1173`; `cards/p8-ejercicios.png` (answers section, PÁGINA 3 column, note 45).

## 7. Adjudicated non-issues (checked, not flagged)

- Getafe–Levante listed among Sunday J17 fixtures: official LaLiga status is "pending programming", but several published calendars list it Sun 20 Dec; ambiguous, not a false statement.
- La Navideña "hasta el 7 de enero" (P2) vs one guide's "21 Nov–6 Jan": closing-day vs last-day phrasing; ambiguous, not flagged.
- Copa band (P4) lists 8 of 16 ties and the article names 4 more; the band is a selection of the big ties and does not claim exhaustiveness. Andorra–Tenerife (Thu 17, 19:00) is not mentioned anywhere on the page — an omission in a selective listing, not a false statement.
- P3 main-flow end y=1581 vs bottom 1560: visually clean (§4, P3).
- boxtitle 2 OBSERVE items (§2): inherited in class from core, both titles fit on one line on the cards.
- D2 "18песен": extraction artifact only (§5).
- F2/F3 substance: verified clean on corrected re-runs; only the checker/record is defective.

## 8. What was NOT done

- No edition files were modified; no fixes applied. No git commands, no commit, no push, no `lint --write`, no Discord. `run.py` ran only on a scratch copy with OUT repointed to scratch; SVGs re-verified byte-identical afterwards. No render was needed (all gates run on existing outputs); the render lock was never claimed.

**Verdict: NOT FINAL — 5 issues.**
