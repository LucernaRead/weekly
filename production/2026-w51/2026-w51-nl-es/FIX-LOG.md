# FIX-LOG — 2026-w51-nl-es (target=nl, native=es, VOL.8)

Fan-out of core-nl (round-3 FINAL, 0 issues). Only the Spanish explanation
layer was touched; Dutch core text (articles, titles, exercise stems) is
byte-identical — verified by verify_map.py PASS (0 unexpected / 0 missing).

## Build 1 (2026-12-08) — 5 overflows, all from Spanish being longer than Chinese

| Flow | Build 1 | Core | Cause |
|---|---|---|---|
| P1-headline | 1942/1828 OVERFLOW | 1408 | bridge +1 line, box rows +2 lines pushed the whole DE WEEK IN CIJFERS box into col 2 (column-break cascade) |
| P6-main | 1811/1560 OVERFLOW | 1544 | gloss box 251px > 208px remaining in col 2 |
| P7 col3 | 1976.0 (golden line 1937) | 1830.0 | PAS OP / HET WOORD / BRIEVEN Spanish strings +146px |
| P8-ex | 1000 (photo NOT placed) | 855 | P8 bridge 3 lines + E stems wrapping to 2 lines |
| P8-keys | 2590/2560 OVERFLOW | 2444 | 23 answer notes wrapped to 2 lines (178 key lines vs core 155) |

## Build 2 fixes (fix_build2.py, 35 counted replacements, map.json updated for 31 entries)

- F1 P1 bridge: kept at 4 lines (W50 form preserved); the fix came from F2.
- F2 P1 box rows → 2 lines each: parentheticals shortened to
  `(Buma incumple el plazo)`, `(llega el 15 de enero)`,
  `(los tres partidos)`, `(Jetten pidió consejo a Buma)` — dates dropped
  from the parentheticals because the Dutch text already carries them.
- F3 P6 gloss → 4 lines: `de minimumleeftijd mínima · de identificatieplicht
  identificarse · de helmplicht casco · de cyberaanval ciberataque ·
  de leverancier proveedor.`
- F4 P7 col3 (−175px): PAS OP notes shortened (cn1 `op … rijden, no naar …
  gaan`; cn2 `Tras una subordinada con als, el verbo va primero: wordt het
  plan.`; cn3 `stemmen va con op.`); HET WOORD Spanish shortened;
  BRIEVEN disclosure shortened; BRIEVEN height-formula string aligned to
  the already-shorter drawn string (it had counted a longer string than
  drawn — a core quirk, now consistent).
- F5 P8 bridge 3 → 2 lines: `Sin una única respuesta correcta; ver el texto
  modelo abajo.`
- F6 Q139 stem 2 → 1 line: `Las Navidades empiezan el sábado 19 de
  diciembre. → ___` (natural short form of `Las vacaciones de Navidad`).
- F7 P8 answer notes: 22 of the 23 grown notes shortened to 1 line each
  (Q3, Q11, Q15, Q22, Q23, Q33, Q42, Q63, Q64, Q69, Q81, Q82, Q90, Q94,
  Q100, Q103, Q112, Q115, Q116, Q123, Q135, Q144). Q137 keeps 2 lines: its
  key is the redirected Spanish sentence itself and cannot fit on one line.
  Q100/Q135 use the abbreviated pattern `S + V + tiempo (+ objeto)`; the
  other `Sujeto + verbo + ...` notes keep the long form, so the two shared
  map entries were NOT updated (map would misrepresent the unchanged ones).

Build 2 results: P1-headline 1408 (= core), P6-main 1544 (= core),
P7 col3 1830.0 (= core), P8-keys 2460 (≤ 2560), P8-ex 970.1 — photo still
NOT placed (needed ≤ 958, short by 12.1px; the Q139 stem saving was
absorbed by a column-break shift).

## Build 3 fix (1 counted replacement + map update)

- P8 bridge 2 → 1 line: `Sin una única respuesta correcta.` The dropped
  half (`ver el texto modelo abajo`) is already said by the Q150 note
  (`Ver el texto modelo en la sección H (98 palabras)`).

Build 3 results (build3.log): TOTAL 150 (A2 47 / B1 71 / B2 32), model
words 98, ZERO overflow warnings. All flows within bounds:
P1-headline 1408, P1-extra 2229, P1-quiz 2521, P2-feature 1160,
P2-ex 2473, P3-feature 1172, P3-ex 2526, P4-feature 1511, P4-ex 2435,
P5-main 960, P5-ex 2524, P6-main 1544, P6-ex 1926, P7-a2 1509,
P7-b1 1312, P7-b2 1279, P7 col3 1830.0, P8-ex 940 (photo placed at
1439.5, 956.3, ends 1253.8 — caption ends 10.2px above the answers rule
at 1264; no collision), P8-keys 2460.

## checks.py corrections (scratch script, not edition content)

