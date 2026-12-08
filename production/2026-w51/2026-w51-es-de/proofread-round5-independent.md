# Independent proofread — round 5 — W51 es-de, build 6 (Stranger Things reframe)

- Edition: `2026-w51-es-de` (Spanish text, German explanations), build 6.
- Proofreader: independent (did not build or fix this edition).
- Date: 2026-12-08. Scope: full SOP §8 independent proofread round from scratch.
- Prior verdict: build 5 was FINAL by independent round 4 (`proofread-round4-independent.md`);
  that verdict does not stand in substance — build 5 presented the «Stranger Things»
  season-5 release as arriving in December 2026. Build 6 applies the 7-item reframe.
- My scratch: `hidden_files/w51/scratch-proof-es-de-r5-dec08/` (created by me — the
  named scratch dir did not exist). Build-5 baselines used: `text-build5.md` and
  `registry.json` in `scratch-fix-es-de-stranger-dec08/`, and the round-4 proof
  scratch `scratch-proof-es-de-r4-dec08/` (`svg-hashes-final-r4.txt`, `registry.json`).
- I fixed nothing in the edition; no commit/push/lint/Discord.

## 1. SHAs, sizes, build-5 diff — all verified

Measured with `sha256sum` / `stat` on the shipped files (edition dir):

| file | bytes | sha256 | claim |
|---|---|---|---|
| `La-Lucerna-VOL8-es-de.pdf` (print) | 259,273 | `6b8179a97b6afbcdc1c0eed51fc9f0aae6496d7fae3d45b24b57ddde4675059e` | match |
| `La-Lucerna-VOL8-es-de-web.pdf` (web) | 278,460 | `9bcc3f5d8d63d5230285dbadd712652c070a47abd1da2e309c27c80d8a4ee12b` | match |
| `2026-w51-es-de.text.md` | 53,366 | `093a535c1f66bdb1e56ca92585c7f674a5117831740b99210bd702fcb89cc3e8` | match |
| `ABSTRACT.txt` | 378 | `2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe` | match, unchanged |

SVG hashes (measured): p1 `fc9e5ebf…`, p2 `a922e9a0…`, p3 `010cdc6d…`, p4 `47037477…`,
p5 `0a17343d…`, p6 `40c0cc5b…`, p7 `a08f6466…`, p8 `16e14f97…` — all match
`shas-build6.txt` in full. Against the build-5 hashes in
`scratch-proof-es-de-r4-dec08/svg-hashes-final-r4.txt`: p1–p4/p6/p7 byte-identical;
only p5 (`94f70df2…` → `0a17343d…`) and p8 (`aeaafdab…` → `16e14f97…`) changed.

`diff` of `2026-w51-es-de.text.md` vs `text-build5.md`: exactly 9 lines changed —
text.md:605 (article para), :615 (fact box), :625 (shb), :633 (etvous stem),
:635 (etvous gloss), :651 (Q68 stem), :681 (Q78 stem), :1221 (Q68 note), :1223
(Q69 note). No other line differs.

Registry diff vs build 5 (my comparison of the round-4 `registry.json` against the
build-6 `registry.json` in the fix scratch): exactly two entries differ, both notes
only — Q68 (`„Stranger Things“, Band 2, ab 25. Dezember` →
`„Stranger Things“, Band 2, erschienen am 25. Dezember 2025`) and Q69
(`Finale am Donnerstag, 31. Dezember, auch in US-Kinos` →
`Finale am Mittwoch, 31. Dezember, auch in US-Kinos`). All 150 keys identical
(n sets equal, no key changed).

Reproducibility (extra check I ran): `run.py` in my own scratch copy of the
edition regenerates all 8 SVGs byte-identical to the shipped ones (same 8 SHAs).

## 2. The seven reframe items — verified in source + text.md + registry + SVG + both PDF text layers

Weekdays verified with `date -d`: 2025-12-25 Thursday, 2025-12-31 Wednesday,
2026-12-25 Friday, 2026-12-17 Thursday, 2025-11-26 Wednesday.

