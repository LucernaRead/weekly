# FIX-LOG — 2026-w51-es-fr (fan-out of core-es, French explanations)

Build 1 (run.py clean, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE)
found one layout defect on P7; build 3 fixed it. No Spanish target text
was touched in any fix — only the French explanation layer and the
quotes-loop layout code.

## D1 — P7 quotes rows overlapped (build 1)

French translations wrap to 2 lines at 19.5pt in 873px, but the quotes
loop used the core's fixed 108px row pitch (core translations are 1 line).
Measured in svg/p7-lengua.svg: translation 2nd line at y=2365.6 vs next
quote at y=2367.9.

## D2 — P7 "LA PRÓXIMA SEMANA" box crossed the footer (build 1)

P7 col3 ended 2050.89 (core 1963.89, +87px from longer French col3
strings), so the box landed at py=2569.89, bottom 2665.89, over the
footer line (2596) and footer text (2624).

## Fix, round 1 — fix_p7.py (build 2)

Shortened 3 quote translations to 1 line each (wrap() verified at
19.5pt / 873px):
- Q2: dropped "à la télévision et à la radio" (kept "en direct")
- Q5: dropped "au Navarra Arena de"
- Q6: "la dernière avant la trêve de Noël" → "dernière avant la trêve"
Shortened P7 col3 French by 2 lines (wrap() verified 4 → 3 lines each
at 20pt / 378.5px):
- word-box gloss dropped "et rend hommage aux donneurs d'organes"
  (the Spanish paragraph above already says it)
- letters disclosure tightened to "aucune vraie lettre reçue ;
  cet exemple, promesse reportée au VOL.9. Écrivez-nous !"
Restructured the quotes loop to per-column measured cursors
(quote lh 1.38 → 1.32, translation lh 1.35 → 1.30, py = max(coly)+12).

Build 2: TOTAL 150, zero warnings, P7 col3 1992.89 — but py still
2564.95 (box bottom 2660.95, still over the footer). Root cause: each
row also carries the +21 quote-baseline offset, so a 2-line-quote row
costs ~127px, not ~106px.

## Fix, round 2 — fix_p7b.py (build 3)

The core's fixed 108px pitch already fits its worst row (2-line quote
+ 1-line translation = 105.7px); with all 8 French translations now
1 line, the edition's worst row is the same, so the quotes loop was
reverted to the core's fixed-pitch version (pitch 108, lh 1.38/1.35,
gap 20, py = fy+60+3*108+95+20). One more col3 line saved by
shortening the word-box gloss to 2 lines (wrap() verified):
"corazonada = un pressentiment : la campagne s'appelle
« Corazonada »." (the Spanish paragraph above names the El Gordo
campaign, so nothing is lost).

Build 3: TOTAL 150, zero warnings, P7 col3 ends 1963.89 (= core),
py 2482.89 (= core), box bottom 2578.89, 17px clear of the footer
line. Quotes rows at the core's y positions, no overlaps.
make_map_fr.py updated to record the 5 superseded French strings
(Q2/Q5/Q6 translations, word gloss, letters disclosure); map.json
keeps the initial-application record.

## Gate fixes — fix_gates.py (build 4)

Build 3 gates found two real defects (plus one inherited item):

- G1 boxtitle DEFECT (P1): box title "EL SORTEO EN CIFRAS　En chiffres"
  overflowed its box right edge by +19.1px (core −18.0px slack). Fix:
  subtitle "En chiffres" → "Chiffres" (text_w 23pt sans bold 423.8 →
  392.3px, saves 31.5px). P5's "En chiffres" (+93.7px) stays: OBSERVE,
  inherited from the core (+17.7px), same pattern as P2 (+202.0px,
  core +112.0px).
- G2 occlusion LINEX (P1): the French word-box gloss wrapped to 2 lines
  and its 2nd line "euros le billet." (baseline 1855.85) straddled the
  full-width rule at y=1844.0 ("l" ascenders reach ~1842.5). In the core
  the gloss was 1 line, so no collision. Fix: gloss shortened to 1 line
  (wrap() verified at 19pt / 378.5px): "décimo = un billet de loterie,
  20 €." The "(un dixième)" etymology is already in the P1 bridge notes
  line, so nothing is lost.