- GOLDEN counts for the two P7 quotes fixed 2 → 1: the second occurrence
  in build 1 was the P8 stem/note, both shortened by F6/F7; the verbatim
  quote itself appears once, as required.
- GOLDEN bridge entry updated to the build-3 one-liner.
- `(ejercicio abierto, texto modelo abajo)` removed from GOLDEN: the Q150
  registry key is never printed (Escritura prints the note instead);
  verified via three_way_check (a).
- Forbidden-label scan changed to whole-word `cover`: the Dutch article
  word `covers` (P3, CLOUSEAU cover versions) is core text and tripped
  the substring scan. Core shows the same hit.

## Build 4 fixes — occlusion audit (fix_build4.py, 2 counted replacements)

Occlusion audit on build-3 SVGs found 2 flags (occlusion.log):

- O1 P2 feature title: `CUATRO PALABRAS CLAVE` (28pt) ink overlapped the
  right-anchored question `Wat hoort bij de kerstvakantie?` by
  33.4×15.5px (title ended x=1079.2, question started x=1068.8).
  Fix: title gloss → mixed case `Cuatro palabras clave` (W50 form);
  now ends x=966.2, gap 102.6px.
- O2 P7 `HET WOORD　PALABRA DE LA SEMANA` title at 23pt ended x=1957.4,
  past the page edge 1950. Fix: size 23 → 18 (verbatim W50 port,
  W50 diff content7.py:110); now ends x=1849.6, inside the column
  ending 1862.

Build 4 results (build4.log): all flows identical to build 3, zero
warnings. Occlusion re-run: **0 flags** (occlusion4.log).

## Build 5 fixes — boxtitle_check (fix_build5.py, 2 counted replacements)

boxtitle_check on build-4 SVGs found 2 DEFECT, 1 OBSERVE (boxtitle.log):

- O3 P1 box title `DE WEEK IN CIJFERS　EN CIFRAS` over by +10.2px
  (right; core −7.8px). Fix: gloss `EN CIFRAS` → `CIFRAS` (23pt kept;
  measured slack +30.6px; the Dutch already says IN CIJFERS).
- O4 P2 box title `ZO ONTHOUD JE HET　RECUERDA` over by +24.0px
  (right; core −18.0px). Fix: tsize 23 → 21 for that box only
  (22pt still −4.9px; 21pt slack +13.7px; box height shrinks 2px).
- P4 `[TITLE] OBSERVE` over=+40.5px, core=40.5 — inherited from core,
  not a defect (`SPEELRONDE 16: NOG ONBEKEND`).

Build 5 results (build5.log): TOTAL 150, zero warnings; P2-feature
flow end 1160 → 1158 (as predicted); all other flows identical to
build 3/4. Re-run gates on build-5 SVGs: **boxtitle 0 DEFECT,
1 OBSERVE** (P4 inherited; boxtitle5.log); **occlusion 0 flags**
(occlusion5.log); **freeze diff + adjudication PASS**
(freeze-diff5.log, adjudicate5.log); **checks.py PASS** (checks5.log);
spill still 1 inherited SPILL (spill5.log).

## Gates (final, build 5 + final render 2026-12-09 01:02–01:05Z)

Render: lock claimed after 457 attempts (~38 min queue), RENDER-CHAIN-OK
2026-12-09T01:05:04Z, lock released cleanly. Print
`Lucerna-VOL8.pdf` 20,274,387 B, sha256
`6046c529a2d6267129d3bff6e2ae78fad3f540718b0789e4970d3a1dda1ee246`.
Web `Lucerna-VOL8.web.pdf` 1,560,963 B, sha256
`3b40ba8c8d873ecfbfa2b9344bfe831d2644731c15898af372b0491b925581b8`.
`.text.md` re-exported after the build-5 render: 56,137 B, sha256
`1eaa14f287a06508f915398df20020518b77855bb32cd14ea1be0f8d87ccdc6b`.
ABSTRACT.txt 228 B, sha256
`84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7`.

- `run.py` TOTAL 150 (A2 47 / B1 71 / B2 32), model words 98,
  **zero overflow warnings**. Flows: P1-headline 1408, P1-extra 2229,
  P1-quiz 2521, P2-feature 1158, P2-ex 2473, P3-feature 1172,
  P3-ex 2526, P4-feature 1511, P4-ex 2435, P5-main 960, P5-ex 2524,
  P6-main 1544, P6-ex 1926, P7-a2 1509, P7-b1 1312, P7-b2 1279,
  P7 col3 1830.0, P8-ex 940 (photo placed), P8-keys 2460.
- `verify_map.py`: **PASS** — 0 unexpected / 0 missing literals; core
  layer byte-identical, map exactly applied.
