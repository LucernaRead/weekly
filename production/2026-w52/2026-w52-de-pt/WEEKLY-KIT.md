# WEEKLY-KIT — 2026-w52-de-pt

Die Lucerna VOL.9, week Mon 2026-12-21 – Sun 2026-12-27, press
Mon 2026-12-14. German target × Portuguese reader (European
Portuguese). Fan-out from FINAL core-de (independent proofread
round 4, zero findings); takeover build finished 2026-12-15 after
the first builder was lost to a restart drain. Builder
self-proofread only (proofread-round1.md) — NOT FINAL; an
independent proofread round is still required before insert.

## 1. Core (frozen, re-hashed by this builder, matches core KIT §7)

- text `2026-w52-de.text.md` 44,627 B
  `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3`
- print `Die-Lucerna-VOL9-de.pdf` 602,160 B
  `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a`
- web `Die-Lucerna-VOL9-de-web.pdf` 312,986 B
  `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974`
- ABSTRACT 295 B
  `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71`

German layer frozen byte-for-byte in substance: articles,
prompts/options, answer keys AND notes, captions, heads, chart
labels, P7 lessons, teaser, MUSTER, `— SEITE n —` separators,
10 TO-FILL markers 1:1. Only the explanation/furniture layer is
Portuguese.

## 2. Portuguese layer conventions

European Portuguese throughout (chávena, comboio, equipa,
aprendentes; UND SIE? boxes address the reader as "tu").
Footer `Die Lucerna　SEMANÁRIO ALEMÃO VOL.9　TEXTOS EM ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS`
+ `Página {n} de 8`; gloss prefix `Nota — `; top strip
`WÖCHENTLICH AUF DEUTSCH　UM NÚMERO POR SEMANA`; subtitle
`SEMANÁRIO ALEMÃO　VOL.9　A ALEMANHA CANTA`; tagline
`TEXTOS EM ALEMÃO　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES PORTUGUESES`.
Type labels Texto com lacunas / Escolha múltipla / Verdadeiro ou
falso / Construção de frases / Reescrita / Ligar as palavras /
Diálogo / Redação; instructions Completa / Calcula / Decide /
Ordena / Reescreve / Ligar as palavras.
Scoped glosses: Euro clinic (no -s plural after a number; die
Euros in everyday speech), Pfand = cup deposit returned on
hand-back, not part of the price; Sternsinger 20/27 = 2027,
stars = Star of Bethlehem; Adventskranz three violet + one rose
candle (verified on P1 card); Grundform = forma base;
geheim = secret ballot (não se sabe quem votou em quê);
P7 shorten lines keep their qualifiers (2026 + cerca de 4,60;
saldo anual até 3.539 euros, pedir até 31 de dezembro).

## 3. Build / reproduce

