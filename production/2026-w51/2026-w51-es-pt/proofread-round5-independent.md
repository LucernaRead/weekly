# Independent proofread — round 5 — 2026-w51-es-pt (build 10)

- Edition: **2026-w51-es-pt** (Spanish target text, Portuguese explanations), build 10.
- Proofreader: independent round 5, from scratch. The builder's claims were not taken on trust; every gate below was re-run by me.
- Date: 2026-12-08.
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-pt`
- Scratch / logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-pt-r5-dec08`
- SOP: production SOP §8. Python only `tools/venv/bin/python`. No git touched; no commit/push/lint/Discord; no other edition/week/core touched; edition files not modified (hashes re-verified unchanged at the end of this round).
- Cards viewed: all 8 (`cards/p1-portada.png` … `cards/p8-ejercicios.png`) in full. No overflow, overlap, truncation, or footer intrusion seen on any page.
- Scope: build 10 fixes the round-4 Stranger Things issue with a one-year-anniversary reframe; this round re-verifies that reframe item by item, re-runs every gate from scratch, reads the full text end to end, and fresh-checks the Stranger Things dates against my own 2026-12-08 web searches (not the builder's or core's citations). The fresh check + the item-by-item sweep caught two remaining defects (§10) that the reframe did not propagate to: the Q69 answer note still carries the wrong weekday, and the Q78 stem still presupposes the finale is upcoming.

## 1. Verified hashes (all match the build-10 claims)

| Artifact | SHA-256 | Size |
|---|---|---|
| Print PDF `La-Lucerna-VOL8-es-pt.pdf` | `538b655a0cc1e0673bd4cd72830c23127ea6e3d85b9f07b741f02f29d1493410` | 256,960 B, 8 pages, 1462.5×2025 pt |
| Web PDF `La-Lucerna-VOL8-es-pt-web.pdf` | `5d4a6d82f08479cbd907a256de254fd56a37d25f16cbe0dd2cd3cb14d3dba576` | 276,197 B, 8 pages, 1462.5×2025 pt |
| Text export `2026-w51-es-pt.text.md` | `933ed943137c33ecdcc7b1c3abcd68a6ec7de8f6a78bc64af4275d61d8c868f7` | 53,533 B, 1,383 lines |
| `ABSTRACT.txt` | `096ad279347eb0d09ffaa5dae6d36d98f9f756b9abd1fbc87164b6ea6d12313f` | 294 B (unchanged) |

SVG sha256: p1 `3b845b1214f1c902`, p2 `d3ff71be986416a6`, p3 `812ca874910dcb16`, p4 `9e6c205ef33410ca`, p5 `6b9d05ca04cf50f7`, p6 `51a5219d754f3a0e`, p7 `0bb604718f53d45a`, p8 `a1b3076b5a57aefd`. All 8 match KIT §9 (build 10). p1–p4, p6, p7 byte-identical to the build-9 hashes in the round-4 report; only p5 and p8 changed, as claimed. Edition hashes re-verified unchanged after every gate run (all of which ran against my scratch runcopy, never the edition dir).

## 2. Build-10 reframe verified (round-4 Issue 1 — FIXED except §10)

