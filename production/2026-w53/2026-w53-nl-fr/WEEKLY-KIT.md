# WEEKLY-KIT — W53 nl-fr, De Lucerna VOL.10 (28 December 2026–3 January 2027)

Fan-out edition (target nl × reader fr). 8 pages, 150 exercises, A2–B2.
Built 2026-12-22. Dutch core layer frozen from core-nl; only the
explanation layer is French (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations), written natively
in French with W52 nl-fr furniture (Compléter les phrases / Choix unique /
Associer les mots / Vrai ou faux / Faire des phrases / Texte à trous /
Traduction / Écriture; Note — prefix; Page {n} sur {total}).
Masthead badge: TEXTE EN NÉERLANDAIS / EXPLICATIONS EN FRANÇAIS.
Sanctioned exceptions: translation keys 137/138 in French, stems 139/140
in French with Dutch keys frozen, writing key 150 in French (registry
keydiff [137, 138, 150]; p8 printed-key diff [137, 138]). Matching and
cloze stems stay Dutch, frozen. Source-limited half-sentences kept
(one-bakery oliebol price, NOS review "selon la presse"). TO-FILL markers
kept verbatim (8 printed: T1×2, T2×2, T3, T4, T5, T6). Reader-letter
example + disclosure kept as core. Not published; independent proofread
required before any insert.

Excerpt for the publisher (copied verbatim from donor nl-en frontmatter;
exercises=150): "Dit jaar steekt Nederland zelf geen vuurwerk af.
Donderdag 31 december is oudejaarsavond, de eerste jaarwisseling met het
landelijke vuurwerkverbod. Sinds 1 augustus 2026 mag je als particulier
geen F2-, F3- en F4-vuurwerk meer kopen, bezitten of afsteken."

## Core verification
Core FINAL (proofread-round6-independent.md, zero findings). Four SHA
recomputed at start and matched KIT exactly: text
cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0
(51,165 B); print
a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
(2,299,383 B); web
370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857
(825,757 B); ABSTRACT
5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799
(531 B). Contents, TO-FILL T1–T6, W52 promises and image credits as in
core-nl WEEKLY-KIT (unchanged; archiefbeeld captions and CC0/PD credits
retained verbatim).

## Contents (same as core)
P1 A2 first New Year's Eve without consumer fireworks, Rotterdam/
Amsterdam shows, Nieuwjaarsduik (ex 1–10). P2 A2 oliebollen queues,
carbidschieten, Staatsloterij, holiday tail (11–28). P3 A2→B1 two
oudejaarsconferences, Top 2000 last hour (29–46). P4 B1 NK Allround &
Sprint finals, WK darts, veldrijden close (47–64). P5 B1 Wie is de Mol?
season 27, Dry January/IkPas, resolutions (65–82). P6 B2 fireworks law
in depth, NOS Jaaroverzicht, lottery prize chart (83–100). P7 A2/B1/B2
oud-en-nieuw words, mogen/moeten/kunnen, inversion, clinic, reader
corner, golden sentences, VOL.11 preview (101–112). P8 assessment +
answers (113–150); model essay 90 words.

## Registry
TOTAL 150. Levels A2 46, B1 72, B2 32. Pages 10/18/18/18/18/18/12/38.
Types: Compléter les phrases 64, Choix unique 45, Associer les mots 8,
Vrai ou faux 7, Faire des phrases 8, Texte à trous 13, Traduction 4,
Écriture 1. Registry keydiff vs core [137, 138, 150] (sanctioned, above).

## TO-FILL (8 printed markers, verbatim from core; results not pre-written)
T1 How New Year's Eve/shows went, due 1 Jan, municipalities/police
(P1, P6). T2 Serious Request final amount, due Thu 24 Dec 20:00,
NPO 3FM (P1, P3). T3 Oudejaarstrekking result, due 31 Dec midnight,
nederlandseloterij.nl (P2). T4 Oudejaarsconference start times, due
31 Dec, programme guide (P3). T5 NK Allround & Sprint champions, due
Mon 28 Dec, schaatsen.nl (P4). T6 WK darts quarter-finalists, due
30 Dec (P4).

