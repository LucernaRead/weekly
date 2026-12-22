# WEEKLY-KIT — W53 nl-pt, De Lucerna VOL.10 (28 December 2026–3 January 2027)

Fan-out edition (target nl × reader pt, European Portuguese). 8 pages,
150 exercises, A2–B2. Built 2026-12-22. Dutch core layer frozen from
core-nl; only the explanation layer is Portuguese (glosses, notes,
furniture, instructions, answer notes, band subs, golden-sentence
translations). Sanctioned exceptions: translation keys 137/138 in
Portuguese, stems 139/140 in Portuguese with Dutch keys frozen,
writing key 150 in Portuguese (registry keydiff [137, 138, 150];
p8 printed-key diff [137, 138]). TO-FILL markers kept verbatim
(8 printed: T1×2, T2×2, T3, T4, T5, T6). Not published;
independent proofread required before any insert.

## Core verification
Core FINAL (proofread-round6-independent.md, zero findings). Four SHA
recomputed at start and matched core KIT exactly: text
cfed4e31e428808d49a4fa25b9c22fe8dc921673607b7b9ac1269b1df7daeda0
(51,165 B); print
a3c6c290043c7d8041b8edbf1fb0bdd12d43d325ffeed3cc0224e354b178ec72
(2,299,383 B); web
370eab49d62cb2e20494ddd696b91dd55b4522373a12ad5232921062924b1857
(825,757 B); ABSTRACT
5bfda8911e105e3a5092daf04697a2ab601c8f4fac187402f9f6ed1b697bc799
(531 B). Contents, TO-FILL T1–T6, W52 promises and image credits as in
core-nl WEEKLY-KIT (unchanged; archiefbeeld captions and CC0/PD credits
retained verbatim). Reference editions: W52 2026-w52-nl-pt
(Portuguese furniture/labels, VOL.9→10), W53 2026-w53-de-pt
(Portuguese furniture/ABSTRACT frame), W53 2026-w53-nl-en
(explanation-layer scope).

Excerpt for insert: copy verbatim from published donor nl-en/nl-de
frontmatter (exercises 150): "Dit jaar steekt Nederland zelf geen
vuurwerk af. Donderdag 31 december is oudejaarsavond, de eerste
jaarwisseling met het landelijke vuurwerkverbod. Sinds 1 augustus
2026 mag je als particulier geen F2-, F3- en F4-vuurwerk meer kopen,
bezitten of afsteken."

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
Types: Completar a frase 64, Escolha múltipla 45, Ligar as palavras 8,
Verdadeiro ou falso 7, Formar frases 8, Texto com lacunas 13,
Traduzir 4, Escrever 1. Registry vs core: n/page/level 150/150,
keydiff [137, 138, 150] (sanctioned, above); notes all Portuguese
(4 identical to core are language-neutral: 87, 105, 106, 107).

## TO-FILL (8 printed markers, verbatim from core; results not pre-written)
T1 How New Year's Eve/shows went, due 1 Jan, municipalities/police
(P1, P6). T2 Serious Request final amount, due Thu 24 Dec 20:00,
NPO 3FM (P1, P3). T3 Oudejaarstrekking result, due 31 Dec midnight,
nederlandseloterij.nl (P2). T4 Oudejaarsconference start times, due
31 Dec, programme guide (P3). T5 NK Allround & Sprint champions, due
Mon 28 Dec, schaatsen.nl (P4). T6 WK darts quarter-finalists, due
30 Dec (P4).

