# WEEKLY KIT — 2027-w01-pt-fr (fan-out from core-pt, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — an independent
proofreading round follows. No insert, no commit, no push, no index.json.

Fan-out of core-pt (round-3 independent FINAL, zero findings). Only the
explanation layer was translated to French, written natively; all
Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, 14 TO-FILL placeholders) is unchanged — AST check:
stems/keys 150/150 identical except Q150 key (Texto modelo acima ->
Texte modèle ci-dessus, printed note only). Reference edition:
2027-w01-pt-en (same scope/furniture) + 2027-w01-es-fr (French
furniture/instruction labels). Trend: core's
`hidden_files/w01/trend-pt.md` (2026-12-28, already on file, not
overwritten); weekdays `date -d` Mon 2027-01-04 … Sun 2027-01-10.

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
- Furniture: `VOL. 11 ONZIÈME ÉDITION` / `CHAQUE SEMAINE EN PORTUGAIS` /
  `4 AU 10 JANVIER 2027`; `HEBDOMADAIRE PORTUGAIS VOL.11 LA REPRISE
  L'INVESTITURE LA COUPE`; badge `TEXTES EN PORTUGAIS EXPLICATIONS EN
  FRANÇAIS — POUR LES LECTEURS FRANCOPHONES`; footer `A Lucerna
  HEBDOMADAIRE PORTUGAIS VOL.11 Textes en portugais Explications en
  français`; `Page {n} sur 8`.
- 8 pages, contents/exercises as core-pt (P1 1–10 … P8 113–150; A2 47 /
  B1 72 / B2 31; model text 80 words). Images: same 6 PD/CC0 files,
  French captions, credit lines unchanged.
- Print: CairoSVG + flate_to_jpeg q80. Web: tools/webpdf.py + q80,
  text layer byte-identical to print.

## Translation scope
- French: masthead furniture, footer/page line, `Note — ` gloss prefix
  and all gloss definitions (25 items P2–P6 + P1 bridge), instruction
  bridges/labels (Complétez / Formez la phrase / Transformez / Écrivez /
  Répondez / Associer), type names, three P7 bridges, word-of-the-week
  definitions (P1+P7), And-you prompts (P2–P5), photo captions
  (P1/P2/P3/P5/P7/P8), reader-letter label + disclosure, answers head,
  all 150 answer notes, ABSTRACT.txt.
- Portuguese unchanged: articles, headlines, section/box heads, band
  subtitles, bylines, stems/options, matching definitions, keys
  (149/150; Q150 note key FR), fact boxes, error clinic, example
  letter, quotes + glosses, next-week preview, model text, 14 TO-FILL.
- Map: 193 entries / 430 replacements (scratch map.json via gen_map.py,
  two-phase apply_map.py, whole-quoted-string scoped). Fixes after
  build: fix1 shortened P8 instruction label (Associez le mot à sa
  définition -> Associer, occlusion TEXTX ×2 cleared); fix2 reverted 2
  fact-box strings caught by note-string collisions (P2 discount, P5
  ENEM dates) to Portuguese, same scope as pt-en.

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-pt-fr`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-pt-fr`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
```
python <scratch>/gen_map.py && python <scratch>/apply_map.py
python <scratch>/fix1.py && python <scratch>/fix2.py
python run.py                    # TOTAL 150, zero warnings
python <scratch>/export_text.py  # 2027-w01-pt-fr.text.md from SVG
sh <scratch>/render_driver.sh    # lock-gated: render.py + webpdf.py + flate_to_jpeg q80 x2
python tools/freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python tools/occlusion_audit.py <edition>/svg --core <core-pt>/svg
python tools/boxtitle_check.py <edition>; python tools/spill_sweep.py <edition>
```
Render lock claimed atomically (owner.txt verified own, MemAvailable
>=500MB) 2026-12-28T16:25:30Z (avail 2229MB) and again 16:31:04Z
(avail 1363MB) after fix2; released by owner both times. One stale lock
(owner epoch >30 min old, pid dead) was cleared per the stale rule
before the first claim; no other lock was touched.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; P4-main ends
  y=1099/1105, P8-keys y=2343/2560, P8 min answer font 10.12 pt
  (PyMuPDF).
- freeze baseline 8/8 byte-identical; freeze diff: added CJK = 1
  (U+3000 fullwidth space in P1 badge separator, SOP §1.1 — adjudicated,
  no Han ideographs added), added Latin strings 407.
- p8 compare: CLEAN, 150/150, missing=[] extra=0 keydiff=[].
- occlusion_audit: 0 flags (selftest 6/6 planted), NEW vs core 0.
  boxtitle_check: 20 titles, 0 DEFECT. spill_sweep: 31 boxes, 0 SPILL
  (66 OBSERVE).
- pdftotext print = web = 51,615 B, byte-identical (cmp). TO-FILL in
  print text: 14. pdffonts: all embedded/subset/unicode yes.
- text `2027-w01-pt-fr.text.md` 50,640 B · `1b5c7ac995bd8093a2fb30bca88ae2c5a42ed9496d5a3e0215625705e9651849`
- print `A-Lucerna-VOL11.pdf` 688,539 B · `bff2f0f0aa2ac87b2fc1d651ce1bee528f9015a0bf5af1c9f303c261f8e52e76`
- web `2027-w01-pt-fr.web.pdf` 358,606 B · `4378e0c114fc779bb0fe58a94c404217d17f4f72c3036659ead35b309f366dc2`
- ABSTRACT.txt 440 B French single line, no ASCII double quotes ·
  `70e768c999ed0193e9995cb1d1fc840a2becf1578080da23854ef66b6a45df73`

## TO-FILL (14, verbatim from core; fill at close)
P1: window closing date 1 vs 6 Feb; Benfica×Sporting derby 29 Dec;
São Silvestre champions 31 Dec; Mega da Virada numbers 1 Jan.
P3: Cantar os Reis de Ovar times 3/5/6 Jan.
P4: League Cup semi results 5/6 Jan; first official signings;
Copinha group qualifiers; 29/31 Dec + 2/3 Jan results;
Intercontinental final + December Liga Portugal; P4 note summary.
P5: Glass House cities + Big Day names 8 Jan.
P6: inauguration ceremony time 5 Jan; Mega numbers/winners/prize.
