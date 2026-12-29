# WEEKLY KIT — 2027-w01-pt-nl (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt. Only the explanation layer was translated to Dutch,
written natively (de/het, verb position, decimal comma 51,79%, time
20.15 uur); all Portuguese target content (articles, headlines, stems,
options, keys, facts, model text, 14 TO-FILL placeholders) is unchanged —
p8.py compare keydiff=[] (Q150 key prints Dutch `Modeltekst hierboven`,
printed note only, as in pt-en). Built via the pt-en sibling's scoped
explanation strings as intermediate layer, then EN→NL map (193 entries,
428 replacements, two-phase apply) plus fix1 shortenings (P4 gloss +
answer notes after FLOW OVERFLOW). Reference: 2027-w01-pt-en (scope),
2026-w53-pt-nl (Dutch furniture/type names). Trend: core's
`hidden_files/w01/trend-pt.md`; weekdays `date -d` Mon 2027-01-04 …
Sun 2027-01-10, 11 Mon, 18 Mon, 1 Feb Mon — all agree.

## Core reference (recomputed read-only, matches dispatch)
- text `2027-w01-pt-pt.text.md` 50,685 B · `4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d`
- print `A-Lucerna-VOL11.pdf` 686,802 B · `e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150`
- web `2027-w01-pt-pt.web.pdf` 356,901 B · `83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86`
- ABSTRACT 446 B · `424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5`

## Spec
- SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive
  `#46581f`, goose-yellow `#f6e08e`; Newsreader + Noto Sans/Serif CJK SC
  embedded (no visible CJK); UnifrakturMaguntia masthead `A Lucerna`.
- Furniture: `VOL. 11　ELFDE EDITIE` / `ELKE WEEK IN HET PORTUGEES` /
  `4 TOT 10 JANUARI 2027`; `PORTUGEES WEEKBLAD　VOL.11　DE HERSTART
  DE BEËDIGING　DE BEKER`; badge (tables.py furniture nl --target pt,
  verbatim) `TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS — DE
  EDITIE VOOR NEDERLANDSTALIGE LEZERS`; footer (tables.py, verbatim)
  `A Lucerna　PORTUGEES WEEKBLAD VOL.11　TEKSTEN IN HET PORTUGEES
  UITLEG IN HET NEDERLANDS`; `Pagina {n} van 8`; gloss prefix `Uitleg — `.
- 8 pages, contents/exercises as core-pt (P1 1–10 … P8 113–150; A2 47 /
  B1 72 / B2 31; model text 80 words). Images: same 6 PD/CC0 files,
  Dutch captions, credit lines unchanged.
- Print: CairoSVG + flate_to_jpeg q80. Web: tools/webpdf.py + q80,
  text layer byte-identical to print.

## Translation scope
- Dutch: masthead furniture, footer/page line, `Uitleg — ` gloss prefix
  and all gloss definitions (25 items P2–P6 + P1 bridge), instruction
  bridges/labels (Vul in / Maak de zin / Herschrijf / Schrijf /
  Antwoord / Koppel aan de definitie), type names (Zinnen aanvullen /
  Meerkeuze / Woorden koppelen / Zinnen bouwen / Zinnen omvormen /
  Waar of niet waar / Schrijven), three P7 bridges, word-of-the-week
  definitions (P1+P7), En-jij prompts (P2–P5), photo captions
  (P1/P2/P3/P5/P7/P8), reader-letter label + disclosure, answers head,
  all 150 answer notes, ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, band
  subtitles, bylines, stems/options, matching definitions, keys
  (p8 keydiff=[]), fact boxes, error clinic, example letter, quotes +
  glosses, next-week preview, model text, 14 TO-FILL verbatim.

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-nl`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-nl`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py && python <scratch>/fix1.py
# build in scratch copy (never run.py in edition dir), products copied back
cp content*.py bslib4.py svglib.py run.py render.py dump_reg.py gates_core.py assets <scratch>/build/
cd <scratch>/build && python run.py   # TOTAL 150, zero warnings
python <scratch>/export_text.py       # 2027-w01-pt-nl.text.md from SVG
sh <scratch>/render_driver.sh         # lock-gated: render.py + webpdf.py + flate_to_jpeg q80 x2
python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
```
Render lock claimed atomically (owner.txt verified own, 5,093 MB
available) 2026-12-28T18:21:30Z; released by owner.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; P4-main ends
  y=1099/1105, P8-keys y=2491/2560, P8 min answer font 10.12 pt
  (PyMuPDF), lowest P8 text bbox bottom 1917.0 pt (footer 1968 pt).
- freeze baseline 8/8 byte-identical; freeze diff: added CJK = 1
  (U+3000 fullwidth space in P1 badge separator, SOP §1.1 — adjudicated,
  no Han ideographs added), added Latin strings 426.
- p8 compare: CLEAN, 150/150, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL
  (69 OBSERVE).
- pdftotext print = web = 52,090 B, byte-identical (cmp). TO-FILL in
  print text: 14. pdffonts: all embedded/subset/unicode yes.
  English-residue grep on text.md: 0. All 8 cards viewed one by one.
- text `2027-w01-pt-nl.text.md` 51,096 B · `a7293d79004beee849870d32d8c476244da3bac58bde5713e43884d5e214363c`
- print `A-Lucerna-VOL11.pdf` 688,588 B · `b86702321c5aacf27afc9e4d481a3b412b1cf75f373d13c78b34f6d2346103e5`
- web `2027-w01-pt-nl.web.pdf` 358,696 B · `be1804061c6f451f4fbd7432d6f6ca54e0b1b573bce0a1722c0a3236430ee92f`
- ABSTRACT.txt 509 B Dutch single line, no ASCII double quotes ·
  `471886fa45e2ba844d117fd689a4c11d93a68a8d87dac549d3ce272bca8b4829`

## TO-FILL (14, verbatim from core; fill at close)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.
