# WEEKLY KIT — The Lucerna English Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out edition (target=en, reader=de). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-07 by the W51 fanout-en-de-dec07 builder. No commit, no push
in this task. English body text, numbers, facts and answer keys are frozen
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
- Exercises: 150 total; by page 10 / 17 / 18 / 18 / 18 / 18 / 12 / 39;
  by level A2 58 / B1 68 / B2 24; by type (German labels): Satz
  vervollständigen 33, Mehrfachauswahl 45, Umschreiben 16, Wörter
  zuordnen 20, Diagramm lesen 6, Goldenen Satz vervollständigen 6,
  Bedingungssatz 1, Passiv 1, Fehler korrigieren 4, Lückentext 8,
  Paraphrase 4, Dialog 5, Schreiben 1. Unified registry numbering 1–150;
  P8 answers registry-generated. MCQ key distribution (n=45): A12 / B14 /
  C10 / D9 (unchanged from core).
- P8 model text: 99 words ("Should children under 16 use social media?").
- P8 answers minimum font: 11.25pt (15.0 SVG units; 286 spans on P8;
  whole-doc minimum also 11.25pt).
- Reader language: German (de). Explanations fully in German; excerpt in
  English, shared across natives; abstract = practice framing, in German.
  Pairing badge visible on masthead ("ENGLISCHER TEXT — DEUTSCHE
  ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER").

## Contents

Same as the core (target content byte-identical — see "Target identity"
below). P1 Manchester City verdict (114 of 115 charges, 958 pages,
>£900m, £830.69m); P2 schools break up Fri Dec 18, Christmas markets,
cold snap, solstice Mon Dec 21, Christmas Day Fri Dec 25; P3 Avengers:
Doomsday Wed Dec 16, Dune: Part Three Fri Dec 18, Strictly final Sat
Dec 19 6:30 p.m. BBC One, Christmas Number One race (75th); P4 Ashes
3rd Test Thu Dec 17 – Mon Dec 21 Adelaide Oval, Australia lead 2–0,
Ireland women qualify for 2027 WWC, Euro 2028 Group B draw, Alex Dunne
F2 champion, PL Matchweek 16; P5 Australia under-16 social media ban
turns one Thu Dec 10 (Meta removed 1,536,000 accounts), GTA VI,
World Darts Championship; P6 Woolworths breach (~14m records), Bank of
England Thu Dec 17 12:00 noon (Bank Rate 4%), energy bills +26% from
1 Jan 2027 (£1,723 → £2,166), Warren Buffett died Tue 1 Dec aged 96;
P7 words verdict / breach, grammar present perfect / past vs present
perfect / passive / second conditional, 8 golden sentences, drills,
error clinic, Readers' Corner (editor's example + disclosure, promise
rolled to VOL.9), NEXT WEEK VOL.9 preview; P8 cloze 8 + MCQ 9 +
reading 4 + sentences 4 + paraphrase 4 + matching 4 + dialogue 5 +
writing 1.

## TO-FILL (6, all open at press time, all boxed, carried over verbatim)

- T1 I'm a Celebrity winner (final Mon 7 Dec, 9 p.m. ITV1; finalists Wayne
  Rooney, Chloe Burrows, Leigh Francis; Rooney 1/10 favourite).
- T2 SPOTY winner (announced Sun 13 Dec, Salford; shortlist: Amy Hunt,
  Harry Kane, Josh Kerr, Luke Littler, Rory McIlroy, Matt Weston).
- T3 Strictly winner (final Sat 19 Dec, 6:30 p.m. BBC One).
- T4 Ashes 3rd Test result (Thu 17 – Mon 21 Dec, Adelaide).
- T5 Premier League Matchweek 16 results (Sat 19 – Mon 21 Dec).
- T6 Bank of England decision (Thu 17 Dec, 12:00 noon).

## Target identity (fan-out proof)

- Registry vs core registry: 150/150 match on (page, level, key);
  keydiff=[] (export_text_fanout.py cross-check and three-way check (a)).
- P8 printed keys (direct prefix check on the rendered print PDF):
  150/150 verbatim, missing=[].
