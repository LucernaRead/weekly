# WEEKLY-KIT — W53 nl-ko, De Lucerna VOL.10 (28 December 2026–3 January 2027)

Fan-out edition (target nl × reader ko). 8 pages, 150 exercises, A2–B2.
Built 2026-12-22. Dutch core layer frozen from core-nl FINAL; only the
explanation layer is Korean (glosses, notes, furniture, instructions,
answer notes, band subs, golden-sentence translations), written natively
in 해요체 following the W53 de-ko Korean-column precedent and the W52
nl-ko furniture (badge 네덜란드어 본문, 한국어 해설 — 한국어 독자를 위한 판;
footer De Lucerna　네덜란드어 주간지 VOL.10　네덜란드어 본문　한국어 해설 +
{n} / {total} 페이지; gloss 해설 — ; bridge 설명｜). Sanctioned exceptions:
translation keys 137/138 in Korean, stems 139/140 in Korean with Dutch
keys frozen, writing key 150 in Korean (registry keydiff [137, 138, 150];
p8 printed-key diff [137, 138]). TO-FILL markers kept verbatim (8 printed:
T1×2, T2×2, T3, T4, T5, T6), nothing pre-written. Reader-letter example +
disclosure kept as core. Not published; independent proofread required
before any insert. Seed for insert: exercises=150, excerpt (Dutch,
verbatim from published 2026-w53-nl-en frontmatter) «Dit jaar steekt
Nederland zelf geen vuurwerk af. Donderdag 31 december is
oudejaarsavond, de eerste jaarwisseling met het landelijke
vuurwerkverbod. Sinds 1 augustus 2026 mag je als particulier geen F2-,
F3- en F4-vuurwerk meer kopen, bezitten of afsteken.»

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
retained verbatim). Core not modified (freeze baseline re-hash OK).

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
Types: 문장 완성 64, 객관식 45, 단어 짝짓기 8, 옳고 그름 판단 7,
문장 만들기 8, 빈칸 채우기 13, 번역 4, 쓰기 1. Registry vs core
(dump_reg on freeze-baseline build copy): n/page/level 150/150,
keydiff [137, 138, 150] (sanctioned, above).

## TO-FILL (8 printed markers, verbatim from core; results not pre-written)
T1 How New Year's Eve/shows went, due 1 Jan, municipalities/police
(P1, P6). T2 Serious Request final amount, due Thu 24 Dec 20:00,
NPO 3FM (P1, P3). T3 Oudejaarstrekking result, due 31 Dec midnight,
nederlandseloterij.nl (P2). T4 Oudejaarsconference start times, due
31 Dec, programme guide (P3). T5 NK Allround & Sprint champions, due
Mon 28 Dec, schaatsen.nl (P4). T6 WK darts quarter-finalists, due
30 Dec (P4). Grep: text.md 8, pdftotext print 8, web 8.

## Fonts
KR face only: svglib taken from W53 de-ko (_kr_index, Noto Serif/Sans
CJK KR, never SC/TC/JP), _D5_READER=cjk, CJK kern-off measurement,
D2 trailing-space fix, D2d Hangul↔Latin junction guard — with one
change: D2/D2c advance restored to the unrounded per-char sum (W52
nl-ko form); de-ko's per-glyph rounding undershot and left two P8
answer junctions at negative ink gap (see SYNC-LOG). pdffonts print:
NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only (plus Newsreader/
UnifrakturMaguntia Latin); web: LucernaNotoSansCJKKR/
LucernaNotoSerifCJKKR subsets only. Every font emb/sub/uni =
yes/yes/yes on both PDFs (23 print, 44 web); no SC/TC/JP face anywhere.

