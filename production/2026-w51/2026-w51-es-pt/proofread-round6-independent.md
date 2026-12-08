# Independent proofread — round 6 — 2026-w51-es-pt (build 11)

- Edition: **2026-w51-es-pt** (Spanish target text, Portuguese explanations), build 11.
- Proofreader: independent round 6, from scratch. The builder's claims were not taken on trust; every gate below was re-run by me.
- Date: 2026-12-08.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-pt`
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-pt-r6-dec08`
- SOP: production SOP §8. Python only `tools/venv/bin/python`. No git touched; no commit/push/lint/Discord; no other edition/week/core touched; edition files not modified (hashes re-verified unchanged at the end of this round, §1).
- Cards viewed: all 8 (`cards/p1-portada.png` … `cards/p8-ejercicios.png`) in full. No overflow, overlap, truncation, or footer intrusion seen on any page.
- Scope: build 11 fixes the two round-5 leftovers on top of the build-10 Stranger Things reframe; this round re-verifies those two fixes item by item in source + text.md + registry + SVGs + rendered cards + BOTH PDF text layers, re-runs every gate from scratch, reads the full text end to end, and fresh-checks the facts against my own 2026-12-08 web searches (not the builder's or core's citations).

## 1. Verified hashes (all match the build-11 claims)

| Artifact | SHA-256 | Size |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-pt.pdf` | `7d557d3520c3a9c7082f8aa5767e232c5e4d878f5714940fc7c9ef4a37737d26` | 256,967 B, 8 pages, 1462.5×2025 pt |
| Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` | `b3ee4dd4ca2111013f6bf0d419539a182e9b26506507b51a32d6fe16912456be` | 276,203 B, 8 pages, 1462.5×2025 pt |
| Text export `2026-w51-es-pt.text.md` | `439d1a2dbdf71e7798c8afe01f9b7c4845ace9ad81ca6d246a7bc5e2d2331a9c` | 53,534 B, 1,383 lines |
| `ABSTRACT.txt` | `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f` | 294 B (unchanged) |

SVG sha256: p1 `3b845b1214f1c902`, p2 `d3ff71be986416a6`, p3 `812ca874910dcb16`, p4 `9e6c205ef33410ca`, p5 `f62d30ddd2663663`, p6 `51a5219d754f3a0e`, p7 `0bb604718f53d45a`, p8 `3521568d9057da98`. All 8 match KIT §9 (build 11). p1–p4, p6, p7 byte-identical to build 10; only p5 and p8 changed, as claimed. Edition hashes re-verified unchanged after every gate run (all of which ran against my scratch runcopy, never the edition dir).

## 2. The two round-5 fixes — VERIFIED FIXED

Both fixes confirmed in `content56.py`, in text.md, in the registry, in the SVGs, in both PDF text layers, and on the rendered cards. Every grep below was run twice; counts were stable on re-run (no flicker on my runs).

### Fix 1 — Q69 answer note: quarta-feira, not quinta-feira

- `content56.py:77`: `e.ex("B1", "Múltipla escolha", "C", "O capítulo final é na quarta-feira, 31 de dezembro, também nos cinemas dos EUA", …)` — key C unchanged.
- `text.md:1221`: `69. [B1] Múltipla escolha — C (O capítulo final é na quarta-feira, 31 de dezembro, também nos cinemas dos EUA)`.
- Registry entry Q69 note (dumped by me, `registry.json`): `O capítulo final é na quarta-feira, 31 de dezembro, também nos cinemas dos EUA`. Registry diff vs build 10 is exactly this one entry (§4).
- `svg/p8-ejercicios.svg`: `69. C — O capítulo final é na quarta-feira, 31 de dezembro, também` + continuation `nos cinemas dos EUA`.
- Print PDF text layer (`print-r6.txt:2548`) and web PDF text layer: the quarta-feira note 1× each.
- Rendered P8 card: the Q69 note reads across two lines, `69. C — O capítulo final é na quarta-feira, 31 de dezembro, também / nos cinemas dos EUA`; Q68 note unchanged beside it.
- Forbidden string `"quinta-feira, 31 de dezembro"`: **0×** in `content56.py`, text.md, p8 SVG, print text, web text (each grep run twice).
- Date check: `date -d 2025-12-31` = Wednesday. "quarta-feira" is correct; the finale was Wednesday 31 December 2025.