Sources in this dir: content12/34/56/7/8.py, bslib4.py,
svglib.py, run.py, dump_reg.py, render.py, render_serial.py,
verify.py, assets/ (5 photos + CREDITS.md + lucerna-moth.svg).
Translation was done by the first builder via a 90-rule literal
map (scratch map.json + apply_map.py); four scoped fixes by the
takeover builder are listed in proofread-round1.md.
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Build/verify/render ran in the scratch copy
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-pt/build/`
under the render lock; final svg/cards/PDFs/text.md/reg.json
copied back here. Render lock claimed 2026-12-15T12:00:28Z,
MemAvailable 880 MB at claim (≥500 MB gate), owner marker
`w52-fanout-de-pt-takeover`, only own lock released. An earlier
claim (09:22Z, avail 833 MB) was killed mid-render by a restart
drain after the P1 card; its stale own lock was released by hand
and the render redone in full.

## 4. Gates (all green, re-run after the last source fix)

- run.py rc=0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
  Flow ends: P1-headline 1841 (nominal 1828, rule 1844,
  inherited from core), P1-quiz 2486, P2-ex 2508, P3-ex 2141,
  P4-ex 2347, P5-ex 2132, P6-main 1030, P6-ex 2352,
  P7 col3 1513.5, P8-battery 1227, P8-keys 2327/2560.
- dump_reg.py rc=0: REG 150, text export 1,759 lines.
- verify.py rc=0: TOTAL 150, numbering continuous, SVGs
  byte-identical on re-run, SOP 1.1 style audit True, verbatim
  OK, no CJK, headline 25/56, footer + `Página N de 8` 8/8,
  top band no overlap, MUSTER 100 words, P8 min font 13.0 units
  = 9.75pt floor True.
- Registry vs core: 150/150; non-type field diffs = []
  (page/level/key/note identical; only type labels translated).
- freeze baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze diff core→edition rc=0: added CJK
  = 5 chars, all U+3000 fullwidth separators; added Latin
  strings 257 (all explanation/furniture).
- P8 note-set compare: CLEAN, 150/150 noted both sides,
  missing=[], extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK (6 planted classes), 0 flags.
- boxtitle_check: 28 titles, 235 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep: 32 boxes, 0 SPILL,
  86 OBSERVE (adjudicated non-spill).
- TO-FILL in text export: exactly 10, markers 1–10 once each.
- Weekdays verified with `TZ='Europe/Berlin' date -d`:
  2026-12-21 Mon, 12-23 Wed, 12-24 Thu, 12-27 Sun,
  12-29 Tue, 12-31 Thu, 2027-01-01 Fri — as printed.
- Full text export read page by page (P1–P8, all exercises and
  answers); Portuguese layer clean, no residual German
  explanation layer.
- 8 cards viewed in full: no overflow/overlap, footers correct,
  P1 Adventskranz four flames, three violet + one rose, caption
  matches; images/credits as core.

## 5. PDFs

Both 8 pages, 1462.5 × 2025 pts. pdftotext print vs web:
45,738 B each, byte-identical (cmp clean), 10 TO-FILL markers
in each — web text layer present. Web fonts: Newsreader
Regular/Bold/Italic + UnifrakturMaguntia + Noto CJK subsets
(fullwidth separators only); reader layer is Latin.
Image compression flate_to_jpeg quality 80 for both PDFs
(q85 not needed, recorded per brief): render mean-abs-diff
fat-vs-q80 at 100 dpi — print worst page 0.000049, mean
0.000013; web worst page 0.000293, mean 0.000118. Gate
≤0.0005 met at q80 on every page.

## 6. This edition — final four SHA-256

- `2026-w52-de-pt.text.md` 44,684 B
  `4d9cee013392592dc023ff211a8b04d0bf07dc7b2c61f089da86e48bbe833942`
- `Die-Lucerna-VOL9-de-pt.pdf` (print) 609,830 B
  `bafb83fb78b075c27a68605dfc74a33fe7d1256e05ef9e699c1cd92dddf1591d`
- `Die-Lucerna-VOL9-de-pt.web.pdf` (web) 320,659 B
  `a0192f8919ae67727aa9497236dfcdffa03fbe7d540a7d6d428accbbbcd483ab`
- `ABSTRACT.txt` 448 B (Portuguese, one line, no ASCII quotes)
  `eba06f5e44ff3603b8275217375c3677f3274fb819e13d852856ecd3df8b4843`

## 7. TO-FILL (10, literal markers, 1:1 core KIT §5)

1. P6 Bundesrat decision — due 18 Dec
2. P4 Handball-EM final — due 20 Dec
3. P4 Bundesliga MD14 results/table — due 20 Dec
4. P4 Darts German results — due 19./23. Dec
5. P4 Sportler des Jahres — due 20 Dec
6. P1 Deutschland singt / Union attendance — due 23 Dec
7. P2 Heiligabend weather — due 24 Dec
8. P3 Jumanji / Dunesday box office — due 28 Dec
9. P5 Christmas chart #1 — due 28 Dec
10. P7 reader letters — due before VOL.10

## 8. Status

Builder self-proofread round 1 done (proofread-round1.md);
explicitly not FINAL. No insert, no commit, no push,
index.json untouched, weekly-direct untouched. Awaiting
independent proofread.
