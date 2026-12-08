# Independent Proofread — Round 3 — 2026-w51-es-ru, build 5

- **Edition:** 2026-w51-es-ru (Spanish target, Russian reader-native)
- **Build under review:** 5 (build 4 verdict: NOT FINAL — 5 issues, F1–F5)
- **Proofreader:** independent (did not build this edition). Builder self-proofread (`proofread-round2-fix5-self.md`, claims FINAL) was read but taken on trust for nothing; every claim below was re-measured by me.
- **Date:** 2026-12-08
- **Read first:** `proofread-round2-independent.md`, `proofread-round2-fix5-self.md`, `FIX-LOG.md` Pass 6, `WEEKLY-KIT.md` (build 5).
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ru-r3-dec08` (cited as `$S` below). No edition file was modified; `run.py` ran only on a scratch copy; no render lock claimed; no git/commit/push/lint/Discord.
- **Core reference:** `/home/hatch/workspace/weekly-git/production/2026-w51/core-es`

## 1. Build-5 claims — what was supposed to be fixed

Build 5 claims to fix F2–F5 only. F1 was adjudicated systemic by the coordinator (see §9) and correctly left untouched.

| Issue | Claim | My finding |
|---|---|---|
| F2 | `three_way_check.py` check (c) fixed: now tests Russian type "Дополнить предложения", prints real counts | **Verified fixed, non-vacuous** — §4 |
| F3 | KIT §3 freeze-diff total corrected 136 → 137 | **Verified** — §5 |
| F4 | P8 note 135 grammar analysis corrected | **Verified correct** — §2 |
| F5 | P8 note 45 grammar analysis corrected | **Verified correct** — §2 |

## 2. F4/F5 — the two corrected notes, verified

Exact strings as they appear in the shipped text and on the rendered P8 card:

- `2026-w51-es-ru.text.md:1173` — `45. [B1] Составить предложения — Granada será Capital Europea de la Cultura en 2031. (Подлежащее + глагол-связка + именная часть + время)`
- `2026-w51-es-ru.text.md:1353` — `135. [B1] Составить предложения — El sábado es la gala de los Forqué. (Время + глагол-связка + подлежащее)`

Same strings in `content34.py:106` and `content8.py:65`, and in the fanout registry (`scratch-fanout-es-ru-dec08/registry.json`, notes 45/135). Both entries still occupy 2 lines on the rendered P8 card (crops `$S/r3-note45.png`, `$S/r3-note135.png`, viewed); no overlap with neighbours. Neighbour notes intact: 44 "Подлежащее + глагол + время", 133 "Время — в начале", 134 "Сначала время", 136 "Вопросительное слово — в начале".

Grammar judgment (mine, not the builder's): "será"/"es" are copulas — there is no direct object, so the old "дополнение" was wrong. "Capital Europea de la Cultura" is the predicative (именная часть сказуемого); "El sábado" is a time adverbial; "la gala" is the subject. Both corrected notes are grammatically right.

Sweeps for the same error class:

- "дополнение" sweep: **0 hits** in `registry.json`, `translations.py`, `map.json`, `text.md`, the p8 SVG, and `content12/34/56/7/8.py`. The only hits in the edition dir are in `FIX-LOG.md` / `WEEKLY-KIT.md` / proofread docs quoting the old strings as history — not reader-facing content.
- Copular-error sweep across ALL notes: only 4 notes contain "глагол" — 43, 44 (correct: "se anuncian" passive-reflexive and "llega" intransitive, both subject+verb+time), 45, 135 (corrected). No other note carries the error.
- Note 14 (`text.md:1111`): `14. [A2] Дополнить предложения — 7 («Навиденья» на Пласа-Майор — до 7 января)` — names no square, still clean.

## 3. SHA / size verification — all MATCH KIT §9 (log `$S/sha-r3.txt`)

| File | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ru.pdf` (print) | 390,048 B | `a515b2e157fe038369af001cdbf4ef9c43c256bda52fe6c4ef47079b35e286f6` | match |
| `La-Lucerna-VOL8-es-ru-web.pdf` (web) | 429,527 B | `a68b3d0c4ffd67b120b12b73e35b336ea78fe3b81b6b684f84617a9002c586b5` | match |
| `2026-w51-es-ru.text.md` | 62,002 B | `05097040308da4197d4b639f605f9de10957ad0a128722ad65f02bb9debeefa9` | match |
| `ABSTRACT.txt` | 445 B | `5d1eac786ab5df900e93875c4ef6cc19f662159cfc352a08984e19b8399c93d5` | match (unchanged build 4→5) |