### Fix 2 — Q78 stem: past progressive, not present

- `content56.py:101`: `e.ex("B1", "Completar frases", "esperando", "esperar → esperando", "Todos estaban ___ el capítulo final. (esperar)", …)` — key `"esperando"` and gloss `"esperar → esperando"` unchanged.
- `text.md:679`: `EXERCISE: Todos estaban ___ el capítulo final. (esperar)`; `text.md:1239`: `78. [B1] Completar frases — esperando (esperar → esperando)`.
- `svg/p5-juventud.svg`: `Todos estaban ___ el capítulo final. (esperar)` 1×.
- Print PDF text layer (`print-r6.txt:1379`) and web PDF text layer: the estavam stem 1× each.
- Rendered P5 card: Q78 `Todos estaban ___ el capítulo final. (esperar)` on one line in section C, neighbours Q75/Q76/Q77 unaffected.
- Forbidden string `"Todos están ___ el capítulo final"`: **0×** in `content56.py`, text.md, p5 SVG, print text, web text (each grep run twice). (Note for the record: my first grep for this used the misspelling `estavam`; the correct Spanish form `estaban`/`están` was used for all counted greps above.)

### Print text diff vs build 10: exactly 2 changed lines

`diff print-r5.txt print-r6.txt`: line 1379 `Todos están` → `Todos estaban`; line 2548 `quinta-feira` → `quarta-feira`. Nothing else. `pdftotext` print vs web: byte-identical, 50,550 bytes (raw); `-layout` output also byte-identical, 114,887 bytes.

## 3. The build-10 reframe still intact

All five reframe items confirmed in text.md, and the old strings occur 0× in text.md, all 8 SVGs, and both PDF text layers (`el viernes 25 de diciembre llega`, `jueves 31 de diciembre`, `¿qué pasará con Once`, `na sexta-feira, 25 de dezembro)`):

| # | Item | As printed (build 11) |
|---|---|---|
| 1 | Article para | "hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2 … El volumen 1 se había estrenado el 26 de noviembre … El capítulo final, el miércoles 31 de diciembre, también en cines en Estados Unidos. … ¿qué pasó con Once y con Vecna?" (text.md:603) |
| 2 | Fact box | "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año(«Stranger Things», volume 2, na quinta-feira, 25 de dezembro, há um ano)" (text.md:613) |
| 3 | shb | "el viernes 25 vuelve «Stranger Things», un año después." (text.md:623) |
| 4 | etvous + PT gloss | "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?" / "Vês «Stranger Things» outra vez no dia 25 ou esperas pelo final?" (text.md:631/:633) |
| 5 | Q68 stem + PT key gloss | "El volumen 2 de «Stranger Things» se estrenó el..." / "O volume 2 de «Stranger Things» estreou a 25 de dezembro", key B unchanged (text.md:649/:1219) |

Keys preserved as designed: Q68 B, Q69 C, Q76 "viendo", D Q81 "Verdadero", Q120 B "vuelve" — all verified in the registry, in the printed P8 answers, and in the print text layer (keycheck §4: KEY DIFFS 0).

Sweep of ALL Portuguese notes tied to Dec 25/31 weekdays (text.md): :607 "quinta-feira, 17 de dezembro" (Dec 17, 2026 = Thursday ✓); :613 "na quinta-feira, 25 de dezembro, há um ano" (Dec 25, 2025 = Thursday ✓); :1221 "quarta-feira, 31 de dezembro" (Dec 31, 2025 = Wednesday ✓); :1323 "«Stranger Things» regressa a 25 de dezembro" (no weekday claimed); :1359 "Na quinta-feira saem as canções" (Dec 17, Thursday ✓). No other Dec 25/31 weekday note exists. "viernes 25" (text.md:623) is the Dec 25, 2026 rewatch — Friday is correct there.