## Build / repro commands
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-nl-ko/
(trans.py + map.json 257 rules, 494 replacements + 1 footer special,
apply_map.py two-phase count-verified; export_text.py; render_driver.sh
atomic lock + memory gate; checks.py; qc/ crops; gate logs).
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-nl-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py <scratch>/registry-edition.tsv
/home/hatch/workspace/weekly-git/tools/venv/bin/python <scratch>/export_text.py
sh <scratch>/render_driver.sh   # render.py + tools/webpdf.py under lock
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-q80.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <scratch>/print-q80.pdf De-Lucerna-VOL10.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf De-Lucerna-VOL10-web.pdf
cd /home/hatch/workspace/weekly-git/tools
./venv/bin/python freeze.py baseline --build ../production/2026-w53/core-nl --core-svg ../production/2026-w53/core-nl/svg --out <scratch>/freeze-base
./venv/bin/python freeze.py diff --core-svg ../production/2026-w53/core-nl/svg --edition-svg ../production/2026-w53/2026-w53-nl-ko/svg --json <scratch>/freeze-diff.json
./venv/bin/python p8.py compare --core-p8 ../production/2026-w53/core-nl/svg/p8-toets.svg --edition-p8 ../production/2026-w53/2026-w53-nl-ko/svg/p8-toets.svg --total 150
./venv/bin/python occlusion_audit.py ../production/2026-w53/2026-w53-nl-ko/svg --core ../production/2026-w53/core-nl/svg
./venv/bin/python boxtitle_check.py ../production/2026-w53/2026-w53-nl-ko --json-dir <scratch>
./venv/bin/python spill_sweep.py ../production/2026-w53/2026-w53-nl-ko --json-dir <scratch>
```

## Measurements (final build, 2026-12-22)
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE. Flows: P1-headline 1437/1828, P1-quiz 2491/2560,
  P2-feature 1389/1540, P2-ex 2422/2580, P3-feature 1517/1540,
  P3-ex 2554/2580, P4-feature 1223/1560, P4-ex 2493/2580,
  P5-main 1541/1560, P5-ex 2406/2580, P6-main 1475/1560,
  P6-ex 1895/2580, P7 col3 ends 1889.0, P8-ex 950/1252,
  P8-keys cursor 2474/2560.
- P8 last answer baseline MEASURED from SVG text nodes: y=2548.7
  (core 2537.3), footer rule y=2596, clearance 47.3 px. Answers
  min font 13.5 SVG units = 10.12 pt.
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
  freeze diff: added CJK 3,344 chars = Hangul 3,336 + U+3000×8
  (Korean explanation layer, adjudicated per SOP); added Latin
  strings 92, adjudicated run fragments split at Hangul boundaries
  (Dutch headwords, numbers, punctuation) — no new Dutch core text;
  removed strings are the Chinese explanation layer plus tagline/
  footer furniture. Source-level proof (checks.py): plain/Dutch
  literals core vs edition identical except the tagline (core-only)
  and the footer " / " fragment (edition-only); Han literals in
  edition sources 0. Dutch core frozen verbatim.
- p8 compare CLEAN, 150/150 noted both, missing=[], extra=0,
  uncertain=[], keydiff=[137, 138] (sanctioned translation keys).
  P8 answers full-coverage crop viewed (scratch qc/p8-answers-full.png):
  notes 1–150 all printed, no footer intrusion.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0. boxtitle:
  37 titles, 505 body lines, 0 DEFECT / 0 OBSERVE (build 1 had
  1 P1 DEFECT, fixed — see SYNC-LOG). spill: 26 boxes, 0 SPILL,
  141 OBSERVE.
- Seam scan (checks.py, bidirectional, whole book, character level):
  613 Hangul↔Latin/digit/punctuation junctions from SVG run
  coordinates with true-ink bearings and unkerned drawn widths;
  minimum ink gap 1.11 SVG units (0.83 pt), none below the 0.5 pt
  gate; D2/D2c unrounded advance + D2d junction guard active.
- .text.md internal-semantics grep (checks.py) = 0 hits in every
  class: standalone serif/sans lines, colour hex, font names,
  build-log strings, SOP/proofread/lint/scratch/registry terms,
  source-file names, Han characters. Export excludes print/tag/
  subscript literals by construction.
- Print PDF raw 5,002,567 B → flate_to_jpeg q80 3,231,835 B →
  font_dedup (4 KR families merged) 916,564 B. Web PDF raw
  1,347,826 B → q80 763,045 B. Render diff raw vs final (72 dpi
  mean-abs): print mean 0.000085, worst page 0.000183; web mean
  0.000141, worst 0.000303 (both ≤0.0005).
- pdftotext print == web byte-identical, 55,270 B; text layer
  present; both 8 pages, 1462.5×2025 pt.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d (28 Dec Mon,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 4 Jan Mon, 8 Jan Fri)
  — all match print + ABSTRACT.
- 8 cards viewed in full; P1 figures box and P8 answers re-viewed
  after fixes. No overflow/overlap/footer intrusion; KR glyph forms
  correct; badge/footer pairing visible every page.
- Render lock claimed atomically (mkdir + owner.txt) three times,
  MemAvailable 991,592 / 1,716,876 / 1,724,716 kB at claims (≥500 MB
  gate), own lock released after marker check each time; foreign
  locks never touched.
- ABSTRACT.txt: Korean single line, no ASCII double quotes, 654 B.
- Self-proofread round 1: proofread-round1.md (not FINAL).

## Edition four SHA
- text 2026-w53-nl-ko.text.md 66,289 B
  e167d720fcaaa3b091899c87e98c6b130ddfba0cac21f2b0d0af72da4239581a
- print De-Lucerna-VOL10.pdf 916,564 B
  e9ef90a04918e81dab61b5e52986bd57021aa3bc7307fc4a712d1f52837c472d
- web De-Lucerna-VOL10-web.pdf 763,045 B
  93d06e5dcb2748cd36d2d7ea013b8e0fe86d59bacd6e837e9e75aa1c69d238db
- ABSTRACT.txt 654 B (Korean, single line, no ASCII double quotes)
  590733854aeddd2d35b878303964826c38d6627f4faa3c98640405440036f183

## Files
content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, assets/ (8 photos + moth, as core), svg/ (8), cards/ (8),
De-Lucerna-VOL10.pdf, De-Lucerna-VOL10-web.pdf, 2026-w53-nl-ko.text.md,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md.
No git operations; index.json untouched; nothing published.