- G3 spill SPILL (P1 'bajo la lluvia.' BELOW +10.40px): IDENTICAL in
  the core (same box, same Spanish text, same offset) — inherited, not
  a fan-out regression; left as-is (see KIT §7).

Build 4: TOTAL 150, zero warnings, P7 col3 still 1963.89 (= core).
Re-gates: occlusion 0 flags, boxtitle 0 DEFECT (2 OBSERVE, inherited),
spill 1 SPILL (the inherited one) + 77 OBSERVE. Text export re-run
(53,417 bytes); registry unchanged (keydiff [137, 138, 150]).

## Render (2026-12-08)

- Lock claimed 10:17:35Z (1410 MB available), render.py rc=0,
  webpdf.py rc=0, lock released 10:19:13Z by the trap. Print PDF
  1,557,456 bytes; web PDF (render.py) 411,252 bytes, text layer
  50,245 bytes; print/web pdftotext byte-identical.
- The render took 4 driver rounds (~2 h wall time): the shared lock
  was contended by ~10 agents, and one holder's driver died
  (zh-tw-ja, pid 5635) leaving a stale lock for ~10 min until it was
  cleared; a runtime restart also killed round 3's driver (SIGTERM)
  before it claimed the lock. This builder never touched another
  holder's lock.
- `render.py` writes both PDFs; the driver's extra `tools/webpdf.py`
  call produced a 7-byte-different duplicate
  (`The-Lucerna-VOL8-es-fr.web.pdf`), removed — the render.py web PDF
  is canonical.
- P8 last baseline MEASURED: SVG y=2548.7 ("111. arancel — …", PDF span
  origin y=1911.5pt), footer 2624.0, 75.3px clear — not the flow cursor
  (2533).

- Registry keydiff vs core: [137, 138, 150] — all expected: 137/138
  are the TRADUCE keys (French translations, per W50 es-fr precedent:
  the key IS the reader-language answer); 150 is the translated
  open-question label (per W51 en-fr precedent). p8 compare is
  expected to flag these three; adjudicated, not a defect.
- Weekdays re-checked with date -d (Europe/Paris): 14 Dec Mon …
  22 Dec Tue, 23 Dec Wed, 25 Dec Fri, 26 Jan Tue, 28 Jan Thu,
  30 Jan Sat, 6 Feb Sat — all consistent with the edition text.
- TO-FILL spots stay verbatim/boxed/unfilled (P1 RAE director, P3
  Goya nominations + Forqué winners, P4 jornada 16 + Champions
  results, P6 official 29-N result + turnout/parties/majority +
  pensions date). Counts identical to core.

## Build 5 — fix agent (2026-12-08): spill + two copular-analysis notes

Build 4 left one known SPILL unfixed and no proofread file. Per the
settled es-de ruling ("inherited from core does not excuse a defect"),
all three items below were fixed IN THIS EDITION, in the edition
sources only. The core was not touched; core geometry unchanged.

### F1 — P1 BREVES spill (the build-4 SPILL)

- `content12.py:145`: BREVES box height 416 → 432, exactly as siblings
  es-it/es-de/es-ru/es-ko/es-nl (es-de `content12.py:145`, es-it
  `content12.py:144`). Box bottom 2290.0 → 2306.0.
