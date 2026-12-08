# WEEKLY KIT — The Lucerna Spanish Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=es, reader=en). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-08 by the W51 fanout-es-en-dec08 builder. No commit, no push
in this task. Spanish body text, numbers, facts and answer keys are frozen
from the core — only the explanation layer was written in English (glosses,
notes, furniture, answer notes, section instructions, captions). TO-FILL
items are kept verbatim. First es-family fan-out in W51.

Build 5 (2026-12-08, fix agent fix-es-en-r3-dec08): two P8 grammar-note
fixes from the round-3 core-inherited sweep — note 135 copular analysis
"(S + V + object)" → "(Time first, verb, then subject)" and note 45
"(S + V + object + time)" → "(S + V + predicative complement + time)"
(see FIX-LOG.md F5/F6). Only p8-ejercicios.svg changed vs build 4. Print
and web PDFs are the slimmed builds (jpeg_passthrough + font_dedup print,
flate_to_jpeg web); raw renders kept in the build-5 scratch dir. Publish
still HELD until the round-3 re-proofread lands — do not publish.

Build 6 (2026-12-08, fix agent fix-es-en-stranger-dec08): the seven-item
Stranger Things anniversary reframe (see FIX-LOG.md F7) — season 5 aired
in 2025, not December 2026. Spanish strings verbatim identical to the
es-pt build-11 pattern. Only p5 + p8 SVGs changed vs build 5. Print and
web PDFs are the slimmed builds (jpeg_passthrough + font_dedup print,
flate_to_jpeg web); raw renders kept in the build-6 scratch dir. Publish
still HELD until the fresh independent re-proofread lands.

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life;
  P3 culture; P4 sports; P5 youth; P6 deep-read + charts; P7 language
  column (3 levels) + error clinic + word of the week + reader letters +
  sentences of the week + next-issue preview; P8 assessment + writing +
  all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 48 / B1 74 / B2 28; by type: Sentence completion 47,
  Multiple choice 52, Vocabulary matching 16, Sentence building 7,
  Sentence transformation 6, True or false 4, Cloze choice 13,
  Translation 4, Writing 1. Unified registry numbering 1–150;
  P8 answers registry-generated. MCQ key distribution (n=52):
  A15 / B25 / C12 (unchanged from core).
