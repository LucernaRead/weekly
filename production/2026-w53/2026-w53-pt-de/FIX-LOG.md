# FIX-LOG — 2026-w53-pt-de (VOL.10)

2026-12-22 fix round for proofread-round2-independent.md (NOT FINAL, 6
problems, all German explanation layer). Portuguese core, stems, options
and answer keys untouched. No insert/commit/push, index.json untouched.
Fixer self-check only, not FINAL; a fresh full independent proofread
round is still required (SOP §8.4). Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix-pt-de/`
(pre-fix content12/34/56.py + .text.md, svg-before.sha, run/render/gate
logs, registry.tsv, pdftotext dumps).

## Fixes (build source, count-asserted replaces)

1. P1 masthead centre line (content12.py):
   `JEDE WOCHE AUF PORTUGIESISCH　TEXTE UND ERKLÄRUNGEN AUF DEUTSCH`
   → `JEDE WOCHE AUF PORTUGIESISCH　ERKLÄRUNGEN AUF DEUTSCH`.
   Zoom crop qc/masthead-zoom-fix.png: centre line centred, clear gaps to
   badge line `VOL. 10　ZEHNTE AUSGABE` and date string
   `28. DEZEMBER 2026 BIS 3. JANUAR 2027`, no collision.
2. P8 note 83 (content56.py): `«Starkes» El Niño: 49 % Wahrscheinlichkeit.`
   → `«Starker» El Niño: 49 % Wahrscheinlichkeit.` (note 127 genitive
   `eines «starken» El Niño` untouched).
3. P5 photo caption (content56.py):
   `Der Saal eines alten Kinos, des Washoe Theater in Montana: Am Feiertag empfangen die Kinosäle Brasiliens den neuen Animationsfilm.`
   → `Der Saal eines alten Kinos, des Washoe Theaters in Montana: Am Feiertag zeigen die Kinosäle Brasiliens den neuen Animationsfilm.`
4. P3 E VOCÊ? box (content34.py): `fünf Nächte Salvador, Sand in Fortaleza`
   → `fünf Nächte in Salvador, Sand in Fortaleza` (box rewraps one line
   taller, PALAVRAS DA VIRADA box shifts down, col3 ends y=1278.0, clean).
5. P8 note 55 (content34.py): `janela = Zeitraum der Verpflichtungen (d)`
   → `janela = Transferfenster (Spielerwechsel) (d)`.
6. P8 note 81 (content56.py):
   `Falsch: Portugal beginnt am 4. Januar; Brasilien im Februar.`
   → `Falsch: In Portugal beginnt der Unterricht am 4. Januar, in Brasilien im Februar.`

Old strings: 0 residue in build source and .text.md (all 7 old fragments
checked, incl. `empfangen die Kinosäle`). New strings: exactly 1 each in
build source; in .text.md/SVG/PDF text layer each present once (caption
and note 81 wrap across lines, verified per line fragment in SVG).

## Rebuild / render

run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE;
.text.md re-exported (scratch export_text.py, same exporter as builder).
Whole edition re-rendered under shared lock
`/home/hatch/workspace/weekly-git/tools/render.lock.d` (atomic mkdir,
owner.txt self-verified `w53-pt-de-fix`, own lock only released;
MemAvailable 1155 MB at claim, 1436 MB before render, both ≥500 MB);
webpdf.py + flate_to_jpeg q80 on both PDFs. Changed SVGs vs pre-fix:
P1/P3/P5/P8 only; P2/P4/P6/P7 byte-identical.

## Four SHA (recomputed after fix)

- text: 52,035 B
  0b8d32cb597293f4b4cda8b18799a6989ced390f15dcc38fb7f8219fbf0fdc42
  (was 52,019 B e2910181a00e0db41c7e56f6cd72f66bc3be8c58529ead221383dc1b0a4d6229)
- print: 882,298 B
  1135ac1d71a0056f3e0d43e4e6fa931a350a66e6d48d4ab290329f519545b79c
  (was 882,307 B 5b1cb03b1a432d3a4b4e938b3b81cc93478e7a0b8eea16d2c8b0cbe8ec3a1615)
- web: 383,892 B
  71f504dcc6717e074240226be8921791f61296ce7e8848051ff897ce545ba6a7
  (was 383,899 B f39fde4c3bb98416595728e4811c071c4fb35e2af08a4a380738ce8482be78dc)
- ABSTRACT: 613 B
  2c81b2411a4cd518f825e37291ec42df7815e39b0e6a0476eda400a8770c4fb0
  (unchanged)

WEEKLY-KIT.md synced to the measured bytes/SHA.

## Gates (self-run, 2026-12-22)

- freeze baseline (core-pt): rc=0, 8/8 SVGs byte-identical, core integrity OK.
- freeze diff (core vs edition): added CJK 7, all U+3000 furniture spaces;
  added Latin strings 424 (German explanation layer; +1 vs pre-fix from
  the P3 box rewrap).
- p8 compare: CLEAN, note-set 150/150, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- occlusion_audit: selftest fired all 6 planted classes; edition 0 flags,
  NEW vs core 0.
- boxtitle_check: 20 titles, 234 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 31 boxes, 64 candidates, 0 SPILL, 64 OBSERVE.
- pdftotext print vs web byte-identical (53,091 B; -layout 112,006 B);
  8 pages both PDFs; pdffonts all emb/sub/uni yes.
- .text.md internal-semantics grep 0 (standalone serif/sans, hex colours,
  font names, saved,/exercises so far/TOTAL exercises/MODEL words, flow
  tags incl. P*-col*, SOP/proofread/lint/scratch); TOC Pág. 2–8 each 1.
- TO-FILL: 14 markers / 13 items, unchanged (source and .text.md both 14
  occurrences, same as core).
- German-layer qualifiers retained, each exactly 1 in source and .text.md:
  `erwartet die Stadtverwaltung etwa 2,5 Millionen`,
  `auf über R$ 1 Milliarde geschätzt`, `Suchen, keine Buchungen`.
- Visual: all 8 cards read individually — no overflow, overlap or footer
  intrusion; QC crops in qc/ (masthead-zoom-fix.png, p3-evace-box.png,
  p5-caption.png, p8-notes-81-83.png, p8-note-55.png) confirm the six
  changed spots render cleanly.

## Fix round 2 — proofread-round3-independent.md (NOT FINAL, 1 problem)

2026-12-22 second fix round. Portuguese core, stems, options and answer
keys untouched. No insert/commit/push, index.json untouched. Fixer
self-check only, not FINAL; a fresh full independent proofread round is
still required (SOP §8.4). Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-pt-de/`
(pre-fix content12.py + .text.md, svg-before/after.sha, run/render/gate
logs, registry.tsv, pdftotext dumps, check.py/log).

