# WEEKLY KIT — 2027-w01-pt-ru (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt. Only the explanation layer was translated to Russian,
written natively; all Portuguese target content (articles, headlines,
stems, options, keys, facts, model text, 14 TO-FILL placeholders) is
unchanged. Reference editions: 2027-w01-pt-en (scope), 2027-w01-en-ru
(Russian furniture + svglib Cyrillic seam fix). Trend: core's
`hidden_files/w01/trend-pt.md` (2026-12-28); weekdays `date -d`
Mon 2027-01-04 … Sun 2027-01-10.

## Core reference (recomputed read-only, matches dispatch)
- text `2027-w01-pt-pt.text.md` 50,685 B · `4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d`
- print `A-Lucerna-VOL11.pdf` 686,802 B · `e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150`
- web `2027-w01-pt-pt.web.pdf` 356,901 B · `83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86`
- ABSTRACT 446 B · `424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5`

## Spec
- SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive
  `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin) + Noto Sans /
  Noto Serif (Cyrillic, `_D5_READER="ru"`, svglib ported from en-ru with
  Cyrillic seam fix); UnifrakturMaguntia masthead `A Lucerna`.
- Furniture: `VOL. 11 ОДИННАДЦАТЫЙ ВЫПУСК` / `КАЖДУЮ НЕДЕЛЮ
  ПО-ПОРТУГАЛЬСКИ` / `4–10 ЯНВАРЯ 2027 ГОДА`; badge `ТЕКСТЫ
  ПО-ПОРТУГАЛЬСКИ　ПОЯСНЕНИЯ ПО-РУССКИ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ
  ЧИТАТЕЛЕЙ`; footer `A Lucerna ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.11
  Тексты по-португальски Пояснения по-русски`; `Страница {n} из 8`.
- 8 pages, contents/exercises as core-pt (P1 1–10 … P8 113–150; A2 47 /
  B1 72 / B2 31; model text 80 words). Images: same 6 PD/CC0 files,
  Russian captions, credit lines unchanged.
- Print: CairoSVG + flate_to_jpeg q80. Web: tools/webpdf.py + q80,
  text layer byte-identical to print.

## Translation scope
- Russian: masthead furniture, footer/page line, `Примечание — ` gloss
  prefix and all gloss definitions, instruction bridges/labels, type
  names, three P7 bridges, word-of-the-week definitions (P1+P7),
  And-you prompts (P2–P5), photo captions (P1/P2/P3/P5/P7/P8),
  reader-letter label + disclosure, answers head, all 150 answer
  notes, ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, band
  subtitles, bylines, stems/options, matching definitions, keys
  (149/150; Q150 note key RU), fact boxes, error clinic, example
  letter, quotes + glosses, next-week preview, model text, 14 TO-FILL.
- Map: 194 entries / 431 replacements (scratch map.json via gen_map.py,
  two-phase apply_map.py, whole-quoted-string scoped). Fixes after
  build: shortened P4 gloss + 45 answer notes (P4-main 1099/1105,
  P8-keys 2520/2560); reverted 2 fact-box strings caught by note-string
  collisions; svglib Cyrillic seam fix ported from en-ru (card QC:
  Latin↔Cyrillic space collapse); 10 P8 notes rewritten to avoid
  remaining sans seams.

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-ru`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-ru`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Build runs in the scratch copy (`scratch/build`), never in the edition
dir; svg/cards/PDFs copied back.
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
cp <edition>/*.py <edition>/assets -r <scratch>/build/
cd <scratch>/build && python run.py   # TOTAL 150, zero warnings
python <scratch>/export_text.py       # 2027-w01-pt-ru.text.md from SVG
sh <scratch>/render_driver.sh         # lock-gated: render.py + webpdf.py + flate_to_jpeg q80 x2
python tools/freeze.py baseline --build <scratch>/build --core-svg <edition>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
```
Render lock claimed atomically (owner.txt verified own, MemAvailable
>=500MB) 2026-12-28T19:02:36Z (avail 4645MB), 19:05:09Z (3095MB),
19:09:41Z (2818MB), 19:15:28Z (2183MB); released by owner each time.
One earlier driver instance waited ~15 min without claiming (2s poll
losing the race) and was killed before any render; restarted with
0.2s foreground poll.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; P4-main ends
  y=1099/1105, P8-keys y=2520/2560, P8 min answer font 10.12 pt
  (PyMuPDF), lowest P8 text bbox bottom 1971.7 pt.
- freeze baseline 8/8 byte-identical; freeze diff: added CJK = 1
  (U+3000 fullwidth space in P1 badge separator, SOP §1.1 —
  adjudicated, no Han ideographs added), added Latin strings 262
  (Portuguese fragments inside Russian notes + rewraps).
- p8 compare: CLEAN, 150/150, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL
  (66 OBSERVE).
- pdftotext print = web = 58,419 B, byte-identical (cmp). TO-FILL in
  print text: 14. pdffonts: all embedded/subset/unicode yes.
- text `2027-w01-pt-ru.text.md` 57,472 B · `c371229e5460a1c6c06f5a913b9c39d1fe5a0460895b3f4126285fdb540c0ab4`
- print `A-Lucerna-VOL11.pdf` 979,194 B · `75f38d94a1fc80fcb11fc5831099a19a2960132a97cd5aed1ae40aae6c733afe`
- web `2027-w01-pt-ru.web.pdf` 645,914 B · `beacfc75c8a267c7a04fb2deb1a1927c095510a26b5d10b5eaf03f4393c8aa07`
- ABSTRACT.txt 681 B Russian single line, no ASCII double quotes ·
  `df2f5ec9e47a53f6e505a513fbd8c55df186cff009d115a6000b9427ce1fe430`

## TO-FILL (14, verbatim from core; fill at close)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.
