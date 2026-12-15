# WEEKLY KIT — The Lucerna English Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=en, reader=de). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-14 by the W52 fanout-en-de builder. No insert, no commit, no push,
index.json untouched. English body text, numbers, facts and answer keys are
frozen from the core — only the explanation layer was written in German
(glosses, notes, furniture, answer notes, section instructions, captions).
TO-FILL markers kept verbatim (7).

## Spec

- Masthead: VOL.9, week of December 21 to December 27, 2026. Pairing badge
  visible on masthead ("ENGLISCHER TEXT　DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE
  FÜR DEUTSCHSPRACHIGE LESER"); kicker "ENGLISCHE WOCHENZEITUNG　VOL.9　BOXING
  DAY　HARRY POTTER"; footer "The Lucerna　ENGLISCHE WOCHENZEITUNG VOL.9　TEXT
  AUF ENGLISCH　ERKLÄRUNGEN AUF DEUTSCH", "Seite {n} von 8"; gloss prefix
  "HINWEIS　" (all per W51 en-de precedent).
- Structure (SOP §4): P1 lead + hot list + contents + briefs; P2 life; P3
  culture; P4 sport; P5 youth; P6 deep-read + chart; P7 language column
  (A2/B1/B2) + error clinic + golden sentences (from this issue's own
  articles) + Readers' Corner + next-issue preview; P8 assessment + writing
  + all answers.
- Exercises: 150 total; by page 10 / 17 / 18 / 18 / 18 / 18 / 12 / 39; by
  level A2 60 / B1 68 / B2 22; by type (German labels): Satz vervollständigen
  33, Mehrfachauswahl 45, Umschreiben 16, Wörter zuordnen 20, Diagramm lesen
  6, Goldenen Satz vervollständigen 8, Fehler korrigieren 4, Lückentext 8,
  Paraphrase 4, Dialog 5, Schreiben 1. Unified registry numbering 1–150; P8
  answers registry-generated. MCQ key spread (n=45): A12 B14 C10 D9 (core).
- P8 model text: 90 words ("Is Boxing Day sport a good tradition?").
- P8 answers minimum font: 11.25pt (PyMuPDF, print PDF; whole-doc minimum
  also 11.25pt; per page p1–p5/p7 11.62, p6 12.75, p8 11.25).
- Reader language: German (de). Explanations fully in German; abstract in
  German, single line, no ASCII double quotes.

## Contents

Same as the core (target content frozen — see "Target identity" below).
P1 Boxing Day in four countries (Premier League ×7, Melbourne Test Australia
v New Zealand — not the Ashes, Sydney–Hobart 81st/628 nm, Canada World
Juniors); P2 winter solstice Mon 21 Dec 20:50 GMT, Stonehenge sunrise Tue
22 Dec, Christmas travel, bank-holiday Mon 28 Dec, NZ summer Christmas;
P3 Christmas Number One (75th, announced 25 Dec 13:00–15:00 BBC Radio 1),
Harry Potter two episodes Christmas morning 08:00 London, King's Speech
15:00, Strictly special 17:20, Call the Midwife, pantomimes; P4 seven
Boxing Day Premier League fixtures + Sunday 27 Dec three, 15:00 blackout,
Melbourne Test 26–30 Dec (Latham's 100th Test), Sydney–Hobart; P5 World
Juniors Edmonton/Red Deer 26 Dec–5 Jan, Canada v Switzerland 26 Dec 17:00
local, World Darts Alexandra Palace 128 players, final Sun 3 Jan; P6 winter
here, summer there, chart of published December figures; P7 words
fixture/blackout, will, past simple vs present perfect, passive, second
conditional, 8 golden sentences, drills, error clinic, Readers' Corner
(editor's example + disclosure), VOL.10 preview; P8 cloze, MCQ, reading,
sentences, paraphrase, matching, dialogue, writing, answers 1–150, 75 with
short notes.

## TO-FILL (7 markers, all open at press time, carried over verbatim)

- T1 Christmas Number One winner/song — announced Fri 25 Dec 13:00–15:00 GMT.
  Boxed on P1 and P3 (2 markers).
- T2 Seven Boxing Day Premier League scores — Sat 26 Dec evening. Boxed on
  P1 and P4 (2 markers).
- T3/T4 Melbourne Test first two days + Sydney–Hobart leading yacht —
  26–27 Dec. Boxed on P4 (1 marker, 【TO-FILL T3/T4】).
- T5 Canada v Switzerland World Juniors score — Sat 26 Dec evening local.
  Boxed on P5 (1 marker).
- T6 Darts third-round results — from Sun 27 Dec. Boxed on P5 (1 marker).
No exercise answer depends on a TO-FILL result.

## Target identity (fan-out proof)

- Core four SHA recomputed before building, all match dispatch: text
  0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b (55,236 B);
  print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de
  (802,322 B); web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c
  (352,405 B); ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3
  (439 B). Core FINAL round3.
- Registry vs core registry: 150/150 match on (page, level, key);
  keydiff=[].
- p8.py compare vs core: CLEAN, noted set 75/150 = core 75, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (printed keys identical). P8 header
  states the same count in German ("75 mit kurzen Hinweisen"). Note-length
  print-status flips pages 1–7: none.
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact. freeze.py diff core vs edition: added Latin strings
  332, all German explanation-layer text; removed strings all English
  originals of the same layer (verified item by item — scratch
  freeze-removed.txt). No article text, stem, headline or key removed.
  Added CJK characters: 20, all U+3000 (ideographic space, furniture
  separator).
- Source diff edition vs core: only types / notes / instructions / glosses /
  furniture / captions / render+dump naming changed (map.json 163 entries,
  count-verified two-phase apply); keys, stems, bodies, article text
  untouched. svglib.py byte-identical to core (D2 trailing-space fix already
  in core).

## Translation scope (German explanation layer)

- Exercise instructions, glosses (HINWEIS), answer notes, captions, P8 key
  notes, section instructions, masthead kicker/badge, footer, "Optionen:",
  "Stufen:", "Alle Antworten (Seiten 1–8), 75 mit kurzen Hinweisen",
  "— SEITE {n} —" separators, type names (see Spec), "Einsetzen" /
  "Umschreiben" / "Wörter zuordnen" / "Korrigieren", word-of-the-week gloss,
  phrase-panel sublines, P2 lexicon definitions, searches practice-data
  lines, AND YOU prompt, Readers' Corner promise + disclosure, golden
  sentence attributions.
- Kept in English (W51 en-de precedent): furniture headings, section heads,
  band subtitles, bylines, contents list, P7 teaching paragraphs, example
  letter text, model text, writing prompt, TO-FILL boxes, chart labels,
  match right-hand definitions (exercise material), credit lines verbatim.
- Captions translated into German; German quotes „…" in the P5 caption,
  verified visually on the card.
- Q150 key kept in English ("open question — see the writing box; model text
  in the box"); only its note is German ("nach Inhaltspunkten bewertet").

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py. NEVER edit the Python build sources with muse.write/edit —
use exec Python replacements instead. Translation map: scratch map.json
(163 entries) + apply_map.py (verifies all counts in order, aborts without
writing on mismatch). Text export: scratch export_text_fanout.py.

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-en-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim
# /home/hatch/workspace/weekly-git/tools/render.lock.d by atomic mkdir +
# owner.txt, release only own lock — see scratch render_driver.sh)
sh <scratch>/render_driver.sh
# inside the lock: render.py (cards + print raw), then web PDF from SVG dir:
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL9-en-de.web.pdf
# JPEG passthrough/compression q80 on both raw PDFs:
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py <raw.pdf> <out.pdf> --quality 80
# gates (from /home/hatch/workspace/weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-en \
  --core-svg ../production/2026-w52/core-en/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-en/svg \
  --edition-svg ../production/2026-w52/2026-w52-en-de/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 ../production/2026-w52/2026-w52-en-de/svg/p8-test.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-en/svg/p8-test.svg \
  --edition-p8 ../production/2026-w52/2026-w52-en-de/svg/p8-test.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-en-de/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-en-de --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-en-de --json-dir <scratch>
pdftotext The-Lucerna-VOL9-en-de.pdf print.txt
pdftotext The-Lucerna-VOL9-en-de.web.pdf web.txt   # must be byte-identical
```

## Measurements (final build, 2026-12-14)

- run.py: TOTAL 150; MODEL 90 words; zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Flow ends: P1-headline 1828/1828; P1-clocks 2229/2300;
  P1-quiz 2517/2560; P2-feature col 2 y=358/1540; P2 col3 ends 1468.25;
  P2-ex 2231/2560; P3-main 2116/2560; P3-col3 1594/2560; P4-main 1341/2560;
  P4-col3 1621/2560; P5-main 1375/2560; P5-col3 1656/2560; P6-main
  2336/2560; P6-col3 1319/2560; P7-main 1875/2560; P7-col3 2097/2560;
  P8-battery 1269/1555; P8-keys 2552/2560 (same end height as core; footer
  rule y=2596).
- Print PDF: 809,526 B (raw 4,406,366 B → flate_to_jpeg q80),
  sha256 44c7267acec7ce26751d36ec8c98e44eeb1842a3a08ca68ce856371ee01365bf
- Web PDF: 359,587 B (raw 1,276,229 B → flate_to_jpeg q80),
  sha256 79671f301d9a6dd9076310d815dfd4fe08f445e6c67a03c40ab948f45566394e
- Render diff raw vs q80 (PyMuPDF 100 dpi, mean abs diff): print worst
  0.000187, web worst 0.000293 — both ≤ 0.0005 at q80, no q85 needed.
- pdftotext print vs web: byte-identical, 46,018 B each; also identical to
  raw print/web text (compression did not touch the text layer).
- pdfinfo: both PDFs 8 pages, 1462.5 x 2025 pts.
- pdffonts: all fonts embedded/subset/unicode (Newsreader, UnifrakturMaguntia,
  Noto Serif/Sans CJK SC subsets for U+3000/【】; web = Lucerna* renamed
  subsets). Latin layers both Newsreader; no CJK reader layer in this edition.
- text.md: 56,174 B, sha256
  d7ddaf24f0861d5afc4ac5028db5943f40a9a674dafca9f5db5bed0d822ac1ea;
  registry keydiff vs core [].
- ABSTRACT.txt: 500 B (German, single line, no ASCII double quotes),
  sha256 4714b36c3ece767fb5a6b0d272508039a262162e330d596a551fc31c313697f0
- freeze.py baseline: 8/8 byte-identical. freeze.py diff: see above.
- p8.py extract: noted set 75/150 (= core 75); compare CLEAN (see above).
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 22 titles, 214 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 36 boxes, 154 candidates, 0 SPILL, 154 OBSERVE.
- Golden sentences: all 8 occur exactly twice in the text export.
  Adjacent duplicate words: none. Weekdays verified with date -d
  (Europe/London): 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu, Jan 3 Sun, Jan 5 Tue, Jan 10 Sun.
- All 8 cards visually checked (open and look): masthead/kicker/badge fit,
  German notes/glosses/captions (incl. „…" quotes on P5), no
  overflow/overlap/footer intrusion, P8 keys end above the footer rule,
  images correct (Sydney bridge+city, Stonehenge, Rialto Montreal, Wembley
  1923, Alexandra Palace, Johnson).

## Render-lock / memory record

First render driver (started 14:18:56Z) was killed by SIGTERM while polling
for the lock (no lock touched). Relaunched 14:23:16Z at 2 s polling, claimed
the lock 14:26:18Z (available 1,876 MB ≥ 500 MB), rendered cards + print +
web + q80 compression, released own lock 14:28:19Z. No other agent's lock
was touched; no stale lock removed.

## Proofread record

Builder self-proofread round 1: proofread-round1.md (full text P1–P8 read,
all 150 answers checked against articles/chart/registry, German layer read
in full, all 8 cards visually inspected; zero issues in the final round).
This is NOT a FINAL certification — independent proofreading is assigned
separately by the coordinator.

## Files

- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-en-de/
  (content*.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py, svg/,
  cards/, assets/, The-Lucerna-VOL9-en-de.pdf, The-Lucerna-VOL9-en-de.web.pdf,
  2026-w52-en-de.text.md, ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md,
  proofread-round1.md)
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-en-de/
  (map.json, make_map.py, apply_map.py, export_text_fanout.py,
  dump_reg_fanout.py, registry.json, registry-core.json, render_driver.sh,
  render.log, render_diff.py, freeze-base/, freeze-baseline.log,
  freeze-diff.json/log, freeze-removed.txt, p8-extract.json/log,
  p8-compare.json/log, occlusion.json/log, boxtitle.log, spill.log,
  print-raw.pdf, web-raw.pdf, print-q80.pdf, web-q80.pdf, print.txt, web.txt,
  core-reference/)