- No target-text change: the VALENCIA brief text at `content12.py:150`
  is untouched ("La DANA del domingo 6 deja más de 100 litros por metro
  cuadrado; el Maratón, bajo la lluvia.").
- SVG-verified in `svg/p1-portada.svg`: box rect
  `<rect x="1439.5" y="1874" width="422.5" height="432" …/>`; line
  "bajo la lluvia." baseline y=2300.4, 5.6 px inside the box bottom
  (2306); olive rule at y=2312; quiz header at y=2348, 42 px clear.
- Visually verified on the RENDERED P1 card (shipped slimmed print PDF,
  150 DPI): full BREVES-box crop + 2× crop of the last line —
  "bajo la lluvia." sits inside the beige box with beige space below it
  before the box edge (`scratch-fix-es-fr-spill-dec08/p1-breves.png`,
  `p1-breves-2x.png`). The green line just below the box in the crops
  is the full-width olive rule at y=2312, not the box edge.

### F2 — P8 note 135: wrong copular analysis (FIXED, not left as-is)

- `content8.py:65`: "S + V + complément" → "Temps + V + sujet"
  (17 chars, exactly the original's length; one line; P8-keys flow end
  unchanged at 2533/2560).
- Adjudication: "(S + V + complément)" IS imprecise/misleading as a
  French reader would read it. In French school grammar, unqualified
  "complément" after a verb defaults to complément d'objet (COD/COI);
  the attribut du sujet is a distinct function with its own name, and
  the copula *es* (être) takes no COD — so the note implies an object
  that cannot exist. It also labels "el sábado" as the subject (S),
  while the sentence fronts a time expression and the postposed subject
  is "la gala". The fix follows the it/de/nl siblings exactly
  (es-it "Tempo + verbo + soggetto", es-de "Zeitangabe voran, Verb,
  dann Subjekt", es-nl "Tijd vooraan, werkwoord, dan onderwerp").
- The brief's example "(Temps + verbe + attribut)" was NOT used: it
  would leave the sentence subject-less (if "el sábado" is Temps and
  "la gala" is attribut, there is no subject). In the fronted-time
  reading the post-verbal NP is the subject, so "Temps + V + sujet" is
  the precise analysis.

### F3 — P8 note 45: wrong copular analysis (FIXED, coordinator scope addition)

- `content34.py:106` (registry note; prints as P8 key 45):
  "S + V + C + temps" → "S + V + attribut + temps" (22 chars vs 17;
  the keys para already wraps to 2 lines, unchanged; P8-keys flow end
  still 2533/2560).
- Adjudication: "C" is NOT a neutral shorthand here — it descends
  directly from the core's "主语 + 动词 + 宾语 + 时间" (subject + verb
  + OBJECT + time). In French notation bare "C" after a verb reads as
  complément (d'objet); "attribut" is never abbreviated "C". For the
  copular *será*, "Capital Europea de la Cultura" is the attribut du
  sujet, not an object. The it/de/nl siblings corrected this exact note
  to the predicative analysis (es-it "predicato nominale", es-de
  "Prädikativ", es-nl "naamwoordelijk deel"); es-ru/es-ko kept the
  wrong object analysis. Spelled-out "attribut" (not "attr.") was used
  for clarity to a learner, per the coordinator's example form.
- Sweep: `grep -rn "objet|COD|complément d"` over all `content*.py`,
  `bslib4.py`, `svglib.py` returns nothing after the fix; the only two
  "S + V" notes in the edition were 45 and 135 — both now fixed. The
  remaining "Former des phrases" notes (133 "Temps, verbe ensuite",
  134 "Le temps d'abord", 136 "Mot interrogatif en tête", 43/44
  "S+V+temps") claim no object and are correct as written.

### Build 5 gates (all re-run on the shipped build-5 artifacts)

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; by level
  A2 48 / B1 74 / B2 28; by page P1 10, P2–P6 18 each, P7 12, P8 38.
  All flow ends identical to build 4 (P1-citas 2262/2300, P1-quiz
  2491/2560, P3-ex 2495/2580, P7 col3 1963.89 = core, P8-ex 1024/1252,
  P8-keys 2533/2560).
- **checks.py: NO edition-local checks.py exists for es-fr** (other
  editions carry one, e.g. es-nl/es-en; this edition never had one).
  I ran no checks.py and claim no checks.py PASS. Equivalent coverage
  was done by hand in this fix: the 8 P7 quotes verified verbatim 2×
  each (article + P7 frases box) during the self-proofread, the French
  badge/footer verified on all 8 pages, TO-FILL counted 19, and no
  non-U+3000 CJK in visible text (style check).
- Freeze baseline: the core rebuilt from a scratch copy reproduces its
  checked-in SVGs 8/8 byte-identical (sha256 match), so the core is the
  baseline; the core-copy P8 is the fresh `run.py` product used for the
  p8 compare.
- `freeze.py diff` (core SVG vs edition SVG): rc=0. Added CJK chars: 8
  total, all U+3000 full-width spaces (one per page, SOP §1.1
  separator). Added Latin strings 436, adjudicated: a filter for
  strings with no French-indicative token left 139 suspects, each
  checked by hand — French headings, wrap fragments of French glosses
  (quoting Spanish terms), P8 keys in the "N. <Spanish key> — <French
  note>" format, and U+3000 separators; no Spanish target sentence
  among them. Spanish target text frozen. (Note: build 4's KIT recorded
  437 from a freeze JSON written 08:31, BEFORE fix_gates.py ran at
  08:34 — that JSON still listed the pre-fix P1 strings 'En chiffres'
  and the 2-line gloss; the true post-fix build-4 count was already
  436. The 437→436 delta is that staleness, not a build-5 change; the
  P8 note changes are net 0 strings.)
- `p8.py extract`: 150/150. Compare vs core-copy P8: **CLEAN**,
  missing=[], extra_count=0, keydiff=[137, 138] — the two TRADUCE keys
  (French translations). Registry three-way check: registry vs core
  registry keydiff=[137, 138, 150]; keys unchanged by this fix (only
  notes 45 and 135 changed).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**.
- `boxtitle_check.py`: 34 titles, 283 body lines, **0 DEFECT**,
  2 OBSERVE, 0 marginal. The observes are inherited from the core:
  P2 'Les marchés de Noël' over +202.0px (core +112.0px), P5 'En
  chiffres' over +93.7px (core +17.7px). (Body lines 282 → 283 from the
  re-wrapped key-45 note; no layout shift — P8-keys flow end unchanged.)
- `spill_sweep.py`: 30 boxes, 77 candidates, **0 SPILL**, 77 OBSERVE.
  The build-4 SPILL is gone.
- `style_check.py`: rc=0 on the shipped slimmed print PDF; badges 138,
  no mismatches; paper #fbfaf6 present; CJK chars in visible text 0;
  VOL.4/VOL.5 counts 0.
- `pdftotext` print vs web on the shipped slimmed files: byte-identical,
  50,250 bytes. 8 pages, 1462.5 x 2025 pts.
- Font minima (PyMuPDF on the shipped print PDF): P8 min 10.12pt,
  whole-doc min 10.12pt — above the SOP §1.1 floor of 9.75pt.
- P8 last baseline RE-MEASURED from the shipped print PDF span origins:
  SVG y=2548.7 ("111. arancel — …", PDF span origin y=1911.5pt) —
  identical to build 4; footer 2624.0, 75.3px clear.

### Slimming (shipped PDFs are the slimmed versions)

- Print: `jpeg_passthrough.py` (1,557,458 → 298,631 B; 3 images
  downscaled to A4×150 PPI q80: teatro_real1890 960x710 → 241x178,
  book_hours 620x190 → 268x82, swan_pen 800x789 → 268x264) then
  `font_dedup.py` (→ 255,412 B, under 1 MB; 5/8 pages CJK-remapped,
  3 families merged). Text layer verified byte-identical after EACH
  step (50,250 bytes).
- Web: `flate_to_jpeg.py` q80 (411,254 → 274,580 B; 1 Flate image
  re-encoded, 0 skipped). No font_dedup on web. Text layer verified
  byte-identical.
- Fat builds kept in the fix scratch dir (`fat-print-b5.pdf`,
  `fat-web-b5.pdf`). Style check + text compare re-run on the SHIPPED
  slimmed files, all green (see above).

### Render (2026-12-08)

- Lock claimed 10:35:00Z (1438 MB available), render.py rc=0, webpdf.py
  rc=0, lock released 10:37:47Z by the trap. The lock was re-claimed 2 s
  later by es-it-correction-dec08 — not touched. Print PDF (fat)
  1,557,458 bytes; web PDF (render.py, fat) 411,254 bytes, text layer
  50,250 bytes; print/web pdftotext byte-identical (fat).
- The driver's extra `tools/webpdf.py` call produced the 7-byte-different
  duplicate (`The-Lucerna-VOL8-es-fr.web.pdf`, 411,249 B), removed — the
  render.py web PDF is canonical.
- This builder never touched another holder's lock; its own lock was
  claimed only after the previous holder (fix-es-en-r3-dec08, pid 29621)
  finished and released.

### Self-proofread

- NEW file `proofread-round1.md` (build 5, round 1): full read of all 8
  pages' SVG text (1,829 lines) + rendered-P1 visual check. **Verdict:
  PASS, zero findings.** This is the first self-proofread file for this
  edition; it covers build 5 only, not build 4.

## Build 6 — fix agent (2026-12-08): Stranger Things anniversary reframe

Build 5's round-2 independent verdict does not stand in substance: the
edition dated the «Stranger Things» season-5 release to December 2026.
It aired in 2025 — Vol. 1 Wed Nov 26, 2025; Vol. 2 Thu Dec 25, 2025;
finale Wed Dec 31, 2025 (`date -d`, Europe/Paris: Thu 2025-12-25, Wed
2025-12-31, Fri 2026-12-25, Thu 2026-12-31). The pattern is the es-pt
reframe (build 10 + build 11, round-6 independent proofread FINAL, 0
issues). All seven items below were fixed IN THIS EDITION, in the
edition sources only (`content56.py` — the only source file changed).
The core was not touched; core geometry unchanged.

### The seven items (Spanish verbatim from es-pt; French glosses reworded in-edition style)

1. **Article para** (`content56.py:24`): "el viernes 25 de diciembre
   llega" → "hace un año, el jueves 25 de diciembre de 2025, llegó";
   "se estrenó" → "se había estrenado"; "el jueves 31 de diciembre" →
   "el miércoles 31 de diciembre"; "¿qué pasará" → "¿qué pasó".
   Programmatically verified byte-identical to es-pt `content56.py:24`.
2. **Fact box** (`content56.py:29`): "25 — de diciembre, viernes:
   «Stranger Things», volumen 2" → "25 — de diciembre, jueves:
   «Stranger Things», volumen 2, hace un año"; French gloss
   "(volume 2, vendredi 25 décembre)" → "(volume 2, jeudi 25 décembre
   2025, il y a un an)" — Thursday Dec 25, 2025, one year ago.