- Q150 key kept in English ("open question — see the writing box; model
  text in the box"); only its note is German ("nach Inhaltspunkten
  bewertet"). p8.py compare vs core: CLEAN, noted set 74 = core 74,
  missing=[], extra=[], keydiff=[].
- freeze.py diff core vs edition: 306 added Latin strings, all German
  explanation-layer text (glosses, notes, captions, furniture, P8 key
  notes); 239 removed strings, all the English originals of the same
  layer (verified item by item — see scratch freeze-removed.txt). No
  article text, stem, headline or key removed. Added CJK characters:
  20, all U+3000 (ideographic space used as the furniture separator).
- Source diff edition vs core (content*.py, bslib4.py): 528 changed
  lines, only types / notes / instructions / glosses / furniture /
  captions changed; keys, stems, bodies, article text untouched.

## Translation scope (German explanation layer)

- Exercise instructions, glosses (HINWEIS), keys notes, captions,
  P8 key notes, section instructions, masthead kicker, footer
  ("Seite {n} von 8"), "Optionen:", "Alle Antworten mit kurzen Hinweisen
  (Seiten 1–8)", "— SEITE {n} —" separators, type names (see Spec),
  "Einsetzen" / "Umschreiben" / "Wörter zuordnen" / "Korrigieren".
- Kept in English (both precedents): furniture headings, section heads,
  band subtitles, P7 teaching paragraphs, example letter text, model
  text, writing prompt, "Levels:" line, TO-FILL boxes.
- Captions translated into German (this edition's task); credit lines
  kept verbatim ("Unknown author — public domain, via Wikimedia Commons").
- Readers' Corner promise + disclosure paragraphs translated; the
  example letter itself stays English.
- "Paraphrase" kept as the type name (it is a German word).
- German quotes „…" used in the P4/P5 captions; verified visually on
  the cards.

## Build / repro commands

Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py. NEVER edit the Python build sources with muse.write/edit —
they silently strip bracketed text and flatten indentation; use exec
Python replacements instead. Translation map: scratch map.json
(169 entries) + apply_map.py (verifies all counts in order, aborts
without writing on mismatch). Text export: scratch export_text_fanout.py.

```
cd production/2026-w51/2026-w51-en-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
# render (memory + lock gated: free -m available >= 500 MB; claim the
# lock first — see scratch render_driver.sh)
nohup sh <scratch>/render_driver.sh > /dev/null 2>&1 &
# web PDF — NOTE: first arg is the SVG DIRECTORY, not the print PDF
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
  /home/hatch/workspace/weekly-git/tools/webpdf.py svg/ The-Lucerna-VOL8-en-de.web.pdf
# gates (from weekly-git/tools/)
./venv/bin/python freeze.py baseline --build ../production/2026-w51/core-en \
  --core-svg ../production/2026-w51/core-en/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w51/core-en/svg \
  --edition-svg svg/ --json <scratch>/freeze-diff.json
./venv/bin/python p8.py extract --p8 svg/p8-test.svg --total 150
./venv/bin/python p8.py compare --core-p8 ../production/2026-w51/core-en/svg/p8-test.svg \
  --edition-p8 svg/p8-test.svg --total 150
./venv/bin/python occlusion_audit.py svg/
./venv/bin/python boxtitle_check.py . --json-dir <scratch>
./venv/bin/python spill_sweep.py . --json-dir <scratch>
pdftotext The-Lucerna-VOL8-en-de.pdf print.txt
pdftotext The-Lucerna-VOL8-en-de.web.pdf web.txt   # must be byte-identical
```

## Measurements (final build 3, 2026-12-07 21:42 UTC — cascade fixes E1–E4 + P7 spacing; see FIX-LOG.md)

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
  TOTAL 150; MODEL 99 words. Flow ends: P1-headline 1786/1828;
  P1-countries 2264/2300; P1-quiz 2487/2560; P2-feature col 2 y=387/1540;
  P2-ex 2231/2560; P3-main 1694/2560; P3-col3 1594/2560; P4-main
  1375/2560; P4-col3 1565/2560; P5-main 1375/2560; P5-col3 1656/2560;
  P6-main 2471/2560; P6-col3 1259/2560; P7-main 1841/2560; P7-col3
  2067/2560; P8-battery 1269/1555; P8-keys 2493/2560 (footer rule
  y=2596, footer text y=2624 — keys end 67 units above the footer rule).
- Print PDF: 16,618,039 bytes,
  sha256 d92465ae6628f2bfd92b434ab3b25660022ce27978e756eb002e4af23ff50bc1
  (large mostly base64 images — normal for this pipeline; only the web
  PDF goes to the repo).
- Web PDF: 1,844,593 bytes (< 7 MB),
  sha256 4259655d27b46f10f7e2b8b55faba577bb73660fa0f532a1d2182228fe17245d
- pdftotext print vs web: byte-identical, 47,014 bytes (raw),
  100,022 bytes (-layout).
- text.md: 52,109 bytes; registry keydiff vs core [].
  sha256 5258b9725da58394bb13b38684e5847c16b343c0b986440132a6e2b329c3dc3b
- ABSTRACT.txt: 451 bytes (German).
  sha256 b91049b80b6df599fe5aa1c58ee34591455ebb884bc29fada6555754ae7c9ad3
- freeze.py baseline (core self-reproduction): 8/8 SVGs byte-identical;
  core integrity intact.
- freeze.py diff core vs edition: see "Target identity" above.
- p8.py extract: noted set 74/150 (= core 74); compare vs core: CLEAN,
  missing=[], extra=0, keydiff=[].
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 22 titles, 207 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 36 boxes, 158 candidates, 0 SPILL, 158 OBSERVE.
- Font minima (PyMuPDF, print PDF): p1 11.62, p2 11.62, p3 11.62,
  p4 11.62, p5 11.62, p6 12.75, p7 11.62, p8 11.25 pt — whole-doc
  minimum 11.25pt, above the 9.75pt floor.
- Three-way check: (a) registry keys vs core 150/150; (b) printed keys
  from the rendered print PDF 150/150 (direct prefix check; the
  three_way_check.py parser itself reports 142/150 because the 8
  page-group boundary keys glue to the "— SEITE n —" separators — all
  8 verified present verbatim by the direct check); (c) key-in-article
  150 checked, missing=[].
- All 8 cards visually checked (open and look): masthead/kicker fit,
  German notes/glosses/captions (incl. „…" quotes on P4/P5), no
  overflow/overlap/footer intrusion, P8 keys end above the footer rule,
  P1 IN BRIEF box intact, P8 Reading Room caption on one line.

## Proofread record

- Round 1 (builder self-pass, 2026-12-07): full self-proofread on the
  rendered product — see proofread-round1.md. Defects found and fixed
  during the build: (1) P8-keys overflow in build 1 (ended y=2625,
  past the 2560 bottom into the footer zone) — fixed by shortening
  German P8 notes (round-1 shortenings + round-2 shortenings, simulator
  predicted 2493, build 2 confirmed 2493); (2) P8 noted-set boundary
  flips (6 match notes crossed the len<=12 print filter in German:
  n24, n26, n39, n57, n58 dropped, n41 added) — fixed by rewording to
  restore the core's print status exactly (Schulende c, Tageswende a,
  Premiere a, geflügeltes Wort c, Remis a, Summe b), p8 compare CLEAN.
  Round 1 status: CLEAN. Independent proofreader to verify.

## Notes / incidents

- Cascade fixes E1–E4 + P7 spacing (2026-12-07, see FIX-LOG.md): core
  build-7 wording ported (E1 "two days" ×5 incl. German abstract, E2
  whole-sentence Ashes replacement, E3 daylight/red-ball box, E4 "more
  than double"). P7 golden-quote line height is 1.22 / attribution 1.30
  in this edition (NOT the core's 1.42/1.40): the German golden block
  runs ~95 px longer than the core's, so the en-it values (1.32/1.30)
  left the 8th attribution orphaned; 1.22 puts all 8 quotes +
  attributions whole in the middle column.
- P8-keys overflow (build 1): German notes are longer than the English
  originals; the P8 keys block grew from 65 to 75 wrapped lines and
  ended at y=2625 (footer rule 2596). Fixed by shortening printed P8
  notes only (never to ≤12 chars where the core note was >12, never
  leaving >12 where the core note was ≤12 — the len<=12 filter decides
  which notes print). A simulator replicating Flow.para packing exactly
  predicted the fix (2493) before the rebuild; build 2 confirmed it.
- Render lock contention: waited through 8 holders (zh-tw-en 15:32,
  en-es 15:39, core-nl-r2 15:41, zh-tw-fr 15:44, zh-tw-nl 15:49,
  zh-tw-ru 15:54, core-de-r4 15:57, core-fr-r3 16:03); the first driver
  (started 15:38) was killed by a service restart at ~15:58 and was
  relaunched at 16:00; claimed the free lock 16:16:06 UTC, render +
  webpdf ran clean, lock released 16:25:50 UTC. Memory available at
  claim: 2,243 MB.
- Known non-defects carried over from the core (not fixed): the "about
  75%" market figure is a fair approximation (Q84 key unaffected); the
  P5 photo two-letter sliver is part of the PD source photo.
- P1 IN BRIEF box is hand-drawn with a fixed-height rect (1874, h=416):
  briefs total 2+2+2 lines, all inside the box (verified on the card).
- Repo AGENTS.md says rendered PDFs/SVGs/PNGs are NOT kept in
  production/ (reproducible; final web PDFs under issues/) — the
  edition build dir holds working renders per the W50 fan-out
  precedent and the parent task; nothing from this task was committed
  or pushed.

## Files

- Edition dir: /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-en-de/
  (content*.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py,
  svg/, cards/, assets/, The-Lucerna-VOL8-en-de.pdf,
  The-Lucerna-VOL8-en-de.web.pdf, 2026-w51-en-de.text.md, ABSTRACT.txt,
  WEEKLY-KIT.md, proofread-round1.md)
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-en-de-dec07/
  (map.json, apply_map.py, shorten_map.py, update_map2.py,
  simulate_keys.py, registry.json, registry-notes.txt, build.log,
  build2.log, render.log, render_driver.sh, export_text_fanout.py,
  three_way_check.py, p8-extract*.json/log, p8-compare.json/log,
  occlusion.json/log, boxtitle.log, spill.log, freeze-diff.json/log,
  freeze-removed.txt, freeze-baseline.log, print.txt, web.txt,
  2026-w51-en-de.json)