- P8 model text: 99 words («Mi semana de Navidad»).
- P8 answers minimum font: 10.12pt (13.5 SVG units; same as the core).
- Reader language: English (en). Explanations fully in English; excerpt
  in Spanish, shared across natives; abstract = practice framing, in
  English. Pairing badge visible on masthead ("TEXT IN SPANISH
  EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS").

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 El Gordo draw Tue 22 Dec 9:00 Teatro Real (2.87bn euros,
400,000 per décimo); P2 Christmas markets (Plaza Mayor, Santa Llúcia
since 1786, Belén fair), lights, ice rink; P3 Goya nominations Tue 15
Dec 11:00 (232 features), Forqué awards Sat 19 Dec IFEMA, Avengers:
Doomsday Thu 17 Dec, Dune: Part Three Fri 18 Dec, Granada European
Capital of Culture 2031; P4 La Liga matchday 16 (Fri 11–Mon 14 Dec),
matchday 17 (Sat 19–Sun 20 Dec), Copa del Rey round of 32 (Tue 15–Thu
17 Dec), Champions matchday 6 (Tue 8–Wed 9 Dec); P5 Benidorm Fest songs
Thu 17 Dec (18 songs, final Sat 30 Jan 2027), Stranger Things vol. 2
Thu 25 Dec 2025, one year ago (finale Wed 31 Dec 2025); P6 investiture (election 29 Nov, Cortes constituted Wed 23
Dec, investiture 15–20 Jan, absolute majority 176/350), Christmas food
basket +8.6%, pensions, retirement age 67 from 1 Jan 2027; P7 future
simple / lottery words / words of the year, error clinic, word of the
week (corazonada), reader letters (editor's example + disclosure,
promise rolled to VOL.9), 8 sentences of the week quoted verbatim from
this issue, NEXT WEEK VOL.9 preview; P8 cloze 8 + MCQ 8 + reading 4 +
sentence building 4 + translation 4 + matching 4 + admin dialogue 5 +
writing 1.

## TO-FILL (19 spots, all open at press time, all boxed, carried over verbatim)

- RAE director, 2nd vote Thu 10 Dec (P1 BREVES).
- Goya nominations, Tue 15 Dec 11:00 (P3 box).
- Forqué winners, Sat 19 Dec (P3 box).
- Jornada 16 results, 11–14 Dec (P4 article + P4 results box).
- Champions matchday 6 results, 8–9 Dec (P4 article + P4 results box).
- P4 fixtures note, final bare [TO-FILL] (results of J16 + Champions).
- P6 result box (10 spots): box title, official 29-N result head,
  participation, PP votes/seats, PSOE votes/seats, Vox votes/seats,
  absolute-majority (176)? question.
- Pensions, definitive figure Tue 15 Dec (P6 basket box).

## Target identity (fan-out proof)

- Registry vs core registry: 148/150 match on (page, level, key);
  keydiff=[137, 138] — the two legitimate translation keys (Chinese
  model answers → English: 137 "Tuesday is the El Gordo draw day.",
  138 "The songs are unveiled on Thursday."). Q150 key frozen in
  Chinese ("（开放题，范文如下）", byte-identical to the core); only its
  note is English. Export cross-check and three-way check (a) agree.
- P8 printed keys (substring check on the rendered print PDF answers
  block): 149/149 found, missing=[] (Q150 prints only its note by
  design: "150. ✓ See the model text in section H on this page
  (99 words)").
- p8.py extract: noted set 150/150 (core 150, edition 150); compare vs
  core: CLEAN, missing=[], extra_count=0, keydiff=[137, 138].
- freeze.py diff core vs edition: 434 added Latin strings, all English
  explanation-layer text (glosses, notes, captions, furniture, P8 key
  notes); added CJK characters: 9, all U+3000 (ideographic space used
  as the furniture separator). Removed strings: the Chinese explanation
  layer plus re-wrapped Spanish fragments (same Spanish words, new line
  breaks — verified: no added string contains non-U+3000 CJK). No
  article text, stem, headline or key removed.
- Source diff edition vs core (content*.py, bslib4.py): translation map
  (261 entries, map.json + apply_map.py) plus one layout fix — BREVES
  box height 416 → 432 (see FIX-LOG.md). Keys, stems, bodies, article
  text untouched.

## Translation scope (English explanation layer)

- Exercise instructions ("Fill in", "Build the sentence", "Translate",
  "Write", "Rewrite", "Match word to definition", "Read the page N
  article and choose the correct answer", "Complete the sentences with
  ...", "Fill in with a word from the box", "Put the words in order
  ...", "Look at the two charts above ...", "Fill in with the
  comparative ...", "Rewrite the sentences in the present perfect ..."),
  glosses (Note | ...), P8 key notes, section instructions, masthead
  tagline, footer ("Spanish text / English explanations"), "— PÁGINA
  {n} —" separators kept in Spanish (page furniture), type names
  (see Spec), "Answers on page 8", "Levels are mixed — find your
  number", "One short English note per item / ✓ marks the writing
  task", "Answer key — arranged by page; just find the number".
- P1 tagline replaced (de-en precedent): "TEXT IN SPANISH
  EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING
  READERS" (not the W50 extra-line approach).
- Kept in Spanish: all article text, stems, bodies, headlines, keys
  (except 137/138), model text, writing prompt, TO-FILL boxes, example
  letter text, captions, P7 teaching paragraphs, "— PÁGINA {n} —"
  separators, "LA PALABRA DE LA SEMANA" / "CARTAS DE LOS LECTORES" /
  "FRASES DE LA SEMANA" / "LA PRÓXIMA SEMANA" furniture heads (with
  English gloss where the core had a Chinese one).
- P2 box title shortened to fit the single-column box: "LA NAVIDAD EN
  LAS CALLES　Markets" (see FIX-LOG.md). P5 box title "BENIDORM FEST,
  EN CIFRAS　Figures" kept; its +55.7px overhang is inherited-class
  (core +17.7px) and lands in empty column space.

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, checks.py. Translation map: scratch map.json (261 entries)
+ apply_map.py (verifies all counts in order, aborts without writing
on mismatch). Text export: scratch export_text_fanout.py (stub-bslib4;
also stubs text_w, GUT, illus_cine/illus_micro, Flow.y — names the
es core uses that the en-de stub did not need). Three-way check:
scratch three_way_check.py.

```
cd production/2026-w51/2026-w51-es-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see scratch render_driver.sh; 5 s tight poll while held)
sh <scratch>/render_driver.sh   # runs render.py (webpdf.py is internal)
# slim (build 5: shipped PDFs are slimmed; raw renders kept in scratch)
# print: jpeg_passthrough (A4x150 q80) then font_dedup; web: flate_to_jpeg
# q80 only, never font_dedup on web; verify pdftotext byte-identical
# raw vs slimmed (plain + -layout) before installing as the edition PDFs
./venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py <raw-print.pdf> . <scratch>/print-jpeg.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf <scratch>/print-slim.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <raw-web.pdf> <scratch>/web-slim.pdf
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-es \
  --core-svg ../production/2026-w51/core-es/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-es/svg \
  --edition-svg svg/ --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 svg/p8-ejercicios.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-es/svg/p8-ejercicios.svg \
  --edition-p8 svg/p8-ejercicios.svg --total 150
./venv/bin/python occlusion_audit.py svg/ --core ../production/2026-w51/core-es/svg
./venv/bin/python boxtitle_check.py . --json-dir <scratch>
./venv/bin/python spill_sweep.py . --json-dir <scratch>
pdftotext La-Lucerna-VOL8-es-en.pdf print.txt
pdftotext La-Lucerna-VOL8-es-en-web.pdf web.txt   # must be byte-identical
```

## Measurements (final build 6, 2026-12-08 12:05 UTC — see FIX-LOG.md F7)

Build 6 is the seven-item Stranger Things anniversary reframe (Spanish
verbatim identical to the es-pt build-11 pattern). Only p5 + p8 changed
vs build 5; all other measurements below are build-6 values.

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 99
  words. Flow ends: P1-headline 1743/1828; P1-citas 2262/2300;
  P1-quiz 2491/2560; P2-feature 1262/1540; P2-ex 2492/2580; P3-main
  1522/1560; P3-ex 2495/2580; P4-main 998/1080; P4-ex 2012/2580;
  P5-main 1244/1560 (was 1179 in build 5 — the longer para); P5-ex
  2406/2580; P6-main 961/1540; P6-ex 2458/2580; P7-a2 1157/1560;
  P7-b1 1190/1560; P7-b2 1380/1560; P7 col3 ends 1963.89 (= core
  exactly); P8-ex 1024/1252; P8-keys 2502/2560 (footer rule y=2596,
  footer text y=2624).
- P8 last baseline MEASURED (not the flow cursor): SVG text y=2485.90
  (entry 150, "150. ✓ See the model text in section H on this page
  (99 words)", unchanged from build 5); PDF span origin y=1864.43 pt
  (= 2485.90 × 0.75). Core last baseline 2454.58. Flow cursor 2502 =
  baseline + 16.10. Footer clearance: 2596 − 2485.90 = 110.10px SVG =
  82.58pt. Lowest answer line is entry 74's wrapped note at baseline
  2553.70 (42.3px clear of the footer rule).
- Print PDF (slimmed): 256,225 bytes (< 1 MB),
  sha256 1f3ed5097d7be81a1c797c0f2ada5304d5130ae04bdb545d7bd78fae92c8f2e9
  Raw render 1,558,277 B → jpeg_passthrough (A4×150 q80) 299,450 B →
  font_dedup (3 CJK families merged, 5/8 pages remapped) 256,225 B.
- Web PDF (slimmed): 275,383 bytes (< 7 MB),
  sha256 0e6acfdd2d1ce9d5a5f79339f1355173d5ee7ad5a339cf2d50d84f8c4a323c36
  Raw render 412,057 B → flate_to_jpeg q80 275,383 B (no font_dedup
  on web). Text layer byte-identical raw vs slimmed for both PDFs
  (pdftotext plain + -layout).
- pdftotext print vs web (slimmed): byte-identical, 49,197 bytes
  (raw), 112,017 bytes (-layout). (Build 5: 49,078 / 111,691 — the
  +119 raw bytes are the seven reframe items.)
- text.md: 52,383 bytes (+124 vs build 5 — exactly the seven items);
  1,383 lines; registry keydiff vs core [137, 138].
  sha256 40bf8deab6bf50fd5610aceb51395c7448624117a1f863c7b0e458fec00f7db2
- ABSTRACT.txt: 266 bytes (English, unchanged from build 4).
  sha256 8a531d2bafbf257869030f124b7bda39f276b176f151139bbef8faa8269730be
- Edition SVG hashes (§5, build 6; only p5 + p8 changed vs build 5,
  p1–p4, p6, p7 identical):
  - p1-portada 3307ba3ccaac3076016a17047e7fffb206f393e812a8cf32c11f4986cba2ac60
  - p2-vida ed1d7fdc927276c5ebc9ec128c8c5a49eb41c9b0db17f9948bc218cd85e8337f
  - p3-cultura 08ea99406c33bfebe181e10ef74bd0eeb215ce99da6c43fc501eff79585f1d06
  - p4-deporte 745d985e5e7990ef66c6a042596ca4c279c62b56feaea36c4643a2c8ddea06b2
  - p5-juventud 86705c955171b8299c1361714b89242f2e8b2a5662ff24ccc2fcabeaa20afa34
  - p6-afondo f4f9f50111d04d06ddfce6d7e273d26c053e15090656d0feda3a4c668e619d08
  - p7-lengua 3c4e0f7262ef77ddcd6a75944266e797777529c96cc696925b67f6c4fa1d951c
  - p8-ejercicios 9998377cb906d74649f1a5839c82f2759e3fa90677f05e6d4e37a14ab349d98d
- Core SVG hashes (for reference): p1 b033ef0674645354b279af81d4ae123604e62a46815c29a5958a86ba83e221fc;
  p2 3e425bb1dd2e3d8435a9f47db78ae15c5034031c083a288b58ff5dc102739571;
  p3 55d49cf2d7ea053ca419c76ea1f02fa7fdcec16806e575897b1d3d03d39b3f20;
  p4 1f566725cdffd25b1f6d6c64745b56c568020345dec01556e13ad46b8a7867c7;
  p5 26308f935092ecc20d451765fa364d80c70463abea8183c574e0f37c4cb4f;
  p6 eb77b14979e1950e7ba448e255ee8fd04fa84e585e1481842a716acda7c9264f;
  p7 9f477b634704eb77cb3838038bd5f4941d44484597af2ceba0af41a5e1b9da0d;
  p8 8cedb243ae0ac5544756c078d050bbacae7f903971324d40288c43f87ec27d5b.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by the run).
- freeze.py diff core vs edition: 454 added Latin strings (build 5:
  435; +19, all p5 reflow fragments of the seven items; every other
  page's count identical to build 5), added CJK characters: 9, all
  U+3000. String-set diff vs the build-5 freeze JSON: ONLY p5/p8
  fragments of the seven items changed. No article text, stem,
  headline or key added or removed.
- p8.py extract: noted set 150/150 (= core 150); compare vs core:
  CLEAN, missing=[], extra_count=0, keydiff=[137, 138].
- occlusion_audit.py: selftest OK (all 6 planted classes fired),
  0 flags; NEW vs core: 0.
- boxtitle_check.py: 34 titles, 286 body lines, 0 DEFECT, 2 OBSERVE,
  0 marginal. P2 "Markets" over +69.0px (core +112.0px, inherited);
  P5 "Figures" over +55.7px (core +17.7px, inherited). Both overhangs
  land in empty next-column space at that y (verified on the card).
- spill_sweep.py: 30 boxes, 75 candidates, 0 SPILL, 75 OBSERVE.
- Font minima (PyMuPDF, slimmed print PDF): p1 11.62, p2 12.75,
  p3 11.62, p4 12.75, p5 11.62, p6 12.75, p7 11.62, p8 10.12 pt —
  whole-doc minimum 10.12pt, above the 9.75pt floor (P8 10.12pt =
  core). Identical to build 5.
- checks.py: PASS (phrases [2]×8, badge 1, footer ×8, TO-FILL 19,
  no forbidden strings, CJK-in-SVG 0, page lines ×1 each).
- Three-way check: (a) registry keys vs core 148/150, diff=[137, 138]
  (legitimate translation keys); (b) printed keys from the rendered
  print PDF answers block 149/149 (excl. Q150, by design); (c)
  key-in-article 150 checked, missing=[].
- style_check.py: rc=0; badges 138 total, 0 mismatches; CJK chars in
  visible text: 0; paper #fbfaf6 present.
- keycheck (REG vs printed P8 keys + quotes census): KEY DIFFS 0,
  quotes 0 defective (8/8, body 1× + P7 1× each).
- Edge scan (pdf_edge_scan.py): 8 pages, 0 TOUCH, 0 NEAR.
- Rendered P5 card viewed + crops: article reflows cleanly and ends
  "¿qué pasó con Once y con Vecna?"; fact-box Stranger entry wraps to
  3 lines inside its box; shb "el viernes 25 vuelve «Stranger
  Things», un año después.", etvous "¿Vuelves a ver «Stranger
  Things» el 25…" + "…again on the 25th…", Q68 stem (3 lines), Q78
  "Todos estaban ___ el capítulo final." all as printed. P8 crops
  viewed: "68. B — Stranger Things vol. 2 premiered 25 Dec 2025" and
  "69. C — Finale Wed 31 Dec 2025, also in US cinemas" on one line
  each; entry 150 clear above the footer rule.

## Proofread record

- Round 1 (builder self-pass, 2026-12-08): full read of the exported
  text (1,384 lines) + visual check of all 8 rendered pages — see
  proofread-round1.md. Zero findings requiring changes. Defects found
  and fixed during the build are in FIX-LOG.md. Independent proofreader
  to verify.
- Round 2 (independent, 2026-12-08): see
  proofread-round2-independent.md. Verdict: FINAL — 0 issues. (Build 4
  SHAs verified; all gates re-run independently and green.)
- Round 3 (fix self-proofread, 2026-12-08, build 5): see
  proofread-round3-fix.md. Verdict: FINAL — 0 issues. Covers the F5/F6
  fixes only: both notes verified in source, SVG, rendered PDF text
  and on the rendered P8 card; note 14 confirmed unchanged; core
  untouched; all gates re-run green on the shipped build-5 artifacts.
  Independent re-proofread of build 5 still pending (publish HELD).
- Build 6 (fix self-proofread, 2026-12-08): see FIX-LOG.md F7. Covers
  the seven-item Stranger Things anniversary reframe only: all seven
  items verified in source, text.md, registry, SVGs, rendered PDF text
  layers (both) and on the rendered P5/P8 cards; old strings 0×
  everywhere; unchanged-by-design items confirmed (Q69 key C, Q76
  "viendo", D V/F Vol. 1 Verdadero, P8 Q120 key B, notes 14/45/135);
  core untouched; all gates re-run green on the shipped build-6
  artifacts. A fresh independent re-proofread follows (publish HELD).

## Notes / incidents

- Render lock contention: first driver (started 08:25:23Z, 845 MB
  available) exhausted 240 attempts over 20 min through 5 holders
  (w51-cascade-zh-tw-ja, es-it-w51, cascade-zh-tw-nl, cascade-zh-tw-ko,
  fanout-es-de) and exited 1 without ever claiming the lock; second
  driver (started 08:46:07Z, 1,289 MB available, 480 attempts) claimed
  the lock ~09:09 UTC, render ran clean, lock released 09:14:00Z.
  Neither driver ever touched another holder's lock.
- Build 5 render contention: two renders needed (5a before the note-45
  precision fix, 5b after). Driver 5a (started 10:31:07Z, 1,519 MB
  available) claimed the lock 10:32:44Z through holder fix-es-nl,
  render OK, lock released 10:35:00Z. Driver 5b (started 10:38:07Z,
  1,335 MB available) polled through 5 holders (es-it-correction,
  es-ru-fix, fix-es-ko-b6, es-ja-w51-fix6, es-zh-tw-w51 took it at
  10:54:04Z just after), claimed the lock ~10:52Z, render OK, lock
  released 10:54:00Z. Neither driver ever touched another holder's
  lock. Render 5a output was superseded by 5b and never shipped.
- Build 6 render contention: driver started 11:57:56Z (2,021 MB
  available), polled through 2 holders (w51-cascade-zh-tw-ja-dec08
  pid 1987, corr-zh-tw-en-dec08 pid 2232), claimed the lock after
  12:02:20Z, render OK 12:03:40Z, lock released 12:03:40Z. Never
  touched another holder's lock.
- Build 6 slimming: ships slimmed PDFs (print 256,225 B, web
  275,383 B) with raw renders kept in the build-6 scratch dir
  (print-build6-raw.pdf, web-build6-raw.pdf). Text layer verified
  byte-identical raw vs slimmed (plain + -layout) for both PDFs before
  installing.
- Build 5 slimming: build 4 shipped raw renders (print 1,558,168 B);
  build 5 ships slimmed PDFs (print 256,131 B, web 275,291 B) with
  raw renders kept in the build-5 scratch dir (print-raw-1558184.pdf,
  web-raw-411965.pdf). Text layer verified byte-identical raw vs
  slimmed (plain + -layout) for both PDFs before installing.
- Known non-defects carried over from the core (not fixed): P7 frases
  rows 2/6/7 wrap to 2 lines (nominal row 126.7px vs 108px pitch);
  glyph ink does not collide — same as the core. The P2/P5 box-title
  overhangs are inherited-class (see boxtitle above). The P1 BREVES
  box shortfall WAS fixed in this edition (416 → 432); the core still
  carries it.
- The edition's remaining CJK in SVG text is only U+3000 (ideographic
  space, the SOP furniture separator, 9 added chars) and the full-width
  parentheses （） around the Spanish words "ejemplo, escrito por la
  redacción" in the P7 sample letter (inherited from the core's target
  text). No Chinese ideographs anywhere in the edition SVGs.
- Repo AGENTS.md says rendered PDFs/SVGs/PNGs are NOT kept in
  production/ (reproducible; final web PDFs under issues/) — the
  edition build dir holds working renders per the W50 fan-out
  precedent and the parent task; nothing from this task was committed
  or pushed.

## Files

- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-en/
  (content*.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py,
  checks.py, svg/, assets/, La-Lucerna-VOL8-es-en.pdf,
  La-Lucerna-VOL8-es-en-web.pdf, 2026-w51-es-en.text.md, ABSTRACT.txt,
  WEEKLY-KIT.md, FIX-LOG.md, proofread-round1.md,
  proofread-round2-independent.md, proofread-round3-fix.md)
- Scratch (build 5):
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-en-r3-dec08/
  (build5-run.log, build5b-run.log, dump-reg5b.log, export5.log,
  export5b.log, checks5.log, checks5b.log, freeze-baseline5.log,
  freeze-baseline5b.log, freeze-diff5.json/log, freeze-diff5b.json/log,
  freeze-adjudication5.txt, freeze-adjudication5b.txt,
  p8-extract5.log, p8-extract5b.log, p8-compare5.log, p8-compare5b.log,
  occlusion5.log, occlusion5b.log, boxtitle5.log, boxtitle5b.log,
  spill5.log, spill5b.log, style5b.log, three_way_check5b.py,
  three-way5b.log, registry.json, registry-build5.json,
  registry-build5b.json, print.txt, print-raw.txt, print-slim.txt,
  print-raw-layout.txt, print-slim-layout.txt, web-raw.txt,
  web-slim.txt, web-raw-layout.txt, web-slim-layout.txt,
  print-raw-1558184.pdf, web-raw-411965.pdf, print-jpeg.pdf,
  print-slim.pdf, web-slim.pdf, slim-print1.log, slim-print2.log,
  slim-web.log, svg-hashes-build5.txt, svg-hashes-build5b.txt,
  render_driver5.sh, render_driver5b.sh, render5.log, render5b.log,
  card-p8-8.png, crop-45.png, crop-135.png, crop-150-footer.png)
- Scratch (build 6):
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-en-stranger-dec08/
  (build6-run.log, dump-reg6.log, dump_reg6.py, export6.log,
  export_text6.py, checks6.log, freeze-baseline6.log,
  freeze-diff6.json/log, freeze-diff6-strict.json/log,
  p8-extract6.log, p8-compare6.log, occlusion6.log, boxtitle6.log,
  spill6.log, style6.log, keycheck_es_en6.py, keycheck6.log,
  three_way_check6.py, three-way6.log, edge6.log, registry-build6.json,
  reg-keycheck6.json, print.txt, print-final.txt, web-final.txt,
  print-raw.txt, print-slim.txt, print-raw-layout.txt,
  print-slim-layout.txt, web-raw.txt, web-slim.txt, web-raw-layout.txt,
  web-slim-layout.txt, print-build6-raw.pdf, web-build6-raw.pdf,
  print-build6-jpeg.pdf, print-build6-slim.pdf, web-build6-slim.pdf,
  slim-print1-build6.log, slim-print2-build6.log, slim-web-build6.log,
  svg-hashes-build5.txt, svg-hashes-build6.txt,
  svg-hashes-after-render.txt, svg-hashes-after-recheck.txt,
  svg-hashes-after-keycheck.txt, shas-build6.txt, text-build5.md,
  content56.py.build5.bak, render_driver6.sh, render6.log,
  p5-layout.txt, qc-para-p5.png, qc-factbox-p5.png,
  qc-shb-etvous-p5.png, qc-q68-p5.png, qc-q68-q78-p5.png,
  qc-q68-q69-p8.png, qc-p8-bottom.png)
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-es-en-dec08/
  (map.json, apply_map.py, extract_cjk.py, cjk-literals.json,
  distinct-values.txt, registry.json, build.log, build2.log,
  build3.log, build4.log, checks.log, freeze-baseline.log,
  freeze-diff.json/log, occlusion.json/log, boxtitle.log, spill.log,
  p8-extract*.json/log, p8-compare.json/log, render.log,
  render_driver.sh, export_text_fanout.py, export.log,
  three_way_check.py, three_way_check.log, print.txt, web.txt,
  print-raw.txt, web-raw.txt, print-nolayout.txt, p8-bbox.xml,
  svg-hashes-build3.txt, svg-hashes-build4.txt, png/)