3. **shb line 1** (`content56.py:39`): "el viernes 25 llega
   «Stranger Things»." → "el viernes 25 vuelve «Stranger Things», un
   año después." ("viernes 25" stays — Dec 25, 2026 IS a Friday; this
   line is about the present-day rewatch.)
4. **etvous** (`content56.py:51`): "¿Ves «Stranger Things» el 25 o
   esperas al final?" → "¿Vuelves a ver «Stranger Things» el 25 o
   esperas al final?"; French gloss "Regardes-tu" → "Revois-tu" (lines
   52 and 58 — the `eh` height computation and the printed gloss both
   updated).
5. **Q68 stem** (`content56.py:76`): "El volumen 2 de «Stranger
   Things» llega el..." → "…se estrenó el..."; key B unchanged; French
   note "Volume 2 de « Stranger Things », le 25 décembre" → "…le 25
   décembre 2025".
6. **Q69 note** (`content56.py:77`): "Dernier épisode le jeudi 31
   décembre, aussi au cinéma aux États-Unis" → "…le mercredi 31
   décembre…" (the finale aired Wednesday, Dec 31, 2025 — the reframed
   article in this same edition says "el miércoles 31 de diciembre").
   Key C (31 de diciembre) unchanged. Sweep: all French notes tied to
   Dec 25/31 weekdays checked — the fact-box gloss (item 2) and this
   note were the only two carrying a weekday; both now correct. Q68
   note and P8 Q120 note carry no weekday.
