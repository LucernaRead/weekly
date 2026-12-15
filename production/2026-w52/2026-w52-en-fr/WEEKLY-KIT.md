# WEEKLY KIT — The Lucerna English Weekly, VOL.9 (2026-W52, 21–27 Dec 2026)

Fan-out edition (target=en, reader=fr). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-14 by the W52 en-fr fan-out builder. No insert, no commit, no
push, no index.json change in this task. Target-language content (articles,
headlines, stems, keys, facts, TO-FILL boxes, captions, model text) is
byte-identical to the core — only the explanation layer is rewritten in
French. Builder self-proofread only (proofread-round1.md, NOT FINAL);
independent proofreading is for the coordinator to assign.

## Core (read-only, verified at start)
- Core: /home/hatch/workspace/weekly-git/production/2026-w52/core-en/
  (proofread-round3-independent.md verdict FINAL).
- Core four SHA-256 recomputed, all match the dispatch:
  text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b 55,236 B;
  print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de 802,322 B;
  web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c 352,405 B;
  ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 439 B.
- Reference edition: W51 en-fr WEEKLY-KIT.md (furniture/badge/NOTE prefix/
  font layer/PDF naming followed).

## Spec
- Masthead VOL.9, week of December 21 to December 27, 2026 (weekdays verified
  with `date -d` Europe/London: 21 Mon, 25 Fri, 26 Sat, 27 Sun, 28 Mon bank
  holiday, Jan 3 Sun darts final).
- Exercises: 150 total; by page 10 / 17 / 18 / 18 / 18 / 18 / 12 / 39;
  by level A2 60 / B1 68 / B2 22. By type (French names): Compléter la
  phrase 33, Choix multiple 45, Réécrire 16, Associer les mots 20, Lecture
  de graphique 6, Compléter la phrase en or 8, Corriger l’erreur 4, Texte à
  trous 8, Paraphrase 4, Dialogue 5, Rédaction 1. MCQ key spread (n=45):
  A12 B14 C10 D9 (same as core). Model text 90 words, byte-identical.
- P8 answers minimum font 11.25pt (PyMuPDF on print PDF; per-page minima
  P1–P5 11.62pt, P6 12.75pt, P7 11.62pt, P8 11.25pt — at the SOP target).
- Explanation layer in French: top strip ("Une fois par semaine　La vraie
  vie, en anglais"), kicker ("HEBDOMADAIRE ANGLAIS　VOL.9　BOXING DAY
  HARRY POTTER", spacing 7), badge ("TEXTES EN ANGLAIS　EXPLICATIONS EN
  FRANÇAIS — L’ÉDITION POUR LES LECTEURS FRANCOPHONES"), "THE BIG STORY　À la
  une", practice-data lines, bridges ("Note : …"), glosses (bslib4 prefix
  "Note — "), exercise type names, instr labels (Complète / Réécrire /
  Corrige / Associer les mots), all 150 registry notes, section-instruction
  subtitles, "Réponses page 8…" lines, phrase-panel subs and word-list
  glosses, AND YOU? box text, P7 Readers' Corner paras + example-letter
  disclosure, P8 "Options :" / "Niveaux :", ANSWERS header subtitle
  ("Toutes les réponses (pages 1–8), 75 avec de courtes notes"), footer
  ("The Lucerna　HEBDOMADAIRE ANGLAIS VOL.9　TEXTE EN ANGLAIS　EXPLICATIONS
  EN FRANÇAIS", "Page N sur 8"). NOT translated (kept English, target
  content, per W51 en-fr): band titles/subtitles, box titles, captions +
  credits, article text, exercise stems and matching options, P8 section
  heads, "H　WRITING [B1]" + writing instruction, MODEL box, P7 language-
  column paras, golden-sentence "—— From page N of this issue." lines,
  example letter text, dark-band right text, bylines.
- ABSTRACT.txt: French, one line, no ASCII double quote, 516 bytes.

## Contents (same as core; only the explanation layer differs)
- P1 Front page A2 — Boxing Day in four countries; searches; contents;
  word of the week "fixture"; One day, four clocks; In brief; quiz 7–10.
- P2 Life A2 — shortest day / solstice, Stonehenge, Christmas travel,
  bank-holiday Monday, NZ summer Christmas.
- P3 Culture A2→B1 — Christmas Number One (75th), Harry Potter Christmas
  morning, King's Speech, Strictly, Call the Midwife, pantomimes.
- P4 Sport B1 — seven Boxing Day Premier League fixtures, 15:00 blackout,
  Melbourne Test Australia v New Zealand, Sydney–Hobart 81st.
