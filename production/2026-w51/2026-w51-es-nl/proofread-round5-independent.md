# Independent proofread — round 5 — W51 es-nl, build 6 (Stranger Things reframe)

- Edition: `2026-w51-es-nl`, build 6. Proofreader: independent (did not build or fix this edition).
- Baseline: build 5 = round-4 proofread FINAL. Scope of build 6: the 7-item Stranger Things anniversary reframe only.
- Method: every gate re-run from scratch by this proofreader into
  `hidden_files/w51/scratch-proof-es-nl-r5-dec08/` (run5.log, checks5.txt,
  freeze-baseline5[.txt], freeze-diff5[.json], p8-extract5.txt, p8-compare5.txt,
  occlusion5.txt, spill5.txt, boxtitle5.txt, style5.txt, verify-pdfs5[.txt/.py],
  registry5.json, core-reg.json). Nothing below is copied from the builder's logs;
  builder artifacts were used only as the build-5 baseline to diff against.

## 1. File identity (SHAs re-measured)

| file | bytes | SHA-256 | matches claim |
|---|---|---|---|
| `La-Lucerna-VOL8-es-nl.pdf` (print) | 257,032 | `64883261395e183c80eacf833fdd61049a79b56f709c50cd71811197e47d8fc8` | yes |
| `La-Lucerna-VOL8-es-nl-web.pdf` | 276,165 | `a4b9401a39352c54f1ab553d72d6f97c2372f7e7dfb0cf45445b441c06a7f794` | yes |
| `2026-w51-es-nl.text.md` | 52,814 / 1,383 lines | `7e1f3c1c2af5c7be99a8d0c0076e17b6f1b60cddde782e43a05a0a2dd83cbb00` | yes |
| `ABSTRACT.txt` | — | `134c358f222b4fcf038624f1640a2987e543ae5a9a6190faf3001635384fb2c0` | yes, unchanged |

SVG hashes vs build 5 (`scratch-fix-es-nl-stranger-dec08/svg-hashes-build5.txt`):
only p5 and p8 changed — p5 `04d608fc…` → `00558e9c…`, p8 `47ca5aab…` → `44d2aa91…`.
P1–P4, P6, P7 byte-identical to build 5 (P1 identical = D2 scan clean).

`.text.md` diff vs build 5 (`text-build5.md`): exactly 9 lines —
603, 613, 623, 631, 633, 649, 679, 1219, 1221. Nothing else.

