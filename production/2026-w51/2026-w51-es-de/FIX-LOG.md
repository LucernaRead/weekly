# FIX-LOG — 2026-w51-es-de (Spanish text, German explanations)

Build log: fan-out of core-es (FINAL). Each entry: finding → fix → verification.
Self-proofread round 1 (build 3, 2026-12-08). Independent proofread follows
(dispatched by the coordinator); this log records only the builder's own fixes.
Build 4 (2026-12-08): Fix 4 from independent proofread round 2 (the P1
BREVES spill); self-proofread round of build 4: 0 issues.
Build 5 (2026-12-08): Fix 5 from the sibling es-nl round-3 finding (P8
notes 135 + 45 copular analyses); self-proofread round of build 5:
0 issues. Build 4 was FINAL by independent round 3 but its publish was
HELD until Fix 5 landed; build 5 awaits an independent proofread.
Build 6 (2026-12-08): Fix 6, the Stranger Things anniversary reframe
(seven items; Spanish verbatim from the proven es-pt build-11 pattern).
Build 5's round-4 FINAL verdict does not stand in substance — the
edition still presented season 5 as arriving in December 2026. No
independent proofread of build 6 in this task; a fresh round follows.

## Fix 6 — «Stranger Things» season 5 dated to December 2026; it aired in 2025 (build 5 → build 6)

- Finding (coordinator, 2026-12-08): build 5's round-4 FINAL verdict does
  not stand in substance. The edition presented the season-5 release as
  arriving in December 2026; it aired in 2025: Vol. 1 Wed Nov 26, 2025;
  Vol. 2 Thu Dec 25, 2025; finale Wed Dec 31, 2025 (`date -d` verified:
  2025-12-25 Thu, 2025-12-31 Wed, 2026-12-25 Fri, 2026-12-31 Thu).
  The pattern is PROVEN: sibling es-pt build 11 passed round-6
  independent proofread FINAL — 0 issues with exactly this reframe.
  Spanish source strings are VERBATIM identical to the es-pt pattern;
  German glosses reworded in-edition style. Core NOT touched.
- Fix (`content56.py` only, 9 replacements via exec Python script —
  build sources are never edited with muse.write/edit; see
  `scratch-fix-es-de-stranger-dec08/apply_fix6.py`):
  1. Article para: "el viernes 25 de diciembre llega … El volumen 1 se
     estrenó el 26 de noviembre … El capítulo final, el jueves 31 de
     diciembre, también en cines … ¿qué pasará con Once y con Vecna?"
     → "hace un año, el jueves 25 de diciembre de 2025, llegó a Netflix
     el volumen 2 … El volumen 1 se había estrenado el 26 de noviembre
     … El capítulo final, el miércoles 31 de diciembre, también en
     cines en Estados Unidos. La pregunta de la semana: ¿qué pasó con
     Once y con Vecna?" (The article para has no separate German gloss
     in this edition — its vocabulary gloss line carries no date; the
     German rendering of "one year ago / Thursday Dec 25" lives in the
     fact-box gloss, item 2.)
  2. Fact box: "25 — de diciembre, viernes: «Stranger Things», volumen 2
     (Band 2: Freitag, 25. Dezember)" → "25 — de diciembre, jueves:
     «Stranger Things», volumen 2, hace un año (Band 2: Donnerstag,
     25. Dezember, vor einem Jahr)".
  3. shb line 1: "el viernes 25 llega «Stranger Things»." → "el viernes
     25 vuelve «Stranger Things», un año después." (Dec 25, 2026 IS a
     Friday — rewatch framing.)
  4. etvous: "¿Ves «Stranger Things» el 25 o esperas al final?" →
     "¿Vuelves a ver «Stranger Things» el 25 o esperas al final?";
     German gloss (both occurrences, wrap + para): "Siehst du
     „Stranger Things“ schon am 25. …" → "Siehst du „Stranger Things“
     am 25. noch einmal oder wartest du aufs Finale?"
  5. Q68 stem: "El volumen 2 de «Stranger Things» llega el..." →
     "…se estrenó el..."; key gloss "„Stranger Things“, Band 2, ab
     25. Dezember" → "„Stranger Things“, Band 2, erschienen am
     25. Dezember 2025". Key B UNCHANGED.
  6. Q69 answer note weekday: "Finale am Donnerstag, 31. Dezember, auch
     in US-Kinos" → "Finale am Mittwoch, 31. Dezember, auch in
     US-Kinos" (finale was Wednesday). Sweep of ALL German notes tied to
     Dec 25/31 weekdays: only two were wrong — this one and the fact-box
     gloss (item 2). The Dec-17 "Donnerstag" notes (content8.py:25/54/72,
     Benidorm songs) are correct and untouched. Key C UNCHANGED.
  7. Q78 stem: "Todos están ___ el capítulo final. (esperar)" → "Todos
     estaban ___ el capítulo final. (esperar)" (past progressive).
     Key "esperando" UNCHANGED; German key gloss "esperar →
     esperando" states nothing about the finale being upcoming and needs
     no change (same as es-pt build 11).
