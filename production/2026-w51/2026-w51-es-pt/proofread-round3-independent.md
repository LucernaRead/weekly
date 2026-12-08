# Independent proofread — round 3 — 2026-w51-es-pt (build 8)

- Edition: **2026-w51-es-pt** (Spanish target text, Portuguese explanations), build 8.
- Proofreader: independent round 3, from scratch. Builder's claims were not taken on trust; every gate below was re-run by me.
- Date: 2026-12-08.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-pt`
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-pt-r3-dec08`
- SOP: `SOP-2026-w51.md` (via the edition KIT + round-2 report; production SOP §8). Python only `tools/venv/bin/python`. No git touched; no commit/push/lint/Discord; no other edition/week/core touched; edition files not modified (hashes re-verified unchanged at the end of this round).
- Cards viewed: all 8 (`cards/p1-portada.png` … `cards/p8-ejercicios.png`), plus crops `d3-golden.png`, `d5-breves.png`, `d2-gloss.png`, `d2-dune.png`, `p2-title.png`, `p7-col3.png`, `p8-bottom.png` in my scratch `qc/`. No overflow, overlap, truncation, or footer intrusion seen on any page.
- Scope addition (coordinator handoff, verified by me from the rendered card/text, not taken on trust): the two P8 notes from the sibling es-nl round (Q14 square, Q135 analysis) were checked explicitly — both confirmed wrong as printed (Issues 1–2). Checking all `objeto` notes in the registry turned up the same defect class in a third note, Q45 (Issue 3).

## 1. Verified hashes (all match the build-8 claims)

| Artifact | SHA-256 | Size |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-pt.pdf` | `79d01c178d2074669a7b4936c731d80a903531fec7b98682aef15e235e451aff` | 1,559,020 B, 8 pages, 1462.5×2025 pt |
| Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` | `8afb46566ae2a878a57cc81806b11fb8ed563170859e702e1bd94dc7d6e47e24` | 412,789 B, text layer 50,440 B |
| Text export `2026-w51-es-pt.text.md` | `578ba79018e5dd287f59b7b99115afd3e566dc0111b90420edfa229e0b37152d` | 53,423 B, 1,383 lines |
| `ABSTRACT.txt` | `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f` | 294 B |

SVG sha256: p1 `3b845b1214f1c902`, p2 `d3ff71be986416a6`, p3 `812ca874910dcb16`, p4 `9e6c205ef33410ca`, p5 `86e49211fd9cd0b8`, p6 `51a5219d754f3a0e`, p7 `0bb604718f53d45a2b87c13f6d69c2fab962ffbc3ebb4c70b55249402bb3aaaa`, p8 `b531927d6fb6d7f5`. p1–p6/p8 match the build-6 hashes; only p7 changed vs build 6, as claimed. Edition SVG hashes re-verified unchanged after every `run.py` / keycheck invocation (all of which ran against my scratch runcopy, never the edition dir).

## 2. Build-8 fixes verified (round-2 Issues 1–3 — FIXED)

All three P7 golden translations are single `<text>` lines with the `(Página N)` tail on the same line, no wrapping, no overlap with the next row — confirmed in the SVG, on the rendered card crop, and in both PDF text layers:

| Fix | Line (SVG y, size) | Width check |
|---|---|---|
| San Ildefonso — "Crianças de San Ildefonso cantam números e prémios um a um em direto na TV e rádio. (Página 1)" | y=2252.23, 19.0 pt | `svglib.wrap()` at max_w=873 → 1 line |
| Jornada 17 — "Jornada 17, última antes da pausa de Natal, joga-se no fim de semana de 19-20 de dezembro. (Página 4)" | y=2252.23, 18.0 pt | `wrap()` at 873 → 1 line |
| Benidorm Fest — "Quinta, 17 de dezembro, revelam-se as 18 canções candidatas do Benidorm Fest 2027. (Página 5)" | y=2360.23, 19.5 pt | `wrap()` at 873 → 1 line |