All five changes confirmed in `content56.py` (diff vs the builder's `content56.py.build9.bak` shows exactly these), in the SVGs, in text.md, in both PDF text layers, and on the rendered P5 card:

| # | Item | As printed (build 10) |
|---|---|---|
| 1 | Article para | "hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2 … El volumen 1 se había estrenado el 26 de noviembre … El capítulo final, el miércoles 31 de diciembre, también en cines en Estados Unidos. … ¿qué pasó con Once y con Vecna?" (text.md:603) |
| 2 | Fact box | "25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año(«Stranger Things», volume 2, na quinta-feira, 25 de dezembro, há um ano)" (text.md:613) |
| 3 | shb | "el viernes 25 vuelve «Stranger Things», un año después." (text.md:623) |
| 4 | etvous + PT gloss | "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?" / "Vês «Stranger Things» outra vez no dia 25 ou esperas pelo final?" (text.md:631/:633) |
| 5 | Q68 stem + PT key gloss | "El volumen 2 de «Stranger Things» se estrenó el..." / "O volume 2 de «Stranger Things» estreou a 25 de dezembro", key B unchanged (text.md:649/:1219) |

text.md diff vs build 9 (`text-build9.md` in the fix scratch): exactly 7 changed lines — the five items above plus the Q68 answer note (:1219). Nothing else. P8 SVG text-element diff vs build 9: exactly one element changed (the Q68 note, "chega" → "estreou"); 441/441 elements otherwise identical. P5 SVG text-element diff vs build 9: only the five items' reflow fragments (19 out / 22 in, all reflow of the same five strings). p1–p4, p6, p7 byte-identical to build 9 (cmp vs the round-4 runcopy).

Old strings occur 0× in text.md, both SVGs, and both PDF text layers: "el viernes 25 de diciembre llega", "jueves 31 de diciembre", "¿qué pasará con Once", "na sexta-feira, 25 de dezembro)". The remaining "viernes 25" (shb, text.md:623) is the Dec 25, 2026 rewatch — Friday is correct there (see §8).

Keys preserved as designed: Q68 B, Q69 C, Q76 "viendo", D Q81 "Verdadero", Q120 B — all verified in the registry, in the printed P8 answers, and in the print text layer (keycheck §3: KEY DIFFS 0).

## 3. Gates re-run by me (in my scratch dir)

**No edition-local `checks.py` exists for this edition** (confirmed by `ls`/`find` in the edition dir and in `tools/` — no `checks.py` anywhere in either). There is therefore no "checks.py PASS" to report. The KIT does not cite one. The tools I actually ran, and what each returned:

- **`run.py`** in a scratch copy (`runcopy`, `assets/` copied in): rc=0, **TOTAL 150**; by page 10/18/18/18/18/18/12/38; by level A2 48 / B1 74 / B2 28; by type Completar frases 47, Múltipla escolha 52, Emparelhamento 16, Construir frases 7, Transformar frases 6, Verdadeiro ou falso 4, Completar o texto 13, Traduzir 4, Redação 1; MODELO 99 words (recounted independently: 99); 0 FLOW OVERFLOW / HEAD TOO WIDE. P5-main ends y=1358 (bottom 1560), P5 col3 ends 1462.28, P5-ex ends 2406/2580; P7 col3 ends 1963.89 (= core); P8-keys flow cursor y=2562 (see §5 for the measured baseline). Scratch rebuild SVGs byte-identical to the edition SVGs (8/8).
- **`freeze.py baseline`** (core self-reproduction): rc=0, **8/8 SVGs byte-identical**; core integrity intact.
- **`freeze.py diff`** (core vs edition SVG): rc=0. Added CJK chars 6, all U+3000 full-width spaces (p2/p3/p4/p6/p7/p8 one each; p1/p5 zero). Added Latin strings **469** (p1 39, p2 49, p3 33, p4 37, p5 67, p6 17, p7 52, p8 175) — measured by me, matching the builder's 469; p5 rose 49 → 67, all reflow fragments of the five reframe items (verified from the freeze JSON: the new p5 fragments are exactly the reframed article/fact-box/shb/etvous/Q68 strings); every other page's count identical to build 9. The `--strict-cjk` run exits 1 solely on those same 6 adjudicated U+3000 separators (the log's only failure line is `STRICT-CJK FAIL: edition adds CJK characters the core does not have`).
- **`p8.py extract`**: noted set **150/150**. **`p8.py compare`** vs core P8: **CLEAN**, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] (adjudicated in §4).
- **`occlusion_audit.py`**: selftest OK (all 6 planted classes fired), **0 flags**.
- **`boxtitle_check.py`**: 31 titles, 288 body lines, **0 DEFECT, 1 OBSERVE, 0 marginal** — the OBSERVE is P2 `LA NAVIDAD EN LAS CALLES　Os mercados de Natal` (over +215 px right vs core +112 px); crop-verified in round 4, overhangs into the empty gutter, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- **`spill_sweep.py`**: 30 boxes, 78 candidates, **0 SPILL, 78 OBSERVE**.
- **`pdf_edge_scan.py`**: 8 pages, **0 TOUCH, 0 NEAR** (min distances ≥ 53.6 pt on every side).
- **`pdftotext` print vs web**: byte-identical, 50,549 B raw; `-layout` also byte-identical, 114,914 B.
- **`style_check.py <print-pdf> <svg-dir>`**: rc=0; min fonts P1 11.62 / P2 12.75 / P3 11.62 / P4 12.75 / P5 11.62 / P6 12.75 / P7 11.62 / P8 10.12 pt (identical to build 9); paper #fbfaf6 present; VOL.4/5 count 0; CJK chars in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), mismatches none; badge non-ASCII none; fills outside palette 11 colours (moth SVG colours + #cac8ba + #f4efe0/#efe8d2), same list as build 9.
- **`keycheck_es_pt.py`** (builder's script, copied to my scratch and repointed to run against my runcopy, not the edition dir): REG total 150, printed answers 150, **KEY DIFFS 0**, quotes census 8/8 (each golden sentence once in P1–P6 body and once on P7).
- **My own `three_way_check.py`** (builder's script, repointed at my scratch registry + my own `print-r5.txt`): (a) registry vs core 147/150, diff [137, 138, 150]; (b) registry vs printed PDF keys 150/150; (c) key-in-article (Completar frases first word) 32 checked, 0 missing.
- TO-FILL count in edition SVGs = 19; in text.md = 19 occurrences; all verbatim and boxed.
- Text export: 0 Chinese ideographs; 98 U+3000 furniture separators.
- Full text read: all 1,383 lines of `2026-w51-es-pt.text.md` end to end (P1–P8, articles, boxes, all exercises, all 150 answers with notes). Portuguese notes read as correct Portuguese; Spanish target text read as correct Spanish (see §8 for the adjudicated items and §10 for the two issues).

Note on method: `dump_reg.py` in my runcopy carries a hardcoded output path into the builder's scratch dir (`scratch-fanout-es-pt-dec08/registry.json`); I patched my runcopy copy to write into my own scratch instead, so the builder's file was not touched. The builder's `keycheck_es_pt.py` / `three_way_check.py` likewise hardcode the edition dir and the builder's scratch; I ran patched copies from my scratch only.

## 4. Keydiff adjudication

- **P8 compare keydiff [137, 138] — legitimate.** The two ES→PT translation exercises; keys are Portuguese sentences by design (same as W50 es-pt). Q137: stem `El martes es El Gordo.` → key `Terça-feira é o dia do sorteio de Natal.`; Q138: stem `El jueves suenan las canciones.` → key `Na quinta-feira saem as canções.`
- **Registry keydiff 150 — legitimate.** Redação note `(questão aberta; texto modelo abaixo)` vs core Chinese note — legitimate Portuguese translation of the open-writing pointer.

## 5. P8 last baseline (measured from PDF span origins + SVG, not flow cursor)

Last answer text baseline in the SVG: **y=2555.36** (`72. semifinales — semifinal = semifinal (plural)`, x=538.5, col 2). Footer rule: `<line y1=2596 y2=2596>`; clearance 2596 − 2555.36 = **40.64 px** (SVG px on the 1950×2700 canvas). Footer text at y=2624, below the rule. The flow cursor y=2562 (2 px past nominal bottom 2560) is the flow cursor, not ink. P8 bottom crop visually confirms the keys end well above the footer rule. Cross-checked from the PDF: `pdftotext -bbox` page 8 — the lowest non-footer words are the Q72 line, yMax → SVG y=2558.94 (descenders of the 2555.36 baseline); the footer words sit at SVG y≈2611.5 (yMin). Unchanged from build 9.

## 6. D1–D5 verification (geometry measured from the SVGs + visual crops)

- **D1 (40万 → 400.000) — fixed.** P1 word bank reads `400.000 — euros por décimo, El Gordo(400.000 euros por décimo)`; P8 key 3 reads `3. 400.000 — 400.000 euros por décimo`. Both visually confirmed.
- **D2 (P1 word gloss 1 line) — fixed.** P1 SVG is byte-identical to build 9 (hash `3b845b1214f1c902`), so the D2 junctions are unchanged from the round-4 verification; occlusion LINEX 0 flags. Pass.
- **D3 (P7 golden translations 1 line each, content complete) — fixed.** P7 SVG byte-identical to build 9; all 8 single lines, restored words present, old strings 0×. Pass.
- **D4 (P7 col-3 line counts match core) — fixed.** P7 SVG byte-identical to build 9; P7 col-3 ends 1963.89, exactly the core's value. Pass.
- **D5 (P1 BREVES rect 434) — fixed, 434 is correct here.** Rect x=1439.5, y=1874, height=434 → bottom 2308; quiz rule line at y=2312 → 4 px clear; last line `bajo la lluvia.` baseline y=2300.4, inside the box; crop visually confirms the last line sits inside the cream box with margin. (432 would give bottom 2306, also covering descenders to ~2305, but 434 gives the correct margin for this edition's baseline. Do NOT "fix" to 432.) Pass.

## 7. Round-2 P7 fixes and P8 notes 14/45/135 — still correct and unchanged

All three fixes confirmed in text.md, in both PDF text layers, and on the rendered P8 card:

| Fix | text.md | Print text layer |
|---|---|---|
| Q14 square: Plaza de España | :1111 `14. [A2] Completar frases — 7 (A Navideña da Plaza de España abre até 7 de janeiro)` | present |
| Q45 analysis: predicativo | :1173 `45. [B1] Construir frases — Granada será Capital Europea de la Cultura en 2031. (sujeito + verbo + predicativo + tempo)` | present |
| Q135 analysis: tempo + verbo + sujeito | :1353 `135. [B1] Construir frases — El sábado es la gala de los Forqué. (tempo + verbo + sujeito)` | present |

`objeto` occurs 0× in the whole edition (sources, SVGs, text.md, both PDF text layers). The article (:211), stem (:291) and Q24 key/note were already correct and are unchanged.

## 8. Facts fresh-checked against 2026-12-08 sources (my own searches, not the builder's/core's citations)

All dates/weekdays re-checked with `date -d` (Europe/Lisbon): Dec 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 25 Fri, 31 Thu (2026); Nov 29 Sun 2026; Dec 3 Thu, Dec 6 Sun, Dec 8 Tue, Dec 9 Wed, Dec 10 Thu, Dec 11 Fri, Dec 21 Mon; Jan 15 Fri / Jan 20 Wed / Jan 26 Tue / Jan 28 Thu / Jan 30 Sat 2027; Feb 6 Sat 2027; Oct 14 Wed 2026. Day counts: Nov 29 → Dec 23 = 24 days; Nov 29 → Jan 15–20 = 47–52 days; 176 + 174 = 350. All match the text.

Stranger Things 5, confirmed by my own web search on 2026-12-08 (Wikipedia `Stranger Things season 5`, ScreenRant, el-balad, geekchamp, soapcentral — all agreeing):

- Vol 1 (4 episodes: «The Crawl», «The Vanishing of…», «The Turnbow Trap», «Sorcerer»): **Wed Nov 26, 2025**.
- Vol 2 (3 episodes: «Shock Jock», «Escape from Camazotz», «The Bridge»): **Thu Dec 25, 2025**.
- Finale («The Rightside Up»): **Wed Dec 31, 2025**, also in US/Canadian cinemas Dec 31–Jan 1.
- `date -d` confirms: Thu 2025-12-25, Wed 2025-12-31, Fri 2026-12-25, Thu 2026-12-31.

Against this, the reframe is correct everywhere except the two items in §10. In particular: article "jueves 25 de diciembre de 2025" ✓, "miércoles 31 de diciembre" ✓, fact box "jueves … há um ano" ✓, shb "viernes 25 vuelve … un año después" ✓ (Dec 25, 2026 is a Friday; a rewatch), etvous "¿Vuelves a ver … el 25?" ✓, Q68 "se estrenó el 25 de diciembre" key B ✓, Q76 "El 25 estaremos ___ «Stranger Things»" key "viendo" ✓ (a Dec 25, 2026 rewatch), Q81 "El volumen 1 se estrenó el 26 de noviembre" Verdadero ✓, Q120 "«Stranger Things» ___ el 25 de diciembre" key B "vuelve" ✓.

Carried over from round 4 (re-checked against the text, not re-searched in this round): La Navideña (Plaza de España, to 7 Jan 2027); Plaza Mayor market (27 Nov–31 Dec, 104 casetas); El Gordo (Tue Dec 22, 9:00, Teatro Real; 2,870M €; 400,000 €/décimo); Goya nominations Tue Dec 15, 11:00; Forqué Sat Dec 19; Benidorm Fest 2027 (songs Thu Dec 17; semi-finals Tue Jan 26 / Thu Jan 28, 2027; final Sat Jan 30); 29-N election (Feijóo won Sun Nov 29, 2026; Cortes constituted Wed Dec 23, 2026; investiture Fri Jan 15–Wed Jan 20, 2027; absolute majority 176); Granada 2031 (announced Thu Dec 3); Oxford word of the year 2026 «slopaganda» (Tue Dec 1, 2026, usage up 1,300%); cinema premieres («Vengadores: Doomsday» Thu Dec 17, «Dune: Parte tres» Fri Dec 18). The three corrected grammar notes (Q43/Q44/Q45/Q135) are right; `objeto` occurs 0×. The P1 brief "La DANA del domingo 6 deja más de 100 litros por metro cuadrado" is defensible as written (provincial record points), not counted as an issue.

## 9. Adjudicated, not issues

- P2 box-title OBSERVE (+215 px overhang): visually confirmed — overhangs into the empty gutter, ends well before the `¿SABÍAS QUE…?` box, hits nothing, not clipped. Same layout pattern as the core. Not a defect.
- P5 fact-box Stranger Things entry wraps to 5 lines inside its box (build 9: 4 lines): viewed on the rendered P5 card — all five lines sit inside the cream box ("25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año(«Stranger Things», volume 2, na quinta-feira, 25 de dezembro, há um ano)"), with clear margin to the Nota box below; the box wraps entries by design and sibling entries wrap too. Renders clean. Not a defect.
- Freeze-diff tagline replacement (`LUCERNA SPANISH WEEKLY` → Portuguese footer per `tables.json`): correct.
- P8-keys flow cursor 2 px past nominal bottom (2562 vs 2560): no ink past y=2580; measured baseline clear. Not a defect.
- P8 Q64 `El Real Madrid ha terminado primero la jornada 5.` — slightly awkward Spanish, inherited from core, transformation itself correct. Not counted.
- P1 word-bank gloss attached without a space before `(` (e.g. `El Gordo(400.000 euros por décimo)`) — house style, same pattern in P2 and in the core. Not counted.
- P7 golden translation #8 uses "lugares" for "escaños" — acceptable Portuguese. Not counted.
- The Goya-gala golden translation adds "dos Goya" (not in the Spanish) — harmless clarification, not counted.
- `text.md` header lines 3–7 (`` Edition `2026-w51-es-pt` … Exported from the production source manuscript (build-dir sources) … content12.py … ``) carry a week/language code and build-file names. This is the shared export template — byte-identical wording in sibling editions — and it does not appear in the printed PDF. Per the coordinator's settled adjudication, this is a systemic template observation, NOT a defect for this single edition. Not counted; does not block.
- ABSTRACT matches the edition (El Gordo Dec 22, Christmas streets, Goya/Forqué, Liga/Taça, Benidorm Fest, investiture, 150 exercises A2–B2, all answers; Portuguese, practice framing, 294 B).

## 10. Issues

**Issue 1 — Q69 answer note still gives the wrong weekday for the finale: "quinta-feira, 31 de dezembro".**
The finale aired on **Wednesday, Dec 31, 2025** — confirmed by my own fresh search (Wikipedia: "the finale was released on December 31 [2025]"; el-balad: "Series Finale … Wednesday, Dec. 31, 2025"; `date -d 2025-12-31` = Wednesday) — and the reframed article in this same edition says so: "El capítulo final, **el miércoles 31 de diciembre**". But the Q69 answer note was deliberately left unchanged by the builder ("Deliberately NOT changed: Q69") and still reads "O capítulo final é na **quinta-feira**, 31 de dezembro, também nos cinemas dos EUA" — Thursday. Thursday Dec 31 is the 2026 date, not the 2025 finale date, so the note both states the wrong weekday for the event it describes and directly contradicts the article on the same page's facing spread. The key itself (C, 31 de diciembre) is correct and must not change; only the weekday in the note is wrong ("quinta-feira" → "quarta-feira").
Evidence: `content56.py:77` (registry note); `2026-w51-es-pt.text.md:1221` ("69. [B1] Múltipla escolha — C (O capítulo final é na quinta-feira, 31 de dezembro, também nos cinemas dos EUA)"); print text layer line 2548 (same string); rendered P8 card, answers block, "69. C — O capítulo final é na quinta-feira, 31 de dezembro, também nos cinemas dos EUA" (visually confirmed). Counter-evidence: text.md:603 (article: "el miércoles 31 de diciembre"); `date -d 2025-12-31` = Wednesday; Wikipedia `Stranger Things season 5` (crawled 2026-12-02): "Original release November 26 (2025-11-26) – December 31, 2025"; episode table Vol 1 Nov 26, 2025 / Vol 2 Dec 25, 2025 / finale Dec 31, 2025. This is the one item the round-4 report explicitly cited (A69 note) that the build-10 reframe did not fix.

**Issue 2 — Q78 stem still presupposes the finale is upcoming: "Todos están ___ el capítulo final."**
Under the reframe the final chapter aired a year ago (article, text.md:603: "El capítulo final, el miércoles 31 de diciembre [de 2025]"). The Q78 gerund drill, in the present tense, says "Todos están ___ el capítulo final" — everyone *is waiting for* the final chapter — which was coherent only under the old (wrong) framing, where the finale was still to come on Dec 31, 2026. In the Dec 14–20, 2026 issue week nobody is waiting for it; it aired a year ago. The key ("esperando", the correct gerund of esperar) is fine; the stem sentence itself is temporally incoherent with the reframed article. (Contrast Q76, "El 25 estaremos ___ «Stranger Things»", which the reframe correctly leaves as a future rewatch, and Q120, "«Stranger Things» ___ el 25 de diciembre" key B "vuelve", likewise a rewatch.)
Evidence: `content56.py:101` ("Todos están ___ el capítulo final. (esperar)"); `2026-w51-es-pt.text.md:679` ("EXERCISE: Todos están ___ el capítulo final. (esperar)"); rendered P5 card, section C, "78. Todos están ___ el capítulo final. (esperar)" (visually confirmed); answer note text.md:1239 ("78. [B1] Completar frases — esperando (esperar → esperando)"). Counter-evidence: text.md:603 (article: finale "hace un año … el miércoles 31 de diciembre").

**Verdict: NOT FINAL — 2 issues.**
