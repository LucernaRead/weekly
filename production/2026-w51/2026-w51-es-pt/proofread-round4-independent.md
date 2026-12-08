# Independent proofread — round 4 — 2026-w51-es-pt (build 9)

- Edition: **2026-w51-es-pt** (Spanish target text, Portuguese explanations), build 9.
- Proofreader: independent round 4, from scratch. Builder's claims were not taken on trust; every gate below was re-run by me.
- Date: 2026-12-08.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-pt`
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-pt-r4-dec08`
- SOP: `SOP-2026-w51.md` (via the edition KIT + round-3 report; production SOP §8). Python only `tools/venv/bin/python`. No git touched; no commit/push/lint/Discord; no other edition/week/core touched; edition files not modified (hashes re-verified unchanged at the end of this round).
- Cards viewed: all 8 (`cards/p1-portada.png` … `cards/p8-ejercicios.png`), plus crops `p8-q14.png`, `p8-q45.png`, `p8-q135.png`, `p8-bottom.png`, `p3-dune.png`, `p1-breves.png`, `p2-title.png` in my scratch `qc/`. No overflow, overlap, truncation, or footer intrusion seen on any page.
- Scope: build 9 fixes the three round-3 issues; this round re-verifies those fixes, re-runs every gate from scratch, reads the full text end to end, and fresh-checks article facts against my own 2026-12-08 web searches (not the builder's or core's citations). The fresh fact-check caught one new issue (§10) that rounds 1–3 missed — the Stranger Things 5 release year.

## 1. Verified hashes (all match the build-9 claims)

| Artifact | SHA-256 | Size |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-pt.pdf` | `8d5bd422bde648cd6069386c688190366254658b57d80a349dd65879d21c28cf` | 256,889 B, 8 pages, 1462.5×2025 pt |
| Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` | `a9999e6498215cf4fe81d27bffb459e6fc8333ce739188d3584e26441ebf6850` | 276,119 B |
| Text export `2026-w51-es-pt.text.md` | `b66d35e931dbed0bb5d6bee2cb5a59650437d0f679ac251fcea69d49e5c59715` | 53,432 B, 1,383 lines |
| `ABSTRACT.txt` | `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f` | 294 B (unchanged) |

SVG sha256: p1 `3b845b1214f1c902`, p2 `d3ff71be986416a6`, p3 `812ca874910dcb16`, p4 `9e6c205ef33410ca`, p5 `86e49211fd9cd0b8`, p6 `51a5219d754f3a0e`, p7 `0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa`, p8 `60a3a2fd031b227b0857d9f9d610cf79cd74640e97c65009fbc4c6cf984a83aa`. p1–p7 byte-identical to the build-8 hashes in the round-3 report; only p8 changed, as claimed. Edition hashes re-verified unchanged after every gate run (all of which ran against my scratch runcopy, never the edition dir).

## 2. Build-9 fixes verified (round-3 Issues 1–3 — FIXED)

All three fixed P8 notes confirmed in the SVG, in text.md, in both PDF text layers, and on the rendered P8 card crops:

| Fix | SVG (P8) | text.md | Print text layer |
|---|---|---|---|
| Q14 square: Plaza de España | y=1791.56, 1 line: `14. 7 — A Navideña da Plaza de España abre até 7 de janeiro` | :1111 | line 2386 |
| Q45 analysis: predicativo | y=1564.78 / 1580.44, 2 lines: `… — sujeito + verbo + predicativo + tempo` | :1173 | lines 2334–2335 |
| Q135 analysis: tempo + verbo + sujeito | y=2085.58, 1 line: `135. El sábado es la gala de los Forqué. — tempo + verbo + sujeito` | :1353 | line 2451 |

Each new string occurs 1× in the SVG, text.md, print and web text layers. Each old string occurs 0× in all four: `A Navideña da Plaza Mayor` 0×, `objeto` 0× (whole-edition sweep of sources, SVGs, text.md, both PDF text layers). The article (:211), stem (:291) and Q24 key/note (:319, :1131) were already correct and are unchanged; the Plaza Mayor market (27 Nov–31 Dec, 104 casetas) is untouched — all 9 remaining "Plaza Mayor" occurrences in text.md verified by me to be the legitimate market (article :205, box :215, stems :285/:313/:319, golden sentence :935/:937, Q21 note :1125, quiz distractor :191). Q45's replacement keeps its 2 lines at the same baselines as build 8; Q135 stays 1 line at the same baseline. Both new analyses are grammatically correct (see §8).

