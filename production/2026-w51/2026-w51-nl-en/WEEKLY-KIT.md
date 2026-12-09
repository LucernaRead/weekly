# WEEKLY KIT — The Lucerna Dutch Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=nl, reader=en). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-08/09 by the W51 fanout-nl-en-dec08 builder. No commit, no push
in this task. Dutch body text, numbers, facts and answer keys are frozen
from the core — only the explanation layer was written in English (glosses,
notes, furniture, answer notes, section instructions, captions). The two
sanctioned exceptions are the translation-exercise keys Q137/Q138 (English)
and the Q139/Q140 stem direction (English source, Dutch key). TO-FILL items
are kept verbatim. Closest precedent: 2026-w51-zh-cn-en (same reader en);
furniture/instr conventions from 2026-w51-es-en and 2026-w51-ko-en.

Build 2 (2026-12-09, gate fixes): the round-1 gates found 2 occlusion
flags (P2 title "A way to remember"), 3 boxtitle DEFECTs and 1 inherited
spill (+7.77px, same as core). Shortened three box titles to one-word
glosses and raised the P2 facts box by 16px (see FIX-LOG.md F2). Only
p1-voorpagina.svg, p2-leven.svg and p6-verdieping.svg changed vs build 1.
Print and web PDFs are the slimmed builds (jpeg_passthrough + font_dedup
print, flate_to_jpeg web); raw renders kept in the build scratch dir.
Self-proofread (round 1) CLEAN — see proofread-round1-self.md.
Independent proofread follows — do not publish until it lands FINAL.

## Spec

- Masthead: VOL.8, week of December 14 to December 20, 2026. Frontmatter
  vol = 8 (production/volumes.json, VOL.8 already allocated for 2026-W51).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life;
  P3 culture; P4 sports; P5 youth; P6 deep-read + chart; P7 language
  column (3 levels) + error clinic + word of the week + reader letters +
  sentences of the week + next-issue preview; P8 assessment + writing +
  all answers.
- Exercises: 150 total; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38;
  by level A2 47 / B1 71 / B2 32; by type: Sentence completion 64,
  Multiple choice 45, Vocabulary matching 8, True or false 7,
  Sentence building 8, Cloze choice 13, Translation 4, Writing 1.
  Unified registry numbering 1–150; P8 answers registry-generated.
