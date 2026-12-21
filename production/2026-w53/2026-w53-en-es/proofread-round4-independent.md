FINAL

# Independent proofread round 4 — 2026-w53-en-es (VOL.10, target=en, reader=es)

Independent full-round proofread after fix round 3, 2026-12-21. Whole
round re-proofread, not only the two fixes. Zero problems found.
No source files changed; no git; no publish.

## Four SHA recomputed (all match dispatch/KIT exactly)

- text `2026-w53-en-es.text.md` 64,897 B
  sha256 b244088989b4004b089e63a0cff8533b6cbeb176c581807d85291127b25f0db6
- print `The-Lucerna-VOL10-en-es.pdf` 814,971 B
  sha256 9d6b25584530ab548b202f44438e8fc7f00e76888e45067dab51bc4416e687eb
- web `The-Lucerna-VOL10-en-es.web.pdf` 365,036 B
  sha256 97ec7cf702c746b939b15ce0c591ab1ff9b7b915f9c553720878cd46920f0468
- `ABSTRACT.txt` 534 B
  sha256 36499f869f640a65cb5d40c6ba76a56ea6007c2427ffd2cf0159087592a7016b

## P1 word-of-the-week box — personally verified on 2x crop

Crop made from `cards/p1-front.png` (1950x2700), box x1380-1950 /
y1600-1950, upscaled 2x, saved in scratch `qc/p1-wordweek-round4.png`
and viewed. The Spanish gloss "segundos finales antes de medianoche:
“Ten, nine, eight... the countdown begins.”" wraps to exactly two
lines (SVG baselines y=1760 and y=1790.1). The tagline "Todas cuentan
atrás. La noche es la misma." is one whole line, baseline y=1830.2,
entirely above the section rule at y=1862 (x=88-1862) with a clearly
visible gap; no rule strikes through any text. The round-2 defect is
fixed. (occlusion_audit 0 flags was not relied on for this judgement.)

## Coordinator rulings applied

- P2 YOUR TURN cross-reference now reads "para VOL.11 (página 2,
  «¿Y tú?»).", matching the ¿Y TÚ? heading on the same page (seen on
  the P2 card and in pdftotext). Whole-edition grep for "And you":
  zero residual.
- P8 "(page 7, “Readers' Corner”)" sits inside the frozen English
  writing prompt and matches the English READERS' CORNER heading on
  P7; kept as ruled.

## Mechanical gates re-run independently (scratch-proof-en-es-ind/)

- freeze.py diff core-en vs edition: added Latin strings 329, all
  Spanish explanation-layer text (read in full from the diff JSON);
  removed strings all English originals of the same layer — no
  article text, stem, headline or key removed. Added CJK characters:
  11, all U+3000 (ideographic space, furniture separator). English
  core frozen.
- p8.py compare vs core: CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (printed keys identical).
  P8 header states the same count in Spanish ("73 con notas breves").
- occlusion_audit.py: selftest OK (all 6 planted classes fired),
  0 flags.
- boxtitle_check.py: 29 titles, 237 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 45 boxes, 202 candidates, 0 SPILL, 202 OBSERVE
  (all adjacent-column observations, none a spill).
- pdftotext print vs web: byte-identical, 51,620 B each,
  sha256 1bedb2e319159821922797184a67879b1190fe2702891afa366bca6da4765c11.
- pdfinfo: both PDFs 8 pages, 1462.5 x 2025 pts. pdffonts: all fonts
  embedded/subset/unicode in both PDFs (Newsreader,
  UnifrakturMaguntia, Noto Serif/Sans CJK SC subsets for U+3000;
  web = Lucerna* renamed subsets).

## Content checks (full round, no sampling)

- Full visible text P1-P8 read (text export 2,605 lines in full + all
  8 cards viewed one by one). English core layer frozen per freeze
  diff above.
- Spanish explanation layer read in full (masthead strip/week
  line/kicker/badge, furniture, glosses, captions, instructions, type
  names, answer notes, Readers' Corner promise/disclosure, CHECK
  YOURSELF, abstract): native Spanish, no residual English
  explanation beyond the KIT-declared kept-English
  furniture/teaching material; accents correct (inglés, página,
  Opción, Diálogo, Paráfrasis, Sídney, Canadá, Edimburgo, Letonia,
  Chequia, Nochevieja; « … » quotes on P2/P4 render correctly).
  Gloss headwords all occur in their articles.
- Address tú throughout: Lee/Completa/Reescribe/Escribe/Cuenta/
  Búscalas/Dila/dilo/envía/Úsala/apréndelas, abstract "para que
  aprendas", ¿Y TÚ? heading. Word-boundary grep for
  usted/ustedes/vosotros/vosotras in text export and PDF text: zero
  hits.
- All 150 answers checked one by one against stems, articles and
  chart: all correct. Numbering 1-150 continuous; by page
  10/17/18/18/18/18/12/39; by level A2 60 / B1 68 / B2 22; by type
  Completar la frase 33, Opción múltiple 45 (key spread A12 B14 C10
  D9), Relacionar las palabras 20, Reescribir 16, Completar la frase
  de oro 8, Texto con huecos 8, Lectura de gráfico 6, Diálogo 5,
  Corregir el error 4, Paráfrasis 4, Redacción 1. Clock arithmetic
  verified (Auckland midnight = 11 a.m. London; Sydney = 1 p.m.;
  Toronto = 5 a.m. Jan 1). P8 model text 94 words.
- Golden sentences: all 8 occur exactly twice in the text export
  (article + P7), attributions match pages (P1, P2, P3, P4, P5, P6,
  P1, P3).
- Dates/weekdays verified with `date -d` (Europe/London): Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed,
  Dec 31 Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue
  — all match print, including Spanish answer notes (jue. 31 de dic.,
  vie. 1 de ene., dom. 3 de ene.).
- TO-FILL: 8 boxes printed as in core (T1/T2 P1, T7 P1, T2 P3, T1 P4,
  T6/T7 P4, T3/T4 P4, T5 P5, T8 P6), none pre-filled; no answer
  depends on a TO-FILL result; press-time line (Monday, December 21,
  2026) kept on P6; Readers' Corner editor's-example disclosure in
  Spanish, no name/city, promise rolled to VOL.11.
- No internal semantics in the printed PDFs (no SOP/proofread/
  occlusion/week-code/edition-slug strings in pdftotext output;
  TO-FILL markers are the intended boxes). Adjacent duplicate words
  in the text export are all headword/key repeats, verified in
  context.
- Abstract: Spanish, single line, no ASCII double quotes, tú form,
  names VOL.10, dates, topics, 150 exercises, A2-B2, page 8 answers.
- Cards p1-p8 viewed: masthead/kicker/pairing badge fit, no overflow,
  overlap or footer intrusion; images match Spanish captions (Sky
  Tower Auckland, English Bay postcard, Edinburgh Castle, Alexandra
  Palace, Sydney summer sky with bridge at edge, Samuel Johnson);
  P8 answers end above the footer rule.

## Verdict

FINAL — one full independent round, zero problems.