All 8 SVGs match KIT §9 (p1 `4bd19dc3…`, p2 `c762b1da…`, p3 `69ade7ef…`, p4 `31f78e16…`, p5 `fc70e403…`, p6 `cdeafc0b…`, p7 `3e57fe2e…`, p8 `c55108e2e0a3ddd640a08cf79b09ea71042a7b30e047f7cab5470a6ddd8145db`). **Only the p8 SVG changed vs build 4** (build-4 p8 was `39616964…`); p1–p7 are byte-identical to build 4. Build-4 SHAs on record for contrast: print 521,142 B `42f06c9d…`, web 429,516 B `d37c7bf4…`, text 61,981 B `c3d87008…`.

## 4. Gates re-run independently — all pass

Tools run (all from `~/workspace/weekly-git/tools/`, venv python): `run.py`, `freeze.py` (baseline + diff), `p8.py` (extract + compare), `occlusion_audit.py`, `boxtitle_check.py`, `spill_sweep.py`, `style_check.py`, `pdf_edge_scan.py`, plus the fixed three-way checker and my own word-level freeze adjudication, D2 eaten-space scan, and P8 baseline measurement. **There is NO edition-local `checks.py` for es-ru, and none in `tools/` or builder scratch — no checks.py PASS is claimed; the coverage above is what was done instead.**