7. **Q78 stem** (`content56.py:101`): "Todos están ___ el capítulo
   final. (esperar)" → "Todos estaban ___ el capítulo final.
   (esperar)" (past progressive — present-tense waiting for a finale
   that aired a year ago is incoherent). Key "esperando" unchanged.
   No French equivalent change needed: the note "esperar → esperando"
   is tense-neutral (same adjudication as es-pt build 11 for its PT
   gloss), and the section-C bridge states nothing about the finale
   being upcoming.

- Old strings occur 0× in `content56.py` after the fix ("el viernes 25
  de diciembre llega", "el jueves 31 de diciembre, también", "Todos
  están ___ el capítulo final", "el volumen 2 de «Stranger Things»
  llega el...", "¿Ves «Stranger Things» el 25", "vendredi 25 décembre",
  "jeudi 31 décembre", "¿qué pasará con Once", "Regardes-tu « Stranger
  Things »"); the new strings occur exactly once each (the "Revois-tu"
  gloss twice: height computation + printed gloss, by construction).
  `diff` vs build 5 shows only these lines. Spanish strings verified
  programmatically identical to es-pt (para, fact-box, shb, etvous, Q68
  stem, Q69 stem, Q78 stem).
- Deliberately NOT changed: Q69 options/key C; Q76 gerund "viendo"
  ("El 25 estaremos ___ «Stranger Things»" — a Dec 25, 2026 rewatch);
  D V/F "El volumen 1 se estrenó el 26 de noviembre." key Verdadero;
  P8 Q120 "«Stranger Things» ___ el 25 de diciembre. (A. duerme ·
  B. vuelve)" key B "vuelve"; notes 14 ("Plaza de España"), 45
  ("S + V + attribut + temps") and 135 ("Temps + V + sujet") — all
  verified still present and byte-identical in text.md. The P3
  "El 25 de diciembre llega «Puedes verlo todo»." is a different film's
  Dec 25, 2026 release, not Stranger Things — untouched. The P2
  "27 nov – 31 dic" market dates carry no weekday claim — untouched.
  All keys verified preserved (68. B, 69. C, 76. viendo, 78. esperando,
  81. Verdadero, 120. B).