- P8 model text: 98 words ("Mijn week met de Top 2000 en de kerstmarkt").
- P8 answers minimum font: 10.12pt (whole-doc minimum; P1–P7 11.62pt).
- Reader language: English (en). Explanations fully in English; abstract
  in English. Pairing badge visible on masthead ("TEXT IN DUTCH
  EXPLANATIONS IN ENGLISH — THE EDITION FOR ENGLISH-SPEAKING READERS").
  Kicker width 804.8px, limit 1774.

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 Buma misses the 17 December deadline, advice only around
15 January; minority cabinet D66/VVD/CDA with no majority; Belastingplan
Senate vote Tue 15 Dec; P2 Christmas holidays from Sat 19 Dec, NS new
timetable Sun 13 Dec with line numbers, Dickens Festijn 34th edition,
Amsterdam Light Festival to 17 Jan; P3 full Top 2000 list Mon 14 Dec,
top 10 Mon 7 Dec 17:00–18:00 (not fixed at press time — VOL.9), 28th
edition, Jeroen Kramer (70) leaves the Sinterklaasjournaal; P4 Eredivisie
round 15 results (PSV 2–1 at AZ, Feyenoord 0–1 at Willem II, Ajax 4–0
vs Utrecht), round 16 TO-FILL, round 17 Fri 18–Sun 20 Dec last before
the winter break, darts World Championship to 3 Jan, Verstappen Abu
Dhabi GP win, Conijn/Grevelt skating, Jílek 10 km world record; P5 3FM
Serious Request from the Glass House in Arnhem Fri 18 Dec, Spotify
Wrapped 2026 (Lil Kleine most-streamed), Expeditie Robinson ep. 7 Sun
13 Dec / ep. 8 Sun 20 Dec, Winter Vol Liefde season 4 from Mon 4 Jan
2027; P6 fatbike minimum age 14 (cabinet decision Fri 4 Dec, law
2.5–3 years out, helmet duty under-18s planned 1 Sep 2027), Intersolve
gift-card outage from Wed 2 Dec (chart: practice data, 100 young
people), Belastingplan passed Tweede Kamer 12 Nov 76–74, Senate vote
Tue 15 Dec; P7 A2 December words / B1 zullen + infinitive / B2
als-clauses, error clinic, word of the week (de fatbike), reader letters
(editor's example Joris + disclosure, promise rolled to VOL.9), 8
sentences of the week quoted verbatim from this issue, NEXT WEEK VOL.9
preview (full Top 2000 list, Belastingplan vote, letters, best P8 texts,
round-16 results); P8 chronicle cloze 8 + general questions 8 + read &
answer 4 + sentence building 4 + translation 4 + words of the week 4 +
dialogue 5 + writing 1 + keys 1–150.

## TO-FILL (5 spots, all open at press time, all boxed, carried over verbatim)

- Round-16 results (P4 box): "At press time round 16 had not yet kicked
  off; results in next issue VOL.9."
- Top 2000 top 10 (P3 article): not fixed at press time — VOL.9.
- Full Top 2000 list, Mon 14 Dec (P1/P3/P7 preview) — VOL.9.
- Belastingplan Eerste Kamer vote, Tue 15 Dec (P1/P6/P7 preview) — VOL.9.
- Reader letters + best P8 texts (P2 EN JIJ? / P7 BRIEVEN VAN LEZERS):
  none arrived by press time — Joris example + disclosure, VOL.9.

## Target identity (fan-out proof)

- Registry vs core registry: 150/150 match on (page, level, key);
  keydiff=[137, 138] exactly as sanctioned (Q137 key Chinese→English
  "Buma will miss the 17 December deadline."; Q138 key→"PSV are top
  with 35 points."; Q139/Q140 stems Chinese→English, Dutch keys
  frozen). typediff 150/150 (all type names translated). Q150 key
  frozen in Chinese "（开放题，范文如下）", byte-identical to the core;
  only its note is English. Export cross-check and three-way check (a)
  agree.
- P8 printed keys (substring check on the rendered print PDF answers
  block): 149/149 found, missing=[] (Q150 prints only its note by
  design: "150. ✓ See the model text in section H on this page
  (98 words)").
- p8.py extract: noted set 150/150 (core 150, edition 150); compare vs
  core: CLEAN, missing=[], extra_count=0, keydiff=[137, 138].
- freeze.py diff core vs edition: added CJK = 9, ALL U+3000
  (ideographic-space separators, re-wrap fragments: 2 on p1, 1 on each
  other page) — no added CJK letters/ideographs. Added Latin = 446
  strings, ALL English explanation-layer translations (furniture,
  bridges, glosses, keys 1–149 in English, P7 sentence translations).
  --strict-latin never applies on core-vs-edition diffs. Removed
  strings are the Chinese explanation layer. No article text, stem,
  headline or key added or removed.
- Residual CJK in the edition sources: exactly 2 literals, both frozen
  by precedent — Q150 key "（开放题，范文如下）" (content8.py:110) and
  the svglib docstring "Mountains, sun, two stick climbers,
  chrysanthemums — for 重阳." (code doc, not visible text; es-en/ko-en/
  de-en kept it). CJK in edition SVG visible text: 0.
- Source diff edition vs core (content*.py, bslib4.py, svglib.py):
  translation map (253 entries, map.json + apply_map.py) plus the D2
  fix ported verbatim from core-ko's svglib.py into this edition's
  svglib.py (see FIX-LOG.md) plus overflow/gate fixes F1/F2. Keys,
  stems, bodies, article text untouched.

## Translation scope (English explanation layer)

- Exercise instructions ("Fill in", "Read the page N article and choose
  the correct answer", "Fill in with a word from page N", "Fill in with
  a number from page N", "Fill in with a word from the box", "Match
  word to definition", "Work it out: answer with numbers from page N",
  "Complete with the present perfect (hebben/zijn)", "Complete with the
  past tense", "Say the future with gaan + infinitive; the infinitive
  goes last", "Look at the page 6 chart (practice data) and answer",
  "Put the words into a correct sentence"), glosses ("Note — " /
  "Note | " prefixes as in the core, two separators preserved), P8 key
  notes, section instructions, masthead tagline, kicker, badge, footer
  ("DUTCH WEEKLY VOL.8", "Dutch text", "English explanations",
  "Page N of 8"), "Answers on page 8", type names (Sentence completion
  / Multiple choice / Vocabulary matching / True or false / Sentence
  building / Cloze choice / Translation / Writing), P5 word-box
  glosses, P6 chart note, P7 column sentences, P1 word-of-week gloss
  sentence, band subs, calendar date line, "Read the front page and
  choose the right answer".
- Kept in Dutch: all article text, stems, bodies, headlines, keys
  (except Q137/Q138), model text, captions, P7 teaching paragraphs,
  example letter (Joris), dt_nl disclosure, "— PAGINA {pg} —" answers
  headers, "Pagina 1" golden-sentence page labels, TO-FILL Dutch box
  lines (P4 round-16 box).
- Furniture labels keep the Dutch label, gloss translated: "HET NIEUWS
  Top story", "DE WEEK IN CIJFERS　Figures", "ZO ONTHOUD JE HET
  Recall", "DE GRAFIEK　Chart", "NU JIJ　Now you try", "EN JIJ?
  Your turn", "IN HET KORT　In brief", "BLIKSEMQUIZ　Lightning quiz",
  "PAS OP!　Common mistakes", "HET WOORD　Word of the week".
- The word "cover": "covers" ×1 in the edition SVG text (the article
  loanword, P3 "brengen covers uit de Top 2000"); bare "cover" 0.
  checks.py asserts this.

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, checks.py. Translation map: scratch map.json (253 entries)
+ apply_map.py (two-phase: verify all counts first, write only on
match; aborts without writing on mismatch) + apply_tagline.py (entry
253, masthead tagline). D2 port: scratch port_d2.py. Overflow fix:
scratch fix_overflow.py. Gate fixes: scratch fix_gates.py. Text export:
scratch export_text_fanout.py (stub-bslib4; stub Flow needed `.ci`
because content8.py prints `f.ci`; ANSWERS cut on the "ANTWOORDEN
Answer key" heading). Three-way check: scratch three_way_check.py.
D2 scan: scratch d2-scan.py (adapted from the zh-cn-en preserved
publish dir).

```
cd production/2026-w51/2026-w51-nl-en
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see scratch render_driver.sh; 5 s tight poll while held)
sh <scratch>/render_driver.sh   # runs render.py (webpdf.py is internal)
# slim (shipped PDFs are slimmed; raw renders kept in scratch)
# print: jpeg_passthrough (A4x150 q80) then font_dedup; web: flate_to_jpeg
# q80 only, never font_dedup on web; verify pdftotext byte-identical
# raw vs slimmed (plain + -layout) before installing as the edition PDFs
./venv/bin/python /home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py <raw-print.pdf> . <scratch>/print-jpeg.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-jpeg.pdf <scratch>/print-slim.pdf
./venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <raw-web.pdf> <scratch>/web-slim.pdf
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-nl \
  --core-svg ../production/2026-w51/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-nl/svg \
  --edition-svg svg/ --json <scratch>/freeze-diff.json --strict-cjk
./venv/bin/python p8.py extract --p8 svg/p8-toets.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-nl/svg/p8-toets.svg \
  --edition-p8 svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py svg/ --core ../production/2026-w51/core-nl/svg
./venv/bin/python boxtitle_check.py . --json-dir <scratch>
./venv/bin/python spill_sweep.py . --json-dir <scratch>
pdftotext Lucerna-VOL8.pdf print.txt
pdftotext Lucerna-VOL8.web.pdf web.txt   # must be byte-identical
```

## Measurements (final build 2, 2026-12-09 01:15 UTC — see FIX-LOG.md F2)

Build 2 is the gate-fix build (3 box titles + P2 facts box +16px). Only
p1, p2, p6 SVGs changed vs build 1; all other measurements below are
build-2 values.

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; by page
  10/18/18/18/18/18/12/38; by level A2 47 / B1 71 / B2 32; by type
  Sentence completion 64 / Multiple choice 45 / Vocabulary matching 8
  / True or false 7 / Sentence building 8 / Cloze choice 13 /
  Translation 4 / Writing 1. Flow ends: P1-headline 1357/1828;
  P1-extra 2229/2300; P1-quiz 2521/2560; P2-feature 1130/1540; P2-ex
  2473/2580; P3-feature 1113/1540; P3-ex 2526/2580; P4-feature
  1481/1560; P4-ex 2435/2580; P5-main 902/1560; P5-ex 2524/2580;
  P6-main 1544/1560; P6-ex 1926/2580; P7-a2 1509/1560; P7-b1
  1312/1560; P7-b2 1249/1560; P8-ex 884/1252; P8-keys 2535/2560
  (footer rule y=2596, footer text y=2624). P2 col3 ends 1534.75
  (+16 vs build 1, as intended); P7 col3 ends 1976.0.
- P8 last baseline MEASURED (not the flow cursor): SVG text y=2551.30
  ("38. stembus — stembus = ballot bus", last keys line across the
  four columns); PDF span origins y=1913.47 pt (= 2551.30 × 0.75).
  Core last baseline 2551.30 (same). Flow cursor 2535 = last-column
  end; the fullest column ends at 2551.30. Footer clearance:
  2596 − 2551.30 = 44.70px SVG = 33.53pt.
- Print PDF (slimmed): 406,561 bytes,
  sha256 ff3d702cb28085d663c8de06f7fab2006ac7a2a13e91a1bea9dedfc4ad79c718
  Raw render 20,272,009 B → jpeg_passthrough (A4×150 q80) 437,740 B →
  font_dedup 406,561 B. Text layer byte-identical raw vs slimmed
  (pdftotext plain + -layout).
- Web PDF (slimmed): 431,981 bytes (< 7 MB),
  sha256 c05e5eb3b644ee481f60d21f5636bcc6be3034aa99900b3703ef5814d3f4d0fb
  Raw render 1,558,562 B → flate_to_jpeg q80 431,981 B (27.7%; no
  font_dedup on web). Text layer byte-identical raw vs slimmed for both
  PDFs (pdftotext plain + -layout).
- pdftotext print vs web (slimmed): byte-identical, 52,865 bytes.
- text.md: 55,681 bytes; 1,355 lines; registry keydiff vs core
  [137, 138].
  sha256 62fb3a0f71a227a56eb724affd543feb3affa82b58d4ee5fd5604d1fa7bfc7bd
- ABSTRACT.txt: 485 bytes (English).
  sha256 acc823761c375c5d9f7d88a43778cca71102632374908fc050b4594d495cbf24
- Edition SVG hashes (build 2):
  - p1-voorpagina 92f993fe7f93627405b63e50abac2442803863ceef15d5bef41d29f3288d2698
  - p2-leven 91e762d55077dba802b80bd94735a0a9827781c2056bb1251739c2c2a34eb865
  - p3-cultuur 4753fdc6b0846ca602b3c3bcecae2941632c0ced78abac4380abc3d1dbc93390
  - p4-sport 99dc166483a79bac2d083c8b7f63709e98bb68a8b2dfc4c15790298b5b6c76a9
  - p5-jongeren e33a24bee63f3aef5b58c9d5634776c3203db6be274b5948154a5debdc7a641e
  - p6-verdieping 273c5ad67d421719da663fb1c3ab76e57c92205c69c48d1c82554ef8eded1150
  - p7-taal 641554620b0d6d1e048ee69ba31ba43fb5ac19007cd37f99a8f363d937e70b80
  - p8-toets a61803668eaf49beba3977359d0b2f730c8f0f4fc33747a95bacd71256ec189c
- Core SVG hashes (for reference):
  - p1-voorpagina 27735b43bf7dd145533ade4c9b2bb6252884ea01ae0e83bf599059f87a45c287
  - p2-leven 26584c5c8d0c27a3e68b9f0aeff1dc48317b5c1b19d6dedcd346085093b89898
  - p3-cultuur 02d6929e3ab53dd96ca300f2e4e0a63a663e23992d136eab9f1a20597ba0ba7a
  - p4-sport 4366f750ea05dc479830ca143885432fbdcff7eb43c1a27225c7d39982498225
  - p5-jongeren c52310e9186d28513b9d3946fa57d06b49c89e6a4002ed4143a8f1158a9a3f1a
  - p6-verdieping 7c73db94a5caa5fc89a3fd2645f4eeb1e9d424387327a8b39da6669f4a4b100b
  - p7-taal 5e38be21851f2d28cadfb5994254408e706e0426b1122dccaac7df1b8c7facd6
  - p8-toets bf19aa8e7f40285f745c968fd11a48442cdcee999efd0e2d78182473adfddcfd
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact (shipped core SVGs unchanged by the run).
- freeze.py diff core vs edition: added CJK 9 (all U+3000), added Latin
  446. Adjudication in "Target identity" above.
- p8.py extract: noted set 150/150 (= core 150); compare vs core:
  CLEAN, missing=[], extra_count=0, keydiff=[137, 138].
- occlusion_audit.py: selftest OK (all 6 planted classes fired),
  0 flags; NEW vs core: 0. (Build 1 had 2 flags, fixed by F2.)
- boxtitle_check.py: 25 titles, 233 body lines, 0 DEFECT, 1 OBSERVE
  (P4 "SPEELRONDE 16: NOG ONBEKEND" +40.5px, inherited from the core —
  the core's own title overflows its box by the same amount; visible
  on the card, stays inside the box).
- spill_sweep.py: 26 boxes, 0 SPILL, 73 OBSERVE. (Build 1 had 1 SPILL,
  the inherited P2 facts-box +7.77px, fixed by F2.)
- Font minima (PyMuPDF, slimmed print PDF): p1 11.62, p2 11.62,
  p3 11.62, p4 11.62, p5 11.62, p6 11.62, p7 11.62, p8 10.12 pt —
  whole-doc minimum 10.12pt, above the 9.75pt floor. style_check.py
  rc=0: badges 144 total (A2 44 / B1 71 / B2 29; matching-type groups
  share one badge), 0 mismatches; badge non-ASCII hits none.
- checks.py: PASS (8 golden sentences quoted 1× / unquoted 2× in both
  core and edition; badge 1; footer ×8; CJK in edition SVG text 0;
  forbidden strings TO-FILL/2026-w51/W51/TODO 0; "covers" article
  loanword 1; bare "cover" 0; page lines "Page N of 8" 1× each;
  kicker width 1096.1/1774; top strip 638.3; tagline 804.8; TO-FILL
  notice 1).
- Three-way check: (a) registry keys vs core 150/150, keydiff
  [137, 138]; (b) printed keys from the rendered print PDF answers
  block 149/149 (excl. Q150, by design); (c) key-in-article,
  token-aware and page-aware, corpus = exported text.md body BEFORE
  the Answers appendix: 60/64 sentence-completion keys found on their
  own page; the 4 missing are adjudicated, not defects — Q45 "34":
  the fact lives on P2 ("de 34e editie"), the exercise is on P3
  (cross-page reference); Q46 "1981": computed (2000 − 19); Q59
  "scoorde": grammar production (past tense of "scoren", which is on
  P4); Q85 "70": computed (41 + 29), and the numeral 70 also occurs
  in the issue (P3, "Jeroen Kramer (70)").
- D2 scan (d2-scan.py, gap < 2.0pt = adjacency): print 0, web 0,
  core-print 69 adjacencies (reference only — the core's Chinese
  layer); 0 SPACE verdicts (no eaten space) in the edition; intent
  contexts 1 (the svglib docstring junction, not visible text). The D2
  fix (trailing-space runs advance by unkerned width) is in this
  edition's svglib.py, ported verbatim from core-ko.
- Edge scan (pdf_edge_scan.py): 8 pages, 0 TOUCH, 0 NEAR.
- Rendered cards viewed: all 8 (see proofread-round1-self.md). No
  overflow, overlap, truncation, wrong image or footer intrusion.

## Proofread record

- Round 1 (builder self-pass, 2026-12-09): full read of the exported
  text (1,355 lines) + visual check of all 8 rendered pages — see
  proofread-round1-self.md. Verdict: CLEAN — 0 issues. This is a
  self-pass only, NOT a FINAL certification.
- Round 2 (independent): pending — dispatched separately. Publish HELD
  until it lands FINAL.

## Notes / incidents

- Render lock contention: build-1 driver (pid 30275, started
  2026-12-08 23:54:20Z) waited behind ko-fr/pt-nl/pt-ja/pt-fr/
  pt-zh-tw/nl-fr/nl-ja/es renders and was killed by a runtime restart
  at ~2026-12-09 00:15Z while waiting (attempt 248). No PDFs produced.
  Restarted driver (pid 2132, 00:16:47Z) polled 480 attempts (~40 min)
  and expired RC=1 at ~00:57:30Z without winning the lock (extreme
  contention that hour). Restarted again (pid 45195, 00:57:43Z);
  claimed the lock 01:05:05Z; render.py rc=0, webpdf.py rc=0; lock
  released 01:06:28Z. Build-2 driver claimed the lock 01:13:14Z
  (free at the time), render rc=0, webpdf rc=0, lock released
  01:15:34Z, DRIVER-RC=0. No driver ever touched another holder's
  lock. The lock holder that died in the restart (fanout-nl-it-dec08)
  had its lock cleared by another agent ~00:33Z, before the 30-min
  stale threshold — their call, not mine.
- Core verification (this session): core round-3 FINAL, 0 issues.
  Core print PDF 21,727,863 B,
  sha256 d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43;
  core web PDF 1,926,453 B,
  sha256 85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc;
  core .text.md 52,361 B,
  sha256 aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec;
  core ABSTRACT.txt 452 B,
  sha256 ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296.
  Core pdftotext print (51,867 B) vs web (51,866 B): differ by exactly
  one empty line (line 10); non-empty lines byte-identical.
- W50 nl promises (5, w50-promises.md §8): all honoured in the core
  (see core KIT §8): Top 2000 top 10; full Top 2000 list Mon 14 Dec;
  Belastingplan vote Tue 15 Dec; reader letters + best P8 texts;
  Christmas holidays from Sat 19 Dec — each covered in this issue,
  with the still-open items carried to VOL.9 as TO-FILL above.

## Files

- Lucerna-VOL8.pdf (print, slimmed) — 406,561 B
- Lucerna-VOL8.web.pdf (web, slimmed) — 431,981 B
- 2026-w51-nl-en.text.md — 55,681 B
- ABSTRACT.txt — 485 B
- WEEKLY-KIT.md (this file)
- proofread-round1-self.md
- FIX-LOG.md
- Build sources: content12.py, content34.py, content56.py, content7.py,
  content8.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py,
  checks.py, svg/ (8), cards/ (8 PNGs, in the build scratch dir)