- Deliberately NOT changed: Q69 options/key C; Q76 gerund "El 25
  estaremos ___ «Stranger Things». (ver)" key "viendo" (a Dec 25, 2026
  rewatch); D V/F "El volumen 1 se estrenó el 26 de noviembre." key
  Verdadero; P8 Q120 "«Stranger Things» ___ el 25 de diciembre.
  (A. duerme · B. vuelve)" key B "vuelve"; notes 14/45/135 (already
  correct in build 5).
- Verification: build 6: `run.py` TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE; P5-main col 1 y=1179→1244 (+65, longer article para),
  P5 col3 ends 1460.75→1491.28 (+30.53, one extra etvous wrap line),
  P5-ex unchanged 2406/2580; only the p5 and p8 SVGs changed vs build 5
  (p5 `0a17343d…`, p8 `16e14f97…`; p1–p4/p6/p7 byte-identical); text.md
  changed in exactly 9 lines (the seven items; etvous = 2 lines);
  registry diff vs build 5 is exactly 2 entries (Q68/Q69 notes); all 150
  keys identical (Q68 B, Q69 C, Q76 viendo, Q78 esperando, Q120 B).
  Old strings 0× in source + text.md + registry + rendered SVGs +
  both PDF text layers ("el viernes 25 de diciembre llega",
  "el jueves 31 de diciembre, también", "Todos están ___ el capítulo
  final"); new strings 1× each (German etvous 2×, wrap + para). The
  article para reconstructs exactly once in the P5 SVG in flow order;
  in the PDF text layers it is split only by the column break (col 1
  bottom → col 2 top), same shape as build 5 — verified fragment-wise
  in raw + layout dumps.
  Freeze baseline 8/8; freeze diff vs core 465 added Latin / 14 CJK
  (all U+3000) — vs build 5 only p5 moved (+19, all reframe reflow
  fragments) and p8 moved by exactly the two note lines ("2025" wrap
  fragment + Mittwoch note); p1–p4/p6/p7 string sets byte-identical to
  build 5. p8 extract 150/150, compare CLEAN keydiff=[137, 138];
  keycheck REG 150, printed 150, KEY DIFFS 0, quotes 0 defective;
  occlusion 0 flags; boxtitle 0 DEFECT 1 OBSERVE (P2, inherited);
  spill 0 SPILL; style_check PASS (badges 138, CJK 0); edge scan 8
  pages 0 TOUCH 0 NEAR; checks PASS; print vs web pdftotext
  byte-identical (50,149 B raw; layout also byte-identical); text layer
  byte-identical fat vs slim. Font minima identical to build 5
  (p8 10.12 pt, doc min 10.125 pt, above the 9.75 pt floor).
  P8-keys flow 2518→2550 (+32: Q68 note wraps to 2 lines + column
  rebalance); P8 last baseline re-measured from the slimmed print PDF
  (item 150 at SVG y=2533.8 / PDF 1900.35 pt; lowest keys text item 112
  at SVG ≈2548.7, ≈33 pt above the footer rule at SVG 2596).
  Visual: P5 article start + continuation + fact box + shb + etvous +
  Q68/Q78 stems, P8 notes 68/69, P8 keys bottom — all viewed on the
  rendered cards, no overflow, overlap, or footer intrusion.
  All gates re-run green on the shipped slimmed build-6 PDFs (see
  WEEKLY-KIT.md Measurements, build 6). Self-proofread round of build 6:
  0 issues in the reframe scope; independent proofread follows.
- Slimming (same recipe as build 5): fat render.py print 1,561,323 B →
  jpeg_passthrough (A4 150 PPI q80, 3 images swapped) → font_dedup
  → 259,273 B (< 1 MB); fat web 415,134 B → flate_to_jpeg q80
  (3 swapped) → 278,460 B (no font_dedup on web). Fat builds kept in
  the build-6 fix scratch.
- Build-6 SHAs (also in WEEKLY-KIT.md): print
  `6b8179a97b6afbcdc1c0eed51fc9f0aae6496d7fae3d45b24b57ddde4675059e`
  (259,273 B); web
  `9bcc3f5d8d63d5230285dbadd712652c070a47abd1da2e309c27c80d8a4ee12b`
  (278,460 B); text.md
  `093a535c1f66bdb1e56ca92585c7f674a5117831740b99210bd702fcb89cc3e8`
  (53,366 B); ABSTRACT.txt
  `2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe`
  (unchanged, 378 B). SVGs: p1 `fc9e5ebf…`, p2 `a922e9a0…`, p3
  `010cdc6d…`, p4 `47037477…`, p5 `0a17343d…`, p6 `40c0cc5b…`, p7
  `a08f6466…`, p8 `16e14f97…` (full SHAs in shas-build6.txt).
- Render lock (build 6): driver waited through cascade-zh-tw-ja,
  fix-es-en-stranger, fanout-es-zh-cn, fix-es-nl-stranger,
  fix-es-fr-stranger, es-it-stranger (5 s foreground polls), claimed
  12:12:05Z (pid 3404, memory available 2,475 MB), render + webpdf
  clean, released 12:13:26Z — the corrected `*$$*` release pattern
  (unquoted) worked; the build-5 trap bug did not recur.
- Incidents: the copied build-5 `gates.sh` freeze commands use `../`
  paths but run from `weekly-git`, so freeze baseline/diff failed with
  FileNotFoundError (rc=1) on the first gates run; re-ran both from
  `tools/` (the KIT's documented cwd) with the same relative args —
  baseline 8/8, diff rc=0. The other gates all ran green in the same
  run. (The build-5 scratch's freeze logs are evidently from manual
  runs from `tools/`, not from its gates.sh.)

## Non-fixes (adjudicated, no change)

- Finding: `run.py` build 1 ended `P7 col3` at y=2048.41 (core: 1963.89).
  The quotes grid and the "LA PRÓXIMA SEMANA" band are positioned from that
  end, so the band rect would land at y≈2567–2663, crossing the footer rule
  (2596) and the footer text (2624).
- Cause: three German texts in col 3 wrap longer than the Chinese originals:
  the "LA PALABRA" gloss (4 lines vs 2), the letters-box note (3 vs 2),
  one error note (2 vs 1). +84.5 px in total.
- Fix (`content7.py`, German only; Spanish text untouched):
  - Error note: "Nach „cuando“ + Zukunft steht der Subjunktiv."
    → "Nach „cuando“ steht der Subjunktiv." (2 → 1 line)
  - Word gloss: "corazonada = Vorahnung, Eingebung: Die El-Gordo-Kampagne
    heißt dieses Jahr „Corazonada“ und ehrt Organspender."
    → "corazonada = Vorahnung: Die Kampagne „Corazonada“ ehrt Organspender."
    (4 → 2 lines)
  - Letters note: "Anmerkung: Bis Redaktionsschluss keine echten Briefe —
    wir drucken dieses Beispiel. Das Versprechen gilt für VOL.9!"
    → "Keine echten Briefe — Beispieltext; Versprechen gilt für VOL.9!"
    (3 → 2 lines)
  - Each replacement verified with `svglib.wrap()` line counts before applying.
- Verification: build 2 ends `P7 col3` at y=1934.89; band rect
  y≈2454–2550, clear of the footer rule (2596). TOTAL 150, zero
  FLOW OVERFLOW / HEAD TOO WIDE.

## Fix 2 — P7 quotes: duplicated page attributions (build 2 → build 3)

- Finding: `occlusion_audit.py` flagged `[TEXTX] p7-lengua.svg '(Página 1)'`
  — ink overlaps the next quote by 89.5×18.2 px. Inspection showed every
  German teaching paragraph ended with "(Página N)" AND the drawing code
  appends " (Página N)" from the third tuple element, so the attribution
  printed twice: "…Radio. (Página 1) (Página 1)". The longest paragraph
  wrapped to a second line that collided with the next quote.
- Cause: translation-table error — the page reference was added to the
  German paragraph text, duplicating the code-appended attribution.
  (In the core the paragraph carries no page reference; the code appends it.)
- Fix (`content7.py`): stripped the trailing " (Página N)" from all 8 German
  teaching paragraphs; the third tuple element ("Página N") is unchanged
  and is still appended once by the code.
- Verification: all 8 paragraphs measured with `svglib.wrap()` at 19.5 pt in
  the 884 px column — 1 line each (longest 767.1 px). Build 3:
  `occlusion_audit.py` 0 flags; quotes grid reads with single attributions.

## Fix 3 — P1 word-of-the-week gloss crossed the row-B rule (build 2 → build 3)

- Finding: `occlusion_audit.py` flagged `[LINEX] p1-portada.svg 'pro Los.'`
  — the German gloss under "« el décimo »" measured 464.3 px in the
  422.5 px column, wrapped to 2 lines, and its second line crossed the
  horizontal rule at y=1844.
- Cause: German gloss longer than the Chinese original (1 line).
- Fix (`content12.py`): "„décimo“ = Lotterielos (ein Zehntel), 20 Euro pro Los."
  → "„décimo“ = Lotterielos (ein Zehntel), 20 Euro" (387.5 px, 1 line;
  "pro Los" dropped as redundant — the price already reads per décimo).
- Verification: build 3: `occlusion_audit.py` 0 flags; only p1 and p7 SVGs
  changed vs build 2 (hash diff confirms).

## Fix 4 — P1 BREVES box: "bajo la lluvia." spilled below the box (build 3 → build 4)

- Finding (independent proofread round 2, 2026-12-08, blocking): the
  VALENCIA brief's last line "bajo la lluvia." sat 10.40 px below the
  beige BREVES box's bottom edge (box bottom y=2290.0, line y=2300.4),
  on white paper. Visually confirmed on the P1 card. Same spill exists
  in the core — but "inherited from core" does not excuse it: sibling
  es-it fixed this identical spill in its build 4.
- Fix (`content12.py:145`, exactly as es-it): box height 416 → 432
  (box bottom 2290 → 2306; next text — the quiz header — at y=2348,
  42 px clear). NO target-text change: the VALENCIA brief text at
  `content12.py:150` is untouched.
- Verification: build 4: `run.py` TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE; `spill_sweep.py` 0 SPILL (30 boxes, 77 candidates);
  only the p1 SVG changed (fc9e5ebf…); "bajo la lluvia." visually
  confirmed inside the beige box on the P1 card (2× detail crop).
  All other gates re-run green (see WEEKLY-KIT.md Measurements,
  build 4). Self-proofread round of build 4: 0 issues.

## Fix 5 — P8 key notes 135 + 45: wrong "(Subjekt + Verb + Objekt)" analysis of copular sentences (build 4 → build 5)

- Finding (sibling es-nl independent proofread round 3, 2026-12-08;
  coordinator verified by grep that this edition carries the same
  core-inherited error; build-4 publish HELD until fixed): P8 note 135
  read "135. [B1] Sätze bilden — El sábado es la gala de los Forqué.
  (Subjekt + Verb + Objekt)". A copular sentence has no direct object:
  "el sábado" is a time adverbial, "la gala" is the subject/predicative
  complement. Same error sits in core-es/content8.py:65 ("主语 + 动词 +
  宾语") — the core was NOT touched; the fix is in this edition only,
  per "inherited from core does not excuse a defect".
- Sweep (whole edition, all .py sources): one more occurrence of the
  same error class — item 45, "Granada será Capital Europea de la
  Cultura en 2031." ("será" + predicative NP "Capital Europea de la
  Cultura" + time "en 2031", no object), analysed as "Subjekt + Verb +
  Objekt + Zeit". The other two "Subjekt + Verb + Zeit" notes (items 43,
  44) are correct — passive/intransitive verbs with a time adverbial and
  no object claimed — and were left alone. No other "Objekt" remains in
  any edition .py source after the fix. Note 14 ("La Navideña bis
  7. Januar", no square named) was checked first and is NOT wrong — left
  untouched, as instructed.
- Fix (German analysis notes only; stems, keys, article text untouched):
  - `content8.py:65`: "Subjekt + Verb + Objekt"
    → "Zeitangabe voran, Verb, dann Subjekt"
  - `content34.py:106`: "Subjekt + Verb + Objekt + Zeit"
    → "Subjekt + Verb + Prädikativ + Zeit"
  Both notes stay one line in the source; in the rendered P8 keys each
  wraps to two lines (the keys column is narrow), which is the normal
  wrapping behaviour — no layout change was needed.
- Verification: build 5: `run.py` TOTAL 150, zero FLOW OVERFLOW /
  HEAD TOO WIDE; only the p8 SVG changed vs build 4 (aeaafdab…);
  text.md changed in exactly 2 lines (items 45, 135); P8-keys flow
  2502→2518 (+16 = one wrapped line); P8 last baseline re-measured from
  PDF span origins (item 150 at SVG y=2501.56 / PDF 1876.17 pt; lowest
  keys text item 74 at SVG 2553.7, 42.3 units above the footer rule);
  both corrected notes visually confirmed on the rendered P8 card (2×
  detail crops); freeze diff vs core 446 added Latin / 14 CJK (only p8
  page data changed vs build 4); p8 extract 150/150, compare CLEAN
  keydiff=[137, 138]; keycheck KEY DIFFS 0. All gates re-run green on the
  shipped slimmed build-5 PDFs (see WEEKLY-KIT.md Measurements, build 5).
  Self-proofread round of build 5: 0 issues
  (proofread-round4-self-build5.md).
- Slimming (new in build 5, not a fix — planned step): fat render.py
  print 1,561,236 B → jpeg_passthrough (A4 150 PPI q80, 3 images swapped)
  302,409 B → font_dedup (3 CJK families merged, 5/8 pages remapped)
  259,186 B (< 1 MB); fat web 415,051 B → flate_to_jpeg q80 (3 swapped)
  278,377 B (no font_dedup on web). Text layer byte-identical fat vs
  slim at each step; print vs web pdftotext byte-identical (50,027 B).
  Fat builds kept in the build-5 fix scratch.

## Non-fixes (adjudicated, no change)

- P2 box title "LA NAVIDAD EN LAS CALLES　Märkte" overflows +58.0 px
  (boxtitle_check OBSERVE, 0 DEFECT). Core overflows +112.0 px on the same title, so
  the edition is BETTER than the core — straddle rule, observation not a
  regression. Kept.
- P5 box title shortened at build time to "BENIDORM FEST　Zahlen" (fits;
  no boxtitle flag). Core overflows +17.7 px on its title.
- Spill sweep (build 3 entry, SUPERSEDED by Fix 4 above): 1 SPILL
  ("bajo la lluvia.", +10.40 px below its box on P1). Identical SPILL
  in the core (same box, same text, same +10.40 px) — a pre-existing core
  layout artifact in Spanish target text, not a fan-out regression.
  Independent round 2 ruled it blocking anyway; fixed in build 4.
- p8 compare keydiff=[137, 138]: E-section items 1–2, whose keys are the
  reader-language source sentences (Chinese in the core → German here),
  exactly as in W50 es-de. Spanish bodies byte-identical. Expected.