- P5 Youth B1 — World Juniors Edmonton/Red Deer, Canada v Switzerland;
  World Darts Alexandra Palace, final Sun Jan 3.
- P6 Deep Read B2 — winter here, summer there; December figures chart.
- P7 Language A2→B2 — fixture/blackout; will; past simple vs present
  perfect; passive; second conditional; 8 golden sentences; drills; error
  clinic; Readers' Corner (editor's example + disclosure); VOL.10 preview.
- P8 Test — cloze, MCQ, reading, sentences, paraphrase, matching, dialogue,
  writing ("Is Boxing Day sport a good tradition?", model 90 words),
  answers 1–150, 75 with short notes.

## TO-FILL (7 markers, carried over exactly; results unknown at press)
- 【TO-FILL T2】 P1 RESULTS box and P4 SCORES box — seven Boxing Day
  Premier League scores, Sat 26 Dec evening.
- 【TO-FILL T1】 P1 NUMBER ONE box and P3 NUMBER ONE box — Christmas Number
  One winner/song, announced Fri 25 Dec 13:00–15:00 GMT.
- 【TO-FILL T3/T4】 P4 TEST AND RACE box — Melbourne Test first two days'
  score/state (26–27 Dec) and Sydney–Hobart leading yacht (from 27 Dec).
- 【TO-FILL T5】 P5 CANADA box — Canada v Switzerland World Juniors score,
  Sat 26 Dec evening local.
- 【TO-FILL T6】 P5 DARTS box — darts third-round results, from Sun 27 Dec.
No exercise answer depends on a TO-FILL result.

## Images (frozen from the core, none changed)
sydney.jpg (Dinkum CC0), stonehenge.jpg (Tristan J. Wilson CC0), rialto.jpg
(Shawn in Montreal, public domain), wembley.jpg (unknown author, public
domain), allypally.jpg (Robert-brook CC0), johnson.jpg (Reynolds, public
domain), lucerna-moth.svg. Licence records in the core KIT.

## Build / repro commands
Build sources in this dir: content12.py, content34.py, content56.py,
content7.py, content8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py. Never edit the Python build sources with muse.write/edit;
translation map + apply script in scratch (make_map.py, map.json 153
entries / 331 replacements, apply_map.py two-phase count-verified;
fix1_shorten_notes.py shortened printed French notes after the first build
put P8-keys at y=2571 > 2560; two French style fixes after that).

```
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
# render (memory + lock gated; scratch/render_driver.sh: atomic mkdir lock,
# owner.txt, trap releases only own lock, available >= 500 MB)
#   render.py -> cards/*.png (8) + The-Lucerna-VOL9-en-fr.pdf (raw 4,406,986 B)
#   webpdf.py svg/ The-Lucerna-VOL9-en-fr.web.pdf (raw 1,276,865 B)
#   flate_to_jpeg.py --quality 80 on both (raw PDFs kept in scratch)
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py baseline --build ../production/2026-w52/core-en \
  --core-svg ../production/2026-w52/core-en/svg --out <scratch>/freeze-baseline
./venv/bin/python freeze.py diff --core-svg ../production/2026-w52/core-en/svg \
  --edition-svg ../production/2026-w52/2026-w52-en-fr/svg
./venv/bin/python p8.py compare --core-p8 ../production/2026-w52/core-en/svg/p8-test.svg \
  --edition-p8 ../production/2026-w52/2026-w52-en-fr/svg/p8-test.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w52/2026-w52-en-fr/svg/
./venv/bin/python boxtitle_check.py ../production/2026-w52/2026-w52-en-fr/
./venv/bin/python spill_sweep.py ../production/2026-w52/2026-w52-en-fr/
pdftotext print/web (must be byte-identical)
```

## Measurements / gates (final build)
- run.py: TOTAL 150, MODEL 90 words, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE,
  0 BOX TITLE TOO WIDE. Flow ends: P1-headline 1828/1828; P1-clocks
  2229/2300; P1-quiz 2517/2560; P2-feature col2 y=358 (bottom 1540);
  P2 col3 ends 1442.6; P2-ex 2231/2560; P3-main 2116/2560; P3-col3
  1594/2560; P4-main 1341/2560; P4-col3 1566/2560; P5-main 1375/2560;
  P5-col3 1656/2560; P6-main 2336/2560; P6-col3 1289/2560; P7-main
  1904/2560; P7-col3 2064/2560; P8-battery 1269/1555; P8-keys 2532/2560.
  P8 answers max baseline measured from print PDF at SVG y=2558.8 (same as
  core), footer rule 2596, 37.2 units clear; visually confirmed on P8 card.