- `tools/freeze.py baseline`: **8/8 SVGs byte-identical** (core
  reproduction). Freeze-diff adjudication: **PASS** (edition CJK =
  only U+3000, ×16 added; per-node digit runs 8, all owned by
  translated literals; pure-content literals 396, 2 mismatches both
  explained — `hebben meegezongen` and `identificatieplicht` counts
  differ because F7 dropped the redundant repetition of the key word
  inside the P8 note; the key itself is present once in both).
- `tools/p8.py extract`: noted set **150/150**. `p8.py compare` vs
  core: **CLEAN** (missing=[], extra_count=0, keydiff=[137, 138] —
  the two NL-stem E exercises whose keys are redirected to Spanish,
  W50 precedent).
- `tools/occlusion_audit.py`: **0 flags** (selftest 6 classes all
  fired, clean controls silent).
- `tools/boxtitle_check.py`: **0 DEFECT, 1 OBSERVE** (P4
  `SPEELRONDE 16: NOG ONBEKEND`, inherited from core, over=+40.5px
  exactly as in core).
- `tools/spill_sweep.py`: **1 SPILL, 74 OBSERVE** — the single SPILL
  is inherited from the core verbatim: P2 `WIST JE DAT?` box,
  line `lijnnummers IC, ICD en S.` 7.77px below the box bottom.
  spill_sweep on core-nl gives the identical SPILL (same box, same
  line, same +7.77px). Pre-existing core formula undercount (~8px),
  present in the round-3 FINAL core — not a fan-out defect.
- `checks.py` (edition self-checks): **PASS** — kicker, masthead,
  footer 8/8, `Página N de 8` all pages, P8 separators 1–8, 8 golden
  Spanish sentences verbatim (each 1×), forbidden-label scan OK,
  TO-FILL count = core 0.
- Print vs web text layer (`pdftotext -raw`): **byte-identical**,
  53,302 bytes each.
- Three-way check (final run on the final render): **THREE_WAY PASS**
  — (a) registry vs core 147/150, diffs exactly {137, 138, 150};
  (b) printed keys parsed 150/150, mismatch only at 150 (the
  Q150 note, expected); (c) key-in-article 43/44, missing only Q59
  `scoorde` — CORE_DESIGN (verb-conjugation exercise: the article
  contains the infinitive `scoren`, never the inflected form,
  identically in the core).
- P8 minimum font size: **10.12pt ≥ 9.75pt**, identical to core.
  P8 true last-line baseline (SVG text-node max y): **2624.0**,
  identical to core (answers last line 2551.3, identical to core).
  Print PDF: 8 pages, 1462.5 × 2025 pts.
- D2 junction re-test (crops from the final cards): P1 kicker,
  P1 masthead + moth, P1 box title `DE WEEK IN CIJFERS　CIFRAS`,
  P2 box title, P7 `HET WOORD　PALABRA DE LA SEMANA`, P8 title band
  `TOETS EN ANTWOORDEN　PRUEBA Y RESPUESTAS`, P8 photo + caption —
  all clean; U+3000 separators render as wide spaces; no trailing-
  space or junction defect. P1 masthead ink bottom ~341 vs moth top
  384.5 (43px clear); kicker at y=92 vs moth at y=384.5 — no
  collision (measured from the SVG, confirmed on the card).
- Visual check: all 8 cards read in halves (top + bottom) on the
  final render — see proofread-round1-self.md. **CLEAN**; the only
  anomalies are the two inherited core items above (P2 spill,
  P4 boxtitle OBSERVE).

## Render-queue incidents (2026-12-09 00:10–01:05Z)

- 00:10–00:12Z: lock dir existed ownerless after fanout-nl-ja logged
  "lock released 00:10:26Z" (its render completed, PDFs exist) but
  its rmdir failed, leaving an empty ownerless dir. Verified no live
  holder, no render running, last holder's own log said released —
  removed the empty dir with `rmdir` at 00:12:41Z (stale-lock
  recovery; the dir itself is the claim, and an empty ownerless dir
  from a completed release is not another holder's lock). Queue then
  drained.
- 00:14:41Z: fanout-nl-it claimed the lock (pid 33902), then died
  mid-render (render.log ends at `--- render.py ---`, no completion;
  pid confirmed dead 00:26Z and 00:30Z; its PDFs stale from Dec 8
  23:29). I did NOT touch it: the holder had been dead <30 min at
  every check, and the stale-lock rule forbids removal before 30 min.
  The queue drained on its own ~00:33Z (pt-ja-final4 claimed next);
  the orphan was cleared by someone else before my 00:57Z deadline.
- 00:20–01:02Z: my render_driver.sh polled every 5s (457 attempts)
  through a fast-moving queue (pt-ja-final4, pt-zh-tw-final,
  pt-ko-final5, pt-zh-cn-final2, pt-ru-final, nl-ja, pt-fr-r4,
  pt-es-final3, nl-fr, ko-es-slim, pt-it-final), claimed the lock
  01:02:34Z, rendered rc=0, released 01:05:04Z.