### Fix (build source, count-asserted replace)

P1 gloss bridge (content12.py): `réveillon — Feier in der Nacht zum 31.
Dezember` → `réveillon — Feier in der Nacht zum 1. Januar` (German
`Nacht zum X` is the night leading into X; the old form read as the
night of 30→31 December, one day early). Nothing else changed. Old
string 0 residue in build source, .text.md, SVG and both PDF text
layers; new string exactly 1 in each (bridge rewraps within the same
lines; QC crop qc/fix2/p1-bridge-reveillon.png).

### Ambiguity adjudicated — accepted, not changed

P3 `empfängt derselbe Platz am Fluss die Feier «VIVA 2027!»` and P8
`empfängt derselbe Strand den Réveillon`: coordinator ruling accepts
both as idiomatic German personification of a place welcoming a
celebration/new year (cf. `die Stadt empfängt das neue Jahr`), unlike
the round-2 cinema-halls calque. Both strings retained verbatim,
1 each in build source.

### Rebuild / render

run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
WIDE; .text.md re-exported (same exporter as builder/fix round 1).
Whole edition re-rendered under shared lock
`/home/hatch/workspace/weekly-git/tools/render.lock.d` (atomic mkdir,
owner.txt self-verified `w53-pt-de-fix2`, own lock only released;
MemAvailable 1702 MB at claim, 1692 MB before render, both ≥500 MB);
webpdf.py + flate_to_jpeg q80 on both PDFs. Changed SVGs vs pre-fix:
P1 only; P2–P8 byte-identical.

### Four SHA (recomputed after fix round 2)

- text: 52,032 B
  4b3dc3e1758b4027433f9aee422859ef072a92eab43c5178e38603469d7c5826
  (was 52,035 B 0b8d32cb597293f4b4cda8b18799a6989ced390f15dcc38fb7f8219fbf0fdc42)
- print: 882,297 B
  1fa3ca156ab2b716ae08801b8279c65f50137e49889208db2c5012a22ff9eb51
  (was 882,298 B 1135ac1d71a0056f3e0d43e4e6fa931a350a66e6d48d4ab290329f519545b79c)
- web: 383,887 B
  e8c1b7ab359b5148beca23cae88951b3a8fc1db123c3482903631077fbb9ffcf
  (was 383,892 B 71f504dcc6717e074240226be8921791f61296ce7e8848051ff897ce545ba6a7)
- ABSTRACT: 613 B
  2c81b2411a4cd518f825e37291ec42df7815e39b0e6a0476eda400a8770c4fb0
  (unchanged)

WEEKLY-KIT.md synced to the measured bytes/SHA.

### Gates (self-run, 2026-12-22, fix round 2)

- freeze baseline (core-pt): rc=0, 8/8 SVGs byte-identical, core
  integrity OK.
- freeze diff (core vs edition): added CJK 7, all U+3000 furniture
  spaces; added Latin strings 424 (German explanation layer).
- p8 compare: CLEAN, note-set 150/150, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- occlusion_audit: selftest fired all 6 planted classes; edition
  0 flags, NEW vs core 0.
- boxtitle_check: 20 titles, 234 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 31 boxes, 64 candidates, 0 SPILL.
- pdftotext print vs web byte-identical (53,088 B; -layout
  112,002 B); 8 pages both PDFs; pdffonts all emb/sub/uni yes.
- .text.md internal-semantics grep 0 (standalone serif/sans, hex
  colours, font names, saved,/exercises so far/TOTAL exercises/MODEL
  words, flow tags incl. P*-col*, SOP/proofread/lint/scratch);
  TOC Pág. 2–8 each 1.
- TO-FILL: 14 markers / 13 items, unchanged (source and .text.md
  both 14 occurrences, same as core).
- German-layer qualifiers retained, each exactly 1 in source and
  .text.md: `erwartet die Stadtverwaltung etwa 2,5 Millionen`,
  `auf über R$ 1 Milliarde geschätzt`, `Suchen, keine Buchungen`.
- Visual: all 8 cards read individually — no overflow, overlap or
  footer intrusion; P1 bridge now prints `réveillon — Feier in der
  Nacht zum 1. Januar` (qc/fix2/p1-bridge-reveillon.png).
