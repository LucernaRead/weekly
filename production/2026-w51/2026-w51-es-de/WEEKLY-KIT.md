# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=es, reader=de). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-08 by the W51 fanout-es-de-dec08 builder. Build 6 (2026-12-08):
Fix 6, the Stranger Things anniversary reframe (seven items; see FIX-LOG.md).
Build 5's round-4 FINAL verdict does not stand in substance — the edition
still presented season 5 as arriving in December 2026; build 6 reframes it
as the December 2025 anniversary (Spanish verbatim from the proven es-pt
build-11 pattern). No commit, no push in this task. Spanish body text, numbers, facts and answer keys are frozen
from the core — only the explanation layer was written in German (glosses,
notes, furniture, answer notes, section instructions, captions). TO-FILL
items are kept verbatim.

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life;
  P3 culture; P4 sports; P5 youth; P6 deep-read + charts; P7 language
  column (3 levels) + error clinic + quote of the week (from this issue's
  own articles) + reader corner + next-issue preview; P8 assessment +
  writing + all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 48 / B1 74 / B2 28; by type (German labels):
  Sätze vervollständigen 47, Multiple Choice 52, Wörter zuordnen 16,
  Sätze bilden 7, Sätze umformen 6, Richtig oder falsch 4,
  Lückentext (Auswahl) 13, Übersetzen 4, Schreiben 1. Unified registry
  numbering 1–150; P8 answers registry-generated.
- P8 model text: 99 words ("Mi semana de Navidad").
- P8 answers minimum font: 10.12pt (SOP §1.1 floor 9.75pt).
- Reader language: German (de). Explanations fully in German; excerpt in
  Spanish, shared across natives; abstract = practice framing, in German.
  Pairing badge visible on masthead ("SPANISCHER TEXT — DEUTSCHE
  ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER").

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 El Gordo draw Tue 22 Dec 9:00 Teatro Real (2.870 Mrd. Euro,
400.000 Euro per décimo, 20 Euro per décimo, 205 series); P2 Christmas
markets (Plaza Mayor 27 Nov–31 Dec, 104 casetas; Fira de Santa Llúcia
since 1786; Feria del Belén Sevilla; lights Madrid 21 Nov–6 Jan, Vigo
from 14 Nov, Málaga calle Larios; La Navideña ice rink to 7 Jan; Feria
de Santo Tomás Bilbao Mon 21 Dec); P3 Goya nominations Tue 15 Dec 11:00
(232 largometrajes, "La bola negra" 10 Feroz nominations), Forqué gala
Sat 19 Dec IFEMA, Goya gala Sat 6 Feb 2027 Navarra Arena Pamplona,
Granada European Capital of Culture 2031, "Vengadores: Doomsday" Thu 17
Dec, "Dune: Parte tres" Fri 18 Dec; P4 jornada 16 Fri 11–Mon 14 Dec
(Espanyol–Celta Mon 21:00), jornada 17 Sat 19–Sun 20 Dec (Barça–Real
Sociedad Sat 21:00, Deportivo–Real Madrid Sun 21:00), Copa
dieciseisavos Tue 15–Thu 17 Dec, Champions jornada 6 Tue 8–Wed 9 Dec
(Real Madrid 15 points, first; Barça 4th, 12 points); P5 Benidorm Fest
18 songs Thu 17 Dec (896 received; semifinals Tue 26 + Thu 28 Jan 2027,
final Sat 30 Jan; Eurovision participation open), "Stranger Things"
volume 2 Fri 25 Dec, final chapter Thu 31 Dec; P6 investiture (Feijóo
won 29 Nov; Cortes constitute Wed 23 Dec; investiture 15–20 Jan;
absolute majority 176 of 350; escrutinio general 4–7 Dec; PSOE gestora
22 members, Armengol), cesta de Navidad +8,6 % (OCU), pensions +~3,5 %
from Jan 2027 (definitive figure Tue 15 Dec), retirement age 67 from
1 Jan 2027, Christmas campaign 588.365 contracts (Randstad); P7 future
simple / lottery words / words of the year ("slopaganda", "human",
"mogging", "maxxing", FundéuRAE 2025 "arancel"), 8 golden sentences,
error clinic, Readers' Corner (editor's example + disclosure, promise
rolled to VOL.9), NEXT WEEK VOL.9 preview; P8 cloze 8 + MCQ 8 +
reading 4 + sentences 4 + translation 4 + matching 4 + dialogue 5 +
writing 1.

