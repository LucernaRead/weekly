# WEEKLY KIT — La Lucerna, spanische Wochenzeitung VOL.9 (2026-W52, 21.–27. Dez. 2026)

Fan-out edition (target=es, reader=de). 8 pages, 150 exercises, A2–B2.
Spanish core frozen from core-es (FINAL, proofread round 3 independent,
zero findings); only the explanation layer is German (glosses, box
titles, furniture, instructions, answer notes, chart glosses).
TO-FILL slots and the 29-N proclamation wording are verbatim from the
core. No insert, no commit, no push; weekly-direct untouched.
This KIT replaces an earlier byte-identical copy of the core KIT
(independent proofread round 2, finding 2); the builder self-proof
report is proofread-round1.md (finding 1), fixes in FIX-LOG.md.

## Spec

- Masthead La Lucerna (Spanish article), VOL.9, week of
  21–27 December 2026. Pairing badge on the masthead: "SPANISCHER TEXT
  DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER";
  footer "TEXT AUF SPANISCH　ERKLÄRUNGEN AUF DEUTSCH / Seite N von 8".
- Exercises 150; by page 10/18/18/18/18/18/12/38; by level A2 48 /
  B1 74 / B2 28; by type Sätze vervollständigen 47, Multiple Choice 52,
  Wörter zuordnen 16, Sätze bilden 7, Sätze umformen 6, Richtig oder
  falsch 4, Lückentext (Auswahl) 13, Übersetzen 4, Schreiben 1.
- P8 model text 89 words. P8 answers minimum font 10.12 pt
  (13.5 px × 0.75; SOP §1.1 floor 9.75 pt). Lowest P8 answer baseline
  measured in the SVG: entry 76 at y=2550.38 px, footer rule y=2596,
  clearance 45.62 px; entry 150 answer baseline y=2395.26 px.
- Contents identical to the core: P1 El Gordo Tue 22 9:00 Teatro Real,
  «Compartir nos da la vida»; P2 Christmas at home (Nochebuena, OCU
  table +8,6 %, Reyes letter); P3 «Corazonada» advert, markets,
  cinema; P4 La Liga matchday 17 and Christmas break, San Silvestre;
  P5 second-hand presents and surveys (56 % se plantea = erwägen
  Gebrauchtes), Stranger Things vol. 2 Fri 25; P6 new Cortes Wed 23
  10:00, 29-N proclamation status (not complete at 14 Dec close; no
  party seats printed as official results), lottery odds and tax;
  P7 future simple (escribiremos = wir werden schreiben) / compartir
  + me gustaría / cuando + subjunctive, word of the week compartir,
  editor example letter + disclosure, 8 sentences quoted from this
  issue, VOL.10 preview; P8 assessment + all answers.
- ABSTRACT.txt: German, single line, 356 B, no ASCII double quote,
  names La Lucerna / VOL.9 / 21.–27. Dezember 2026 / topics /
  150 exercises A2–B2 / German explanations.

## TO-FILL (10 spots, verbatim from the core: P1×1 P2×2 P3×1 P4×4 P6×2)

1. P1 El Gordo winning number and place of sale (SELAE, after Tue 22).
2. P2 king's message theme (Thu 24 21:00, Casa Real text only).
3. P2 OCU third price check before Nochebuena (with its date).
4. P3 Jumanji opening-weekend box office (distributor figures).
5. P4 matchday 17 results incl. Athletic–Betis (3 spots: article,
   results box, table note; LaLiga official).
6. P4 San Silvestre Salmantina results (Sun 27).
7. P6 29-N proclamation date and official publication (specialist
   fill task; this edition only mirrors the status).
8. P6 Congreso and Senado presidents (after Wed 23 sitting).

## Target identity (fan-out proof)

- Core four SHA-256 re-verified, all matched the brief:
  text 57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f
  (53,052 B); print
  b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57
  (2,429,198 B); web
  be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86
  (711,879 B); ABSTRACT
  4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988
  (244 B).
- freeze.py diff core vs edition: 450 added Latin strings (German
  explanation layer plus re-wrapped Spanish fragments); added CJK
  characters 15, all U+3000 (furniture separator); no CJK ideographs
  in visible text (style_check: 0).
- p8.py extract 150/150; compare vs core CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[137, 138] (translation keys
  only; 150 note differs in wording, key identical — SYNC-LOG
  corrected accordingly).
- Sentences of the week: each quoted sentence occurs twice in the
  exported text (body + P7), 8/8.

## Build / repro commands