Spanish strings are verbatim identical to the proven es-pt build-11 pattern
(checked against `2026-w51-es-pt/content56.py` and `2026-w51-es-pt.text.md`:
article para, fact-box Spanish, shb, etvous stem, Q68 stem, Q78 stem all 1× in
both editions). German glosses are reworded in-edition style; I checked them
for the same facts, not the same words.

1. **Article para** — `content56.py:24`, text.md:605, P5 SVG (reconstructed in flow
   order, lines 39–53 of my SVG text dump, byte-equal to text.md:605), raw PDF
   dump lines 648–661 (reconstructs exactly; split only by the column break,
   col 1 bottom → col 2 top, same shape as build 5). New text:
   "hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2
   … El volumen 1 se había estrenado el 26 de noviembre … El capítulo final, el
   miércoles 31 de diciembre, también en cines en Estados Unidos. La pregunta de
   la semana: ¿qué pasó con Once y con Vecna?" Thursday 2025-12-25 ✓,
   Wednesday 2025-12-31 ✓, Vol. 1 26 Nov 2025 (Wednesday) ✓. No separate German
   gloss for the para in this edition (confirmed: no date gloss on its vocab
   line); the German "one year ago / Thursday Dec 25" lives in the fact-box
   gloss, item 2.
2. **Fact box** — `content56.py:29`, text.md:615, P5 SVG lines 64–67 (joins exactly
   to text.md:615), PDF raw dump lines 672–673: "25 — de diciembre, jueves:
   «Stranger Things», volumen 2, hace un año (Band 2: Donnerstag, 25. Dezember,
   vor einem Jahr)". Thursday ✓, "vor einem Jahr" ✓.
3. **shb** — `content56.py:39`, text.md:625, P5 SVG lines 78–80, PDF raw dump
   line 685: "Festival para unos, series para otros: el jueves suenan las
   canciones y el viernes 25 vuelve «Stranger Things», un año después."
   Dec 25, 2026 IS a Friday ✓ — rewatch framing, correct.
4. **etvous** — stem `content56.py`, text.md:633, P5 SVG lines 93–94; gloss
   `content56.py` (2 occurrences: wrap + para), text.md:635, P5 SVG lines 98–99;
   PDF raw dump lines 696, 701: "¿Vuelves a ver «Stranger Things» el 25 o
   esperas al final?" / "Siehst du „Stranger Things“ am 25. noch einmal oder
   wartest du aufs Finale?" Both occurrences present, German gloss states the
   same rewatch choice ✓.
5. **Q68** — stem `content56.py`, text.md:651, P5 SVG line 126: "El volumen 2 de
   «Stranger Things» se estrenó el... A. 26 de noviembre · B. 25 de diciembre ·
   C. 31 de diciembre". Key B unchanged (registry Q68 key `B`). Note
   (registry/text.md:1221, P8 SVG lines 314–315, PDF raw dump lines 1273–1274):
   "„Stranger Things“, Band 2, erschienen am 25. Dezember 2025" — wraps to two
   lines ("2025" alone on line 2) and renders cleanly on the P8 card, no
   collision. Dec 25, 2025 release ✓.
6. **Q69** — answer note (registry/text.md:1223, P8 SVG line 316, PDF raw dump
   line 1275): "Finale am Mittwoch, 31. Dezember, auch in US-Kinos". Finale
   Wednesday 2025-12-31 ✓. Full German December-weekday sweep of all edition
   sources (`content*.py`): every other weekday/date pair is correct and
   untouched — Dec 22 Dienstag ✓, Dec 14 Montag / Dec 20 Sonntag ✓, Dec 21
   Montag ✓, Dec 15 Dienstag ✓, Dec 19 Samstag ✓, Dec 17 Donnerstag ✓ (the
   Benidorm notes in `content8.py:25/54/72`, `content56.py:26`, `content7.py:125`
   — all correct, untouched). No other Dec 25/31 weekday note exists to be wrong.