## TO-FILL (19 code spots, all open at press time, all boxed, carried over verbatim)

- P1 BREVES — RAE director result (2nd vote Thu 10 Dec).
- P3 facts — Goya nominations (Tue 15, 11:00) + Forqué winners (Sat 19).
- P4 — J16 results (3 spots, one group) + Champions J6 results (2 spots,
  one group, shared footnote).
- P6 result box — 10 spots (title 1 + header 1 + 8 numeric: turnout 1,
  PP votes/seats 2, PSOE 2, Vox 2, absolute majority 1).
- P6 pensions definitive figure (Tue 15 Dec).
- Consistency (W50 §6): winner is PP / Feijóo; never invent fill data;
  fill only from official sources.

## Target identity (fan-out proof)

- Registry vs core registry: 147/150 match on (page, level, key);
  keydiff=[137, 138, 150] — all three are reader-language keys, not
  target content: 137/138 are the E-section translation items 1–2 whose
  keys are the source sentences (Chinese in the core → German here),
  exactly as in W50 es-de; 150 is the Q150 writing-item key
  ("Offene Aufgabe — Mustertext unten auf dieser Seite", never printed).
  Spanish keys, stems, bodies, article text: 147/147 identical.
- P8 printed keys (keycheck_esde.py, REG vs keys printed in the P8 SVG
  answers region): 150/150, KEY DIFFS 0, pages 1–8 all present.
  p8.py compare vs core: CLEAN, missing=[], extra_count=0,
  keydiff=[137, 138] (same two reader-language keys, expected).
  Q150 prints only the note as "150. ✓ Siehe den Mustertext in
  Abschnitt H (99 Wörter)"; p8 compare sees ✓ on both sides.
- Quotes census (keycheck_esde.py): all 8 golden sentences body=1,
  p7=1, 0 defective.
- freeze.py diff core vs edition: 446 added Latin strings, all German
  explanation-layer text (glosses, notes, captions, furniture, P8 key
  notes); 389 removed-string entries without CJK (730 counting
  multiplicity; 321 union-distinct) — all tspan-split fragments, numbers
  and furniture artefacts, no Spanish sentence removed (p8 compare CLEAN,
  keycheck 147/150 with only reader-language keydiffs [137, 138, 150]); 0 added
  Latin strings read as Spanish sentences. Added CJK
  characters: 14, all U+3000 (ideographic space used as the furniture
  separator). (Build 5: 446, not 445 — the two corrected P8 key notes
  add one net string vs build 4: note 135 wraps to two lines and note 45
  changes its analysis fragment; all other pages byte-identical in the
  freeze diff. Removed-string counts corrected per round-3 observation O1:
  389/730/321, verified from the build-5 freeze-diff JSON.)
- Source diff edition vs core (changed lines, `diff | grep -c "^[<>]"`):
  content12.py 155, content34.py 146, content56.py 146, content7.py 88,
  content8.py 102, bslib4.py 6, render.py 6; svglib.py and run.py
  byte-identical to the core. Only types / notes / instructions /
  glosses / furniture / captions changed; keys, stems, bodies, article
  text untouched.

## Translation scope (German explanation layer)

- Exercise type labels: 完成句子→Sätze vervollständigen,
  单选→Multiple Choice, 词汇配对→Wörter zuordnen, 判断对错→Richtig oder
  falsch, 造句→Sätze bilden, 句型转换→Sätze umformen, 翻译→Übersetzen,
  写作→Schreiben, 完形单选→Lückentext (Auswahl). Instructions:
  填空→Ausfüllen, 判断→Richtig oder falsch, 造句→Sätze bilden,
  改写→Umformen, 翻译→Übersetzen, 写作→Schreiben,
  把词和释义配对→Zuordnen.