```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-es-de
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-de/export_text.py
# render: memory gate (available >= 500 MB) + atomic mkdir
# tools/render.lock.d with owner.txt, tight poll; release only own lock.
# render.py does cards PNG, print PDF, webpdf.py web PDF, then
# flate_to_jpeg q80 on both PDFs in place.
/home/hatch/workspace/weekly-git/tools/venv/bin/python -u /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover/render_driver.py
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/occlusion_audit.py production/2026-w52/2026-w52-es-de/svg --core production/2026-w52/core-es/svg --json /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover/occlusion.json
tools/venv/bin/python tools/boxtitle_check.py production/2026-w52/2026-w52-es-de --json-dir /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover
tools/venv/bin/python tools/spill_sweep.py production/2026-w52/2026-w52-es-de --json-dir /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w52/2026-w52-es-de/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w52/core-es/svg/p8-ejercicios.svg --edition-p8 production/2026-w52/2026-w52-es-de/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w52/core-es/svg --edition-svg production/2026-w52/2026-w52-es-de/svg --json /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover/freeze-diff.json
tools/venv/bin/python tools/style_check.py production/2026-w52/2026-w52-es-de/La-Lucerna-VOL9-es-de.pdf production/2026-w52/2026-w52-es-de/svg
tools/venv/bin/python tools/pdf_edge_scan.py production/2026-w52/2026-w52-es-de
pdftotext La-Lucerna-VOL9-es-de.pdf print.txt
pdftotext La-Lucerna-VOL9-es-de-web.pdf web.txt   # byte-identical
```

Original build scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-es-de/`
(map.json 284 entries / 499 occurrences, apply_map.py, logs).
Fix/takeover scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-es-de-takeover/`
(render drivers + logs, gate logs/JSON, pdftotext extracts).

## Measurements

- run.py: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; MODELO 89
  words. Flow ends P1-headline 1743/1828, P1-quiz 2491/2560,
  P2-ex 2356/2580, P3-ex col2 2554/2580, P4-ex 1865/2580,
  P5-ex col2 2406/2580, P6-ex 2434/2580, P7 a2/b1/b2 1385/1477/1575
  (bottom 1850), P8-ex 1024/1252, P8-keys 2411/2560. Re-run produced
  8/8 SVG byte-identical to the fixed source build.
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check: 47 titles, 323 body lines,
  0 DEFECT, 0 OBSERVE, 0 marginal. spill_sweep: 38 boxes,
  158 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 138
  (A2 42 / B1 71 / B2 25) mismatch 0, CJK visible 0; font minima
  p1/p3/p5/p7 11.62 pt, p2/p4/p6 12.75 pt, p8 10.12 pt.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 52,911 bytes each.
  Fonts: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK SC
  subsets (U+3000/full-width parens only); web Lucerna* subsets.
- 8 cards viewed full size (P1–P8): no overflow, overlap, footer
  intrusion or clipped German; images + credits present; badge and
  footers correct. Fixes visible: P5 chart "erwägen Gebrauchtes",
  P8 answers 65/128 "56 % erwägen Gebrauchtes", 103 "wir werden
  schreiben".
- Print PDF La-Lucerna-VOL9-es-de.pdf: 466,453 B (raw 1,043,342 ->
  flate_to_jpeg q80), 8 pages, sha256
  cd05677ee66d7f408066d977e5e8659f77eb4b6f8b4a7a0cecbf0c4bb06c301f
- Web PDF La-Lucerna-VOL9-es-de-web.pdf: 283,328 B (raw 420,599 ->
  flate_to_jpeg q80), 8 pages, sha256
  ad56ed472976a354fae84ad79fe15db7ea3d5868a2afe9a90586cab0e7a2fa3c
- text 2026-w52-es-de.text.md: 51,974 B, sha256
  b6727ec9268849bb07e43ba1d3688ceb72f0b8a6721efad8657de1e17b8c9435
- ABSTRACT.txt: 356 B, sha256
  ad327718e58e232acece5a2a11a8f31aa07fe7b575aa3c909902493ffbddcfd6
- Edition SVG sha256: p1 2528768cc846dfb8262bea3de4a2f00782ec7e4cf1d6d837175f0f5eb73304e1;
  p2 9e44ea35d1eeca7fe36caab83a8dd48e3f041106b487906259535f24c56c4d2f;
  p3 ec4c9d81739c71bc8054d4ad9976edc13e46a448e1ec9715a54c3cad9f44b750;
  p4 c4e89f7f152cac94c54e93b4fe373d7f06780484b8dacf9c951d660da5c5cd73;
  p5 4b5671742a3b9d24c3e52cf049c41d4def635511741cbe772cfd3332f1614c16;
  p6 550f4f97416dbbfd4f184e9a0109cf4d5a800c6f5b5c47c6b1ac376b77eca7f7;
  p7 10762a6cd1f015e3c2b32e0e02923017887b3bd5300c70b855cb2e71fbb09dc7;
  p8 bf0b1bb5380ce89590968149cdfc6fbf0ff713907ea88b2944de38937d060a4f.
- Render lock: tight-poll drivers waited under heavy contention;
  first claim 2026-12-14T21:38:39Z (available 1477 MB) was killed
  mid-render by a runtime restart after cards p1–p3 (PDFs untouched);
  own stale lock (dead pid verified) removed, driver restarted;
  second claim attempt 166308, available 1340 MB, render rc=0,
  own lock released. No other holder's lock touched.

## Proofread record

Builder self-pass: proofread-round1.md. Independent round 2:
proofread-round2.md (NOT FINAL, 4 findings + 1 minor). Fix/takeover
round: FIX-LOG.md (all findings fixed in source, same-class
tense/modality sweep clean, re-rendered, all gates re-run green).
Not self-certified FINAL; a fresh full independent proofread round
is still required.
