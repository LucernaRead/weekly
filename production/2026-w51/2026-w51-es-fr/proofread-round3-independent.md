# Independent proofread — 2026-w51-es-fr, BUILD 6 (round 3)

**Scope:** full independent proofread of build 6 (Stranger Things anniversary
reframe) as rendered (shipped slimmed PDFs, checked-in SVGs, text export),
SOP §8. I did not build or fix this edition. The builder's FIX-LOG and
`WEEKLY-KIT.md` were read first and **nothing in them was taken on trust**:
every SHA, gate, measurement and claim below was re-run or re-measured
independently. Scratch (all logs, scripts, crops, card renders):
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-fr-r3-dec08/`.
Build 5 baseline for every diff: the round-2 proofreader's pristine
`run-copy` in `scratch-proof-es-fr-r2-dec08/run-copy/` (its FIX-LOG is the
pre-build-6 reference). No `checks.py` exists for this edition and none is
claimed (see §7).

## 1. SHA / size verification (all match the build-6 KIT §9 values)

| File | Bytes | sha256 | |
|---|---|---|---|
| `La-Lucerna-VOL8-es-fr.pdf` (print, slimmed) | 255,481 | `1a8f95662cde25f7e30c3eedfc8869da2368c3b5e1b958a4840cff8d60923c61` | match |
| `La-Lucerna-VOL8-es-fr-web.pdf` (web, slimmed) | 274,656 | `c993e499d733ece022a89bff2bb9c1a6ed728610a209011c4d226f4ab455d7cd` | match |
| `2026-w51-es-fr.text.md` | 53,526 | `12a2455c6ed61e6a37dc8952f93ca6eb4a824dae3fe4cb7e4e7e9b291ad58d20` | match |
| `ABSTRACT.txt` | 422 | `804a0f6b44d63e54383ea9a49879cc6d38acd750abef5dbd1e670ab596d7704d` | match (unchanged from build 5) |

SVG hashes vs build 5 (`run-copy-hashes.txt`): **only p5 and p8 changed** —
p5 `e12e4cef4f6e28aab1e6a367ef5e8a241597263e68c3db6df4100f98ac178206`,
p8 `5b248f3bcb00714d399f68b4ee3d494ae6457fea9fb037b6f7b8dee78ee557c8`;
p1–p4, p6, p7 byte-identical. Source diff vs build 5: **only
`content56.py` changed**; `content12.py`, `content34.py`, `content7.py`,
`content8.py`, `bslib4.py`, `svglib.py`, `render.py`, `run.py`, `dump_reg.py`
all byte-identical to build 5.

## 2. The seven reframe items — VERIFIED in source, text.md, SVG and both PDF layers

Weekdays re-checked with `date -d` (Europe/Madrid and Europe/Paris agree):
Thu 2025-12-25, Wed 2025-12-31, Fri 2026-12-25, Wed 2025-11-26.

- **(1) Article para** (`content56.py:24`, `text.md:605`): "hace un año, el
  jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2…",
  "se había estrenado", "el miércoles 31 de diciembre",
  "¿qué pasó con Once y con Vecna?" — all present. Line 24 is
  **byte-identical to es-pt `content56.py:24`** (Spanish verbatim per the
  es-pt pattern); lines 39, 51, 76 also byte-identical to es-pt, and lines
  29/52/58/75/77/101 differ from es-pt only in the reader-language gloss
  (French vs Portuguese) or the instruction word (`Compléter` vs
  `Complete`), as expected.
- **(2) Fact box** (`content56.py:29`, `text.md:615`): "25 — de diciembre,
  jueves: «Stranger Things», volumen 2, hace un año (volume 2, jeudi 25
  décembre 2025, il y a un an)" — present. Renders as a 5-line wrap inside
  its box on the P5 card, no spill.
- **(3) shb** (`content56.py:39`, `text.md:625`): "el viernes 25 vuelve
  «Stranger Things», un año después" — present. Dec 25, 2026 is a Friday
  (verified), so the rewatch framing is coherent.
- **(4) etvous** (`content56.py:51–52,58`, `text.md:633,635`): "¿Vuelves a
  ver «Stranger Things» el 25…?" and French gloss "Revois-tu « Stranger
  Things » le 25…" — present in both the height computation (line 52) and
  the printed gloss (line 58).
- **(5) Q68** (`content56.py:75–76`, `text.md:651,1221`): stem "se estrenó
  el...", key B unchanged, note "le 25 décembre 2025" — present.
- **(6) Q69** (`content56.py:77`, `text.md:1223`): note "Dernier épisode
  le mercredi 31 décembre, aussi au cinéma aux États-Unis", key C
  unchanged — present. **Weekday sweep:** every Dec 25/31 mention in
  `text.md` was listed (lines 207, 217, 307, 317, 359, 605, 615, 651, 653,
  669, 937, 939, 989, 995, 1107, 1221, 1223, 1325); the only weekday
  claims attached to Dec 25/31 are the two reframe items (Thu 25 Dec
  2025, Wed 31 Dec 2025) — both correct. Q68 and Q120 notes carry no
  weekday. The P2 "27 nov – 31 dic" market dates carry no weekday.
- **(7) Q78** (`content56.py:101`, `text.md:681`): "Todos estaban ___ el
  capítulo final. (esperar)" — present; key "esperando" unchanged; note
  "esperar → esperando" is tense-neutral, so no French change is needed
  (same adjudication as es-pt build 11).
- **Old strings 0×** in source, all 8 SVGs, `text.md`, and both PDF text
  layers (PyMuPDF whitespace-normalised): "el viernes 25 de diciembre
  llega", "el jueves 31 de diciembre", "Todos están ___ el capítulo
  final", "¿Ves «Stranger Things» el 25", "vendredi 25 décembre",
  "jeudi 31 décembre", "¿qué pasará con Once",
  "Regardes-tu « Stranger Things »", "El volumen 2 de «Stranger Things»
  llega el...". Two apparent hits were investigated and cleared as
  unrelated pre-existing strings, present in build 5 too: "llega el..."
  is the P3 Q32 «Vengadores: Doomsday» stem (`svg/p3-cultura.svg`,
  `text.md:405`), and "Regardes-tu" is the P4 football
  etvous gloss "Regardes-tu la Coupe…" (`svg/p4-deporte.svg`,
  `text.md:487`). Neither is a Stranger Things leftover.
- **New strings 1× each in both PDF text layers** (PyMuPDF, normalised):
  all 13 checked phrases (para ×4, fact box ×2, shb, etvous ×2, Q68 stem
  + note, Q69 note, Q78 stem) read exactly once in print and once in web.
  (Naive `pdftotext` grep reads 0 for some para phrases because of column
  interleave in extraction order; PyMuPDF span-ordered text reads them
  directly — no interleave workaround was needed.)
- **`text.md` diff vs build 5 is exactly 9 lines** (605, 615, 625, 633,
  635, 651, 681, 1221, 1223) — the seven items and nothing else.
- **Unchanged, verified:** Q69 options/key C; Q76 gerund "viendo"
  (`text.md` "El 25 estaremos ___ «Stranger Things»" — a Dec 25, 2026
  rewatch, consistent with the reframe); D V/F "El volumen 1 se estrenó
  el 26 de noviembre." key Verdadero; P8 Q120 key B "vuelve"
  (`text.md:989,1325`); notes 14 ("La Navideña de la Plaza de España",
  3 occurrences), 45 ("S + V + attribut + temps"), 135 ("Temps + V +
  sujet") byte-identical in `text.md`. The P3 "El 25 de diciembre llega
  «Puedes verlo todo»." line is a different film's Dec 25, 2026 release
  — untouched (present 1×, `text.md` and P3 card).
- Note on item (1) vs D V/F 81: the article now says "se había
  estrenado" (pluperfect, narrative past) while the V/F statement keeps
  "se estrenó el 26 de noviembre" — the stated fact (premiere date Nov
  26) is identical in both; the tense difference is narrative, not
  factual. Not a defect.

## 3. KEYDIFF ADJUDICATION — pre-existing, unchanged, not a regression

- `p8.py compare --total 150` (core-copy P8 vs edition P8): **CLEAN**,
  missing=[], extra_count=0, keydiff=[137, 138].
- Three-way registry check (own dump script on scratch copies, never the
  edition's `dump_reg.py` in place): edition vs core registry
  keydiff=**[137, 138, 150]**.
- **Determined from scratch, not rubber-stamped:** the identical
  three-way keydiff [137, 138, 150] is present in build 5 (round-2
  registries), and the core registry is byte-identical between rounds
  (my fresh core dump equals `registry-core-r2.json`). The three entries:
  137 TRADUCE, edition key "Mardi, c'est le tirage d'El Gordo." vs core
  key '周二是圣诞彩票开奖日。'; 138 TRADUCE, "Jeudi, les chansons sont
  dévoilées." vs '周四歌曲亮相。'; 150 Écrire, "Question ouverte — texte
  modèle ci-dessous sur cette page" vs '（开放题，范文如下）'. In all
  three, the "key" field itself is the reader-language rendering, so the
  edition and core keys differ by construction — the same translation-type
  class as es-nl build 6 / es-ko build 8. Build 6 changed none of them:
  edition keys are identical build 5 → build 6 for all 150 entries, and
  the registry diff vs build 5 is exactly the two notes (Q68, Q69).
  **Not a regression, not a defect.**
- **Sloppy label, stated plainly:** printing `status: CLEAN` alongside a
  non-empty `keydiff=[137, 138]` is misleading wording — the tool's own
  status word claims clean while listing differences that need the
  adjudication above. The differences are expected and documented, but
  the label should have said something like "CLEAN except expected
  translation keydiff". This is a wording sloppiness in the tool output /
  FIX-LOG record, not an edition defect, and it does not change the
  verdict.

## 4. FIX-LOG incident check — reconstruction verified

- The pre-build-6 portion (lines 1–281) of the current `FIX-LOG.md` is
  **byte-identical** to the proofreader's pristine build-5 copy
  (`scratch-proof-es-fr-r2-dec08/run-copy/FIX-LOG.md`, 281 lines).
- The file is now 496 lines; the Build 6 section (lines 282–496) is
  present and I verified its claims item by item against my own diffs:
  the seven-item descriptions match the `content56.py` diff exactly
  (lines 24, 29, 39, 51/52/58, 75–77, 101); the "old strings 0×" claim
  holds (see §2, with the two cleared false positives); the "deliberately
  NOT changed" list holds (see §2); the gate figures match my re-runs
  (§5); the SHAs match §1. No reconstruction error found.

## 5. Gates re-run from scratch (tools run)

All tools are the shared repo tools run with `tools/venv/bin/python`
(`gates.py` is W47-nl-specific and not applicable; there is no
edition-local `checks.py` — verified by `find`, none exists, and no
checks.py PASS is claimed).

- `run.py` on a scratch copy (no in-place run): rc=0, **TOTAL 150**,
  A2 48 / B1 74 / B2 28; by page P1 10, P2–P6 18 each, P7 12, P8 38;
  MODELO 99 words; **0** `FLOW OVERFLOW` / `HEAD TOO WIDE` / warnings.
  Re-run SVGs byte-identical to shipped (8/8, `run-r3.log`). A second
  run (registry dump copy) and a third run (core copy) also reproduce
  byte-identical SVGs — deterministic. Flow ends identical to build 5
  except P5-main 1179 → **1244** and P5 col3 1431.75 → **1462.28**
  (157.7 px clear of the exercises header at 1620); P5-ex 2406/2580,
  P7 col3 1963.89 (= core), P8-ex 1024/1252, P8-keys 2533/2560 — all
  unchanged, as the builder claimed.
- `freeze.py baseline` (core-es scratch copy): **8/8 SVGs byte-identical**,
  core integrity re-hash clean (`freeze-baseline-r3.log`).
- `freeze.py diff` (core SVG vs edition SVG): rc=0. Added CJK **8 total,
  all U+3000** (one per page). Added Latin strings **455** (build 5: 436;
  **+19, all on p5**: 44 → 63). Adjudication of the +19 by JSON diff vs
  the round-2 freeze JSON: 22 new added-strings, all reframe reflow
  fragments (para, fact-box, shb, etvous, Q68/Q69/Q78 stems), and 3 old
  ones gone; 16 old reframe fragments now count as removed vs the core
  (the core still carries the old wording). p1–p4/p6/p7 added-string sets
  identical to build 5; p8 only the re-wrapped Q68/Q69 key lines
  (3 strings swapped). **Spanish target text frozen except the seven
  reframe items.**
- `p8.py extract`: **150/150**. `p8.py compare` vs freeze-baseline core
  P8, re-run properly with `--total 150`: **CLEAN**, missing=[],
  extra_count=0, keydiff=[137, 138] (see §3).
- Registry three-way (own dump script): edition vs core keydiff
  [137, 138, 150] (see §3); registry diff vs build 5 exactly two entries
  (Q68 note + Q69 note); Q78's stem is not in the registry. `text.md`
  key lines vs registry: **150/150, 0 mismatches** (key + note
  containment). All 150 registry keys/notes are present in both shipped
  PDF text layers modulo extraction spacing around "→" (e.g. the PDF
  renders "sumar→ ha sumado" where the registry stores "sumar →
  ha sumado"; the same spacing artifact exists in build 5's PDFs —
  verified against `print-r2.txt`; key 150's registry label vs the
  printed "✓ Voir le texte modèle…" line is the same as round 2).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**.
- `boxtitle_check.py`: 34 titles, 285 body lines, **0 DEFECT, 2 OBSERVE**,
  0 marginal. Both observes inherited from the core: P2 'Les marchés de
  Noël' over +202.0px (core +112.0px), P5 'En chiffres' over +93.7px
  (core +17.7px). (Body lines 283 → 285 from the re-wrapped Q68/Q69 key
  notes; no layout shift — P8-keys flow end unchanged.)
- `spill_sweep.py`: 30 boxes, 77 candidates, **0 SPILL**, 77 OBSERVE.
- `style_check.py` on the shipped slimmed print PDF: rc=0; badges 138,
  no mismatches; paper #fbfaf6 present; CJK chars in visible text 0;
  VOL.4/VOL.5 counts 0; P8 min font 10.12pt (whole-doc min 10.12pt,
  above the SOP §1.1 floor of 9.75pt).
- `pdf_edge_scan.py` (D2): 8 pages, **0 TOUCH, 0 NEAR** (min distances
  ≥ 53.6 pt on every page).
- `pdftotext` print vs web on the shipped slimmed files: **byte-identical,
  50,349 bytes**; 8 pages, 1462.5 × 2025 pts.
- **P8 last baseline — MEASURED from PDF span origins** (PyMuPDF, not a
  flow cursor): lowest answer baseline "111. arancel — …" origin
  y=1911.54 pt → **SVG y=2548.7**; footer text origin y=1968.0 pt →
  SVG 2624.0. Clearance **56.46 pt = 75.3 SVG px** to the footer text.
  Identical to build 5 and to the builder's figure. Bottom-of-page crop
  (`p8-bottom-r3.png`) shows keys 148–150 and the footer clean.
- TO-FILL: **19** in edition SVGs, **19** in `text.md`, **19** in core
  SVGs — identical.

## 6. Full read, keys, arithmetic, weekdays, visuals

- Read `2026-w51-es-fr.text.md` end to end (1,385 lines). **All 150 keys
  verified against their stems and the articles** (and programmatically
  0 mismatches vs the registry, §5). MODELO word count re-counted from
  the text.md model text by whitespace split (the build's own method,
  `content8.py:145`): **99 words**.
- Arithmetic re-checked: 29 Nov → 23 Dec = **24 days**; 29 Nov → 15–20
  Jan = **47–52 days**; 176 + 174 = **350**; 8.6% is more than double
  4.1% (2×4.1 = 8.2) ✓; 2,870 − 98 = 2,772 (2025 total, implied) ✓.
- Weekday pairs re-checked with `date -d` (Europe/Paris): Mon 14, Tue
  15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22, Wed 23,
  Thu 3 Dec, Sun 29 Nov, Wed 26 Nov 2025, Thu 25 Dec 2025, Wed 31 Dec
  2025, Fri 25 Dec 2026, Tue 26 / Thu 28 / Sat 30 Jan 2027, Sat 6 Feb
  2027, Fri 15 / Wed 20 Jan 2027, Thu 7 Jan 2027 — **all consistent
  with the edition text**. (Unchanged weekday pairs re-verified, not
  carried from round 2.)
- All 8 rendered cards viewed in full at 150 DPI (`view-1-1.png` …
  `view-8-8.png`, from the shipped print PDF): **no overflow, overlap,
  truncation, or footer intrusion** on any page. P5 reframe items viewed
  close: para, 5-line fact-box entry, shb, etvous + "Revois-tu" gloss,
  Q68 "se estrenó el…", Q69, Q78 "Todos estaban ___" — all clean.
  P8 keys crop viewed: "68. B — Volume 2 de « Stranger Things », le 25
  décembre 2025" on one line; "69. C — Dernier épisode le mercredi 31
  décembre, aussi au cinéma aux États-Unis" across two lines, inside
  the column, no spill.
- P7 quotes verified programmatically: all 8 verbatim in the P7 quotes
  box **and** in the P1–P6 article text (8/8 both ways).

## 7. No checks.py — equivalent coverage done instead

No edition-local `checks.py` exists for es-fr (never had one). I ran none
and claim no checks.py PASS. Equivalent coverage, done by hand in this
round: the 8 P7 quotes verified verbatim 2× each (§6); French badge/footer
verified on all 8 pages (style check: 138 badges, no mismatches, plus full
visual read); TO-FILL counted 19 in the text export, the SVGs and the core;
0 non-U+3000 CJK in visible text (style check + freeze diff); all 150 keys
verified against stems/articles (§6) and text.md-vs-registry parsed with
0 mismatches (§5).

## 8. Fresh fact-checks (Stranger Things reframe; unchanged content re-verified by diff, not re-researched)

- **Stranger Things S5** (fresh web sources, 2026-12-08): Vol. 1 Wed Nov
  26, 2025 (4 episodes); Vol. 2 Thu Dec 25, 2025 (3 episodes: "Shock
  Jock", "Escape from Camazotz", "The Bridge"); finale Wed Dec 31, 2025,
  also in US cinemas — confirmed across multiple outlets (Tom's Guide,
  TV Guide, Netflix Tudum schedule). The edition's reframed dates,
  weekdays, episode count and titles are all correct.
- Unchanged content: build 6's diff vs build 5 is confined to the seven
  reframe items (source diff, SVG hashes, text.md 9-line diff, freeze
  diff — all in §1/§2/§5), so round 2's fresh fact-checks for the rest of
  the edition stand and were not re-researched; every weekday pair and
  every arithmetic claim was still re-checked from scratch in §6.

## 9. Observations (not defects, no action)

1. **Settled — do not re-open:** the `.text.md` export header (week slug,
   "production source manuscript", build source file names, "## Page P1"
   headings) is the shared export template, byte-identical in every
   sibling. Systemic observation, not a defect for this edition.
2. P1 sommaire row 7: the level tag "A2→B2" sits tight after the title
   "Tres niveles, tres herramientas" — glyphs do not touch, layout is
   byte-identical to the FINAL core. Cosmetic, inherited, not a defect
   (same as round 2).
3. Keys 43/44 use compact "S+V+temps" while key 45 uses spaced
   "S + V + attribut + temps" — pre-existing style inconsistency (also
   noted in rounds 1–2); both readable, analyses correct.
4. Key 138 renders "El jueves suenan las canciones" loosely as "Jeudi,
   les chansons sont dévoilées" — matches the core's own key semantics
   and the article's "se dan a conocer"; defensible paraphrase,
   inherited from the FINAL core, not a defect.
5. P7 error note "« cuando » + futur : le subjonctif" is terse shorthand
   (the rule is cuando + present subjunctive for future reference); the
   Spanish correction («Cuando se sortee El Gordo») is right and the
   note is not wrong in substance.
6. The `p8.py compare` status word "CLEAN" printed alongside a non-empty
   keydiff is sloppy labelling (see §3) — a tool-output wording issue,
   not an edition defect.

## Verdict

**Verdict: FINAL — 0 issues.**