### Build 6 gates (all re-run on the shipped build-6 artifacts)

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; by level
  A2 48 / B1 74 / B2 28; by page P1 10, P2–P6 18 each, P7 12, P8 38.
  All flow ends identical to build 5 except P5-main 1179 → 1244 (the
  longer anniversary para + fact-box entry) and P5 col3 ends 1431.75 →
  1462.28 (157.7px clear of the exercises header at 1620); P5-ex
  2406/2580, P7 col3 1963.89 (= core), P8-ex 1024/1252, P8-keys
  2533/2560 — all unchanged.
- **checks.py: NO edition-local checks.py exists for es-fr** (as build 5).
  No checks.py was run and no checks.py PASS is claimed.
- Freeze baseline: the core rebuilt from a scratch copy reproduces its
  checked-in SVGs 8/8 byte-identical (sha256 match), so the core is the
  baseline; the core-copy P8 is the fresh `run.py` product used for the
  p8 compare.
- `freeze.py diff` (core SVG vs edition SVG): rc=0. Added CJK chars: 8
  total, all U+3000 full-width spaces (one per page, SOP §1.1
  separator). Added Latin strings 455 (build 5: 436); the +19 is all on
  p5 — the seven reframe items' reflow fragments (22 new strings, 3 old
  ones gone, each checked by hand; no other Spanish target sentence
  among them); p1–p4/p6/p7 added-string sets identical to build 5; p8
  only the re-wrapped Q68/Q69 key lines. Spanish target text frozen
  except the seven reframe items.