## 3. Gates re-run by me (in my scratch dir)

**No edition-local `checks.py` exists for this edition** (confirmed by `ls`/`find` in the edition dir and in `tools/` — no `checks.py` anywhere in either). There is therefore no "checks.py PASS" to report. The KIT does not cite one. The tools I actually ran, and what each returned:

- **`run.py`** in a scratch copy (`runcopy`, `assets/` copied in): rc=0, **TOTAL 150**; by page 10/18/18/18/18/18/12/38; by level A2 48 / B1 74 / B2 28; by type Completar frases 47, Múltipla escolha 52, Emparelhamento 16, Construir frases 7, Transformar frases 6, Verdadeiro ou falso 4, Completar o texto 13, Traduzir 4, Redação 1; MODELO 99 words (recounted independently: 99); 0 FLOW OVERFLOW / HEAD TOO WIDE. Scratch rebuild SVGs byte-identical to the edition SVGs (8/8). P7 col3 ends 1963.89 (= core); P8-keys flow cursor y=2562 (see §5 for the measured baseline).
- **`freeze.py baseline`** (core self-reproduction): rc=0, **8/8 SVGs byte-identical**; core integrity intact.
- **`freeze.py diff`** (core vs edition SVG): rc=0. Added CJK chars 6, all U+3000 full-width spaces (p2/p3/p4/p6/p7/p8 one each; p1/p5 zero). Added Latin strings 451 (p1 39, p2 49, p3 33, p4 37, p5 49, p6 17, p7 52, p8 175) — identical to build 8. The `--strict-cjk` run exits 1 solely on those same 6 adjudicated U+3000 separators (verified: the log's only failure line is `STRICT-CJK FAIL: edition adds CJK characters the core does not have`). My own word-survival check over the freeze JSON (838 removed fragments): the only removed content words not surviving in the edition are `SPANISH`/`WEEKLY` of the core footer tagline `LUCERNA SPANISH WEEKLY` (8 pages) — correctly replaced by the Portuguese footer per `tables.json`. No Spanish target text lost.
- **`p8.py extract`**: noted set **150/150**. **`p8.py compare`** vs freeze-baseline core P8: **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (adjudicated in §4).
- **`occlusion_audit.py`**: selftest OK (all 6 planted classes fired), **0 flags**.
- **`boxtitle_check.py`**: 31 titles, 286 body lines, **0 DEFECT, 1 OBSERVE, 0 marginal** — the OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right vs core +112 px); crop-verified, overhangs into the empty gutter, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- **`spill_sweep.py`**: 30 boxes, 78 candidates, **0 SPILL, 78 OBSERVE**.
- **`pdf_edge_scan.py`**: 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥ 53.6 pt on every side).
- **`pdftotext` print vs web**: byte-identical, 50,449 B raw; `-layout` also byte-identical, 114,651 B.
- **`style_check.py <print-pdf> <svg-dir>`**: rc=0; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical to core); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches none; badge non-ASCII none; fills outside palette 11 colours (moth SVG colours + #cac8ba + #f4efe0/#efe8d2), same list as core.
- **`keycheck_es_pt.py`** (builder's script, copied to my scratch and repointed to run against my runcopy, not the edition dir): REG total 150, printed answers 150, **KEY DIFFS 0**, quotes census 8/8 (each golden sentence once in P1–P6 body and once on P7).
- **My own `three_way_check.py`** (builder's script, repointed at my scratch registry + my own `print-r4.txt`): (a) registry vs core 147/150, diff [137, 138, 150]; (b) registry vs printed PDF keys 150/150; (c) key-in-article (Completar frases first word) 32 checked, 0 missing.
- Matching-letter assignments verified by me from text.md stems vs answers: P2 D 25=c, 26=a, 27=d, 28=b; P3 B 34=d, 35=c, 36=a, 37=b; P4 B 52=b, 53=d, 54=a, 55=c; P8 F 141=c, 142=a, 143=b, 144=d. All correct.
- TO-FILL count in edition SVGs = 19; in text.md = 19 occurrences; all verbatim and boxed.
- Text export: 0 Chinese ideographs; 98 U+3000 furniture separators.
- Full text read: all 1,383 lines of `2026-w51-es-pt.text.md` end to end (P1–P8, articles, boxes, all exercises, all 150 answers with notes). Portuguese notes read as correct Portuguese; Spanish target text read as correct Spanish (see §8 for the adjudicated items and §10 for the one issue).

Note on method: `dump_reg.py` in my runcopy carries a hardcoded output path into the builder's scratch dir (`scratch-fanout-es-pt-dec08/registry.json`); I patched my runcopy copy to write into my own scratch instead, so the builder's file was not touched. The builder's `keycheck_es_pt.py` / `three_way_check.py` likewise hardcode the edition dir and the builder's scratch; I ran patched copies from my scratch only.

## 4. Keydiff adjudication

- **P8 compare keydiff [137, 138] — legitimate.** The two ES→PT translation exercises; keys are Portuguese sentences by design (same as W50 es-pt). Q137: stem `El martes es El Gordo.` → key `Terça-feira é o dia do sorteio de Natal.`; Q138: stem `El jueves suenan las canciones.` → key `Na quinta-feira saem as canções.`
- **Registry keydiff 150 — legitimate.** Redação note `(questão aberta; texto modelo abaixo)` vs core Chinese note — legitimate Portuguese translation of the open-writing pointer.

## 5. P8 last baseline (measured from PDF span origins + SVG, not flow cursor)

Last answer text baseline in the SVG: **y=2555.36** (`72. semifinales — semifinal = semifinal (plural)`, x=538.5, col 2). Footer rule: `<line y1=2596 y2=2596>`; clearance 2596 − 2555.36 = **40.64 px** (SVG px on the 1950×2700 canvas). Footer text at y=2624, below the rule. The flow cursor y=2562 (2 px past nominal bottom 2560) is the flow cursor, not ink. P8 bottom crop visually confirms the keys end well above the footer rule. Cross-checked from the PDF: `pdftotext -bbox` page 8 — the lowest non-footer words are the Q72 line, yMax → SVG y=2558.94 (descenders of the 2555.36 baseline); the footer words sit at SVG y=2628.5.

## 6. D1–D5 verification (geometry measured from the SVGs + visual crops)

- **D1 (40万 → 400.000) — fixed.** P1 word bank reads `400.000 — euros por décimo, El Gordo(400.000 euros por décimo)`; P8 key 3 reads `3. 400.000 — 400.000 euros por décimo`. Both visually confirmed.
- **D2 (P1 word gloss 1 line) — fixed.** Gloss `décimo = bilhete (um décimo), 20 euros.` is a single SVG text line at y=1830, visually one line and clear. Full-width fine rule at y=1844, gloss descenders end ~y=1835, ~9 px clear; BREVES rect top at y=1874, ~39 px clear; occlusion LINEX 0 flags. Pass.
- **D3 (P7 golden translations 1 line each, content complete) — fixed.** All 8 single lines, restored words present, old strings 0×. Crop visually confirms no overlap. Re-verified in this round: "um a um em direto", "fim de semana de 19-20 de dezembro", "candidatas do Benidorm Fest 2027" each 1× in the print text layer; the three build-6 strings 0×.
- **D4 (P7 col-3 line counts match core) — fixed.** Clinic note `cuando + futuro = subjuntivo.` 1 line (core 1 line); corazonada gloss 3 lines (core 3 lines); letters-box note 2 lines (core 2 lines). P7 col-3 ends 1963.89, exactly the core's value; LA PRÓXIMA SEMANA band at y=2523, band rect bottom 2578.89, footer rule 2596 — clear.
- **D5 (P1 BREVES rect 434) — fixed, 434 is correct here.** Rect x=1439.5, y=1874, height=434 → bottom 2308; quiz rule line at y=2312 → 4 px clear; last line `bajo la lluvia.` baseline y=2300.4, inside the box; crop visually confirms the last line sits inside the cream box with margin. (432 would give bottom 2306, also covering descenders to ~2305, but 434 gives the correct margin for this edition's baseline. Do NOT "fix" to 432.) Pass.

## 7. D2 eaten-space scan

CairoSVG strips trailing spaces of `<text>` runs. I scanned every same-baseline run junction in all 8 SVGs (149 junctions where a run ends with a space or the next run is a standalone space, mostly the `stem → ___` exercise construction and the P7 clinic `→ «…»` corrections). **No true defect.** The x-geometry of the sampled junctions is byte-identical to core-es (e.g. P3 y=2192.22: stem at x=989.0, `→` at x=1359.4, standalone ` ` at x=1379.4, `___` at x=1384.3 — identical in core-es and in this edition; P8 y=227.5 likewise identical), so the gap survives as x-geometry even though the space glyph is stripped. The rendered P3 crop (`p3-dune.png`) confirms a visible gap before the arrow. This is core-inherited rendering, not a fan-out defect. In the PDF text layer these junctions read as `18→ ___` (pdftotext drops the sub-glyph gap), which is a text-extraction artifact only. No source text changed for D2.

## 8. Facts fresh-checked against 2026-12-08 sources (my own searches, not the builder's/core's citations)

All dates/weekdays re-checked with `date -d` (Europe/Lisbon): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 25 Fri, 31 Thu; Jan 15 Fri / Jan 20 Wed / Jan 26 Tue / Jan 28 Thu / Jan 30 Sat 2027; Feb 6 Sat 2027; Nov 29 Sun 2026; Dec 3 Thu, Dec 10 Thu, Dec 8 Tue, Dec 9 Wed, Nov 27 Fri, Nov 21 Sat, Nov 14 Sat, Dec 11 Fri, Dec 1 Tue. Day counts: Nov 29 → Dec 23 = 24 days; Nov 29 → Jan 15–20 = 47–52 days; 176 + 174 = 350. All match the text.

Confirmed by my own web searches on 2026-12-08:

- **La Navideña**: Plaza de España, 21 Nov–7 Jan 2027, 600 m² natural ice rink, 36–37 craft stalls (diario.madrid.es, eldiariodemadrid.es, planinfantil.es, capital.es, guiadelocio.es). Q14's corrected note is right. (One summary table, vozdeldia.es, lists "21 nov – 6 ene" for the market; the rink and the event run to 7 Jan per the Ayuntamiento and multiple outlets — the edition's "até 7 de janeiro" stands.)
- **Plaza Mayor market**: 27 Nov–31 Dec 2026, 104 casetas (eldecano.es, vozdeldia.es, emesa-m30.es, tourtime.es, elfolio.es). Untouched and correct.
- **El Gordo**: Tue Dec 22, 9:00, Teatro Real; 2,870M € prizes, 98M more than 2025; décimo 20 €; El Gordo 400,000 €/décimo; second 125,000; third 50,000; 205 series; 100,000 numbers. All match.
- **Goya**: nominations Tue Dec 15, 11:00, Irene Escolar and Ricardo Gómez, via Academia YouTube; 232 Spanish features; 41st edition; gala Sat Feb 6, 2027, Navarra Arena, Pamplona. All match.
- **Forqué**: Sat Dec 19, 32nd edition, Palacio Municipal IFEMA Madrid; Gorka Otxoa and Rocío Muñoz; fiction nominees «El ser querido», «La bola negra», «Tres adioses», «Yo no moriré de amor»; series «Celeste T2», «El castillo», «Ravalear», «Se tiene que morir mucha gente»; «La bola negra» five nominations; César Benítez Medalla de Oro. All match.
- **Benidorm Fest 2027**: 18 artists presented Oct 14, chosen from 896 songs (Vicco, Merche, Isabel Aaiún, Bombai, Ladilla Rusa, Andrés Koi ex-Dvicio, Pipiolas among them); songs revealed Thu Dec 17; semi-finals Tue Jan 26 / Thu Jan 28, 2027, final Sat Jan 30, Palau d'Esports L'Illa de Benidorm. All match.
- **29-N election**: Feijóo (PP) won Sun Nov 29, 2026 (PP 132, PSOE 116, Vox 52; PP+Vox 184 of 350); PP–Vox coalition talks; Cortes constituted Wed Dec 23, 2026, 10:00; Senate president Pedro Rollán expects the investiture between Fri Jan 15 and Wed Jan 20, 2027; escrutinio general Dec 4–7; absolute majority 176; second vote 48 hours later; two months → new elections. (Exact seat numbers are correctly left as TO-FILL in the edition.)
- **Granada 2031**: announced Thu Dec 3 by Tanja Mlaker at the Museo Arqueológico Nacional, Madrid; beat Cáceres, Las Palmas de Gran Canaria and Oviedo (nine cities in the process); shares the title with Victoria, Gozo; motto «Una llave para Europa». All match.
- **Oxford word of the year 2026 «slopaganda»**: announced Tue Dec 1, 2026, usage up 1,300% in 12 months. Cambridge «human» Nov 18, 2026; Collins «mogging» Nov 3, 2026; Dictionary.com «maxxing» Oct 25, 2026 (one source says Oct 26 — a one-day variance across sources, not counted). All match.
- **Cinema premieres (Spain)**: «Vengadores: Doomsday» Thu Dec 17, «Dune: Parte tres» Fri Dec 18; «Dune» / «Dune: Parte dos» re-releases from Dec 4. All match.
- **The three corrected grammar notes are right**: `ser/será` is copular and takes no direct object. Q45 `Granada será Capital Europea de la Cultura en 2031` — subject `Granada`, predicative `Capital Europea de la Cultura`, time `en 2031`: `(sujeito + verbo + predicativo + tempo)` is correct. Q135 `El sábado es la gala de los Forqué` — subject `la gala de los Forqué`, `el sábado` a time adverbial: `(tempo + verbo + sujeito)` correctly describes the order. The sibling notes Q43/Q44 (`sujeito + verbo + tempo`) were re-checked and are fine: Q43 `Las nominaciones se anuncian el martes 15` (passive-reflexive, no object) and Q44 `«Dune: Parte tres» llega el viernes 18` (intransitive, no object) — no copular error in any other sentence-formation note; `objeto` occurs 0× in the whole edition.
- Carried over from round 3 (re-checked against the text, not re-searched in this round): Fira de Santa Llúcia since 1786; Feria del Belén to Dec 22; Madrid lights Nov 21–Jan 6; Vigo from Nov 14; Santo Tomás fair Mon Dec 21; LaLiga matchday 17 Sat Dec 19–Sun Dec 20 fixtures and times; Champions League matchday 6 Tue Dec 8–Wed Dec 9 fixtures; Copa del Rey round of 32 Tue Dec 15–Thu Dec 17; RAE second vote Thu Dec 10, Fernández-Ordóñez vs Cebrián; DANA Sun Dec 6 Valencia >100 l/m² at provincial points; tourists ~90M Jan–Oct 2026, +4.9%, spending €127.524bn; pensions ~3.5% from Jan 2027 (definitive figure Tue Dec 15 — correctly TO-FILL); retirement age 67 from Jan 1, 2027; Randstad 588,365 Christmas contracts, +9.1%; registered unemployment −4,234 in November to ~2.4M. The P1 brief "La DANA del domingo 6 deja más de 100 litros por metro cuadrado" is defensible as written (provincial record points), not counted as an issue.

## 9. Adjudicated, not issues

- P2 box-title OBSERVE (+215 px overhang): visually confirmed — overhangs into the empty gutter, ends well before the `¿SABÍAS QUE…?` box, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- Freeze-diff tagline replacement (`LUCERNA SPANISH WEEKLY` → Portuguese footer per `tables.json`): correct.
- P8-keys flow cursor 2 px past nominal bottom (2562 vs 2560): no ink past y=2580; measured baseline clear. Not a defect.
- P8 Q64 `El Real Madrid ha terminado primero la jornada 5.` — slightly awkward Spanish, inherited from core, transformation itself correct. Not counted.
- P1 word-bank gloss attached without a space before `(` (e.g. `El Gordo(400.000 euros por décimo)`) — house style, same pattern in P2 and in the core. Not counted.
- P7 golden translation #8 uses "lugares" for "escaños" — acceptable Portuguese. Not counted.
- The Goya-gala golden translation adds "dos Goya" (not in the Spanish) — harmless clarification, not counted.
- `text.md` header lines 3–7 (`` Edition `2026-w51-es-pt` … Exported from the production source manuscript (build-dir sources) … content12.py … ``) carry a week/language code and build-file names. This is the shared export template — byte-identical wording in sibling editions — and it does not appear in the printed PDF. Per the coordinator's settled adjudication, this is a systemic template observation, NOT a defect for this single edition. Not counted; does not block.
- ABSTRACT matches the edition (El Gordo Dec 22, Christmas streets, Goya/Forqué, Liga/Taça, Benidorm Fest, investiture, 150 exercises A2–B2, all answers; Portuguese, practice framing, 294 B).

## 10. Issues

**Issue 1 — P5 presents Stranger Things 5 as arriving in December 2026; the season aired in 2025.**
The P5 article, fact box, series box, ¿Y TÚ? prompt and four exercises treat the final season's rollout as current news for the week of 14–20 Dec 2026: Vol 2 "llega" Fri Dec 25, Vol 1 "se estrenó el 26 de noviembre", finale Thu Dec 31. In fact the fifth and final season was released on Netflix in 2025 — Vol 1 (4 episodes) Nov 26, 2025, Vol 2 (3 episodes: «Shock Jock», «Escape from Camazotz», «The Bridge») Dec 25, 2025, finale («The Rightside Up») Dec 31, 2025 — and by Dec 2026 it had already received seven nominations at the 78th Primetime Emmy Awards, winning one. The edition's weekdays (viernes 25, jueves 31) match the 2026 calendar, confirming it means Dec 2026, not Dec 2025 (in 2025 those dates fell on Thursday and Wednesday). The episode titles and the "crashed the platform" detail match the real 2025 premiere exactly; only the year was shifted. This is core-inherited (the wrong year comes from core-es) but it is printed wrong in THIS edition, in the article, in two boxes, and in the keys of Q68, Q69, Q76, Q78, Q81 and Q120 — a reader doing the exercises learns wrong dates. Rounds 1–3 carried this over without re-searching it; my fresh search caught it. The fix belongs in core-es and in this edition's P5 (reframe as a one-year retrospective, or replace the item, with the affected stems/keys/notes re-keyed).
Evidence: `2026-w51-es-pt.text.md:603` (article: "el viernes 25 de diciembre llega a Netflix el volumen 2 … El volumen 1 se estrenó el 26 de noviembre … El capítulo final, el jueves 31 de diciembre, también en cines en Estados Unidos"); `:613` (fact box: "25 — de diciembre, viernes: «Stranger Things», volumen 2"); `:623` ("el viernes 25 llega «Stranger Things»"); `:631` ("¿Ves «Stranger Things» el 25 o esperas al final?"); `:649` (Q68 stem, key B 25 de diciembre); `:675` (Q76: "El 25 estaremos ___ «Stranger Things»"); `:987` (Q120: "«Stranger Things» ___ el 25 de diciembre", key B); `:1219` (A68 note), `:1221` (A69 note: "O capítulo final é na quinta-feira, 31 de dezembro"), `:1245` (A81 note: "O volume 1 estreou a 26 de novembro"), `:1323` (A120 note). Counter-evidence: Wikipedia `Stranger Things season 5` (crawled 2026-12-02): "Original release November 26 (2025-11-26) – December 31, 2025"; episode table Vol 1 Nov 26, 2025 / Vol 2 Dec 25, 2025 / finale Dec 31, 2025; corroborated by 9 further sources (Netflix Tudum / Wikipedia-cited, plus an explicit 2026→2025 correction) against 2 low-quality pages carrying 2026 dates.

**Verdict: NOT FINAL — 1 issue.**
