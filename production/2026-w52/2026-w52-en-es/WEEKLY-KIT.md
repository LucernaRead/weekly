# WEEKLY KIT — The Lucerna English Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=en, reader=es). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-14 by the W52 fanout-en-es builder. No insert, no commit, no push,
index.json untouched, weekly-direct untouched (read-only reference). English body
text, numbers, facts, stems, keys and answer notes are frozen from the core —
only the explanation layer was written in Spanish. TO-FILL markers kept
verbatim (7).

## Spec
- Masthead: VOL.9, week of December 21 to December 27, 2026. Pairing badge
  visible on masthead ("TEXTOS EN INGLÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN
  PARA LOS LECTORES HISPANOHABLANTES"); kicker "SEMANARIO INGLÉS　VOL.9　BOXING
  DAY　HARRY POTTER" (spacing 5); footer "The Lucerna　SEMANARIO INGLÉS VOL.9
  TEXTO EN INGLÉS　EXPLICACIONES EN ESPAÑOL", "Página {n} de 8"; gloss prefix
  "Nota — " (W51 en-es precedent).
- Exercises: 150 total; by page 10 / 17 / 18 / 18 / 18 / 18 / 12 / 39; by level
  A2 60 / B1 68 / B2 22; by type (Spanish): Completar la frase 33, Opción
  múltiple 45, Reescribir 16, Relacionar las palabras 20, Lectura de gráfico 6,
  Completar la frase de oro 8, Corregir el error 4, Texto con huecos 8,
  Paráfrasis 4, Diálogo 5, Redacción 1. MCQ key spread (n=45): A12 B14 C10 D9.
- P8 model text 90 words; answers minimum font 11.25pt (PyMuPDF print PDF;
  per page p1–p5/p7 11.62, p6 12.75, p8 11.25).
- ABSTRACT.txt Spanish, single line, no ASCII double quotes, 538 B.

## Contents
Same as core (target frozen). P1 Boxing Day in four countries; P2 winter
solstice Mon 21 Dec, Stonehenge sunrise Tue 22 Dec, bank-holiday Mon 28 Dec;
P3 Christmas Number One 75th announced 25 Dec 13:00–15:00, Harry Potter two
episodes Christmas morning 08:00 London; P4 seven Boxing Day Premier League
fixtures, Melbourne Test Australia v New Zealand (not the Ashes), Sydney–Hobart
81st/628 nm; P5 World Juniors Edmonton/Red Deer 26 Dec–5 Jan, World Darts
Alexandra Palace, final Sun 3 Jan; P6 winter here, summer there; P7 words
fixture/blackout, will, past simple vs present perfect, passive, second
conditional, 8 golden sentences, Readers' Corner (editor's example +
disclosure in Spanish), VOL.10 preview; P8 assessment + writing + answers
1–150, 75 with short notes.

## TO-FILL (7 markers, open at press, verbatim)
- T1 Christmas Number One winner/song, announced Fri 25 Dec 13:00–15:00 GMT (P1, P3).
- T2 Seven Boxing Day Premier League scores, Sat 26 Dec evening (P1, P4).
- T3/T4 Melbourne Test first two days + Sydney–Hobart leading yacht, 26–27 Dec (P4).
- T5 Canada v Switzerland World Juniors score, Sat 26 Dec evening local (P5).
- T6 Darts third-round results, from Sun 27 Dec (P5).
No exercise answer depends on a TO-FILL result.

## Target identity
- Core four SHA recomputed before building, all match dispatch (FINAL round 3):
  text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b (55,236 B);
  print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de (802,322 B);
  web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c (352,405 B);
  ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 (439 B).
- Answer lines vs core text.md: 150/150 identical (level, key, note). Answer
  notes kept in core English per dispatch; only type names are Spanish.
- p8.py compare vs core: CLEAN, noted set 75/150 = core 75, missing=[],
  extra_count=0, uncertain=[], keydiff=[]. P8 header states the same count in
  Spanish ("Todas las respuestas (páginas 1–8), 75 con notas breves").
- freeze.py baseline: 8/8 SVGs byte-identical, core integrity intact.
  freeze.py diff: added Latin strings 248 (all Spanish explanation layer),
  added CJK 9, all U+3000 furniture separators; removed strings audited item
  by item (scratch freeze-removed-audit.txt) — furniture, glosses, captions,
  instructions, Readers' Corner, P8 header/separators only; no article text,
  stem, headline or key removed.
- Translation map scratch map.json (85 entries, count-verified two-phase
  apply; scope follows the W52 en-de sibling string set plus Titular, ¿Y TÚ?
  and Paráfrasis; answer-note entries deliberately not translated).

## Translation scope (Spanish explanation layer)
Masthead kicker/badge, top strip, week line, footer, gloss prefix and glosses
(English headwords/examples shown in original form), bridges, captions,
practice-data lines, word-of-the-week gloss, phrase-panel sublines, P2 lexicon
definitions, AND YOU prompt (¿Y TÚ?), exercise instructions and type names,
instr labels (Completa / Reescribir / Corrige / Relacionar las palabras),
golden-sentence attributions, Readers' Corner promise + disclosure, P8
"Opciones:", "Niveles:", ANSWERS header, "— PÁGINA {n} —" separators.
Kept English (target content / precedent): band titles/subtitles, section
heads, box titles, bylines, contents list, P7 teaching paragraphs, example
letter, model text, writing prompt, TO-FILL boxes, chart labels, match
right-hand definitions, credit lines, answer notes.