- `p8.py extract`: 150/150. Compare vs core-copy P8: **CLEAN**,
  missing=[], extra_count=0, keydiff=[137, 138] — the two TRADUCE keys
  (French translations). Registry three-way check (export cross-check):
  registry vs core registry keydiff=[137, 138, 150]; registry diff vs
  build 5 is exactly two entries (Q68 note + Q69 note); Q78's stem is
  not in the registry. All keys unchanged by this fix.
- Only p5 and p8 SVGs changed vs build 5: p5
  `e12e4cef4f6e28aab1e6a367ef5e8a241597263e68c3db6df4100f98ac178206`
  (the seven items); p8
  `5b248f3bcb00714d399f68b4ee3d494ae6457fea9fb037b6f7b8dee78ee557c8`
  (exactly the two re-wrapped key lines). p1–p4, p6, p7 byte-identical
  to build 5. SVGs deterministic across run.py / dump_reg.py / text
  export (hashes identical after each step).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**.
- `boxtitle_check.py`: 34 titles, 285 body lines, **0 DEFECT**,
  2 OBSERVE, 0 marginal. The observes are inherited from the core:
  P2 'Les marchés de Noël' over +202.0px (core +112.0px), P5 'En
  chiffres' over +93.7px (core +17.7px). (Body lines 283 → 285 from
  the re-wrapped Q68/Q69 key notes; no layout shift — P8-keys flow end
  unchanged.)
- `spill_sweep.py`: 30 boxes, 77 candidates, **0 SPILL**, 77 OBSERVE.
- `style_check.py`: rc=0 on the shipped slimmed print PDF; badges 138,
  no mismatches; paper #fbfaf6 present; CJK chars in visible text 0;
  VOL.4/VOL.5 counts 0.
- `pdf_edge_scan.py` (D2): 8 pages, **0 TOUCH, 0 NEAR**.
- `pdftotext` print vs web on the shipped slimmed files: byte-identical,
  50,349 bytes (raw and -layout). 8 pages, 1462.5 x 2025 pts.
- Font minima (PyMuPDF on the shipped print PDF): P8 min 10.12pt,
  whole-doc min 10.12pt — above the SOP §1.1 floor of 9.75pt, identical
  to build 5.
- P8 last baseline RE-MEASURED from the shipped print PDF span origins:
  SVG y=2548.7 ("111. arancel — …", PDF span origin y=1911.5pt) —
  identical to build 5; footer 2624.0, 75.3px clear.
- TO-FILL still 19 in the edition SVGs, 19 in text.md, 19 in the core
  SVGs — identical.
- Seven-item verification in BOTH shipped PDF text layers
  (whitespace-normalized; the two article-para phrases that read 0 in a
  naive grep are a pdftotext column-interleave artifact — the etvous
  gloss / byline lines sit between the para's lines in extraction order;
  with those lines removed both phrases read 1× in each layer, and the
  p5 SVG holds each phrase exactly once): all seven items present 1×
  each in print and web; all old strings 0× in both.
- ABSTRACT.txt unchanged (422 bytes,
  sha256 804a0f6b44d63e54383ea9a49879cc6d38acd750abef5dbd1e670ab596d7704d).

### Slimming (shipped PDFs are the slimmed versions)

- Print: `jpeg_passthrough.py` (1,557,527 → 298,700 B; 3 images
  downscaled to A4×150 PPI q80: teatro_real1890 960x710 → 241x178,
  book_hours 620x190 → 268x82, swan_pen 800x789 → 268x264) then
  `font_dedup.py` (→ 255,481 B, under 1 MB; 5/8 pages CJK-remapped,
  3 families merged). Text layer verified byte-identical after EACH
  step (50,349 bytes).
- Web: `flate_to_jpeg.py` q80 (411,330 → 274,656 B; 3 swapped, 0
  skipped). No font_dedup on web. Text layer verified byte-identical.