- Gloss style: `el X, <German> · el Y, <German>.` (comma after the Spanish
  term); box rows use `(German)` in round parens; dates as
  `4.–7. Dezember`.
- Masthead/furniture: top-strip center →
  `CADA SEMANA EN ESPAÑOL　JEDE WOCHE　SPANISCH, WIE SPANIEN ES LIEST`;
  sub → `SPANISCHE WOCHENZEITUNG　VOL.8　EL GORDO　LA INVESTIDURA　EL CINE`
  with spacing 11.5→1.0; badge line at y=614:
  `SPANISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR
  DEUTSCHSPRACHIGE LESER` (16pt, centered). Footer →
  `La Lucerna　SPANISCHE WOCHENZEITUNG VOL.8　TEXT AUF SPANISCH
  ERKLÄRUNGEN AUF DEUTSCH` + `Seite {n} von {total}` (f-string in
  bslib4.py). Gloss prefix `译注｜` → `HINWEIS　`. render.py PDF names →
  `La-Lucerna-VOL8-es-de.pdf` / `La-Lucerna-VOL8-es-de-web.pdf`.
- P7 quotes: German attributions kept to one line (≤ ~88 chars at 19.5pt
  in the 884px column) because quotes sit in fixed 108px slots.
- P8 specifics: `if e_["type"] == "写作"` → `"Schreiben"`; Q150 key →
  `Offene Aufgabe — Mustertext unten auf dieser Seite` (never printed).
  E-section 翻译: items 1–2 keys Chinese→German (bodies stay Spanish);
  items 3–4 bodies Chinese→German (keys stay Spanish).
- Kept verbatim (target content): all Spanish articles/headlines/stems/
  keys/facts, captions (Spanish), P7 teaching paragraphs, Marta example
  letter including fullwidth parens `（ejemplo, escrito por la
  redacción）` (Spanish text inside; W50 precedent), model text,
  TO-FILL boxes (19 code spots).
- German quotes „…" used in the P3/P5 "¿Y TÚ?" paragraphs; verified
  visually on the cards.

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py.
NEVER edit the Python build sources with muse.write/edit — they strip
bracketed text and flatten indentation; use exec Python replacements
instead. Translation map: scratch map.json (256 entries, 469
occurrences) + apply_map.py (verifies all counts in order, aborts
without writing on mismatch). Text export: scratch
export_text_fanout.py (stub-bslib4 approach; note the stub must define
GUT=28 — content56.py/content7.py use it at module level).

```
cd production/2026-w51/2026-w51-es-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/keycheck_esde.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see scratch render_driver.sh; 5s tight poll in foreground)
sh <scratch>/render_driver.sh
# slim (after render, before gates on the shipped PDFs; fat builds kept
# in scratch as fat-print-b5.pdf / fat-web-b5.pdf; text layer verified
# byte-identical at each step with pdftotext + cmp)
sh <scratch>/slim.sh
#   print: tools/jpeg_passthrough.py <fat print> <edition dir> <print-pt.pdf>
#          (A4 150 PPI q80) -> tools/font_dedup.py <print-pt.pdf> <print PDF>
#   web:   tools/flate_to_jpeg.py <fat web> <web-slim.pdf> --quality 80
#          (NO font_dedup on web)
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-es \
  --core-svg ../production/2026-w51/core-es/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-es/svg \
  --edition-svg svg/ --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 svg/p8-ejercicios.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-es/svg/p8-ejercicios.svg \
  --edition-p8 svg/p8-ejercicios.svg --total 150
./venv/bin/python occlusion_audit.py svg/
./venv/bin/python boxtitle_check.py . --json-dir <scratch>
./venv/bin/python spill_sweep.py . --json-dir <scratch>
./venv/bin/python style_check.py La-Lucerna-VOL8-es-de.pdf svg/
pdftotext La-Lucerna-VOL8-es-de.pdf print.txt
pdftotext La-Lucerna-VOL8-es-de-web.pdf web.txt   # must be byte-identical
```