## Build / repro commands
Sources in this dir: content12.py, content34.py, content56.py, content7.py,
content8.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py. Never edit
Python build sources with muse.write/edit; use exec Python replacements.
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-en-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text_fanout.py
sh <scratch>/render_driver.sh   # lock+memory gated; render.py, webpdf.py svg/, flate_to_jpeg q80
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-en --core-svg ../production/2026-w52/core-en/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-en/svg --edition-svg ../production/2026-w52/2026-w52-en-es/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-en/svg/p8-test.svg --edition-p8 ../production/2026-w52/2026-w52-en-es/svg/p8-test.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-en-es/svg
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-en-es --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-en-es --json-dir <scratch>
pdftotext The-Lucerna-VOL9-en-es.pdf print.txt; pdftotext The-Lucerna-VOL9-en-es.web.pdf web.txt  # byte-identical
```

## Measurements (final build, 2026-12-14)
- run.py: TOTAL 150; MODEL 90 words; zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE (build4.log). Flow ends: P1-headline 1828/1828;
  P1-clocks 2229/2300; P1-quiz 2517/2560; P2-ex 2231/2560; P3-main 2116/2560;
  P4-main 1341/2560; P5-main 1375/2560; P6-main 2336/2560; P7-main 1791/2560;
  P7-col3 2036/2560; P8-battery 1269/1555; P8-keys 2552/2560.
  (First build overflowed P1-headline by one bridge line; Spanish bridge
  shortened, rebuilt clean. Paraphrase type name then fixed to Paráfrasis.)
- Print PDF: 810,604 B (raw 4,407,444 B → flate_to_jpeg q80),
  sha256 8dab6434f8d2f030373a5f246ffc67f102635d3e7b24db65e34caf768214a3fe
- Web PDF: 360,699 B (raw 1,277,341 B → q80),
  sha256 9be301bd44873d1a031a025b612a3851c8acb5a3de49e3b345d9845fd53d47ac
- Render diff raw vs q80 (PyMuPDF 100 dpi mean abs): print worst 0.000187,
  web worst 0.000293 — both ≤0.0005 at q80, no q85 needed.
- pdftotext print vs web byte-identical, 45,879 B each. pdfinfo both 8 pages,
  1462.5 x 2025 pts. pdffonts: all embedded/subset/unicode (Newsreader,
  UnifrakturMaguntia, Noto Serif/Sans CJK SC subsets for U+3000/【】 only;
  Latin target+reader layers both Newsreader, Spanish accents render
  correctly on all cards, no wrong glyphs).
- text.md: 56,146 B, sha256 291d2e1316481eea38d9c234a0b375e9710787b285de6482b7f9bfa3eb6a0b6e
- ABSTRACT.txt: 538 B, sha256 2b21fdd5ee03d18e3181e8285745c4de2bbcb141b690e835c4761c73b46dd60f
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check: 22 titles, 200 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep: 36 boxes, 148 candidates, 0 SPILL, 148 OBSERVE.
- Weekdays verified date -d Europe/London: 21 Mon, 22 Tue, 25 Fri, 26 Sat,
  27 Sun, 28 Mon, Jan 3 Sun. TO-FILL markers in text.md: 7 (T1×2, T2×2,
  T3/T4, T5, T6). All 8 cards visually inspected: badge/footer pairing,
  Spanish glosses/captions/instructions, no overflow/overlap/footer
  intrusion, P8 answers end above footer rule, images correct.

## Render-lock / memory record
Driver started 14:48:27Z at 2 s polling, restarted 15:11:44Z at 1 s polling
(lock rotating among W52 builders), claimed 15:31:49Z with available
2,638 MB (≥500 MB), rendered cards + print + web + q80, released own lock
15:33:51Z. No other agent's lock touched; no stale lock removed.

## Proofread record
Builder self-proofread round 1: proofread-round1.md (full Spanish layer read,
answer identity vs core, all 8 cards inspected; clean in final round).
This is NOT a FINAL certification — independent proofreading is assigned
separately by the coordinator.

## Files
- Edition: /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-en-es/
  (content*.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py, svg/,
  cards/, assets/, The-Lucerna-VOL9-en-es.pdf, The-Lucerna-VOL9-en-es.web.pdf,
  2026-w52-en-es.text.md, ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md,
  proofread-round1.md)
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-en-es/
  (map.json, apply_map.py, export_text_fanout.py, render_driver.sh,
  render_diff.py, registry.json, build*.log, render.log, render-diff.log,
  freeze-baseline.log, freeze-diff.json/log, freeze-removed-audit.txt, p8.log,
  occlusion.log, boxtitle.log, spill.log, print.txt, web.txt, text-diff.txt,
  print-raw.pdf, web-raw.pdf, print-q80.pdf, web-q80.pdf)
