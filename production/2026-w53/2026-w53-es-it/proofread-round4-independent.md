FINAL

# Proofread round 4 (independent) — 2026-w53-es-it

Scope: fresh full independent round after fix round 3. SOP
(/home/hatch/workspace/weekly-direct/SOP.md), proofreader brief,
WEEKLY-KIT.md, round2 independent report, fix-round3.md and
proofread-round3-self.md read in full (the latter two as leads only).
Exported text (1,992 lines) read in full page by page; all 150
exercises checked stem-by-stem against the articles, charts and
answer notes; all 8 cards inspected visually one by one; mechanical
gates re-run by me in scratch
(/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-es-it-ind/,
gates-r4.log, freeze-diff-r4.json, occlusion-r4.json, print/web
pdftotext extracts). No source changed, no git, no publish.

## Round2 findings — both verified fixed in place

1. Note 88 (text.md line 1907): "88. B — Prezzo all'origine: detto
   da un agricoltore, non media ufficiale" — Italian preposition now
   correct, matching P6 "un agricultor decía vender en Madrid a 1,50
   euros el kilo" and the chart footnote "*Precio dicho por un
   agricultor". Old "detto di un agricoltore" occurs 0 times.
   Read in place on card P8.
2. Note 148 (text.md lines 1982–1983): "148. A — ¿dónde está la
   Puerta del Sol? = dov'è la Puerta del Sol (la piazza)?" — now
   matches the stem "—¿Dónde está la ___ del Sol? (A. Puerta ·
   B. Liga)" and key A. Old "¿dónde está la plaza?" occurs 0 times.
   Note wraps to two lines on card P8, clear of the footer rule.

## Four SHA — all match the dispatch exactly

- text 2026-w53-es-it.text.md 51,920 B
  sha256 b35287df147fdfb3b5913a0eb7a10a75948da8c0865968daee871745717fcafd
- print La-Lucerna-VOL10-es-it.pdf 544,612 B
  sha256 7c27e4360b19fc890aa60264cebbe3a00931870a12f6989664f247ce91a1e34c
- web La-Lucerna-VOL10-es-it-web.pdf 296,868 B
  sha256 6a968303dd61445ef065c380c3051c4281a0e04ae6a1c9b7634cc409564f9352
- ABSTRACT.txt 314 B
  sha256 60377f5aa411c853f0ac02ceecb9fba14344276befdbdf834ac265f3049e87e4

## Mechanical gates (self-run)

- freeze.py diff core-es vs edition: added CJK characters 8, all
  U+3000 (1 per page, furniture separator); added Latin strings 457
  (Italian explanation layer + re-wrapped Spanish fragments).
  Removed strings adjudicated: re-wrap fragments, core masthead
  subtitle replaced by the pairing badge, footer furniture,
  Chinese-explanation fragments — no article/exercise Spanish
  removed; Spanish core frozen. Visible text has 0 Han/kana/hangul;
  the only full-width characters in text.md are the core-frozen
  （ejemplo, escrito por la redacción） parentheses on P7.
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN,
  missing=[], extra_count=0, uncertain=[], keydiff=[137, 138]
  (Italian translation model answers, as expected).
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0.
- boxtitle_check: 48 titles, 303 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep: 38 boxes, 152 candidates, 0 SPILL, 152 OBSERVE
  (adjacent-column/head texts, as in core).
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima P1/P3/P5/P7 11.62pt, P2/P4/P6 12.75pt,
  P8 10.12pt.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: byte-identical plain (52,969 B each) and
  -layout (118,149 B each). Both PDFs 8 pages, 1462.5x2025 pt.
- pdffonts: print Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC subsets (U+3000/full-width parens only), all embedded/
  subset/unicode; web Lucerna* renamed subsets, same coverage.

## Content checks (zero findings)

- Explanation layer fully Italian, no residue: masthead badge
  "TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I
  LETTORI ITALIANI", footer, "Pagina n di 8" (x8), gloss prefix
  "Nota — " all match tables.py furniture it/es (vol 10, verified
  by running it) exactly; section/box subtitles, exercise
  instructions and type names, ¿Y TÚ? bridges, PARA SEGUIR bridges
  (P3/P5), P7 sentence translations, error-clinic notes,
  reader-letter disclosure and all 150 answer notes are native
  Italian (accents giovedì/lunedì/perché/già/è correct throughout).
  Spanish retained only as core text, quoted terms, and core-frozen
  furniture (DÉCIMA EDICIÓN, Nivel de lectura, NIVEL badges,
  (Página n) refs).
- Glossed words all occur in their page's body (P1 campanada/
  cuartos/preuvas/brindar; P2 inocentada/monigote/uva/pepita/
  atasco; P3 Año Santo/Puerta Santa/peregrino/credencial/sello;
  P4 oleada/dorsal/acreditar/derbi/jornada; P5 inocentada/
  propósito/rebajas/cuesta de enero/tique; P6 salario mínimo/
  pensión/cotizar/jubilación/convalidar).
- 150 answers verified against stems/articles/charts: keys all
  correct, answer numbering continuous 1–150 (machine-checked),
  levels/pages as KIT (10/18/18/18/18/18/12/38). Arithmetic
  re-checked: 1.286−1.221=65, 65/1.221=5,3%; 1.286×14=18.004;
  1,29/0,045=28,67 €/kg; 40.000+2.000=42.000; MEI 0,17+0,83=1,0.
  P8 model text 83 words (machine-counted). Translation items
  137–140 correct both directions.
- Dates/weekdays verified with date -d Europe/Madrid: 20 Sun,
  23 Wed, 28 Mon, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun,
  4 Mon, 5 Tue, 6 Wed, 7 Thu, 14 Thu Jan 2027; 25 Jul 2027 Sun —
  all as printed (incl. Liga Mon 4 Jan close, inscription
  Wed 23 Dec, Aledo prices at Sun 20 Dec).
- TO-FILL: 11 printed spots, bracket contents byte-equal (after
  whitespace normalisation) to the 11 in core-es, in the same
  order (P1 audience; P3 Puerta Santa report + box office; P4 six
  San Silvestre/Liga spots; P6 CPI flash x2); no result
  pre-written anywhere; answer notes and previews do not
  anticipate them.
- Sentences of the week: 8/8 verbatim, each occurs exactly twice
  in the exported text (body + P7, machine-counted), page refs
  correct; Italian renderings accurate (abbreviated, no added
  facts).
- Reader letters: editor example disclosed in Spanish (core) and
  Italian, promise carried to VOL.11; VOL.11 preview matches the
  P2/P5 calendar (cabalgata Tue 5, Reyes/Niño Wed 6, rebajas
  Thu 7).
- ABSTRACT.txt: Italian single line, no ASCII double quotes, names
  the issue's real topics (dodici acini, Porta Santa, San
  Silvestre Vallecana, derby della Liga, numeri del 1° gennaio),
  150 esercizi A2–B2, answers explained in Italian.
- No internal semantics on the page (no week/language codes, SOP
  or process language; the text.md H1 slug is the export
  convention, same as core).
- Cards P1–P8 visually clean, each inspected: no overflow,
  overlap, footer intrusion or caption/image mismatch; P2 gloss
  box and LAS UVAS box inside their frames; P5 "TRES PROPÓSITOS
  Propositi" title clear of the box edge; P1 Paret 1773 / P3 Holy
  Door CC0 August Dominus / P5 editorial microphone drawing /
  P7 medieval manuscript / P8 swan quill captions match images
  with sources; P8 notes 88 and 148 read correctly in place and
  the answer block ends well above the footer rule.

Verdict: FINAL — one full independent round, zero findings.