- freeze.py baseline: 8/8 core SVGs reproduced byte-identical; core
  integrity re-hash unchanged.
- freeze.py diff: rc=0. Added CJK chars: only U+3000 full-width spaces
  (8 total, SOP separator, no CJK text). Added Latin strings 286 (all
  French explanation layer). Removed strings audited
  (scratch/freeze-removed-audit.txt): furniture, "Note:" gloss fragments,
  instruction labels, Readers' Corner paras, P8 English answer-note
  fragments and wrapped-line artifacts — no article text, headlines, stems
  or keys removed.
- p8.py compare: CLEAN, core noted 75/150, edition noted 75/150, sets
  equal, missing=[], extra_count=0, keydiff=[150] (Q150 translated writing
  label, legitimate). Noted set identical to core list in core KIT.
- Registry keys vs core (text.md answers parse): 149/150 identical
  (level+key); only Q150's label differs (translated). Golden sentences:
  all 8 occur exactly twice in the text export.
- occlusion_audit.py: selftest OK (all 6 planted classes fired), 0 flags.
- boxtitle_check.py: 22 titles, 203 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 36 boxes, 154 candidates, 0 SPILL, 154 OBSERVE.
- PDFs: both 8 pages, 1462.5 x 2025 pts. pdftotext print vs web
  byte-identical (cmp clean), 45,990 B each, web text layer present.
  JPEG passthrough q80: print raw 4,406,986 B -> 810,146 B; web raw
  1,276,865 B -> 360,223 B. Render diff raw vs q80 (PyMuPDF 72dpi mean
  abs/255): web mean 0.000165, max page 0.000294; print mean 0.000089,
  max page 0.000203 — both under the 0.0005 gate at q80 (no q85 needed).
- pdffonts: all fonts embedded/subset/unicode (Newsreader,
  UnifrakturMaguntia, Noto Serif/Sans CJK SC subsets for symbols/full-width
  spaces; Latin reader routing, _D5_READER="latin" as in core).
- VOL.9 count in SVG text: 10 = core 10. All 8 cards visually inspected
  (no overflow/overlap/footer intrusion; French furniture fits; images and
  credits unchanged).
- text.md: 56,371 B. ABSTRACT.txt: 516 B, one line, no ASCII double quote.
- SVG sha256 (first 16): p1 37324547bef62183, p2 a2c73a01304f5f16,
  p3 2557d92f7154f774, p4 3c6837a664b821f7, p5 20efe8efb81b21e0,
  p6 03a454e3d6a33324, p7 229eeaac471ec82d, p8 7a1e26376524e208.

## Render lock / memory record
First render driver was terminated by a runtime restart while still
queueing for the lock (never claimed it; no files written). Second driver
(scratch/render_driver.sh, pid 3201) polled every 5 s, claimed
/home/hatch/workspace/weekly-git/tools/render.lock.d atomically at
2026-12-14T14:37:22Z with available memory 1,459 MB, rendered cards +
print + web + q80 compression, released its own lock at 14:42:09Z. No
other agent's lock was touched; no stale lock was removed.

## Proofread record
Builder self-proofread round 1: proofread-round1.md (full French layer
P1–P8 + all 150 keys/notes vs core + all 8 cards visually inspected).
Findings fixed before final render: P8-keys overflow (notes shortened),
two French style fixes. This is NOT a FINAL certification — independent
proofreading is assigned separately by the coordinator.

## Final files (SHA-256 / bytes)
- 2026-w52-en-fr.text.md — 1b5fb222c1ab7f8e84ddc0e400839108ba8d367fb3dbffd5723d9db75a72e7c8 — 56,371 B
- The-Lucerna-VOL9-en-fr.pdf — ad0d98c76265d3394097516ca2f7881ed3752148870e6cd32aecf53aa5e66db9 — 810,146 B
- The-Lucerna-VOL9-en-fr.web.pdf — 88568ab13cc105fa4d1ba869d6bea8eb1797e903d6b0a0b621711fc7604f52fa — 360,223 B
- ABSTRACT.txt — 74a68927106c8d1e5a16ec2bbf3fb8d5b3e37aa18efb96173e7d26292db6d11a — 516 B

## Not done (by design)
No insert, no commit, no push, no git operation, no index.json change.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-en-fr/
left in place; cleanup is the coordinator's decision.