## Measurements (final build 6, 2026-12-08 12:15 UTC — Fix 6 Stranger Things anniversary reframe; see FIX-LOG.md)

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99 words.
  Flow ends: P1-headline 1743/1828; P1-citas 2262/2300; P1-quiz 2491/2560;
  P2-feature col 1 y=1234/1540; P2 col3 ends 1130.83; P2-ex 2492/2580;
  P3-main col 1 y=1581 (bottom 1560 — flow cursor only; lowest article
  text y=1540.2, identical to core); P3 col3 ends 1528.25; P3-ex 2465/2580;
  P4-main col 2 y=1028/1080; P4 col3 ends 1163.0; P4-ex 2012/2580;
  P5-main col 1 y=1244/1560 (build 5: 1179; +65 = longer reframed article
  para); P5 col3 ends 1491.28 (build 5: 1460.75; +30.53 = one extra etvous
  wrap line); P5-ex 2406/2580 (unchanged); P6-main col 1 y=961/1540;
  P6 col3 ends 1416.45 (timeline box height 624.45); P6-ex 2458/2580;
  P7-a2 1157/1560; P7-b1 1190/1560; P7-b2 1410/1560; P7 col3 ends 1934.89;
  P8-ex col 3 y=1024/1252 (image bottom ~1238); P8-keys 2550/2560 (build 5:
  2518; +32 = Q68 note wraps to 2 lines + keys-column rebalance; footer
  rule y=2596, footer text y=2624 — keys end 46 units above the footer rule).
- Print PDF (slimmed): 259,273 bytes (< 1 MB),
  sha256 6b8179a97b6afbcdc1c0eed51fc9f0aae6496d7fae3d45b24b57ddde4675059e
  Fat render.py output was 1,561,323 B → jpeg_passthrough (A4 150 PPI q80,
  3 images swapped) → font_dedup (3 CJK families merged) 259,273 B.
  Text layer byte-identical fat vs slim (pdftotext + cmp). Fat build kept
  in scratch as fat-print-b6.pdf.
- Web PDF (slimmed): 278,460 bytes (< 7 MB),
  sha256 9bcc3f5d8d63d5230285dbadd712652c070a47abd1da2e309c27c80d8a4ee12b
  Fat webpdf.py output was 415,134 B → flate_to_jpeg q80 (3 images swapped)
  278,460 B; NO font_dedup on web. Fat build kept in scratch as
  fat-web-b6.pdf.
- pdftotext print vs web: byte-identical, 50,149 bytes raw (build 5: 50,027;
  +122 bytes = the reframe text); layout dumps also byte-identical. The
  article para is split only by the P5 column break in both dumps (col 1
  bottom → col 2 top), same shape as build 5 — verified fragment-wise.
- text.md: 53,366 bytes; registry keydiff vs core [137, 138, 150]
  (reader-language keys, expected — see "Target identity").
  sha256 093a535c1f66bdb1e56ca92585c7f674a5117831740b99210bd702fcb89cc3e8
  Exactly 9 lines changed vs build 5 (the seven reframe items; etvous =
  2 lines). Registry diff vs build 5 is exactly 2 entries (Q68/Q69 notes);
  all 150 keys identical.
- ABSTRACT.txt: 378 bytes (German), unchanged from build 5.
  sha256 2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical
  (repointed files: none); core integrity intact.
- freeze.py diff core vs edition: 465 added Latin (build 5: 446), 14 added
  CJK, all U+3000. Vs build 5 only p5 moved (+19, all reframe reflow
  fragments) and p8 moved by exactly the two note lines (Q68 "2025" wrap
  fragment + Q69 Mittwoch note); p1–p4/p6/p7 string sets byte-identical
  to build 5's freeze diff.
- p8.py extract: noted set 150/150 (parse: lines); compare vs core:
  CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (expected).
- keycheck_esde_fix6.py (scratch copy, fresh in-process build): REG 150;
  printed answers 150, pages 1–8; KEY DIFFS 0; REG vs CORE keys 147/150
  (diff 137/138/150, expected); quotes census 0 defective.
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 34 titles, 293 body lines, 0 DEFECT, 1 OBSERVE,
  1 marginal. The OBSERVE is P2 "LA NAVIDAD EN LAS CALLES　Märkte"
  over +58.0px — core overflows +112.0px on the same title, so the
  edition is BETTER than the core (straddle rule: observation, not a
  regression). P5 title "BENIDORM FEST　Zahlen" fits (no flag; core
  overflows +17.7px on its title).