## 4. Gates re-run by me (in my scratch dir)

**No edition-local `checks.py` exists for this edition** (confirmed by `ls`/`find` in the edition dir and in `tools/` — no `checks.py` anywhere in either). There is therefore no "checks.py PASS" to report. The KIT does not cite one. The tools I actually ran, and what each returned:

- **`run.py`** in a scratch copy (`runcopy`, `assets/` copied in): rc=0, **TOTAL 150**; by page 10/18/18/18/18/18/12/38; by level A2 48 / B1 74 / B2 28; by type Completar frases 47, Múltipla escolha 52, Emparelhamento 16, Construir frases 7, Transformar frases 6, Verdadeiro ou falso 4, Completar o texto 13, Traduzir 4, Redação 1; MODELO 99 words (recounted independently by me from text.md: 99); **0 FLOW OVERFLOW / HEAD TOO WIDE**. P5-main ends y=1358 (bottom 1560), P5 col3 ends 1462.28, P5-ex ends 2406/2580; P7 col3 ends 1963.89 (= core); P8-keys flow cursor y=2562 (see §5 for the measured baseline). Scratch rebuild SVGs byte-identical to the edition SVGs (8/8).
- **`freeze.py baseline`** (core self-reproduction): rc=0, **8/8 SVGs byte-identical**; core integrity intact.
- **`freeze.py diff`** (core vs edition SVG): rc=0. Added CJK chars 6, all U+3000 full-width spaces (p2/p3/p4/p6/p7/p8 one each; p1/p5 zero). Added Latin strings **470** (p1 39, p2 49, p3 33, p4 37, p5 68, p6 17, p7 52, p8 175) — measured by me, matching the builder's 470; p5 rose 67 → 68, the +1 being the reflowed Q78 stem fragment. String-set diff vs the saved build-10 freeze JSON (`freeze-diff-r5.json`): exactly the two items — p5 added `Todos estaban ___ el capítulo final. (esperar)` (and the core's `Todos están…` stem now appears in removed_strings, since the edition no longer matches the core's present-tense stem); p8 added the `quarta-feira` Q69 note first line and removed the `quinta-feira` one. No Spanish target text lost. The `--strict-cjk` run exits 1 solely on those same 6 adjudicated U+3000 separators (not a gate).
- **`p8.py extract`**: noted set **150/150**. **`p8.py compare`** vs core P8: **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (adjudicated in §6).
- **`occlusion_audit.py`**: selftest OK (all 6 planted classes fired), **0 flags**.
- **`boxtitle_check.py`**: 31 titles, 288 body lines, **0 DEFECT, 1 OBSERVE, 0 marginal** — the OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right vs core +112 px); crop-verified in round 4, overhangs into the empty gutter, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- **`spill_sweep.py`**: 30 boxes, 78 candidates, **0 SPILL, 78 OBSERVE**.
- **`keycheck_es_pt.py`** (REG vs printed P8 keys + quotes census, run from my r6 copy repointed at my runcopy): REG total 150; printed answers 150; **KEY DIFFS 0**; quotes 8/8 (each golden sentence once in P1–P6 body and once on P7), 0 defective.
- **`three_way_check.py`** (r6 copy): (a) registry vs core 147/150, diff [137, 138, 150] — all by design; (b) registry vs printed PDF keys 150/150; (c) key-in-article (Completar frases first word) 32 checked, 0 missing.
- **`style_check.py`**: rc=0; 8 pages; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical to core and to build 10); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches 0; badge non-ASCII none. «Fills outside palette» 11 colours, all inherited items identical to the core's list (moth SVG colours + #cac8ba + #f4efe0/#efe8d2).
- **`pdf_edge_scan.py`**: 8 pages, **0 TOUCH, 0 NEAR**; P1 SVG byte-identical to build 10.
- **Registry diff vs build 10** (my `registry.json` vs r5's): exactly one entry differs — Q69 note, quinta-feira → quarta-feira. Q78's stem is not in the registry (key "esperando", gloss "esperar → esperando" unchanged), as the KIT states.

## 5. D2/D5 and P8 last baseline — measured by me

- **D5 (P1 BREVES rect 434) — correct, do NOT "fix" to 432.** Measured from `svg/p1-portada.svg`: rect x=1439.5, y=1874, height=434 → bottom 2308; quiz rule line at y=2312 → 4 px clear; last brief line `bajo la lluvia.` baseline y=2300.4, inside the box. The rendered P1 card visually confirms the last line sits inside the cream box with margin.
- **P8 last baseline — re-measured from the print PDF span origins** (never the flow cursor): lowest non-footer word is `72. semifinales — semifinal = semifinal (plural)`, PDF origin y=1916.52 pt → SVG baseline **y=2555.36**; lowest non-footer yMax → SVG y=2558.94 (descenders); footer words at SVG y=2628.51. Footer rule at 2596 → **40.64 px clear**. Exactly as the KIT states.
- D2 (P1 word gloss): P1 SVG byte-identical to build 10, so the D2 junctions are unchanged from the round-4 verification; occlusion LINEX 0 flags. Pass.

## 6. Full end-to-end read: 150 keys, arithmetic, weekdays, facts

Read text.md end to end (1,383 lines) and checked every answer against its stem and the article:

- **All 150 keys verified vs registry and vs the printed P8 answers** (keycheck §4: 0 diffs; answers numbered 1–150 sequential in text.md; 134 EXERCISE lines + 16 Emparelhamento exercises = 150). Spot-verified in the read: P1 Q1–Q10, P2 matching keys (belén=c, caseta=a, tió=d, alumbrado=b), P3 matching (nominación=d, gala=c, largometraje=a, cartelera=b), P4 matching (jornada=b, fase liga=d, eliminatoria=a, pleno=c) and comparatives (más importante / muchísimos / peor / mejor) and pretérito perfecto (ha sumado / ha ganado / ha empezado / ha enfrentado / ha terminado), P5 gerunds (escuchando / viendo / cantando / esperando) and V/F (Verdadero / Falso / Verdadero / Falso), P6 graph keys, P7 future forms (sorteará / compraré / escucharemos / tendré), P8 Q113–Q150 including Q120 B "vuelve", Q133–Q136 construcciones, Q137/138 Portuguese translation keys, Q141–144 matching (investidura=c, escaño=a, mayoría=b, gestora=d), Q145–149 all A, Q150 redação note.
- **Arithmetic**: 176 + 174 = 350 ✓; 29 Nov → 23 Dec = 24 days ✓; 29 Nov → 15–20 Jan = 47–52 days ✓; escrutinio 4–7 Dec = 4 days ✓; 2.870 − 98 = 2.772 (2025 total, consistent with "+98M vs 2025") ✓.
- **Weekday pairs** (`date -d`, Europe/Madrid): Dec 3 Thu, Dec 6 Sun, Dec 8 Tue, Dec 9 Wed, Dec 10 Thu, Dec 11 Fri, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 22 Tue, Dec 23 Wed, Dec 25 Fri (2026), Jan 26 2027 Tue, Jan 28 2027 Thu, Jan 30 2027 Sat, Feb 6 2027 Sat, Jan 1 2027 Fri, Nov 26 2025 Wed, Dec 17 2025 Wed. Every weekday claimed in the edition matches its date.
- **P7 golden-sentence fixes intact**: San Ildefonso sentence, Jornada 17 sentence, Benidorm Fest sentence all present verbatim on P7 and in the P1–P6 body (keycheck quotes 8/8, 0 defective). **P8 notes 14/45/135 intact**: Q14 "7 — A Navideña da Plaza de España abre até 7 de janeiro", Q45 "Granada será Capital Europea de la Cultura en 2031. — sujeito + verbo + predicativo + tempo", Q135 "El sábado es la gala de los Forqué. — tempo + verbo + sujeito".
- **"objeto" 0×** in text.md, all content*.py, all 8 SVGs, and both PDF text layers.
- **Facts fresh-checked against my own 2026-12-08 web searches** (searches run by me today, not the builder's citations):
  - Stranger Things S5: Vol 1 Nov 26, 2025 (4 eps); Vol 2 Dec 25, 2025, eps "Shock Jock", "Escape from Camazotz", "The Bridge"; finale "The Rightside Up" Dec 31, 2025, also in 350+ US/Canada cinemas. All match the reframe.
  - El Gordo 2026: Tue Dec 22, Teatro Real, 9:00; 2.870M € (+98M vs 2025); 205 series; 400,000/125,000/50,000 per décimo; 20 €; 100,000 numbers; new balls; campaign "Corazonada". All match.
  - Goya 2027: nominations Tue Dec 15, 11:00, Irene Escolar + Ricardo Gómez, YouTube; 232 films; gala Sat Feb 6, 2027, Navarra Arena, Pamplona; 41st edition. All match. ("La bola negra" 10 Feroz nominations and Spanish Oscar candidate, per press coverage.)
  - Forqué: 32nd edition, Sat Dec 19, IFEMA Madrid, Gorka Otxoa + Rocío Muñoz; nominees incl. "La bola negra" (5 nominations), "El ser querido", "Tres adioses", "Yo no moriré de amor"; series "Celeste T2", "El castillo", "Ravalear", "Se tiene que morir mucha gente"; César Benítez Medalla de Oro. All match.
  - Granada: Capital Europea de la Cultura 2031, announced Thu Dec 3 by Tanja Mlaker at the Museo Arqueológico Nacional; beat Cáceres, Las Palmas de Gran Canaria, Oviedo; process began with nine cities; shares title with Victoria, Gozo; motto "Una llave para Europa". All match.
  - Election: Feijóo won Nov 29; PP 132, Vox 52, PSOE 116; Cortes constituted Wed Dec 23, 10:00; escrutinio general Dec 4–7; Senate president Pedro Rollán (Dec 3, Onda Madrid) expects investiture Jan 15–20, 2027 ("timing ambicioso"); first vote needs 176 of 350, second vote 48h later simple majority, two-month limit then new elections. All match.
  - Benidorm Fest 2027: 18 artists presented Oct 14, chosen from 896 songs; songs revealed Dec 17; semifinals Tue Jan 26 / Thu Jan 28, 2027, final Sat Jan 30, 2027, Palau d'Esports L'Illa; Eurovision participation undecided (RTVE president proposed maintaining withdrawal). Artists named in the edition (Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi ex-Dvicio, Pipiolas) all on the published list. All match.
  - Words of the year: Oxford "slopaganda" announced Dec 1, 2026, usage +1,300%; Cambridge "human" Nov 18; Collins "mogging" Nov 3; Dictionary.com "maxxing" Oct 25; FundéuRAE 2025 "arancel" announced Dec 17, 2025. All match the edition (see §7 observation on the one-day Cambridge variance in secondary sources).
  - Cinema: "Vengadores: Doomsday" Thu Dec 17 (Spain), "Dune: Parte tres" Fri Dec 18; "Puedes verlo todo" among the December premieres. All match.
  - Economy: OCU Christmas basket +8.6% (17 fresh foods, largest rise since 2018); Randstad 588,365 Christmas contracts, +9.1% vs 2025; registered unemployment −4,234 in November to 2,418,399 (≈2.4M). All match. (Inflation 4.1% and pensions +3.5% / retirement age 67 from Jan 1, 2027 are as stated in the edition; the pensions figure is a [TO-FILL] pending the Dec 15 definitive figure.)
  - "La bola negra" 5 Forqué nominations; "Celeste T2" etc. — confirmed above.
- **19 [TO-FILL] placeholders** in text.md (RAE director, Goya nominations, Forqué winners, jornada 16 results, Champions results, pensions figure): these are the standard pre-fill placeholders, present in the core too, to be filled by the fill-number round. Not defects for this proofread.

## 7. Observations (not defects — do not block the verdict)

- **P8 compare keydiff [137, 138] — legitimate.** The two ES→PT translation exercises; keys are Portuguese sentences by design (same as W50 es-pt). Q137: stem `El martes es El Gordo.` → key `Terça-feira é o dia do sorteio de Natal.`; Q138: stem `El jueves suenan las canciones.` → key `Na quinta-feira saem as canções.`
- **Registry keydiff [137, 138, 150] vs core — legitimate.** 137/138 as above; 150 is the redação note `(questão aberta; texto modelo abaixo)` vs core Chinese note — legitimate Portuguese translation of the open-writing pointer.
- **Cambridge "human" date — one-day variance across secondary sources, not a defect.** The edition says Nov 18; two published tables I found say Nov 18 (englishclass101, theworlddata) and one says Nov 17 (thewordfinder). The edition matches the majority of the sources I checked. Same one-day spread exists for Dictionary.com "maxxing" (Oct 25 vs Oct 26 across sources); the edition's Oct 25 matches the Dictionary.com announcement date in the sources I checked. No change warranted.
- **Boxtitle OBSERVE (P2) — inherited layout, not a defect** (§4).
- **The .text.md export header is the SHARED export template, not a defect.** I verified it is byte-identical (modulo slug/reader-language) across the es fan-out siblings es-de, es-en, es-fr, es-it, es-ja, es-ko, es-nl ("Edition `2026-w51-es-XX` — Spanish text with … explanations. Exported from the production source manuscript (build-dir sources)…", "## Page P1" headings). The core-es export uses a different (Chinese-reader) header. Systemic observation only.
- **Strict-CJK exit 1 is the adjudicated 6× U+3000 separators** (§4), not a gate failure.

## 8. Cards viewed

All 8 rendered cards viewed in full: P1 (D5 BREVES box correct, quiz Q7–Q10 clean), P2 (weekday table, exercises Q11–Q28 clean), P3 (camera illustration labelled, Q29–Q46 clean), P4 (Copa table, Q47–Q64 clean), P5 (reframe article/fact-box/shb render correctly; Q78 "Todos estaban ___ el capítulo final. (esperar)" on one line, neighbours unaffected), P6 (Congress chart, timeline, Q83–Q100 clean), P7 (golden sentences, words of the year, errores típicos, cartas — all clean), P8 (exercises Q113–Q150 and the full answers block legible; Q69 note reads "quarta-feira, 31 de dezembro" across two lines; Q68 note unchanged; last answer baseline well clear of the footer). No overflow, overlap, truncation, or footer intrusion on any page.

## 9. Summary

Build 11 fixes exactly the two round-5 leftovers and nothing else: Q69 note now says quarta-feira (Wednesday 31 December 2025, verified by `date -d` and by fresh sources) with key C unchanged, and Q78 stem now says "Todos estaban" (past progressive, consistent with the one-year-anniversary reframe) with key "esperando" and gloss unchanged. The whole reframe is intact, all 150 keys check out against the registry and the printed answers, every gate re-run by me passes (TOTAL 150, freeze 8/8 + diff exactly the two items, p8 150/150 CLEAN, occlusion 0, boxtitle 0 DEFECT, spill 0, edge 0 TOUCH/0 NEAR, style rc=0, D5 rect 434 correct, P8 last baseline 2555.36 with 40.64 px clear), the full text reads clean end to end, and the facts fresh-check against 2026-12-08 sources. 0 Chinese ideographs in text.md (98 U+3000 furniture separators only). No `checks.py` exists for this edition; the tools actually run are listed in §4.

**Verdict: FINAL — 0 issues.**
