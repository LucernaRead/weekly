# Proofread — round 4 (independent, 2026-12-09)

Edition `2026-w51-pt-es` (target pt, reader es), VOL.8, week Dec 14–20, 2026.
Independent round-4 full re-proofread on the RENDERED product (fresh, per SOP §8 —
not a re-check of the round-3 fix only). Method: SHA verification first; full read
of `2026-w51-pt-es.text.md` (1333 lines) end to end, Answers section included;
all 8 cards viewed; all gates re-run on the shipped artifacts; key-in-article
check redone from scratch for all 150 keys (own script, not the fix agent's
three-way check and not any earlier round's script); strip dates re-verified
with my own web searches; facts/dates re-verified (`date -d`); core-vs-edition
multiset diff read in full; Q98 + Q150 verified in SVG, both PDF text layers,
and text.md.

Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-es-r4-dec08/`
(all logs / scripts / intermediates there; nothing in /tmp).

## SHA verification (all 4 match the task sheet — checked first, before any work)

| file | bytes | sha256 |
|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 9,429,596 | `41a2d13c2c5a9e9113abe6eee81d76343baa34d8d88a5e33496b2143e31a3095` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 937,142 | `4ec7c79caa06c46f3d9efb7b4a36aeba320c36370a1b7824f1abad817c7a2a24` ✓ |
| `2026-w51-pt-es.text.md` | 52,990 | `2300de4a5f9b102043d9d4fa1d8d23721238992317d682ff87a1bec0a6154d6e` ✓ |
| `ABSTRACT.txt` | 444 | `a14ea964edcc00a3cf82acba2405647821675d7c576abbd41ab922f57976b576` ✓ |

## Round-3 fix verification (independently, on the rendered product)

Q98 plural key is in place, in all four places:

- P8 SVG `p8-avaliacao.svg`: `98. internações — internações = estancia en el hospital para tratarse`
- Print PDF text layer: same line (line 831 of the plain extraction).
- Web PDF text layer: same line.
- `2026-w51-pt-es.text.md:1229`: `98. [B2] Completar la frase — internações (internações = estancia en el hospital para tratarse)`
- Source: `content56.py` Q98 key `internações`; the P6 D stem `As ___ por covid-19 estão crescendo em dez estados.` now agrees in number. Word-bank gloss (`content56.py:126`) and bridge (`:231`) stay singular citation form, per the fix brief — correct (lemma forms; the learner inflects for agreement).

Q150 did not regress:

- P8 SVG `p8-avaliacao.svg`, y=2491.16: `150. ` + `✓` + ` ` + `Texto modelo abajo (100 palabras)` — the ✓ glyph is a real text node, not a drawing.
- Print PDF text layer, line 863: `150. ✓ Texto modelo abajo (100 palabras)`.
- Web PDF text layer: same line, same position.
- `2026-w51-pt-es.text.md:1333`: `150. ✓ Texto modelo abajo (100 palabras)`.
- Model text re-counted independently: **100 words** excluding the standalone em dash; model text present in the P8 zone.

## Independent strip-date verification (my own web searches, not the fix agent's sources)

All 7 P4 strip rows verified; strip is chronological (21.11 → 02.12 → 02.12 → 05.12 → 05.12 → 06.12 → 24.01). Weekdays confirmed with `date -d` (America/Sao_Paulo).

| strip row | independent verification |
|---|---|
| Sáb 21.11 Palmeiras 1 × 1 Flamengo | Sat 21 Nov 2026, matchday 36, title decided (OneFootball: "Flamengo drew 1–1 with Palmeiras this Saturday (21)… clinched the 2026 Brasileirão"; besoccer: "On Saturday, 'Fla' held Palmeiras to a 1-1 draw… to mathematically seal the national title"). `date -d 2026-11-21` = Saturday. |
| Qua 02.12 Flamengo 0 × 0 Chapecoense | Wed 2 Dec 2026, round 38, Maracanã, trophy lifted after the draw, Flamengo finish 82 pts (Sportradar matchday 38; OneFootball: "Flamengo drew 0–0 with Chapecoense on Wednesday (2) at the Maracanã in the final round… reached 82 points"). `date -d 2026-12-02` = Wednesday. |
| Qua 02.12 Grêmio 1 × 0 Mirassol | Wed 2 Dec 2026, round 38, Arena do Grêmio, Gustavo Martins 67'/68', Grêmio stay up (Sportradar: "Matchday 38 on Wednesday, 2 December 2026… Winner: Gremio… 1-0"; FIFA match centre "02 Dec 2026… Grêmio 1 · 0 Mirassol"; OneFootball: "beat Mirassol 1-0 on Wednesday… With the 38th round complete"). `date -d 2026-12-02` = Wednesday. |
| Sáb 05.12 Braga vence; Porto 2 × 2 Santa Clara | Sat 5 Dec 2026: Braga 3–2 Arouca ("venceu pela margem mínima" ✓) and Santa Clara 2–2 Porto (uniquescores: "SC Braga 3-2 Arouca · Sat, 5 Dec 2026", "Santa Clara 2-2 FC Porto · Sat, 5 Dec 2026"; Sportradar: "Santa Clara Azores vs FC Porto… Saturday, 5 December 2026… Final: 2-2 draw"). `date -d 2026-12-05` = Saturday. |
| Sáb 05.12 Benfica 4 × 0 Nacional | Sat 5 Dec 2026, Primeira Liga matchday 13, 15:30 WET, Pavlidis hat-trick (Sky Sports live commentary dated 05.12.2026: "Match ends, CD Nacional 0, Benfica 4"; sportmetrics: "Kick-off Saturday 5 December 2026, 15:30 UTC… Benfica won 4–0 away at Nacional"; Wikipedia 2026–27 S.L. Benfica season: "5 December 2026… Nacional 0–4 Benfica"). `date -d 2026-12-05` = Saturday. |
| Dom 06.12 Palmeiras 2 × 1 Grêmio (Copa) | Sun 6 Dec 2026, Copa do Brasil final, Mané Garrincha, Flaco López (pen.) + Jhon Arias first half, Wallace second, ~67,072, first single-leg final, penta (Sportradar: "Final on Sunday, 6 December 2026… Winner: SE Palmeiras SP, 2-1"; insideworldfootball: "A crowd of 67,072… on Sunday, December 6. Palmeiras beat Grêmio 2-1 to win the cup for the fifth time"). `date -d 2026-12-06` = Sunday. |
| Dom 24.01 Supercopa 2027 (prévia) | Sun 24 Jan 2027, CBF calendar, Flamengo (league champion) × Palmeiras (Copa champion) (OneFootball: "According to the CBF calendar, the Super Cup is scheduled for Sunday, January 24, 2027"; "Palmeiras beat Grêmio 2–1, won the Copa do Brasil and will face the Brazilian champion on January 24"). `date -d 2027-01-24` = Sunday. Labelled `(prévia)` — venue/time not yet announced, correctly left as a preview. |

In the P4 SVG, `Qua 02.12` occurs 2×, `Sáb 05.12` 2×, `Dom 06.12` 1× (Copa row only) — the two wrong `Dom 06.12` dates are gone.

## Gates re-run (all on the shipped artifacts)

| gate | result |
|---|---|
| `freeze.py baseline` (edition rebuild) | rc=0. **8/8 SVGs byte-identical** (incl. new p4 `4359bf31…` and p8 `994bf44e…`). Shipped SVGs unchanged by the run. |
| `freeze.py diff` vs true core rebuild (`scratch-fanout-pt-es-dec08/core-rebuild/svg`) | rc=0. P1 +28/−26, P2 +29/−29, P3 +37/−38, P4 **+31/−31**, P5 +33/−33, P6 +22/−22, P7 +36/−38, P8 **+186/−186**. Added CJK = 1 (the single U+3000 separator, same as R1/R2/R3). Diff vs shipped `core-pt/svg` is identical (same counts) — the shipped core p8 no longer diverges from the true core. |
| freeze removed strings, read in full (403 multiset entries) | Every removed string is explanation-layer (furniture, bridges, glosses, captions, instr labels, PT answer notes) — no article text, headline, stem, or key removed. P4 removed includes `Dom 06.12` ×2 (the two old wrong dates); P4 added includes `Qua 02.12` ×1 and `Sáb 05.12` ×1 (the two new dates). P8 removed includes the core's old Q98 `98. internação — internação = ficar no hospital para tratamento` (singular — the deliberate change) and the core's Q150 PT note; P8 added is the Spanish translation with the plural key. |
| `p8.py extract` (edition P8 SVG) | noted set **150/150**, rc=0. |
| `p8.py compare` vs true core P8 | **CLEAN**, missing=[], extra_count=0, **keydiff=[98]**, rc=0. |
| `p8.py compare` vs shipped core P8 | **CLEAN**, missing=[], extra_count=0, **keydiff=[98]**, rc=0. keydiff=[98] is the DELIBERATE documented deviation (Q98 plural); no other keydiff. |
| `occlusion_audit.py` (real audit, not --selftest) | selftest OK (all 6 classes fired), **0 flags**, rc=0. |
| `boxtitle_check.py` | 20 titles, 226 body lines, **0 DEFECT, 0 OBSERVE**, 0 marginal, rc=0. |
| `spill_sweep.py` | 31 boxes, 68 candidates, **0 SPILL**, 68 OBSERVE, rc=0 (same 68 adjacent-label observes as R3, no spill). |
| `pdftotext` print vs web | **byte-identical, 50,058 bytes each** (plain extraction; 105,633 bytes each with `-layout`). Both PDFs 8 pages, 1462.5×2025 pt. |
| P8 true last baseline (SVG text-node max y excl. footer y≥2624; PDF span origins excl. footer) | SVG **2554.37** (`114. A — El 13.º se paga en dos cuotas: noviembre y diciembre.`) / PDF **1915.78 pt**, footer at 1968.0 pt → clearance 52.22 PDF pt. Q150 baseline SVG 2491.16. Min font whole doc **10.125 pt** (floor 9.75 pt). Unchanged from R3. |
| D2 (CJK↔Latin boundary / glued tokens) | `→ ___` ×7 in print text, all with spaces. All 26 `→` nodes in the SVGs are standalone arrow glyphs (level badges `A2→B1`/`A2→B2`, P7 grammar chains, P8 build arrows) — no glued tokens; the "unspaced" hits in plain-text extraction are the badges plus line-wrap artifacts. U+3000 separators extract as spaces in the PDF text. |
| `gates_core.py` (PT-core gate, re-run on this fan-out) | rc=1 with exactly the **4 known false FAILs** (same as R3); each Spanish equivalent verified independently below. All other checks PASS, incl. same-baseline ink collisions = 0, page-frame ink crossings = 0 (min margins L/R/T/B = 47.0/46.9/36.0/32.0), P6 chart-label coverage 0.0, gloss headwords 0 missing, P7 quotes 8/8 with page tags, images + credits 5/5, P1 headline 30 chars (≤56). |

### gates_core.py — the 4 FAILs are false (Spanish equivalents verified by me, gate's own PIL method)

1. **P1 VOL.8 + week dates** — gate looks for PT `14 A 20 DE DEZEMBRO DE 2026`. Edition P1 carries the correct Spanish `14 A 20 DE DICIEMBRE DE 2026` (1×) + `VOL. 8`; the PT string occurs 0 times.
2. **footer+page line 8/8** — gate looks for the PT footer furniture string. Edition footer `Página N de 8` occurs exactly once on each of the 8 pages (verified per page in the SVGs).
3. **P1 top-strip gap ≥ 40px** — gate measures the PT centre string, absent here. Re-measured on the Spanish strings with the gate's own PIL method: centre `CADA SEMANA EN PORTUGUÉS` ink ends x=880.4, right `14 A 20 DE DICIEMBRE DE 2026` ink starts x=1546.3 → **gap 665.9 px** (≥40).
4. **readers corner disclosure** — gate looks for the PT disclosure verbatim. Edition P7 carries the Spanish disclosure verbatim: `Nota de la redacción: las cartas reales y los mejores textos del VOL.7 no llegaron antes del cierre — queda el ejemplo, y la promesa pasa al VOL.9.` (PT disclosure occurs 0 times.)

## Key-in-article check — all 150, redone from scratch

Script `keycheck150-r4.py` (in my scratch, written fresh for R4 — not the fix
agent's three-way check, which checked only 64 keys, and not any earlier
round's script). Article zone = body before `## Answers` with EXERCISE/MATCH
lines removed; MCQ/match letter keys resolved to their option/definition text
(match letters resolve by definition position in the group, so the shuffled
P8 F group b/a/c/d is handled); numbers checked as digit sequences; words
checked accent-insensitive exact or by stem-prefix conjugation rule against
the stem-supplied infinitive; sentence keys by content-word coverage.

- Parsed exercises: 150 (138 EXERCISE + 12 MATCH-pairs). Parsed answers: 150, numbers continuous 1–150.
- Mechanical PASS: 136/150. Flags: **14/150**, each adjudicated below — all correct, none a defect.
- Q150 model: **100 words** (excl. standalone em dash), present in the P8 zone.
- Gloss headwords: 30 checked, 0 missing from the body.

Flag adjudications (all correct):

- Q54 `c` → `descer para a Série B` — `descer` is the paraphrase of `cair`; the article says "Botafogo e Internacional caíram para a Série B" and the P4 gloss defines `cair` as "bajar a la Série B". Correct.
- Q55 `d` → `vencer por muitos gols` — paraphrase of `goleada`; the article says "o Benfica goleou o Nacional por 4 a 0". Correct.
- Q80 Verdadeiro — Fuvest phase 2 has two days: "No domingo, 6… Hoje, segunda, 7, é o segundo dia". Correct.
- Q81 Falso — reaplicação is "só para quem teve o pedido aprovado pelo Inep". Correct.
- Q82 Falso — Primavera Sound was "no sábado, 5, e no domingo, 6", not only Saturday. Correct.
- Q112 `B` → `estrear` — future subjunctive after `quando`, per the P7 B2 rule ("Depois de «quando», «se» e «quem», o futuro pede o subjuntivo"). Correct.
- Q126 `A` → `quatro velas` — the body uses singular `vela` throughout; the wreath has four Sundays (29 Nov, 6, 13, 20 Dec) and the answer note spells out "tres moradas y una rosa". Correct.
- Q128 `C` → `um desenhista` — correct by elimination (A `jogador`, B `compositor` are factually wrong) and by fact (Nast the illustrator; the core's own note calls Nast `o desenhista`). Correct.
- Q130 `B` → `confere o resultado da Unesp` — the C-section story narrates it in the past ("ele conferiu o resultado"), but the whole Q129–132 option set uses uniform present tense (`mora` / `confere` / `vai` / `acende`); the content is the right one. Correct.
- Q138 `«Duna» vai estrear na quinta.` — correct `vai + infinitivo` future; the stem verb is `estreia`. Correct.
- Q140 `O verão começará na segunda, 21.` — correct future of `começar`; the stem gives `começa`. Correct.
- Q141 `b` → `a primeira exibição de um filme` — correct paraphrase of `estreia` (P1 gloss: "estreia — la primera exhibición de una película"). Correct.
- Q142 `a` → `o salário extra de dezembro` — correct paraphrase of the 13º. Correct.
- Q149 `A` → `obrigado` — formulaic `Muito obrigado!` reply to `Bom filme!`; correct by language use.

## Full-text read + Spanish-layer check

- Read the full `.text.md` end to end (P1–P8 + 150 answers). Portuguese article text, headlines, stems, keys: no spelling/accent/punctuation defects found; 8/8 `FRASES DA SEMANA` quotes verbatim from this issue's own articles with correct page attributions (P1, P1, P2, P3, P4, P5, P6, P7).
- Spanish explanation layer read as Spanish: bridges, glosses, instr labels, type names, E VOCÊ? boxes, P7 Readers' Corner + disclosure, P8 bridge, ANSWERS subtitle, `— Página N —`, footers — all natural Spanish.
- Answers re-verified against stems/articles while reading: all 150 answers are correct against their stems and the articles (incl. Q123 quina — Mega da Virada prize goes to the quina when nobody hits six numbers; Q126 four candles / three purple + one pink; Q137–140 tense rewrites; Q141–144 match keys b/a/c/d).
- TO-FILL: 1, carried over in source (`content34.py`) and in the rendered P3 (`[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`); ceremony Dec 9 is after the Dec 7 press time — correctly left open.

## Facts & dates

- Weekdays re-verified with `date -d` (America/Sao_Paulo) for the dated claims: Nov 19 Thu, Nov 21 Sat, Nov 29 Sun, Dec 2 Wed, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 31 Thu, Jan 1 2027 Fri, Jan 18 2027 Mon, Jan 24 2027 Sun, Jan 26 2027 Tue, Jan 27 2027 Wed — **all match the printed weekday labels**.
- Summer start independently checked: December solstice Mon 21 Dec 2026, **17:50 BRT** (20:50 UTC) — timeanddate (Florianópolis: "Dec 21 5:50 pm BRT") and timejones ("December solstice · Monday, 21 December 2026, 17:50 · Summer begins"). The printed "O verão começa na segunda, 21, às 17h50" is exact.
- Strip facts (above) all match the printed text. Other facts re-checked against the R2/R3 fresh-source verification (Palmeiras 2–1 Grêmio Dec 6, penta 1998/2012/2015/2020/2026, ~67,072 crowd, one player sent off; Flamengo 82 pts, title decided Nov 21, trophy after 0–0 Chapecoense Dec 2; Botafogo + Internacional relegated, Grêmio saved; Mega da Virada prize > R$ 1 bilhão, draw Fri Jan 1 2027 11h, simple bet R$ 6.00; Bolsa Família unified Dec 10, minimum R$ 691; Fuvest 8.147 vagas) — all still match the printed text; no fact changed in the fix (the fix touched only the Q98 line and the P4 strip).
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, real topics (Dunesday, 13.º, Mega da Virada, Palmeiras penta, Flamengo, Fuvest, covid), 150 exercises, A2–B2, answers p.8. Correct.
- Core-pt untouched: core content files last modified Dec 7 (pre-fix); only this edition's `content34.py` / `content56.py` changed Dec 9 00:32 (FIX3) and `content8.py` Dec 8 23:30 (FIX2 Q150).

## Visual check — 8/8 cards viewed (post-fix render)

P1: masthead + Spanish kicker/tagline, lead, gloss line, Washoe photo + Spanish caption, quiz with Spanish bridge, footer `Página 1 de 8` — clean. P2: gloss box, E VOCÊ? in Spanish, timeline, `Relaciona cada palabra` on one line — clean. P3: TO-FILL visible in article, concert photo + Spanish caption, Advent box — clean. P4: timeline table reads Sáb 21.11 / Qua 02.12 ×2 / Sáb 05.12 ×2 / Dom 06.12 (Copa only) / Dom 24.01 (prévia), chronological, press-time note present — clean. P5: library photo + Spanish caption, V/F `Responde` labels, `8.147 vagas` legible — clean. P6: 50.4%/49.6% chart, timeline box, Q98 stem `As ___ por covid-19 estão crescendo em dez estados.` — clean. P7: three language columns with Spanish bridges, Nast image + Spanish caption, ERROS COMUNS `→` corrections, FRASES DA SEMANA attributions tight to quotes and in-column, VOL.9 band — clean. P8: exercises A–H, 2-line bridge, model text + Copacabana photo + Spanish caption, answers 150/150 with `— Página N —` headers, **Q98 line visibly reads `98. internações — internações = estancia en el hospital para tratarse`** and **Q150 line visibly reads `150. ✓ Texto modelo abajo (100 palabras)`**, footer `Página 8 de 8` intact, answers end well above footer — clean.

## Issues

None. 0 issues.

## Notes (not issues)

- KIT staleness: `WEEKLY-KIT.md` header/measurements still list pre-FIX2 SHAs and sizes (print 9,429,425 B / web 936,818 B). The correct post-FIX3 SHAs are recorded in `FIX3-LOG.md` §4 in the same directory. The edition artifacts themselves are correct; only the KIT's numbers need refreshing someday. (Same note as R3.)
- FIX2-LOG.md quotes the new Q150 line with "abaixo" (the core's Portuguese form); the artifact actually prints/exports Spanish "abajo". The artifact is right per the translation design; only the log's quotation is off by one word. (Same note as R3.)

**Verdict: FINAL — 0 issues.**