- Fat builds kept in the fix scratch dir (`fat-print-b6.pdf`,
  `fat-web-b6.pdf`). Style check + edge scan + text compare re-run on
  the SHIPPED slimmed files, all green (see above).

### Render (2026-12-08)

- Lock claimed 12:07:40Z (1367 MB available), render.py rc=0, lock
  released 12:09:58Z by the trap. The driver waited ~6 min in the queue
  (lock turning over between sibling stranger-fix agents) and rendered
  in ~2 min. The lock was re-claimed 1 s later by es-it-stranger-dec08
  — not touched. Print PDF (fat) 1,557,527 bytes; web PDF (render.py,
  fat) 411,330 bytes, text layer 50,349 bytes; print/web pdftotext
  byte-identical (fat).
- NO extra `tools/webpdf.py` call this build (per the brief — it makes a
  7-byte-different duplicate; the render.py web PDF is canonical).
- This builder never touched another holder's lock.

### Visual verification (rendered cards, shipped print PDF, 150 DPI)

- P5 article para viewed: "hace un año, el jueves 25 de diciembre de
  2025, llegó…" + "se había estrenado…" + "el miércoles 31 de
  diciembre…" + "¿qué pasó con Once y con Vecna?" — clean, no spill.
  Fact-box Stranger entry wraps to 5 lines inside its box (as es-pt
  build 10), no spill.
- shb "…el viernes 25 vuelve «Stranger Things», un año después." and
  etvous "¿Vuelves a ver «Stranger Things» el 25…" + French gloss
  "Revois-tu « Stranger Things »…" viewed — clean.
- Q68 stem "se estrenó el…", Q69 stem, Q78 "Todos estaban ___ el
  capítulo final." viewed — clean.
- P8 keys crop viewed: "68. B — Volume 2 de « Stranger Things », le 25
  décembre 2025" on one line; "69. C — Dernier épisode le mercredi 31
  décembre, aussi au cinéma aux États-Unis" across two lines, inside
  the column, no spill.

### Shipped build-6 SHAs

- Print PDF `La-Lucerna-VOL8-es-fr.pdf` 255,481 bytes:
  `1a8f95662cde25f7e30c3eedfc8869da2368c3b5e1b958a4840cff8d60923c61`
- Web PDF `La-Lucerna-VOL8-es-fr-web.pdf` 274,656 bytes:
  `c993e499d733ece022a89bff2bb9c1a6ed728610a209011c4d226f4ab455d7cd`
- text.md `2026-w51-es-fr.text.md` 53,526 bytes:
  `12a2455c6ed61e6a37dc8952f93ca6eb4a824dae3fe4cb7e4e7e9b291ad58d20`
- ABSTRACT.txt 422 bytes (unchanged):
  `804a0f6b44d63e54383ea9a49879cc6d38acd750abef5dbd1e670ab596d7704d`
- SVGs: p1 e418df8294defb1d2b493de9bc013f6a40c787d9aecfad603ed2de29c73517cd,
  p2 fa31a5b4c1d110b2d8c04dffaedc4166b671be717561c49604187ad6a035bc32,
  p3 8a76eb2b06eee8667fdb5b905778bf932b8ff1abeceb0e4bf4b3027ce3b0f7b8,
  p4 9a524c5e57970832c490608a29e9df474d0e5d68a34f79787583f4764a8fb454,
  p5 e12e4cef4f6e28aab1e6a367ef5e8a241597263e68c3db6df4100f98ac178206,
  p6 fcf2d6c996a7a69e4ca5b834e87ad3c47147358c780d2164464b7ee0ea8b367b,
  p7 76b477222721a38d58e014ce6cab80524debd3c751a17371c0efbbdd9dd814c7,
  p8 5b248f3bcb00714d399f68b4ee3d494ae6457fea9fb037b6f7b8dee78ee557c8

### Handoff

- No independent proofread was run for build 6 (per the brief — a fresh
  round follows; the build-5 round-2 verdict does not stand in
  substance). No commit, no push, no lint, no Discord. The core was not
  touched; no git touched.