- spill_sweep.py: 30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE. The
  build-4 BREVES fix holds: "bajo la lluvia." still inside the box
  (box bottom 2306, line y=2300.4); only the p5/p8 SVGs changed in build 6.
- style_check.py (slimmed print PDF): paper #fbfaf6 present; VOL.4/5 counts 0;
  CJK chars in visible text: 0; badges 138 total (A2 42 / B1 71 / B2 25)
  — identical to core; badge mismatches: none; badge non-ASCII hits: none.
  Fills outside palette are raster-image colors (photos/illustrations).
- pdf_edge_scan.py (D2 scan, slimmed print PDF): 8 pages, 0 TOUCH, 0 NEAR.
- Font minima (PyMuPDF, print PDF): p1 11.62, p2 12.75, p3 11.62,
  p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt — whole-doc
  minimum 10.12pt, above the 9.75pt floor. (Identical to build 5.)
- P8 last baseline MEASURED (not flow cursor; re-measured in build 6):
  SVG text y=2533.8 for "150. ✓ Siehe den Mustertext in Abschnitt H
  (99 Wörter)" (build 5: 2501.56; +32.24 = the keys-flow shift);
  PDF span origin (1111.58, 1900.35) at 10.125pt. The lowest keys text
  overall is item 112 ("112. B — Oxford gibt sein Wort am 1. Dezember
  bekannt") at SVG y≈2548.7 / PDF 1911.54pt, still ≈35.5pt above the
  footer rule (SVG 2596 / PDF 1947). Footer text baseline PDF y=1968.0.
- All 8 cards visually checked in build 4 (round 3); build 5 re-checked the
  changed page only (p8); build 6 re-checked the changed pages (p5 + p8):
  P5 article start + continuation + fact box + shb + etvous + Q68/Q78
  stems, P8 notes 68/69 + keys bottom — no overflow, overlap, or footer
  intrusion. The article para crosses the P5 column break (col 1 bottom →
  col 2 top), as in build 5; both halves read cleanly. Note 14
  ("La Navideña bis 7. Januar") unchanged.
- Edition SVG hashes (final build 6; only p5/p8 differ from build 5):
  p1-portada fc9e5ebf0591e0e07491ec76ab9cb6b9420a53d5d49f13e9c5da634265bad61e
  p2-vida a922e9a0225f6b4ae634233bf3d332f5d471332f4a39ab2028ef8e347b2c32a5
  p3-cultura 010cdc6d963b1807ffa7a2e9b359367edd3f42bce4e122d988a8ede9dc47f923
  p4-deporte 4703747771b4763f9603e09890254e2f835d24b092031ebbd5ea50bd22ad2cee
  p5-juventud 0a17343d8f166f131eb73c558e9f4dabe966df6c4c1a27acd7bc281ec5a3fd3d
  p6-afondo 40c0cc5b823911923ec2361528e1c89eacf161641b52066c0ebce7c692c825ee
  p7-lengua a08f64667c258ea81e9a01d4a52c6ba35c2b55d00df946be78e6dd69e49662f6
  p8-ejercicios 16e14f9747c6b84d6e41fec68bccad4d1778726612ab3a8d53268243fef769c9

## Proofread record

- Round 1 (builder self-pass, 2026-12-08): full read of the rendered
  product (all 8 SVG texts + all 8 cards opened and looked at). Defects
  found and fixed during the build — see FIX-LOG.md: (F1) P7 col3
  overflow pushing the next-week band into the footer (build 1) — fixed
  by shortening three German col-3 texts (build 2 confirmed col3 ends
  1934.89); (F2) P7 quotes duplicated "(Página N)" attributions, one
  wrapping into the next quote (build 2) — fixed by stripping the
  duplicate from the 8 German paragraphs (build 3, occlusion 0 flags);
  (F3) P1 décimo gloss wrapped to 2 lines crossing the row-B rule
  (build 2) — fixed by shortening to 1 line (build 3, occlusion 0 flags).
  Round 1 status: CLEAN. Independent proofreader to verify.
- Round 2 (independent, 2026-12-08, from scratch, build 3): NOT FINAL —
  1 issue. Everything else passed: F1/F2/F3 genuinely fixed (verified on
  the rendered cards), boxtitle P2 +58.0 px passed as observation, all
  gates re-run green, keys 137/138 verified correct, P8 last baseline
  measured, 19 TO-FILL verbatim, zero factual errors (fresh-checked
  against 2026-12-08 sources). The one issue: P1 BREVES spill — VALENCIA
  brief's "bajo la lluvia." +10.40 px below the box bottom (see FIX-LOG
  Fix 4). KIT corrections from round 2, all applied in build 4: freeze
  total is 445 (not 446 — stale build-2 data); boxtitle is 0 DEFECT,
  1 OBSERVE (not "1 DEFECT"); the "0 removed non-CJK strings" line was
  imprecise — 389 removed-string entries without CJK (730 counting
  multiplicity; 321 union-distinct), all tspan-split fragments / numbers /
  furniture artefacts, no Spanish sentence removed (counts corrected in
  build 5 per round-3 observation O1, verified from the build-5
  freeze-diff JSON). Round 2 also corrected the
  "no checks.py" claim: `2026-w51-es-en/checks.py` exists in the same
  target family; the adapted script runs CHECKS PASS (rc=0) for this
  edition.