## Build / repro commands
Scratch: hidden_files/w53/scratch-fanout-nl-fr/ (trans.py + map.json
250 entries, 494 occurrences, count-verified two-phase; export_text.py;
render_driver.sh lock + memory gate; gate logs; qc/ crops).
```
cd production/2026-w53/2026-w53-nl-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
python3 <scratch>/export_text.py
sh <scratch>/render_driver.sh   # render.py + tools/webpdf.py under lock
# slim: flate_to_jpeg q80 on print and web; pdftotext must stay identical
cd ../../tools
./venv/bin/python freeze.py baseline --build ../production/2026-w53/core-nl --core-svg ../production/2026-w53/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w53/core-nl/svg --edition-svg ../production/2026-w53/2026-w53-nl-fr/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w53/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w53/2026-w53-nl-fr/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w53/2026-w53-nl-fr/svg --core ../production/2026-w53/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w53/2026-w53-nl-fr --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w53/2026-w53-nl-fr --json-dir <scratch>
```

## Measurements (final build, 2026-12-22)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE. Flows: P1-headline 1437/1828, P1-quiz 2491/2560,
  P2-feature 1389/1540, P2-ex 2562/2580, P3-feature 1517/1540,
  P4-feature 1223/1560, P5-main 1541/1560, P5-ex 2524/2580,
  P6-main 1535/1560, P8-keys cursor 2521/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2551.3
  (core 2537.3), footer rule y=2596, clearance 44.7 px. Answers
  min font 13.5 SVG units = 10.12 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 9, all U+3000 separators, no added CJK
  letters; added Latin 450 strings (French explanation layer; pre-fix build
  measured 449 against a recorded 450 — after the round-2 fix the F1
  golden gloss wraps to two lines, +1 string, measured 450);
  CJK letters in edition text export: 0.
- p8 compare CLEAN, 150/150 noted both, missing=[], extra=0,
  keydiff=[137, 138].
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  25 titles, 232 body lines, 0 DEFECT / 0 OBSERVE. spill: 26 boxes,
  0 SPILL, 68 OBSERVE.
- .text.md internal-semantics grep (standalone serif/sans, hex colours,
  font names, build-log fragments, wrap literals): 0. Stems, golden
  sources (Pagina 1–6) and TOC page numbers (Pag. 2–8) present.
- Print PDF raw 2,650,163 B → flate_to_jpeg q80 878,820 B.
  Web PDF raw 1,052,308 B → q80 467,527 B. Render diff raw vs q80
  (72 dpi mean, web): max page 0.000303 (≤0.0005).
  pdftotext print == web byte-identical, 53,873 B; text layer present;
  both 8 pages, 1462.5×2025 pt. pdffonts web: Newsreader /
  UnifrakturMaguntia / Noto Sans+Serif CJK SC subsets, all embedded
  with ToUnicode (CJK subsets carry U+3000 and symbols only).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri).
- 8 cards viewed; P1 top strip and P7 bottom re-viewed after fixes.
  No overflow/overlap/footer intrusion. D2 trailing-space fix present
  in svglib.py (_D5_READER=latin); no CJK↔Latin junctions in visible
  text (0 CJK letters).
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w53-nl-fr.text.md 53,217 B
  9dccf2e62dcb38346f482e2e9585c644632250450c5482a0aceb592e40ab889c
- print De-Lucerna-VOL10.pdf 878,820 B
  33a5c6d1079a15de0dd73b9b2a7bff7ead7ec4d1350be24277b27dd0bffbab03
- web De-Lucerna-VOL10-web.pdf 467,527 B
  a0b34635c8467930858bd9d247cce6af3c566cd4ca3d5f080844852c736d88f1
- ABSTRACT.txt 657 B (French, single line, no ASCII double quotes;
  "150 exercices à partir des thèmes de cette semaine")
  9689554778ec65b95d347f6cea6d471d137ed2f123937f0e049b59b4a216959e

## Round-2 fix (2026-12-22)
Independent proofread round 2 NOT FINAL (4 findings + 2 ambiguities);
coordinator rulings applied, see FIX-LOG.md. Dutch frozen layer and
150 answer keys untouched. Not published; fresh independent proofread
required, no self-certification.

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-fr.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md,
proofread-round2-independent.md, FIX-LOG.md.
No git operations; index.json untouched; nothing published.