## Build / repro commands
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-nl-pt/
(trans1.py + trans2.py + map.json 287 rules / 499 replacements +
apply_map.py two-phase count-verified; D2 port + _D5_READER=latin;
export_text.py SVG-node export; render_driver.py lock + memory gate;
gate logs; stale-core/ holds the copied core PDFs/text/KIT/proofreads,
moved not deleted).
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-nl-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py . 2026-w53-nl-pt.text.md "<h1>" "<h2>"
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/render_driver.py  # render.py + tools/webpdf.py under lock
# slim: flate_to_jpeg q80 on print and web; pdftotext must stay identical
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py baseline --build ../production/2026-w53/core-nl --core-svg ../production/2026-w53/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w53/core-nl/svg --edition-svg ../production/2026-w53/2026-w53-nl-pt/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w53/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w53/2026-w53-nl-pt/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w53/2026-w53-nl-pt/svg --core ../production/2026-w53/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w53/2026-w53-nl-pt --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w53/2026-w53-nl-pt --json-dir <scratch>
```

## Measurements (final build, 2026-12-22)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE. Flows: P1-headline 1437/1828, P1-quiz 2491/2560,
  P2-feature 1389/1540, P2-ex 2562/2580, P3-feature 1517/1540,
  P4-feature 1223/1560, P5-main 1541/1560, P5-ex 2524/2580,
  P6-main 1535/1560, P8-keys cursor 2505/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2537.3
  (core 2537.3), footer rule y=2596, clearance 58.7 px. Answers
  min font 13.5 SVG units = 10.12 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 9, all U+3000 separators, no added CJK
  letters; added Latin 449 strings (Portuguese explanation layer);
  CJK letters in edition text export: 0. Residual CJK in sources: only
  svglib comments/docstring (not visible).
- p8 compare CLEAN, 150/150 noted both, missing=[], extra=0,
  keydiff=[137, 138]. Answer three-way (registry core vs edition vs
  P8 printed): 150/150, sanctioned diffs only.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0 (build 1 had
  P3/P5 gloss FLOW OVERFLOW and a P2 box-title TEXTX, fixed — see
  SYNC-LOG; P1 top-strip overlap caught on card view, shortened).
  boxtitle: 25 titles, 235 body lines, 0 DEFECT / 0 OBSERVE.
  spill: 26 boxes, 0 SPILL, 67 OBSERVE.
- .text.md internal-semantics grep, all classes 0: serif/sans
  standalone lines, serif/sans words, colour codes, font names,
  saved,/exercises so far/TOTAL exercises/MODEL words/flow tags,
  adjacent duplicate (wrap) lines, SOP/proofread/lint/scratch.
  TO-FILL 8 in text.md, print and web pdftotext.
- Print PDF raw 2,654,202 B → flate_to_jpeg q80 882,859 B.
  Web PDF raw 1,056,360 B → q80 471,579 B. Render diff raw vs q80
  (72 dpi mean/worst): print 0.000085/0.000183, web 0.000141/0.000303
  (≤0.0005). pdftotext print == web byte-identical, 53,973 B;
  unchanged by JPEG passthrough; text layer present; both 8 pages,
  1462.5×2025 pt. pdffonts web: Newsreader / UnifrakturMaguntia /
  Noto Sans+Serif CJK SC subsets, all embedded with ToUnicode
  (CJK subsets carry U+3000 and symbols only; no CJK letters).
- Render under render.lock.d (atomic mkdir + owner.txt verified own
  marker before rendering, own lock released after; final render
  MemAvailable 549,800 kB ≥500 MB gate).
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri).
- 8 cards viewed in full; P1 top strip re-viewed after shortening.
  No overflow/overlap/footer intrusion. D2 trailing-space fix ported
  into svglib.py; no CJK↔Latin junctions remain in visible text
  (0 CJK letters).
- Portuguese layer (PT-PT): neerlandês/semanário neerlandês furniture
  as W52 nl-pt (VOL.9→10), gloss prefix Nota —, reader addressed as
  tu; qualifiers kept (a partir dos 12 anos, até 3 de jan. inclusive,
  segundo a imprensa for the NOS reports, nessa padaria for the single
  oliebol price, quem sabota for de Mol); ordinals 12.ª/23.ª/27.ª/28.ª.
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w53-nl-pt.text.md 53,269 B
  fe91e5cb722866e96ba01996bea1f1ee43ee8a47ea3630f5d850d84a904199ed
- print De-Lucerna-VOL10.pdf 882,859 B
  4d8a7b5be5b7cfbc7067d8ae402e43a6e22bb2a5dbb91f0ff81769e965486324
- web De-Lucerna-VOL10-web.pdf 471,579 B
  ff4714ae8084246de8c51c4973e91ce4db7ad62b3b9eaf001b05291edaaee9aa
- ABSTRACT.txt 572 B (Portuguese, single line, no ASCII double quotes)
  be05ab2460cdfb9017ddcdac19f80e83488089f827539b8bb2a09f9794c2d4ed

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-pt.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; nothing published.