- Round 3 (independent, 2026-12-08, build 4): FINAL — 0 issues. (The
  edition's publish was then HELD by the coordinator: the sibling es-nl
  round 3 found a core-inherited copular-analysis error also present here;
  fixed as Fix 5 in build 5.)
- Round 4 (builder self-proofread of build 5, 2026-12-08): 0 issues.
  See proofread-round4-self-build5.md. Only the p8 SVG changed vs build 4
  (aeaafdab…); text.md changed in exactly 2 lines (items 45, 135). All
  gates re-run green on the shipped slimmed build-5 artifacts (run.py
  TOTAL 150, freeze baseline 8/8, freeze diff 446 added Latin / 14 CJK,
  p8 extract 150/150, p8 compare CLEAN keydiff=[137, 138], occlusion
  0 flags, boxtitle 0 DEFECT 1 OBSERVE, spill 0 SPILL, style_check PASS,
  print/web pdftotext byte-identical, keycheck 150/150 KEY DIFFS 0,
  checks PASS, TO-FILL 19 verbatim). Full P8 card + 2× crops of notes 45
  and 135 + keys-bottom crop visually confirmed; P8 last baseline
  re-measured from PDF span origins (1876.17 pt; lowest keys text 31.7 pt
  above the footer rule). Independent proofread of build 5 follows
  (dispatched by the coordinator). NOTE (2026-12-08): that round-4 FINAL
  verdict does not stand in substance — the edition still presented
  «Stranger Things» season 5 as arriving in December 2026. Fixed as
  Fix 6 in build 6 (see FIX-LOG.md); a fresh independent round follows.
- Build 6 (fix agent self-proofread of the reframe, 2026-12-08): 0 issues
  in the reframe scope. All seven items verified in source + text.md +
  registry + rendered SVGs + both PDF text layers; old strings 0×
  everywhere; keys all preserved (Q68 B, Q69 C, Q76 viendo, Q78
  esperando, Q120 B); notes 14/45/135 untouched. All gates re-run green
  on the shipped slimmed build-6 artifacts (see Measurements, build 6).
  No independent proofread of build 6 in this task; a fresh round follows
  (dispatched by the coordinator).
- checks.py: adapted from the sibling `2026-w51-es-en/checks.py`
  (same es target family) as `checks_esde_fix5.py` in the build-5 fix
  scratch (run by the fix agent, rc=0); CHECKS PASS — 8 quotes ×2 each,
  badge 1, footer "SPANISCHE WOCHENZEITUNG VOL.8" ×8, TO-FILL 19,
  forbidden "2026-w51"/"W51"/"TODO"/"cover" all 0, CJK-in-SVG 0, page
  lines "Seite N von 8" once each for N=1–8.