Registry diff vs build 5 (my own dump `registry5.json` is byte-identical to the
builder's `registry-build6.json`): exactly 2 entries changed — 68 (note) and 69 (note).

## 2. The seven reframe items — verified in source + text.md + registry + cards + both PDF layers

Weekdays verified with `date -d` (Europe/Madrid): Thu 2025-12-25, Wed 2025-12-31,
Fri 2026-12-25, Wed 2025-11-26. Facts fresh-checked against live sources
(Tom's Guide, Screen Rant, Dexerto, Bleeding Cool, TechRadar): Vol 1 = Nov 26,
2025, 4 episodes; Vol 2 = Dec 25, 2025, episodes 5–7, titles «Shock Jock»,
«Escape from Camazotz», «The Bridge»; finale = Dec 31, 2025, episode 8
«The Rightside Up», with limited US theatrical screenings. All match the edition.

Spanish strings are verbatim identical to the proven es-pt pattern:
`content56.py` lines 24/39/51/76 byte-identical to `2026-w51-es-pt/content56.py`;
line 101 differs only in the Dutch instruction word («Vul in» vs pt «Complete»).

| # | item | source `content56.py` | text.md | registry | P5/P8 card | PDF layers (print + web) |
|---|---|---|---|---|---|---|
| 1 | article para: «hace un año, el jueves 25 de diciembre de 2025, llegó…», «se había estrenado», «el miércoles 31 de diciembre», «¿qué pasó con Once y con Vecna?» | L24 | L603 | — | P5 col 1 + col 2, reflows cleanly, ends «¿qué pasó con Once y con Vecna?» | 1× each |
| 2 | fact box: «25 — de diciembre, jueves: «Stranger Things», volumen 2, hace un año» (NL «25 december, donderdag: … deel 2, een jaar geleden») | L29 | L613 | — | P5 «BENIDORM FEST, EN CIFRAS», wraps to 4 lines inside its box | 1× |
| 3 | shb: «el viernes 25 vuelve «Stranger Things», un año después» (Dec 25, 2026 IS a Friday — rewatch framing) | L39 | L623 | — | P5 «BENIDORM O SERIES», clean | 1× |
| 4 | etvous: «¿Vuelves a ver «Stranger Things» el 25…?» (NL «…op de 25e opnieuw…») | L51/52/58 | L631/633 | — | P5 «¿Y TÚ?» + Dutch gloss, clean | 1× |
| 5 | Q68 stem «llega el…» → «se estrenó el…», key B unchanged; note «kwam uit op 25 december 2025» | L75/76 | L649, L1219 | entry 68: key B, note updated | P5 Q68 stem clean; P8 answer «68. B — …kwam uit op 25 december 2025» one line | 1× |
| 6 | Q69 note weekday «donderdag 31 december» → «woensdag 31 december» (finale was Wednesday) | L77 | L1221 | entry 69: key C, note updated | P8 answer «69. C — Laatste aflevering: woensdag 31 december, ook in de VS-bioscoop» two lines, no overlap with 70 below | 1× |
| 7 | Q78 stem «Todos están ___» → «Todos estaban ___», key «esperando» unchanged | L101 | L679 | — (stem not stored; key unchanged) | P5 «78. Todos estaban ___ el capítulo final. (esperar)» clean | 1× |

Old strings 0× everywhere (source `content*.py`, all 8 SVGs, `.text.md`, both PDF
text layers, whitespace-normalised PyMuPDF check): «el viernes 25 de diciembre
llega», «el jueves 31 de diciembre, también», «Todos están ___ el capítulo final»,
«donderdag 31 december», «komt uit op 25 december».

UNCHANGED, verified: Q69 options/key C (`text.md:1221`, registry 69, P5 card);
Q76 gerund «viendo» (`text.md:1235`, registry 76, P5 card «El 25 estaremos ___
«Stranger Things». (ver)»); D V/F Vol 1, registry 81 key «Verdadero», note
«Deel 1: 26 november; platform liep even vast» (`text.md:687`, P5 card Q81);
P8 Q120 key B (`text.md:1323`, registry 120, P8 card «120. B — «Stranger Things»
keert terug op 25 december»); notes 14/45/135 intact at `text.md` lines
1111/1173/1353 («7», «onderwerp + koppelwerkwoord + naamwoordelijk deel + tijd»,
«Tijd vooraan, werkwoord, dan onderwerp»).

## 3. KEYDIFF ADJUDICATION — pre-existing, unchanged, NOT a regression

- `tools/p8.py compare --total 150` re-run by me: `status: CLEAN missing=[] extra_count=0
  uncertain=[] keydiff=[137, 138]` — byte-identical to the build-5 round-4 file
  (`scratch-proof-es-nl-r4-dec08/p8-compare4.txt`).
- Registry keydiff vs core re-computed by me from my own dumps
  (`registry5.json` vs `core-reg.json`, dumped from `core-es` sources):
  `[137, 138, 150]` — identical to build 5's own `gates5.log:43`.
- Registry entries 137/138/150 are byte-identical between build 5 and build 6
  (the registry diff is exactly entries 68/69 — see §1).
- Nature of the differences (core keys read from `core-reg.json`):
  - 137: core key «周二是圣诞彩票开奖日。» (Chinese) vs edition «Dinsdag is het El Gordo.»
    — Vertalen (translation) exercise; the key IS the Dutch sentence to produce.
  - 138: core «周四歌曲亮相。» vs edition «Donderdag klinken de liedjes.» — same.
  - 150: core «（开放题，范文如下）» vs edition «(Open vraag; modeltekst hieronder)»
    — open-question marker, rendered on P8 as «✓ Zie de modeltekst… (99 woorden)».
  The core's keys are in the core's reader language (Chinese); the edition's are in
  Dutch by design. A translation-type key can never match across reader languages.
- Finding: pre-existing edition-vs-core differences, present in build 5, untouched
  by build 6. Not a defect. Observation (not an issue): the `p8.py` tool itself
  prints the label `status: CLEAN` while `keydiff` is non-empty — the label is the
  tool's wording, sloppy but harmless; it does not change the verdict.

## 4. Gates re-run from scratch by this proofreader

- `run.py`: TOTAL 150, 0 warnings. By level A2 48 / B1 74 / B2 28. By page
  1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38. MODELO words: 99
  (independently re-counted from `content8.py`: 99).
- `checks.py`: PASS, rc=0. All 8 golden phrases 2×; badge 1; footer 8; TO-FILL 19;
  forbidden `2026-w51`/`W51`/`TODO` 0; `cover` 0; CJK-in-SVG 0; page lines 1 each.
- `tools/freeze.py baseline`: 8/8 SVGs byte-identical; core integrity OK.
- `tools/freeze.py diff`: rc=0. Added CJK 8, all U+3000. Added Latin 470 (build 5: 450).
  Per-page JSON comparison against build 5's freeze diff: pages 1–4, 6, 7 identical;
  only p5/p8 moved, and only Stranger Things reflow fragments (the +20 is reflow
  splitting of the new strings, e.g. «Y en casa, en el sofá: hace un año, el» /
  «jueves 25 de diciembre de 2025, llegó» / «a Netflix el volumen 2 de la»).
- `tools/p8.py extract --total 150`: 150/150 noted.
- `tools/p8.py compare --total 150`: CLEAN, keydiff [137, 138] (see §3).
- `tools/occlusion_audit.py svg/`: 0 flags; selftest OK (all 6 planted classes fired).
- `tools/spill_sweep.py`: 0 SPILL, 77 OBSERVE (same as build 5).
- `tools/boxtitle_check.py`: 0 DEFECT, 2 OBSERVE, 292 body lines — both inherited
  from core (P2 «Kerstmarkten» +132.0px, core +112.0px; P5 «Cijfers» +46.7px,
  core +17.7px).
- `tools/style_check.py` (final slimmed print PDF + SVGs): rc=0. P8 min font 10.12pt
  (≥9.75pt required); CJK in visible text 0; 138 badges, no mismatches; paper
  #fbfaf6 present.
- Print/web PDF text layers (my own `verify-pdfs5.py`, PyMuPDF): byte-identical per
  page, 49,202 bytes total, SHA `dc20b97e…`; TO-FILL 19 each; old strings 0×,
  new strings 1× each, in both layers.
- P8 last baseline MEASURED from PDF span origins (print PDF, page 8): last key
  line (entry 150) y=1899.11pt — same as build 5. SVG last key line y=2532.14.
  (Footer spans sit at y=1968.0pt; the three bottom-strip spans at 1901.73–1911.54pt
  are the pre-existing word strip below the key zone, unchanged from build 5.)
- D2 scan: P1 SVG byte-identical to build 5 (see §1).

## 5. Full end-to-end read

- All 8 rendered cards viewed in full (P1–P8 PNGs): no overlap, no spill, no
  truncation. P5 reframe reflow is clean in all four places (article, fact box,
  shb, etvous) and both exercise stems (Q68, Q78). P8 Q68/Q69 notes clean.
- All 150 keys vs registry: my registry dump vs `.text.md` Answers section —
  150/150, 0 mismatches. P8 answer block read in full on the rendered card
  (entries 1–150, incl. 68/69/76/78/120/137/138/150) — matches the registry.
  (A first regex-based PDF parse produced 27 apparent diffs; all were column
  interleaving artifacts of the parser — the answers flow in 3 interleaved
  columns and wrapped lines cross columns. Each flagged entry was re-checked
  against the SVG text and the rendered card image and is correct, e.g. 61
  «ganar → ha ganado», 63 «enfrentar → ha enfrentado», 69 two-line wrap.)
- Arithmetic spot-checked: 176 + 174 = 350 escaños; Nov 29 → Dec 23 = 24 days;
  Nov 29 → Jan 15/20 = 47–52 days; model text 99 words; 400.000/125.000/50.000/
  20 euros; 2.870 millones (+98 vs 2025); 232 largometrajes; 896 canciones.
- Weekday pairs across the whole edition verified with `date -d`: Sat 2027-02-06
  (gala), Thu 2026-12-17 (Benidorm), Fri 2026-12-18 / Fri 2026-12-04, Fri
  2026-12-11 / Mon 2026-12-14, Wed 2026-12-23 / Wed 2026-12-16, Tue 2026-12-22 /
  Tue 2026-12-15, Sun 2026-12-20, Thu 2026-12-03, Sat 2027-01-30, Tue 2027-01-26 /
  Thu 2027-01-28, Mon 2026-12-21, Sat 2026-12-19, Wed 2025-11-26 (Vol 1),
  Mon 2026-12-14 – Sun 2026-12-20. All correct.
- Other pages (unchanged from build 5, re-read): P1 El Gordo lead, P2 markets,
  P3 Goya/Forqué, P4 Liga/Copa/Champions, P6 investidura, P7 lengua — no new
  issues seen; TO-FILL markers remain the core's 19 verbatim placeholders.

## 6. Systemic observation (NOT a defect, does not block)

The `.text.md` export header (week slug, «production source manuscript»,
«## Page P1» headings) is the shared export template, byte-identical in pattern
to the es-pt sibling. It is not edition content and not a defect.

## Issues

None. Observations recorded in §3 (tool's «CLEAN» label with non-empty keydiff)
and §6 (shared export template) are not defects and require no fix.

**Verdict: FINAL — 0 issues.**
