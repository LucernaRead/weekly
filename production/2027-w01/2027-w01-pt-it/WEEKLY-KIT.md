# WEEKLY KIT — 2027-w01-pt-it (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt. Only the explanation layer was translated to Italian,
written natively; all Portuguese target content (articles, headlines,
stems, options, keys, facts, model text, 14 TO-FILL placeholders) is
unchanged — AST check: stems/keys 150/150 identical except Q150 key
(Texto modelo acima -> Testo modello qui sopra, printed note only).
Reference editions: 2027-w01-pt-fr (same scope) + 2027-w01-de-it
(Italian furniture). Trend: core's `hidden_files/w01/trend-pt.md`
(2026-12-28, already on file, not overwritten); weekdays `date -d`
Mon 2027-01-04 … Sun 2027-01-10.

## Core reference (recomputed read-only, matches dispatch)
- text `2027-w01-pt-pt.text.md` 50,685 B · `4cbf72c8a973addb6939018d2a0f506623b87ab11188a99a2b562dc56597f71d`
- print `A-Lucerna-VOL11.pdf` 686,802 B · `e8bfd112f87f5a9dbe1fc58533572ec46da63e26f56045adb68b8086aa6ef150`
- web `2027-w01-pt-pt.web.pdf` 356,901 B · `83ddf9c547d16491ef0d706ce1f511cf0002072e2ffca27bb72957614f29da86`
- ABSTRACT 446 B · `424b01513088e90c2ab5f167f46efabd2d00b66aee11dcff753dc0e39a36c3e5`

## Spec
- SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive
  `#46581f`, goose-yellow `#f6e08e`; Newsreader + Noto Sans/Serif CJK SC
  embedded (no visible CJK; CJK faces carry U+3000 furniture only);
  UnifrakturMaguntia masthead `A Lucerna` (Portuguese article, as core).
- Furniture: `VOL. 11 UNDICESIMA EDIZIONE` / `OGNI SETTIMANA IN
  PORTOGHESE` / `SETTIMANA DAL 4 AL 10 GENNAIO 2027`; `SETTIMANALE
  PORTOGHESE VOL.11 RIPARTENZA INSEDIAMENTO COPPA`; badge `TESTI IN
  PORTOGHESE SPIEGAZIONI IN ITALIANO — L’EDIZIONE PER I LETTORI
  ITALIANI`; footer `A Lucerna SETTIMANALE PORTOGHESE VOL.11 Testi in
  portoghese Spiegazioni in italiano`; `Pagina {n} di 8`. The gloss
  prefix `Nota — ` is identical in Italian and was left unchanged.
- 8 pages, contents/exercises as core-pt (P1 1–10 … P8 113–150; A2 47 /
  B1 72 / B2 31; model text 80 words). Images: same 6 PD/CC0 files,
  Italian captions, credit lines unchanged.
- Print: CairoSVG + flate_to_jpeg q80. Web: tools/webpdf.py + q80,
  text layer byte-identical to print.

## Translation scope
- Italian: masthead furniture, footer/page line, all gloss definitions
  (25 items P2–P6 + P1 bridge), instruction bridges/labels (Completa /
  Forma la frase / Trasforma / Scrivi / Rispondi / Abbina), type names,
  three P7 bridges, word-of-the-week definitions (P1+P7), And-you
  prompts (P2–P5), photo captions (P1/P2/P3/P5/P7/P8), reader-letter
  label + disclosure, answers head, all 150 answer notes, ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, band
  subtitles, bylines, stems/options, matching definitions, keys
  (149/150; Q150 note key IT), fact boxes, error clinic, example
  letter, quotes + glosses, next-week preview, model text, 14 TO-FILL.
- Map: 192 entries / 429 replacements (scratch map.json via gen_map.py,
  two-phase apply_map.py, whole-quoted-string scoped; one entry fewer
  than pt-fr because the `Nota — ` prefix needs no change). Fix after
  build: 2 fact-box strings caught by note-string collisions (P2
  discount, P5 ENEM dates) reverted to Portuguese, same scope as pt-fr.

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-it`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-it`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Build ran in the scratch copy (`$SC/build`, sources + assets copied in,
products copied back); run.py was not run in the edition dir.
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
python <scratch>/fix_collisions.py
cp <edition>/*.py <scratch>/build/ && cp -r <edition>/assets <scratch>/build/
cd <scratch>/build && python run.py        # TOTAL 150, zero warnings
cp <scratch>/build/svg/*.svg <edition>/svg/
python <scratch>/export_text.py            # 2027-w01-pt-it.text.md from SVG
sh <scratch>/render_driver.sh              # lock-gated, in build copy:
                                           # render.py + webpdf.py + flate_to_jpeg q80 x2,
                                           # cards/PDFs copied back to edition
python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
```
Render lock claimed atomically (owner.txt verified own, MemAvailable
>=500MB) 2026-12-28T18:07:40Z (avail 1580MB); released by owner.
No other lock was touched.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; P8 min answer
  font 10.12 pt (PyMuPDF), P8 lowest text bottom above footer 1894.0 pt.
- freeze baseline 8/8 byte-identical; freeze diff: added CJK = 1
  (U+3000 fullwidth space in P1 badge separator, SOP §1.1 — adjudicated,
  no Han ideographs added), added Latin strings 398.
- p8 compare: CLEAN, 150/150, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL
  (67 OBSERVE).
- pdftotext print = web = 51,540 B, byte-identical (cmp). TO-FILL in
  print text: 14. pdffonts: all embedded/subset/unicode yes.
- text `2027-w01-pt-it.text.md` 50,546 B · `f6376df6a05c920c40dc24d9ecb5245a62c126a907ef242d9df2f3b05a6353a4`
- print `A-Lucerna-VOL11.pdf` 687,086 B · `728f57339e5f335fc67de4e56e942b2b347d72007e4edc05d1e4ef1464d282df`
- web `2027-w01-pt-it.web.pdf` 357,172 B · `718cf5f683989ac8f4eb9695d0d82f442db6c10d869494d93342f8719f9c4a9e`
- ABSTRACT.txt 502 B Italian single line, no ASCII double quotes ·
  `1863fccb155ad82d344c5dfe934e8dfed04940464c10e6adeaf53070ce18239e`

## TO-FILL (14, verbatim from core; fill at close)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.