## Notes / incidents

- Render lock contention (2026-12-08): driver 1 (started ~08:04) waited
  through holders w51-correct-zh-tw-it (from 08:01), cascade-zh-tw-ko
  (08:12), cascade-zh-tw-ja (08:20) and expired at 360 attempts
  (~08:34) without claiming. The ja holder's pid (5635) was dead with
  no render process anywhere and its lock unreleased — verified dead
  (no pid, no render.py/rsvg/cairosvg process system-wide, no ja
  process), the stale lock was removed at 08:31:31Z; the waiting
  cascade-zh-tw-nl driver (since 07:57) claimed it in the same second.
  Driver 2 (relaunched ~08:35) waited through es-it (08:35) and
  cascade-zh-tw-ko (08:38), claimed the free lock 08:45:19Z
  (memory available 1219 MB), render + webpdf ran clean, lock
  released 08:48:02Z. The next holder (fanout-it-zh-cn) claimed it
  08:48:03Z.
- Render lock contention, build 4 (2026-12-08): driver 1 waited through
  fanout-es-en, w51-fix-zh-tw-ja, followup-fix-zh-tw-fr, es-ja,
  fix-zh-tw-nl and cascade-zh-tw-pt and expired at 360 attempts
  (~09:45) without claiming; the runtime restarted ~09:45:54Z and the
  driver died with it (no render had run — PDFs still build 3).
  Driver 2 (relaunched 09:46:04Z) waited through es-ko, fanout-it-zh-tw,
  w51-fix-zh-tw-ja and cascade-zh-tw-pt, claimed the lock 09:55:31Z
  (memory available 866 MB), render + webpdf ran clean, lock released
  09:57:24Z.
- Render lock, build 5 (2026-12-08): driver claimed the free lock
  10:28:06Z (memory available 1433 MB) after a ~1 min wait behind
  fanout-es-zh-cn; render + webpdf ran clean, driver exited rc=0
  10:29:25Z. The driver's trap-release failed (its `release()` case
  pattern carried literal backslash-quotes, `*\"$$\"*`, so it never
  matched the owner pid); the lock was removed by hand right after,
  with owner.txt naming the driver's own pid 27564, verified dead, and
  no render process running anywhere. Next driver scripts: write the
  case pattern as `*$$*` (unquoted) — never with backslash-escaped
  quotes inside a file written by the agent.
- Render lock, build 6 (2026-12-08): driver waited through
  cascade-zh-tw-ja, fix-es-en-stranger, fanout-es-zh-cn,
  fix-es-nl-stranger, fix-es-fr-stranger, es-it-stranger (5 s foreground
  polls), claimed the free lock 12:12:05Z (pid 3404, memory available
  2,475 MB), render + webpdf ran clean, released 12:13:26Z. The
  corrected `*$$*` release pattern (unquoted) worked — the build-5
  trap bug did not recur.
