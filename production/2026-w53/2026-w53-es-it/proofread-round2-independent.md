NOT FINAL

# Proofread round 2 (independent) — 2026-w53-es-it

Scope: full independent round. SOP + proofreader brief + WEEKLY-KIT +
builder round1 read; exported text (1,991 lines) read in full page by
page; all 150 exercises checked stem-by-stem against the articles,
charts and answer notes; all 8 cards inspected visually (incl. P2 gloss
box and P5 "TRES PROPÓSITOS　Propositi" box title); mechanical gates
re-run by me in scratch
(/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-es-it-ind/).
No source changed, no git, no publish.

## Findings (2)

1. P8 answer note 88 — Italian preposition error.
   Printed: "88. B — Prezzo all'origine: detto di un agricoltore, non
   media ufficiale" (text.md line 1907; source content56.py:222).
   The Spanish text (P6) says the 1,50 €/kg price is what a farmer
   said he sells at ("un agricultor decía vender en Madrid a 1,50
   euros el kilo"; chart footnote "*Precio dicho por un agricultor").
   Italian for "said by a farmer" is "detto da un agricoltore";
   "detto di" means "said of/about" and is wrong here.
   Fix: "detto di un agricoltore" -> "detto da un agricoltore",
   rebuild + re-render whole issue, then a fresh full proofread round.

2. P8 answer note 148 — note does not match the stem (core-origin;
   coordinator to adjudicate freeze vs correctness).
   Stem: "— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)",
   key A (Puerta) is correct. Printed note: "148. A — ¿dónde está la
   plaza? = dov'è la piazza?" The note glosses "la plaza", a word
   that is neither the answer (Puerta) nor in the stem; a learner
   checking the note is told about "plaza/piazza" instead of
   "Puerta del Sol". Evidence this came frozen from the core: core-es
   text.md line 2465 has the same note ("148. A — ¿dónde está la
   plaza?" + Chinese gloss), so the builder translated it faithfully.
   Suggested fix if correctness wins over the freeze: "¿dónde está la
   Puerta del Sol? = dov'è la Puerta del Sol (la piazza)?" or
   "Puerta del Sol = la piazza del Sole a Madrid". If the coordinator
   rules the core note stands as a semantic paraphrase (the Puerta
   del Sol is a plaza), record that ruling; finding 1 still blocks
   FINAL on its own.

## Four SHA — all match the dispatch exactly

- text 2026-w53-es-it.text.md 51,891 B
  sha256 9d66e7a40a0c1767f44c9892a0eca173fda4e210ed44cff72c28b137d3456204
- print La-Lucerna-VOL10-es-it.pdf 544,595 B
  sha256 cd7f2f3922771e482480ce05618bf481357552e30dd978ca4af98e93ce0f516d
- web La-Lucerna-VOL10-es-it-web.pdf 296,839 B
  sha256 48eca7f851c40ea6ab3327546dbe6e137d7d2ec8d87c87bed70462f942e1da24
- ABSTRACT.txt 314 B
  sha256 60377f5aa411c853f0ac02ceecb9fba14344276befdbdf834ac265f3049e87e4

## Mechanical gates (self-run)

- freeze.py diff core-es vs edition: added CJK characters 8, all
  U+3000 (1 per page, furniture separator); added Latin strings 456
  (Italian explanation layer + re-wrapped Spanish fragments). Removed
  non-CJK strings adjudicated line by line: re-wrap fragments, core
  masthead subtitle replaced by the pairing badge, footer furniture,
  Chinese-explanation fragments — no article/exercise Spanish removed.
  Visible text has 0 Han/kana/hangul (style_check CJK visible 0);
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
- pdftotext print vs web: byte-identical plain (52,941 B each) and
  -layout (117,560 B each). Both PDFs 8 pages, 1462.5x2025 pt.
- pdffonts: print Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC subsets (U+3000/full-width parens only), all embedded/subset/
  unicode; web Lucerna* renamed subsets, same coverage.

## Content checks (no further findings)

- Explanation layer fully Italian, no residue: masthead badge
  "TESTI IN SPAGNOLO　SPIEGAZIONI IN ITALIANO — L'EDIZIONE PER I
  LETTORI ITALIANI", footer, "Pagina n di 8", gloss prefix "Nota — "
  all match tables.py furniture it/es (vol 10) exactly; section/box
  subtitles, exercise instructions and type names, ¿Y TÚ? bridges,
  PARA SEGUIR bridges (P3/P5), P7 sentence translations, error-clinic
  notes, reader-letter disclosure and all 150 answer notes are native
  Italian (accents giovedì/lunedì/perché/già/è correct throughout),
  apart from finding 1. Spanish retained only as core text, quoted
  terms, and core-frozen furniture (DÉCIMA EDICIÓN, Nivel de lectura,
  NIVEL badges, (Página n) refs).
- Glossed words all occur in their page's body (P1 campanada/cuartos/
  preuvas/brindar; P2 inocentada/monigote/uva/pepita/atasco; P3 Año
  Santo/Puerta Santa/peregrino/credencial/sello; P4 oleada/dorsal/
  acreditar/derbi/jornada; P5 inocentada/propósito/rebajas/cuesta de
  enero/tique; P6 salario mínimo/pensión/cotizar/jubilación/
  convalidar).
- 150 answers verified against stems/articles/charts: keys all
  correct, numbering continuous 1–150, levels/pages as KIT
  (10/18/18/18/18/18/12/38). Arithmetic re-checked: 1.286−1.221=65,
  65/1.221=5,3%; 1.286×14=18.004; 1,29/0,045=28,67 €/kg;
  40.000+2.000=42.000; MEI 0,17+0,83=1,0. P8 model text 83 words.
  Translation items 137–140 correct both directions.
- Dates/weekdays verified with date -d Europe/Madrid: 28 Mon,
  30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 7 Thu,
  14 Thu Jan 2027; 25 Jul 2027 Sun — all as printed (incl. Liga
  Mon 4 Jan close, inscription Wed 23 Dec).
- TO-FILL: 11 printed spots, verbatim from core (P1 audience; P3
  Puerta Santa report + box office; P4 six San Silvestre/Liga spots;
  P6 CPI flash x2), no result pre-written anywhere; answer notes and
  previews do not anticipate them.
- Sentences of the week: 8/8 verbatim, each occurs twice in the
  exported text (body + P7), page refs correct; Italian renderings
  accurate (abbreviated, no added facts).
- Reader letters: editor example disclosed in Spanish (core) and
  Italian, promise carried to VOL.11; VOL.11 preview matches the
  P2/P5 calendar (cabalgata Tue 5, Reyes/Niño Wed 6, rebajas Thu 7).
- ABSTRACT.txt: Italian single line, no ASCII double quotes, names
  the issue's real topics, 150 esercizi A2–B2, answers in Italian.
- No internal semantics on the page (no week/language codes, SOP or
  process language; the text.md H1 slug is the export convention,
  same as core).
- Cards P1–P8 visually clean: no overflow, overlap, footer intrusion
  or caption/image mismatch; P2 gloss box and LAS UVAS box inside
  their frames; P5 "TRES PROPÓSITOS　Propositi" title clear of the
  box edge; P1 Paret 1773 / P3 Holy Door CC0 / P5 editorial drawing /
  P7 manuscript / P8 swan quill captions match images with sources;
  P8 answers end well above the footer rule.

Verdict: NOT FINAL — 1 definite Italian error (note 88) + 1
core-origin note/stem mismatch (note 148) for adjudication. After
the fix and re-render, a fresh full independent round is required
(SOP §8.4).