- **`run.py`** on scratch copy `$S/runcopy` (log `$S/run-r3.log`): TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE, levels A2 48 / B1 74 / B2 28, MODELO 99 words. Flow ends: P1-quiz 2491/2560, P2-ex 2492/2580, P3-ex 2495/2580, P4-ex 2219/2580, P5-ex 2406/2580, P6-ex 2458/2580, P7 col3 1963.89 (= core), P8-ex 1054/1252, P8-keys 2550/2560. Re-run reproduces the shipped SVGs byte-identical (`$S/runcopy.sha256` == `$S/shipped.sha256`).
- **Fixed three-way checker (F2 — the vacuity proof):** I copied `three_way_check-fixed.py` from builder scratch to `$S/three_way_check-r3.py`, verified it byte-identical to the fanout-scratch copy (the builder had also overwritten `scratch-fanout-es-ru-dec08/three_way_check.py` with the fixed version), read the code — check (c) now tests `e["type"] == "Дополнить предложения"` and prints actual counts — and **re-ran it myself**. Results: (a) registry vs core 147/150, diff only [137, 138, 150] (137/138 Russian Перевести keys, 150 Сочинение explanation-layer label — legitimate); (b) printed keys from P8 SVG 150/150, registry vs printed 150/150, Q150 prints "✓ См. образец в разделе H на этой странице (99 слов)"; (c) **Дополнить предложения 47 items, 32 alpha first word, 0 missing; all types 133 alpha first words, 0 missing. Non-vacuous: 47 real items matched.** The note-strip fix (35 notes contain " — ") is untouched and confirmed by (b) 150/150.
- **`freeze.py baseline`** (log `$S/gates-r3a.log`): 8/8 SVGs byte-identical, core integrity confirmed.
- **`freeze.py diff`** (log `$S/freeze-diff-r3.log`, JSON `$S/freeze-diff-r3.json`): **TOTAL added Latin strings 137** (per page 10/10/5/7/11/1/25/68), added CJK 13, all U+3000; p8 strings +1003 vs build-4 +997 (extra 6 = re-split runs of the two corrected notes). My JSON is byte-identical in content to the builder's `freeze-diff5.json`. (Note: my first invocation inside a piped brace group failed with `FileNotFoundError: '/svg'` because `$ED` was empty in that subshell — my invocation quirk, not a product issue; the standalone re-run with literal paths succeeded.)
- **Word-level freeze adjudication** (my own script): core 5823 words / 1157 unique; edition 5791 / 1153. Removed-only words: exactly `LUCERNA` (8), `SPANISH` (8), `WEEKLY` (8) — English footer furniture — plus `AI` (1, citation inside a Chinese note, now `ИИ`). **No Spanish target word lost.** The 137th added Latin string confirmed: p7 `'350. (Página 6)'` present in the edition p7 SVG.
- **`p8.py extract`** edition and core: 150/150 each. **`p8.py compare`: CLEAN**, missing=[], extra=0, keydiff=[137, 138] (legitimate Russian Перевести keys). (Note: my first compare invocation returned rc=2 because I omitted `--total 150` — the same CLI mistake the builder made; re-run with `--total 150` gives rc=0, CLEAN; JSON `$S/p8-compare-r3.json`.)
- **`occlusion_audit.py`:** selftest OK (all 6 planted classes fired, clean controls silent); edition 0 flags, core 0 flags, NEW vs core 0 (JSON `$S/occlusion-r3.json`).
- **`boxtitle_check.py`:** 39 titles, 578 body lines, 0 DEFECT, 2 OBSERVE — inherited in class from core: P2 `Рождественские` +175.0 px vs core +112.0; P5 `Цифры` +58.7 px vs core +17.7; both fit on one line on the rendered cards.
- **`spill_sweep.py`:** 30 boxes, 136 candidates, 0 SPILL, 136 OBSERVE.
- **`style_check.py`** (log `$S/gates-r3c.log`): rc=0; 8 pages; P8 min font 10.12 pt; badges 138 total (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 0; paper #fbfaf6 present.
- **`pdf_edge_scan.py`** (200 dpi): 8 pages, 0 TOUCH, 0 NEAR; min distances top ~54–57.6 pt, bottom 53.6 pt, left ~65.9 pt, right ~64–66 pt.
- **PDF text identity:** plain `pdftotext` 57,576 B and `-layout` 120,570 B — all four byte-identical (print vs web vs fat vs slim; fat PDFs are the builder's `print-fat5.pdf` / `web-fat5.pdf` in fix scratch). Slimming preserved the text layer.
- **P7 full-width parens:** the print PDF embeds NotoSerifCJKsc-Regular (and 3 other CJK subsets post font_dedup); the text layer contains `（ejemplo, escrito por la redacción）`; the rendered P7 card crop `$S/r3-p7-parens.png` was viewed — parens render correctly. This corrects the build-4 KIT claim that the print PDF "embeds only Latin glyphs" (build 4 never ran font_dedup).

## 5. F3 — freeze total 137, verified

Freeze-diff total measured by my own re-run: **137** (per-page 10/10/5/7/11/1/25/68), matching the corrected KIT §3. The extra string vs build 4's 136 is p7 `'350. (Página 6)'`, confirmed present in the edition p7 SVG. KIT §5.8 records the F1 adjudication.

## 6. P8 last baseline — MEASURED from PDF span origins (never a flow cursor)

My own scripts (`$S/measure_p8_r3b.py`, log `$S/measure-p8-r3b.log`; the first script had a footer-filter bug — it reported 1968.0 pt by including footer spans; the corrected script excludes spans at/above the footer hline):

- Last content baseline **1904.8 pt = SVG y 2539.7** ("73. favorito — favorito = фаворит").
- Footer hline at 1947.0 pt = SVG 2596. **Clearance 56.3 px.**
- SVG-side max text y below 2590 also 2539.7. Identical to the builder's claim.

## 7. D2 eaten-space junction scan — NO defect

Full 8-page extraction scan (log `$S/d2-r3.log`): only 4 glued pairs, all on P8 — key 79 "18песен" (gap 0.67 pt), keys 113/121 "Gordoразыгрывается" (gap 1.29 pt each), key 146 "20евро" (gap 1.45 pt). Keys 120 ("возвращаются 25") and 122 ("Ярмарка Санта") have real space glyphs in rawdict (2.39 pt / 1.95 pt) — pdftotext strips leading spaces of spans. Visual crops viewed: `$S/r3-d2-113-121.png`, `$S/r3-line146.png`, `$S/r3-line79.png`, `$S/r3-line120.png`, `$S/r3-line122.png` — all show readable spaces. Same known CairoSVG trailing-space construction as the core (round 2 adjudicated identically for key 79). Not a defect.

## 8. Cards viewed in full (build-5 cards rendered 10:43–10:44 UTC, after SVGs 10:42–10:43)

All 8 cards (`cards/p1-portada.png` … `cards/p8-ejercicios.png`) viewed in full. No overflow, overlap, truncation, or footer intrusion on any page. Footer "Страница N из 8" present on all pages.

- **P1:** title "EL SORTEO EN CIFRAS　Цифры" fits; BREVES box ends inside page; QUIZ RELÁMPAGO all 4 items visible; banner "ДО РОЗЫГРЫША 8 ДНЕЙ" correct (14→22 Dec = 8 days).
- **P2:** LOS DÍAS box complete; exercises 11–28 present.
- **P3:** main flow ends mid-page; exercises 29–46 present; ¿Y TÚ? box clean; TO-FILL boxes verbatim.
- **P4:** fixture band complete (8 ties); ¿Y TÚ? 4 lines, clear of band; exercises 47–64 present.
- **P5:** "BENIDORM FEST, EN CIFRAS　Цифры" box clean; exercises 65–82 present.
- **P6:** charts render (176 vs 174 bars; timeline 1/4/24/47–52 days); result box TO-FILL verbatim; exercises 83–100 present.
- **P7:** clinic notes 1 line each; quotes fit 108 px slots; col3 ends 1963.89; FRASES DE LA SEMANA + LA PRÓXIMA SEMANA clean; full-width parens render (see §4).
- **P8:** exercises 113–150 + model essay (99 words) + all 150 answers, one line each (notes 45/135 two lines); answers end above footer (see §6). P8 bottom crop `$S/r3-p8-bottom.png` and last-lines crop `$S/r3-p8-lastlines.png` made.

False alarm resolved: at full-page scale I misread P8 answer 130 as "A"; the registry key is B, `text.md:1343` is B, the core key is B — "130. B — Diego слушает «Бенидорм Фест» в четверг" is correct. No issue.

## 9. Full text.md read (1384 lines)

Read end to end in 4 chunks. Answers section vs registry: **150/150, zero mismatches** (level/type/key/note all match) — script log `$S/keys-verify-r3.log`. MODELO counted 99 words by script.

- Match-letter keys verified against MATCH blocks: Q25–28 c/a/d/b; Q34–37 d/c/a/b; Q52–55 b/d/a/c; Q141–144 c/a/b/d — all correct.
- Arithmetic re-checked: 29 Nov→23 Dec = 24 days; 29 Nov→15–20 Jan = 47–52 days; 14→22 Dec = 8 days; 176+174=350; 5 wins × 3 = 15 pts; escrutinio 4–7 Dec = 4 days.
- Weekdays re-checked with `date -d` (Europe/Madrid): Thu 3 Dec, Sun 6 Dec, Thu 10 Dec, Fri 11 Dec, Mon 14 Dec, Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec, Mon 21 Dec, Tue 22 Dec, Wed 23 Dec, Fri 25 Dec, Sat 26 Dec, Thu 31 Dec, Tue 26 Jan 2027, Thu 28 Jan 2027, Sat 30 Jan 2027, Sat 6 Feb 2027, Thu 26 Nov, Sun 29 Nov, Wed 18 Nov, Tue 3 Nov, Sun 25 Oct, Tue 1 Dec, Wed 17 Dec 2025, Sat 14 Nov, Wed 14 Oct 2026 — all match the edition.
- TO-FILL: 19 occurrences, verbatim, same lines as round 2 (171, 379, 381, 463, 469, 475, 479, 521, 711, 713, 715×5, 717×3, 737). Result box = 10 places.
- CJK chars in text.md: 0; ASCII double quotes: 0; "cover"/"SOP"/"proofread" hits: 0.

## 10. F1 — observation only (coordinator-adjudicated, NOT a defect)

The `.text.md` export header (week slug, "production source manuscript", build source file names, "## Page P1" headings) is present and unchanged: `text.md:3` production-process sentence, `:5`, `:7`, `:1083` "## Answers (Page 8, from the exercise registry)", headings "## Page P1"–"## Page P8" (lines 9, 193, 339, 451, 585, 691, 825, 963). Per coordinator adjudication it is the shared `export_text_fanout.py` template, byte-identical in every sibling and already in all 53 published W51 editions — a systemic template observation, not a defect for this single edition. The builder correctly did not fix it. It does not block this verdict.

## 11. Fresh fact checks against 2026-12-08 web sources (my own searches, not the builder's or core's citations)

- **El Gordo:** Tue 22 Dec 9:00, Teatro Real; 2,870M prizes (+98M vs 2025; 2,772M in 2025); 400k/125k/50k per décimo; 20€; 205 series; 100,000 numbers; 1,807 prize balls; all balls new; "Corazonada" organ-donor/transplant campaign. ✓
- **Granada 2031:** Thu 3 Dec, Tanja Mlaker, Museo Arqueológico Nacional, beat Cáceres/Las Palmas/Oviedo, 9 starting cities, shared with Victoria (Gozo), motto "Una llave para Europa". ✓
- **Goya:** Tue 15 Dec 11:00, Irene Escolar & Ricardo Gómez, YouTube, 232 films, gala Sat 6 Feb 2027 Navarra Arena Pamplona, 41st edition. ✓
- **Forqué:** Sat 19 Dec, IFEMA, 32nd edition, Gorka Otxoa & Rocío Muñoz, "La bola negra" 5 nominations, 4 fiction films + 4 series as listed, César Benítez Medalla de Oro; "La bola negra" 10 Feroz nominations, Spain's Oscar candidate. ✓
- **Benidorm Fest:** 18 artists presented 14 Oct, 896 songs, songs 17 Dec, semis Tue 26 / Thu 28 Jan, final Sat 30 Jan 2027, Palau d'Esports L'Illa; artist names incl. Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi ex-Dvicio, Pipiolas. ✓
- **Stranger Things:** vol 2 Fri 25 Dec, eps "Shock Jock"/"Escape from Camazotz"/"The Bridge"; vol 1 26 Nov, 4 eps; finale Thu 31 Dec "The Rightside Up", also in US cinemas. (Episode durations differ across sources; the edition states none — no conflict.) ✓
- **Words of the Year:** Oxford "slopaganda" 1 Dec, +1,300%; Cambridge "human" 18 Nov; Collins "mogging" 3 Nov; Dictionary.com "maxxing" 25 Oct; Fundéu 2025 "arancel" 17 Dec 2025. ✓
- **RAG Palabra do Ano 2026:** six finalists andrómena, bocarribeira, canteirán/canteirá, eclipse, pasmar, teito; vote closes Wed 16 Dec 23:59 via Portal das Palabras. ✓
- **Investidura:** Feijóo/PP won 29 Nov — 132 + 2 UPN, Vox 52, together 186 > 176; Cortes constitute 23 Dec; investidura mid-January/after Reyes (the edition's "15–20 Jan" per the Senate president is consistent); PSOE gestora presided by Francina Armengol; first vote absolute majority 176/350; second vote 48 h later simple majority; 2 months → new elections; escrutinio general 4–7 Dec. ✓
- **RAE:** first vote Thu 3 Dec, no absolute majority; second vote Thu 10 Dec, Fernández-Ordóñez vs Cebrián. ✓
- **Tourism:** 89.9M ≈ "roza los 90 millones", +4.9%, spending 127,524M €, +7.5%, INE Frontur/Egatur, published 2 Dec 2026. ✓
- **DANA Valencia:** Sun 6 Dec, >100 l/m² at province points — Gandía 110, Benimaclet 107, Tavernes 101; Valencia city 81.2 l/m²; Maratón Valencia ran in rain that Sunday. ✓
- **Economy:** OCU cesta +8.6% (17 fresh foods, highest since 2018), inflation Nov 4.1%; pensions +3.5% provisional in 2027 with the definitive figure due Tue 15 Dec (the edition says exactly this and leaves a TO-FILL for it); retirement age 67 from 1 Jan 2027 (38y6m caveat for 65); Randstad 588,365 Christmas contracts, +9.1% vs 539,210 in 2025; paro registrado 2,418,399 in Nov 2026, consistent with "bajó en 4.234… hasta 2,4 millones" (the −4,234 delta itself was not separately re-confirmed, only the published total). ✓
- **Champions J5 table:** Real Madrid 15 pts, only team with 5 wins, 1st; Barça 4th, 12 pts; PSG 2nd 13 pts. ✓
- **Champions J6 (Tue 8–Wed 9 Dec):** Villarreal–Sabah Tue 18:45, Barça–City Tue 21:00, Betis–Como Wed 18:45, Arsenal–Real Madrid Wed 21:00, PSV–Atlético Wed 21:00. ✓ **J7: Tue 19–Wed 20 Jan 2027** (Real Madrid–LASK Tue 19 Jan; final J8 Wed 27 Jan). ✓
- **LaLiga J16 (Fri 11–Mon 14 Dec):** Elche–Sevilla Fri 21:00; Levante–Alavés Sat 14:00, Villarreal–Rayo 16:15, Málaga–Barça 18:30, Betis–Racing 21:00; Atlético–Valencia Sun 14:00, Depor–Athletic 16:15, Real Sociedad–Getafe 18:30, Real Madrid–Osasuna 21:00; Espanyol–Celta Mon 14 Dec 21:00. ✓
- **LaLiga J17 (Sat 19–Mon 21 Dec):** Sevilla–Racing Sat 14:00, Valencia–Espanyol 16:15, Osasuna–Villarreal 18:30, Barça–Real Sociedad 21:00; Rayo–Málaga Sun 14:00, Celta–Atlético 16:15, Alavés–Elche 18:30, Depor–Real Madrid 21:00; Athletic–Betis Mon 21 Dec 21:00. ✓
- **Copa dieciseisavos (15–17 Dec, single leg, at the modest side's ground):** Zaragoza–Barça Tue 15 21:00, Reus–Real Sociedad Wed 16 19:00, Arosa–Atlético Wed 16 21:00, Real Ávila–Real Madrid Thu 17 21:00; also Zamora–Betis and Cartagena–Sevilla Tue 15, Sant Andreu–Valencia Wed 16, Granada–Athletic Thu 17 — all as printed (RFEF schedule). ✓
- **Christmas markets:** Plaza Mayor 104 casetas, 27 Nov–31 Dec; Fira de Santa Llúcia since 1786, 240th edition, 27 Nov–23 Dec; Feria del Belén Sevilla 7 Nov–22 Dec; Madrid lights 21 Nov–6 Jan; Vigo lights from 14 Nov; Santo Tomás Bilbao Mon 21 Dec, 77th edition. ✓
- **Dune: Parte tres:** in Spanish cinemas Fri 18 Dec 2026 (international from 16 Dec, North America 18 Dec) — the model essay's "El viernes 18 voy al cine" is right. ✓

## 12. Adjudicated non-issues carried forward (checked, not flagged)

- Getafe–Levante listed among Sunday J17 fixtures: official LaLiga status "pending programming", but several published calendars list it Sun 20 Dec (one lists 18:30 CET); ambiguous, not false.
- La Navideña "hasta el 7 de enero" (P2) vs one guide's "21 Nov–6 Jan": closing-day vs last-day phrasing; ambiguous.
- Copa band lists 8 of 16 ties; selective listing, does not claim exhaustiveness.
- P3 main-flow end y=1581 vs bottom 1560: visually clean.
- boxtitle 2 OBSERVE: inherited in class from core, both titles fit on one line.
- D2 gluings: extraction artifacts only (§7).
- F2/F3 substance verified clean; only the checker/record were defective, both fixed.

## 13. Summary

Build 5 fixes exactly what it claims: the two copular grammar notes are now correct (exact strings verified in text, sources, registry, and on the rendered card); the three-way checker is fixed and proven non-vacuous by my own re-run (47 real items matched); the KIT freeze total is now the true 137. All four SHAs/sizes and all 8 SVG hashes match KIT §9; only the p8 SVG changed vs build 4. Every gate re-run from scratch passes; the P8 last baseline is unchanged at 1904.8 pt = SVG 2539.7 with 56.3 px clearance; all 8 cards were viewed in full with no defect; the full text was read end to end with 150/150 keys, arithmetic and weekdays all verified; and every article fact cluster was fresh-checked against 2026-12-08 web sources with no error found. The F1 export header remains as the adjudicated systemic observation. No blocking issue remains.

**Verdict: FINAL — 0 issues.**