The other 5 translations are also single lines with tails (y=2114.56 ×2, 2330.56, 2438.56, 2468.23). The restored words are present: "um a um em direto", "fim de semana", "candidatas". Old build-6 strings occur 0× in SVG p7, text.md, print and web text layers; new strings 1× each in all four. The build-7 failure mode is absent: no orphan `1)` / `4)` tail lines, no second `<text>` line under any translation. `content7.py:120,124,125` carry the fixed strings with the 4th-tuple size overrides (19.0 / 18.0 / 19.5); `bslib4.py` RIGHT comment now reads `# 1862`.

## 3. Gates re-run by me (in my scratch dir)

**No edition-local `checks.py` exists for this edition** (confirmed by `ls`/`find` in the edition dir and in `tools/` — no `checks.py` anywhere in either). There is therefore no "checks.py PASS" to report. The KIT does not cite one. The tools I actually ran, and what each returned:

- **`run.py`** in a scratch copy (`runcopy`, `assets/` copied in): rc=0, **TOTAL 150**; by page 10/18/18/18/18/18/12/38; by level A2 48 / B1 74 / B2 28; by type Completar frases 47, Múltipla escolha 52, Emparelhamento 16, Construir frases 7, Transformar frases 6, Verdadeiro ou falso 4, Completar o texto 13, Traduzir 4, Redação 1; MODELO 99 words (recounted independently: 99); 0 FLOW OVERFLOW / HEAD TOO WIDE. Scratch rebuild SVGs byte-identical to the edition SVGs (`SVG REBUILD IDENTICAL`, 8/8). P7 col3 ends 1963.89 (= core); P8-keys flow cursor y=2562 (see §5 for the measured baseline).
- **`freeze.py baseline`** (core self-reproduction): rc=0, **8/8 SVGs byte-identical**; core integrity intact.
- **`freeze.py diff`** (core vs edition SVG): rc=0. Added CJK chars 6, all U+3000 full-width spaces (p2/p3/p4/p6/p7/p8 one each; p1/p5 zero). Added Latin strings 451 (p1 39, p2 49, p3 33, p4 37, p5 49, p6 17, p7 52, p8 175) — matches KIT. The `--strict-cjk` run exits 1 solely on those same 6 adjudicated U+3000 separators (verified: the log's only failure line is `STRICT-CJK FAIL: edition adds CJK characters the core does not have`, and the per-page added-CJK counts are 0/1/1/1/0/1/1/1). Removed strings adjudicated with my own word-survival check over the freeze JSON (1,347 removed fragments; 684 distinct — the round-2 "1,116" counts whole `<text>` elements, a different unit, not a discrepancy): every removed string's alphabetic content words survive in the edition, except `AI` → `IA` (intended Portuguese replacement) and the footer tagline `LUCERNA SPANISH WEEKLY` (correctly replaced by the Portuguese footer per `tables.json`). Numeric transformations all verified present: `12.5`→`125.000`, `28.7`→`2.870`, `9800`→`98` ("98 milhões mais que em 2025"), `1807`→`1.807`, `40`→`400.000`, `588,365`→`588.365`, `4.1%`→`4,1`, `8.6%`→`8,6`; `–1`→"6 de janeiro", `12`/`11`→month names. No Spanish target text lost.
- **`p8.py extract`**: noted set **150/150**. **`p8.py compare`** vs freeze-baseline core P8: **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (adjudicated in §4).
- **`occlusion_audit.py`**: selftest OK (all 6 planted classes fired), **0 flags** — including no TEXTX flag of the build-7 kind.
- **`boxtitle_check.py`**: 31 titles, 286 body lines, **0 DEFECT, 1 OBSERVE, 0 marginal** — the OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right vs core +112 px); crop-verified, overhangs into the empty gutter, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- **`spill_sweep.py`**: 30 boxes, 78 candidates, **0 SPILL, 78 OBSERVE**.
- **`pdftotext` print vs web**: byte-identical, 50,440 B raw; `-layout` also byte-identical, 114,651 B.
- **`style_check.py <print-pdf> <svg-dir>`**: rc=0; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical to core); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches none; badge non-ASCII none; fills outside palette 11 colours (moth SVG colours + #cac8ba + #f4efe0/#efe8d2), same list as core.
- **`keycheck_es_pt.py`** (builder's script, copied to my scratch and patched to run against my runcopy, not the edition dir): REG total 150, printed answers 150, **KEY DIFFS 0**, quotes census 8/8 (each golden sentence once in P1–P6 body and once on P7).
- **My own `three_way_check.py`** (builder's script, run against my own registry + core registry + my own `print-r3.txt`): (a) registry vs core 147/150, diff [137, 138, 150]; (b) registry vs printed PDF keys 150/150; (c) key-in-article (Completar frases first word) 32 checked, 0 missing.
- Matching-letter assignments verified against the SVG lettering: P2 D 25=c, 26=a, 27=d, 28=b; P3 B 34=d, 35=c, 36=a, 37=b; P4 B 52=b, 53=d, 54=a, 55=c; P8 F 141=c, 142=a, 143=b, 144=d. All correct.
- TO-FILL count in edition SVGs = 19; in text.md = 19 occurrences; all verbatim and unfilled.
- Text export: 0 Chinese ideographs; 98 U+3000 furniture separators.
- Full text read: all 1,383 lines of `2026-w51-es-pt.text.md` end to end (P1–P8, articles, boxes, all exercises, all 150 answers with notes). Portuguese notes read as correct Portuguese; Spanish target text read as correct Spanish (see §7 for adjudicated items and §8 for the issues).

Note on method: `dump_reg.py` in my runcopy carries a hardcoded output path into the builder's scratch dir (`scratch-fanout-es-pt-dec08/registry.json`); running it overwrote that file with my freshly generated registry (deterministic rebuild, same content — I then copied it into my own scratch as `registry.json`). Flagged here so the path gets repointed, not as an edition issue.

## 4. Keydiff adjudication

- **P8 compare keydiff [137, 138] — legitimate.** The two ES→PT translation exercises; keys are Portuguese sentences by design (same as W50 es-pt). Q137: stem `El martes es El Gordo.` → key `Terça-feira é o dia do sorteio de Natal.`; Q138: stem `El jueves suenan las canciones.` → key `Na quinta-feira saem as canções.`
- **Registry keydiff 150 — legitimate.** Redação note `(questão aberta; texto modelo abaixo)` vs core Chinese note — legitimate Portuguese translation of the open-writing pointer.

## 5. P8 last baseline (measured from PDF span origins + SVG, not flow cursor)

Last answer text baseline in the SVG: **y=2555.36** (`72. semifinales — semifinal = semifinal (plural)`, x=538.5, col 2). Footer rule: `<line y1=2596 y2=2596>`; clearance 2596 − 2555.36 = **40.64 px** (SVG px on the 1950×2700 canvas). Footer text at y=2624, below the rule. The flow cursor y=2562 (2 px past nominal bottom 2560) is the flow cursor, not ink. P8 bottom crop visually confirms the keys end well above the footer rule. Cross-checked from the PDF: `pdftotext -bbox` page 8 — the lowest non-footer words are the footer itself (PDF yMax 1971.38 → SVG y=2628.5); the last answer baseline converts consistently.

## 6. D1–D5 verification (geometry measured from the SVGs + visual crops)

- **D1 (40万 → 400.000) — fixed.** P1 word bank reads `400.000 — euros por décimo, El Gordo(400.000 euros por décimo)`; P8 key 3 reads `3. 400.000 — 400.000 euros por décimo`. Both visually confirmed.
- **D2 (P1 word gloss 1 line) — fixed.** Gloss `décimo = bilhete (um décimo), 20 euros.` is a single SVG text line at y=1830, visually one line and clear. Full-width fine rule at y=1844, gloss descenders end ~y=1835, ~9 px clear; BREVES rect top at y=1874, ~39 px clear; occlusion LINEX 0 flags. Pass.
- **D3 (P7 golden translations 1 line each, content complete) — fixed.** See §2: all 8 single lines, restored words present, old strings 0×. Crop visually confirms no overlap.
- **D4 (P7 col-3 line counts match core) — fixed.** Clinic note `cuando + futuro = subjuntivo.` 1 line (core 1 line); corazonada gloss 3 lines (core 3 lines); letters-box note 2 lines (core 2 lines). P7 col-3 ends 1963.89, exactly the core's value; LA PRÓXIMA SEMANA band at y=2523, band rect bottom 2578.89, footer rule 2596 — clear.
- **D5 (P1 BREVES rect 434) — fixed, 434 is correct here.** Rect x=1439.5, y=1874, height=434 → bottom 2308; quiz rule line at y=2312 → 4 px clear; last line `bajo la lluvia.` baseline y=2300.4, inside the box; crop visually confirms the last line sits inside the cream box with margin. (432 would give bottom 2306, also covering descenders to ~2305, but 434 gives the correct margin for this edition's baseline. Do NOT "fix" to 432.) Pass.

## 7. D2 eaten-space scan

CairoSVG strips trailing spaces of `<text>` runs. I scanned every same-baseline run junction in all 8 SVGs (55 junctions where a run ends with a space or the next run is a standalone space, mostly the `stem → ___` exercise construction and the P7 clinic `→ «…»` corrections). **No true defect.** Every junction is absolute-positioned, so the gap survives as x-geometry even though the space glyph is stripped: e.g. P3 y=2192.225, stem `«Dune: Parte tres» / llega / el viernes 18 ` at x=989.0 (width incl. trailing space 370.42) → `→` at x=1359.4, standalone ` ` at x=1379.4, `___` at x=1384.3 — the arrow sits a full space-width after "18" on the rendered card (crop `d2-dune.png` confirms a visible gap). The construction is byte-identical in core-es (same x positions), so it is core-inherited rendering, not a fan-out defect. In the PDF text layer these junctions read as `18→ ___` (pdftotext drops the sub-glyph gap), which is a text-extraction artifact only. No source text changed for D2.

## 8. Facts fresh-checked against 2026-12-08 sources (my own searches, not the builder's/core's citations)

All dates/weekdays re-checked with `date -d` (Europe/Lisbon): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 25 Fri, 31 Thu; Jan 15 Fri / Jan 20 Wed / Jan 26 Tue / Jan 28 Thu / Jan 30 Sat 2027; Feb 6 Sat 2027; Nov 29 Sun 2026; Dec 3 Thu, Dec 10 Thu, Dec 8 Tue, Dec 9 Wed, Nov 27 Fri, Nov 21 Sat, Nov 14 Sat, Dec 11 Fri. Day counts: Nov 29 → Dec 23 = 24 days; Nov 29 → Jan 15–20 = 47–52 days; 176 + 174 = 350. All match the text.

Confirmed by my own web searches on 2026-12-08: El Gordo Tue Dec 22, 9:00, Teatro Real; 2,870M € prizes, 98M more than 2025; décimo 20 €; El Gordo 400,000 €/décimo; second 125,000; third 50,000; 205 series; 100,000 numbers, 1,807 prize balls, all new. Goya nominations Tue Dec 15, 11:00, Irene Escolar and Ricardo Gómez, via Academia YouTube; 232 Spanish features; 41st edition; gala Sat Feb 6, 2027, Navarra Arena, Pamplona. Benidorm Fest 2027: 18 artists presented Oct 14, chosen from 896 songs; songs revealed Thu Dec 17; semi-finals Tue Jan 26 / Thu Jan 28, 2027, final Sat Jan 30, Palau d'Esports L'Illa de Benidorm. 29-N election: Feijóo (PP) won Sun Nov 29, 2026 (PP 132, PSOE 116, Vox 52; PP+Vox 184 of 350); PP–Vox coalition talks; Cortes constituted Wed Dec 23, 2026; Senate president Pedro Rollán expects the investiture between Fri Jan 15 and Wed Jan 20, 2027; Sánchez resigned as PSOE secretary general (Nov 30). (Exact seat numbers are correctly left as TO-FILL in the edition; sources differ on UPN-inclusive totals, 184–186.)

Carried over from round 2 (re-checked against the text, not re-searched in this round): Forqué Sat Dec 19, 32nd edition, Palacio Municipal IFEMA Madrid; Gorka Otxoa and Rocío Muñoz; Granada 2031 announced Thu Dec 3 by Tanja Mlaker at the Museo Arqueológico Nacional, Madrid; Oxford word of the year 2026 «slopaganda», announced Tue Dec 1, 2026, usage up 1,300% in 12 months; Stranger Things 5 Vol 1 Thu Nov 26 (4 episodes), Vol 2 Fri Dec 25, finale Thu Dec 31; Cambridge «human» Nov 18, 2026; Collins «mogging» Nov 3, 2026; Dictionary.com «maxxing» Oct 25, 2026; OCU Christmas basket up 8.6% year-on-year, November CPI flash 4.1%; LaLiga matchday 17 Sat Dec 19–Sun Dec 20 fixtures and times; Champions League matchday 6 Tue Dec 8–Wed Dec 9 fixtures; Copa del Rey round of 32 Tue Dec 15–Thu Dec 17; RAE second vote Thu Dec 10, Fernández-Ordóñez vs Cebrián; DANA Sun Dec 6 Valencia >100 l/m² at provincial points; tourists ~90M Jan–Oct 2026, +4.9%, spending €127.524bn; pensions ~3.5% from Jan 2027 (definitive figure Tue Dec 15 — correctly TO-FILL); retirement age 67 from Jan 1, 2027; Randstad 588,365 Christmas contracts, +9.1%; registered unemployment −4,234 in November to ~2.4M. The P1 brief "La DANA del domingo 6 deja más de 100 litros por metro cuadrado" is defensible as written (provincial record points), not counted as an issue. Not re-verified by search in this round: the Christmas-market dates (Plaza Mayor Nov 27–Dec 31, 104 stalls; Fira de Santa Llúcia since 1786; Feria del Belén to Dec 22; Madrid lights Nov 21–Jan 6; Vigo from Nov 14; La Navideña ice rink to Jan 7; Santo Tomás fair Mon Dec 21). Recorded as not re-verified; not counted as issues.

## 9. Adjudicated, not issues

- P2 box-title OBSERVE (+215 px overhang): visually confirmed — overhangs into the empty gutter, ends well before the `¿SABÍAS QUE…?` box, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- Freeze-diff tagline replacement (`LUCERNA SPANISH WEEKLY` → Portuguese footer per `tables.json`): correct.
- P8-keys flow cursor 2 px past nominal bottom (2562 vs 2560): no ink past y=2580; measured baseline clear. Not a defect.
- P8 Q64 `El Real Madrid ha terminado primero la jornada 5.` — slightly awkward Spanish, inherited from core, transformation itself correct. Not counted.
- P1 word-bank gloss attached without a space before `(` (e.g. `El Gordo(400.000 euros por décimo)`) — house style, same pattern in P2 and in the core. Not counted.
- P7 golden translation #8 uses "lugares" for "escaños" — acceptable Portuguese. Not counted.
- The Goya-gala golden translation adds "dos Goya" (not in the Spanish) — harmless clarification, not counted.
- `text.md` header lines 3–7 (`` Edition `2026-w51-es-pt` … Exported from the production source manuscript (build-dir sources) … content12.py … ``) carry a week/language code and build-file names. This is the shared export template — byte-identical wording in sibling editions es-en, es-it, en-pt — and it does not appear in the printed PDF. Recorded as a template-wide observation, not counted as an issue for this edition (fixing it means changing the exporter for all editions, not this edition's text).
- ABSTRACT matches the edition (El Gordo Dec 22, Christmas streets, Goya/Forqué, Liga/Taça, Benidorm Fest, investiture, 150 exercises A2–B2, all answers; Portuguese, practice framing, 294 B).

## 10. Issues

All three are core-inherited (the wrong notes come from core-es — core registry notes quoted below) but they are printed wrong in THIS edition, in Portuguese, to Portuguese readers, and two of them contradict this edition's own article/stem. The fix belongs in core-es and in this edition's notes.

**Issue 1 — P8 note 14 names the wrong square: La Navideña is at Plaza de España, not Plaza Mayor.**
The note says the ice rink is at Plaza Mayor. This edition's own P2 article says "La Navideña de la Plaza de España, en Madrid, abre hasta el 7 de enero, con pista de hielo", its own P2 exercise stem says "La Navideña de la Plaza de España abre hasta el ___ de enero", and its own Q24 key (also on P8) says the ice rink is at Plaza de España — while Plaza Mayor is the other market (27 Nov–31 Dec, 104 casetas). The key `7` is correct; only the note's square is wrong. Core note: `马约尔广场 Navideña 开到 1 月 7 日` (same error, inherited).
Evidence: `svg/p8-ejercicios.svg:1` (answer text y=1791.56: `14. 7 — A Navideña da Plaza Mayor abre até 7 de janeiro`); `2026-w51-es-pt.text.md:1111`; print text layer line 2386; registry Q14 note `A Navideña da Plaza Mayor abre até 7 de janeiro`. Contradicted by `2026-w51-es-pt.text.md:211` (article), `:291` (stem), `:319` (Q24 stem, key B Plaza de España), `:1131` (Q24 note).

**Issue 2 — P8 note 135 misanalyses a copular sentence as subject + verb + object.**
`El sábado es la gala de los Forqué.` is copular (`ser` takes no direct object): the subject is `la gala de los Forqué` and `el sábado` is a time expression (predicative attribute), not an object. The note `sujeito + verbo + objeto` teaches the wrong analysis. The sibling notes in the same section get this right for time expressions (Q43/Q44: `sujeito + verbo + tempo`). Core note: `主语 + 动词 + 宾语` (same error, inherited).
Evidence: `svg/p8-ejercicios.svg:1` (answer text y=2085.58: `135. El sábado es la gala de los Forqué. — sujeito + verbo + objeto`); `2026-w51-es-pt.text.md:1353`; print text layer line 2451; registry Q135 note `sujeito + verbo + objeto`.

**Issue 3 — P8 note 45 makes the same copular error as Issue 2 (found by my own all-`objeto` sweep).**
`Granada será Capital Europea de la Cultura en 2031.` is copular (`será`): `Capital Europea de la Cultura` is the attribute/predicative, not a direct object; `en 2031` is the time expression. The note `sujeito + verbo + objeto + tempo` is wrong in the same way as Issue 2. Only two notes in the whole registry use `objeto` — Q45 and Q135 — and both are copular sentences. Core note: `主语 + 动词 + 宾语 + 时间` (same error, inherited).
Evidence: `svg/p8-ejercicios.svg:1` (answer text y=1564.78, continuation y=1580.44: `45. Granada será Capital Europea de la Cultura en 2031. — sujeito + verbo + objeto + tempo`); `2026-w51-es-pt.text.md:1173`; print text layer lines 2334–2335; registry Q45 note `sujeito + verbo + objeto + tempo`.

**Verdict: NOT FINAL — 3 issues.**