7. **Q78** — stem `content56.py`, text.md:681, P5 SVG line 182, PDF raw dump
   line 751: "Todos estaban ___ el capítulo final. (esperar)". Key "esperando"
   unchanged (registry Q78); gloss "esperar → esperando" states nothing about
   the finale being upcoming and needs no change ✓.

**Old strings 0× everywhere** (source `content*.py`, all 8 SVGs, text.md, and
both PDF text layers in raw, layout and default `pdftotext` modes): "el viernes
25 de diciembre llega", "el jueves 31 de diciembre, también", "Todos están ___
el capítulo final", "el viernes 25 llega «Stranger Things»", "¿Ves «Stranger
Things» el 25 o esperas al final?", "Siehst du „Stranger Things“ schon am 25",
"Band 2, ab 25. Dezember", "Finale am Donnerstag, 31. Dezember",
"Band 2: Freitag, 25. Dezember", "de diciembre, viernes: «Stranger Things»",
"El volumen 2 de «Stranger Things» llega el".

**Unchanged items verified**: Q69 options/key C (registry Q69 key `C`);
Q76 "El 25 estaremos ___ «Stranger Things». (ver)" key "viendo" (text.md:677;
rewatch, Dec 25 2026 Friday — consistent); D V/F "El volumen 1 se estrenó el
26 de noviembre." key Verdadero (registry Q81, note "Band 1 ab 26. November;
die Plattform brach kurz zusammen"); P8 Q120 key B "vuelve" (registry Q120,
note "„Stranger Things“ kehrt am 25. Dezember zurück"); notes 14 ("La Navideña
bis 7. Januar"), 45 ("Subjekt + Verb + Prädikativ + Zeit"), 135 ("Zeitangabe
voran, Verb, dann Subjekt") — all unchanged from build 5.

## 3. KEYDIFF adjudication — pre-existing, unchanged, not a regression

- My re-run of `tools/p8.py compare --core-p8 … --edition-p8 … --total 150`:
  `status: CLEAN  missing=[] extra_count=0 uncertain=[] keydiff=[137, 138]`
  (core 150 noted, edition 150 noted).
- My re-run of the keycheck (own copy in my scratch, fresh in-process build):
  `REG vs CORE keys: 147/150 match; diff=[(137, 'Dienstag ist der Tag der
  El-Gordo-Ziehung.', '周二是圣诞彩票开奖日。'), (138, 'Am Donnerstag erklingen
  die Lieder.', '周四歌曲亮相。'), (150, 'Offene Aufgabe — Mustertext unten auf
  dieser Seite', '（开放题，范文如下）')]`.
- Evidence it is pre-existing and unchanged by build 6: registry entries 137,
  138, 150 are byte-identical between build 5 and build 6 (registry diff §1
  shows only Q68/Q69 notes changed); the core-es registry
  (`scratch-core-es-dec07/reg_w51.json`) holds the Chinese originals for
  137/138/150. The class is translation-type: 137/138 are the E-section
  "Übersetzen" items whose keys are the reader-language source sentences
  (German here, Chinese in the core), and 150 is the open writing-task key
  (German vs Chinese). The Spanish bodies are byte-identical to the core.
- Same pattern in siblings, same entries: es-pt build 11 (round-6 FINAL)
  `p8-compare-r6.log` reads `keydiff=[137, 138]` and its three-way check reads
  `(a) registry keys vs core: 147/150 match; diff=[137, 138, 150]` with the
  Portuguese keys; es-nl build 5 `p8-compare5.txt` also reads `keydiff=[137, 138]`.
- Finding: **pre-existing edition-vs-core difference, unchanged by build 6, not
  a regression and not a defect.** The tool's `CLEAN` label with a non-empty
  keydiff is sloppy — the label only covers missing/extra/uncertain, while the
  keydiff is printed alongside it — but that is the tool's wording, not an
  edition defect. (Observation, not an issue.)

## 4. All gates re-run by me from scratch

Tools run (all from `tools/venv/bin/python`; freeze run from `tools/` as the KIT
documents — the copied `gates.sh` in the fix scratch indeed runs freeze with
`../production/...` paths from `weekly-git` and fails with FileNotFoundError,
as the builder reported; I ran freeze from `tools/` myself, rc=0 both times):

- `run.py` (in my own scratch copy of the edition): `TOTAL 150`, 0 `FLOW OVERFLOW`,
  0 `HEAD TOO WIDE`; by level A2 48 / B1 74 / B2 28; by page 1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38; MODELO words 99. P5-main col 1 y=1244, P5 col3 ends
  1491.28, P5-ex 2406/2580, P8-keys flow ends y=2550 (bottom 2560) — all as claimed.
- `tools/freeze.py baseline` (from `tools/`): 8/8 OK, core integrity confirmed
  (shipped core SVGs unchanged by the run). `freeze.py diff`: rc=0; vs core 465
  added Latin strings / 14 CJK (all U+3000). Vs build 5 (my comparison of
  `freeze-diff-r5.json` against the round-4 `freeze-diff-r4.json`): pages 1–4,
  6, 7 string sets byte-identical; p5 differs by exactly the reframe reflow
  (23 added fragments in build 6 vs 4 in build 5 = net +19, all reframe text:
  article-para lines, fact-box lines, shb/etvous wraps, Q68 stem re-wrap
  "C. 31 de diciembre", Q78 stem); p8 differs by exactly the two note lines
  ("2025" wrap fragment + Mittwoch note). Nothing else moved.
- `tools/p8.py extract --total 150`: 150/150 noted. `p8.py compare --total 150`:
  CLEAN, keydiff=[137, 138] (see §3). Note: this edition's `gates.sh` DOES pass
  `--total 150` for p8 compare (I read it); I re-ran it with `--total 150` anyway.
- `tools/occlusion_audit.py`: selftest OK, `0 flags`.
- `tools/boxtitle_check.py`: `34 titles, 293 body lines, 0 DEFECT, 1 OBSERVE,
  1 marginal` — P2 `[TITLE] observe over=+58.0px (right) core=112.0`, inherited
  from core, edition better than core. Observation, not a defect.
- `tools/spill_sweep.py`: `30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE`.
- `tools/style_check.py` (slimmed print PDF): rc=0; badges 138 total
  (A2 42 / B1 71 / B2 25), badge mismatches none, CJK chars in visible text 0.
  (The tool prints no explicit PASS line; rc=0 with no mismatches is the pass.)
  Min fonts: p8 10.12 pt, doc min 10.125 pt — above the 9.75 pt floor.
- `tools/pdf_edge_scan.py` (edition dir): `8 pages, 0 TOUCH, 0 NEAR`
  (min distances ≥54.0 pt top, ≥56.5 pt bottom, ≥64.1 pt sides).
- `checks_esde_r5.py` (my copy of the builder's `checks_esde_fix6.py` — the
  build-5 adaptation of the es-en `checks.py`; **no edition-local `checks.py`
  exists for es-de**, so I do not claim a `checks.py` PASS): `CHECKS PASS`
  (8 golden quotes 2× each, badge, footer ×8, TO-FILL 19, no week codes/TODO/
  standalone "cover", no CJK in SVG, page lines 1–8).
- `keycheck_esde_r5.py` (my copy, fresh in-process build in my scratch):
  `REG total: 150`, `printed answers: 150 pages: [1, 2, 3, 4, 5, 6, 7, 8]`,
  `KEY DIFFS: 0`, `REG vs CORE keys: 147/150` (see §3), `QUOTES defective: 0`.
- Print vs web `pdftotext` (default mode): byte-identical, 50,149 B each
  (raw mode also byte-identical, 49,137 B each; layout mode also byte-identical).
- P8 last baseline, measured from PDF span origins (my copy of `measure_p8.py`,
  slimmed print PDF): item 150 at SVG y=2533.8 / PDF origin (1079.62, 1900.35)
  size 10.125; lowest keys text item 112 origin y=1911.54 pt; footer rule at
  1947.0 pt; footer text at 1968.0 pt. Clearance: 1947.0 − 1911.54 = **35.46 pt**
  above the footer rule. No footer intrusion.

## 5. Full end-to-end read

- Read `2026-w51-es-de.text.md` in full (lines 1–1386): all 150 exercises and all
  150 answers against the registry (keycheck REG-vs-printed KEY DIFFS 0 covers
  every key; I additionally checked every matching exercise's option letters
  against its key in the SVGs — P2 25–28 (c/a/d/b), P3 34–37 (d/c/a/b),
  P4 52–55 (b/d/a/c), P8 F-section 141–144 (c/a/b/d) — all correct).
- Arithmetic re-checked: Nov 29 → Dec 23 = 24 days ✓; Nov 29 → Jan 15/20 =
  47/52 days ✓; 176 + 174 = 350 seats ✓; 4.–7. Dezember = 4 days ✓;
  8,6 % is more than double 4,1 % (2×4,1 = 8,2) ✓; model text = 99 words
  (whitespace split, counted programmatically) ✓, within the 80–100 range.
- Weekday/date pairs re-checked with `date -d` across the whole edition
  (not just the reframe): Dec 3 Thu ✓, Dec 6 Sun ✓, Dec 8 Tue ✓, Dec 9 Wed ✓,
  Dec 10 Thu ✓, Dec 11 Fri ✓, Dec 14 Mon ✓, Dec 15 Tue ✓, Dec 16 Wed ✓,
  Dec 17 Thu ✓, Dec 18 Fri ✓, Dec 19 Sat ✓, Dec 20 Sun ✓, Dec 21 Mon ✓,
  Dec 22 Tue ✓, Dec 23 Wed ✓, Dec 25 2026 Fri ✓, Dec 31 2026 Thu ✓,
  Jan 26 2027 Tue ✓, Jan 28 2027 Thu ✓, Jan 30 2027 Sat ✓, Feb 6 2027 Sat ✓.
  No other weekday error found.
- Grammar keys spot-checked: futures (sorteará/compraré/escucharemos/tendré),
  ir+a (voy/vas/vamos/van/va), comparatives (más importante/muchísimos/peor/mejor),
  pretérito perfecto (ha sumado/ha ganado/ha empezado/ha enfrentado/ha terminado),
  gerunds (escuchando/viendo/cantando/esperando) — all correct.
- Viewed all 8 rendered cards in full (`cards/p1-portada.png` …
  `cards/p8-ejercicios.png`): no overflow, overlap, or footer intrusion on any
  page. P1 "bajo la lluvia." sits inside the beige BREVES box (Fix 4 holds).
  P5 reframe renders cleanly (article para across the column break, fact box,
  shb, etvous both languages, Q68/Q78 stems). P8 Q68 note wraps "2025" to a
  second line and reads cleanly; the keys block ends well clear of the footer.
  P7 quotes grid carries single attributions; the "LA PRÓXIMA SEMANA" band is
  clear of the footer rule.

## 6. Observations (not defects)

1. **Export header template**: the `.text.md` header (week slug, "production
   source manuscript", "## Page P1" headings) is the shared export template —
   systemic, not a defect, per the brief. One variance to record: this
   edition's header reads `# La Lucerna · VOL.8` while the other ten es-*
   siblings read `# The Lucerna · VOL.8`. It is pre-existing (build 5's
   `text-build5.md` line 1 is identical), not a build-6 change, and this
   edition's form matches the printed masthead. Not an issue.
2. **p8 compare "CLEAN" label** with non-empty keydiff — see §3. Tool wording,
   not an edition defect.
3. **P2 boxtitle OBSERVE** (+58.0 px, core +112.0 px) — inherited, edition
   better than core. Not a defect.
4. **Builder's copied `gates.sh`** runs freeze with `../` paths from `weekly-git`
   and fails with FileNotFoundError (rc=1) on the first gates run; the builder
   re-ran freeze from `tools/` (the KIT's documented cwd). I ran freeze from
   `tools/` myself, rc=0. Process note only.

## Issues

None. 0 issues found in the reframe scope or in the full re-read and gates.

**Verdict: FINAL — 0 issues.**