- gates.sh freeze paths (build 6): the copied build-5 gates.sh runs the
  freeze commands with `../production/...` paths but from `weekly-git`,
  so freeze baseline/diff failed with FileNotFoundError (rc=1) on the
  first gates run; re-ran both from `tools/` (the KIT's documented cwd)
  with the same relative args — baseline 8/8, diff rc=0. The build-5
  scratch's freeze logs are evidently from manual runs from `tools/`,
  not from its gates.sh. Fix gates.sh's cwd or paths before reusing it.
- P3-main flow cursor ends at y=1581 vs bottom 1560: the flow cursor,
  not text — the lowest article text is y=1540.2, identical to the core.
  No visual issue (P3 card checked, occlusion 0 flags).
- P6 box rows ("¿CUÁNDO SE SABE EL GOBIERNO?", "EL CONGRESO") are
  Spanish-only data tables in the core (no explanation layer); the
  edition matches the core exactly (P6 col3 ends 1416.45 = core).
- Repo AGENTS.md says rendered PDFs/SVGs/PNGs are NOT kept in
  production/ (reproducible; final web PDFs under issues/) — the
  edition build dir holds working renders per the W50 fan-out
  precedent and the parent task; nothing from this task was committed
  or pushed.

## Files

- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-de/
  (content*.py, bslib4.py, svglib.py, run.py, render.py, svg/, cards/,
  assets/, La-Lucerna-VOL8-es-de.pdf, La-Lucerna-VOL8-es-de-web.pdf,
  2026-w51-es-de.text.md, ABSTRACT.txt, WEEKLY-KIT.md, FIX-LOG.md)
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-es-de-dec08/
  (w50-diff-*.txt, extract_cjk.py, cjk-literals.json, build_map.py,
  map.json, apply_map.py, fix_p7.py, fix_round1.py, render_driver.sh,
  render.log, build.log, build2.log, build3.log, svg-hashes-build2.txt,
  svg-hashes-build3.txt, freeze-base/, freeze-diff.json,
  keycheck_esde.py, keycheck.log, registry.json, export_text_fanout.py,
  svg-text-dump.txt, print.txt, web.txt, core-es.json, core-boxtitle/,
  core-spill/)
- Fix scratch (build 4): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-de-spill-dec08/
  (render_driver.sh, render.log, run-build4.log, svg-hashes-build3.txt,
  svg-hashes-build4.txt, svg-hashes-after-render.txt, shas-build4.txt,
  freeze-base/, freeze-base.log, freeze-diff.json, freeze-diff.log,
  p8-extract.log, p8-compare.log, occlusion.log, boxtitle/, boxtitle.log,
  spill/, spill.log, style.log, print.txt, web.txt, keycheck_esde_fix.py,
  keycheck.log, registry.json, checks_esde_fix.py, checks.log,
  crop-p1-breves-fix.png, crop-p1-rowB.png)
- Fix scratch (build 5): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-de-r3-dec08/
  (render_driver.sh, render.log, slim.sh, slim.log, fat-print-b5.pdf,
  fat-web-b5.pdf, print-fat.txt, print-slim.txt, web-fat.txt, web-slim.txt,
  run-build5.log, export-build5.log, text-build4.md, svg-hashes-build5.txt,
  svg-hashes-after-gates.txt, shas-build5.txt, freeze-base/,
  freeze-base.log, freeze-diff.json, freeze-diff.log, p8-extract.log,
  p8-compare.log, occlusion.log, boxtitle/, boxtitle.log, spill/,
  spill.log, style.log, checks_esde_fix5.py, checks.log,
  keycheck_esde_fix5.py, keycheck.log, registry.json, edition-copy/,
  measure_p8.py, p8-measure.log, gates.sh, crop-p8-note45.png,
  crop-p8-note135.png, crop-p8-keys-bottom.png)
- Fix scratch (build 6): /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-de-stranger-dec08/
  (apply_fix6.py, render_driver.sh, render.log, slim.sh, slim.log,
  fat-print-b6.pdf, fat-web-b6.pdf, print-fat.txt, print-slim.txt,
  web-fat.txt, web-slim.txt, print-layout.txt, web-layout.txt,
  run-build6.log, export-build6.log, text-build5.md, svg-hashes-build6.txt,
  svg-hashes-after-gates.txt, shas-build6.txt, freeze-base/,
  freeze-base.log, freeze-diff.json, freeze-diff.log, p8-extract.log,
  p8-compare.log, occlusion.log, boxtitle/, boxtitle.log, spill/,
  spill.log, style.log, edge/, edge.log, checks_esde_fix6.py, checks.log,
  keycheck_esde_fix6.py, keycheck.log, registry.json, edition-copy/,
  measure_p8.py, p8-measure.log, gates.sh, gates-run.log,
  export_text_fanout.py, crop-p5-article-top.png,
  crop-p5-article-start.png, crop-p5-para-start.png, crop-p5-factbox.png,
  crop-p5-col3.png, crop-p5-shb.png, crop-p5-exercises.png,
  crop-p8-notes6869.png, crop-p8-keys-bottom.png)
