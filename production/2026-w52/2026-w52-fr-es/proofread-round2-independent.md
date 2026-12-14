FINAL — W52 fr-es VOL.9 independent proofread round 2 (zero issues)

Independent proofreader, fresh skeptical pass per SOP + brief-proofreader.md.
Object: /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-es/
Core: /home/hatch/workspace/weekly-git/production/2026-w52/core-fr/ (FINAL round 3).
No files changed except this report; no insert/commit/push. run.py re-run only
in a scratch copy (hidden_files/w52/scratch-proof-fr-es-r2/), never in the
edition directory.

## Four SHA recomputed (start and end, all match dispatch and KIT)
Edition: text ee0191c73297cc78537f29f62684ed98a165b7e365a1ba88f1ef7dabba18f291
48,328 B; print b49587516a67900ec129baf0006ab028f6a0b21bbfceac7004970bbb9d495c1d
833,979 B; web 5034382865bef4f646e3e090b2ad9a0630a0a934d048042b6dfe6f8fbbcb2c0f
411,672 B; ABSTRACT 2fec19ce655a414e8e161a7d648585eff635340a894c049d7b56a602db24eb57
331 B.
Core: text 5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760
48,082 B; print c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7
830,538 B; web d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099
393,579 B; ABSTRACT f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a
338 B. All eight match.

## French core frozen byte-for-byte
- content12/34/56/7/8.py, bslib4.py, dump_reg.py, run.py: cmp-identical to core.
  Only expl.py differs in content, plus svglib.py _D5_READER cjk→latin and
  render.py print-PDF name (diff verified line by line).
- Scratch rebuild of the edition: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO
  WIDE / warnings; regenerated 8 SVGs byte-identical to shipped svg/.
- freeze.py diff core→edition: added CJK = 17 chars total, all U+3000
  fullwidth furniture separators, no CJK glyphs; removed strings are the
  French explanation layer only, added strings the Spanish layer.
- Registry core vs edition (dump_reg.py in scratch copies): 150 each;
  differing fields only note ×145 and #150 key (translated writing label).
  All 149 other answer keys, levels, pages, types identical to core.
  Distribution 10/15/18/18/17/18/12/42 by page; A2 51 / B1 76 / B2 23.

## Explanation layer fully Spanish, native
All 309 expl.py keys read side-by-side against the French core values, and the
full visible text (2026-w52-fr-es.text.md, 2,020 lines) read page by page.
Spanish is native throughout: furniture/badge/footer pairing
(TEXTO EN FRANCÉS / EXPLICACIONES EN ESPAÑOL, Página N de 8, Nota —),
glosses, bridges, instructions (Completa/Reescribe/Relaciona/Corrige), date
lines, grammar points, courrier comment/disclosure, P8 section labels and
all 145 answer notes. Identical-to-core values are only legitimate: note_wrap
(half), MICRO-DRILLS ×2 (kept as in core/W51), frozen French reformulation
stems stem_e1–e5 (byte-identical), and language-neutral fragments
(nous/tu/vous → allons/vas/allez, jamais + ne ×2). French headings retained
are paired with Spanish (e.g. À VOUS ! ¡TE TOCA!, LE DÉBAT DEBATE) or are
core section titles; the few Spanish-only headings (EL DEPORTE EN CIFRAS,
NAVIDAD EN TRES FRASES, MERCADOS Y CINE, SALIR ESTA SEMANA, GUÍA DE RUGBY,
CAJA DE HERRAMIENTAS, CLÍNICA DE ERRORES) are correct Spanish. Accents and
¿ ¡ render correctly on all cards; no residual French explanation, no tofu.
Glossed words all occur in the printed text (checked: pont, réveillon,
solstice, colis, soldes, bûche, bredele, chalet, séance, sortie, forfait,
derby, candidate, dauphine, couronne, jury, sondage, échantillon, moyenne,
médiane, étrennes in its matching exercise).

## TO-FILL: 10 markers, verbatim, same slots as core
Counted 10 in text.md, 10 in svg/, 10 in pdftotext print; contexts identical
to core: P2 La Poste [TO-FILL 2026-12-20]; P3 cinema [TO-FILL 2026-12-28];
P4 Coupe [TO-FILL 2026-12-20], PSG [TO-FILL 2026-12-16], handball
[TO-FILL 2026-12-20], snow [TO-FILL 2026-12-21], Top 14 [TO-FILL 2026-12-27];
P6 budget [TO-FILL 2026-12-17], chart note [TO-FILL 2026-12-27];
P8 Q111 [TO-FILL 2026-12-27]. The one translated TO-FILL line (chart_note)
keeps the marker literal.

## P8 note-set and keydiff=[150] adjudication
p8.py compare: CLEAN, core 121 noted / edition 121 noted, missing=[],
extra_count=0, uncertain=[], keydiff=[150]. Sets equal (121/150 both).
keydiff 150 is solely the translated open-writing key label
("Pregunta abierta — puntos en el recuadro; modelo en el recuadro de
enfrente" vs core French) — legitimate reader-language translation of a
writing prompt label, not an answer change. Accepted; no other key differs.

## All 150 answers re-verified against stems/text
Every answer 1–150 checked against its stem, article, chart and options
(incl. matching sets 22–25/49–52/73–76/85–88/140–144, negation rewrites
35–37, comparatives 53–55/89–91 with agreement moins longue / aussi
importante, cloze 109–116 incl. aimé with avoir, reformulations 135–139
against frozen stems, dialogue 145–149, writing model 83 words within the
80–100 brief). Arithmetic: 581−90=491 (Q8 distractor), poll shares
31+18+17+10+7=83 (remainder other candidates, as printed), budget parts
340/132/33 as in article. Numbering continuous 1–150, sommaire page/level
entries and cross-references (pages 2–8, VOL.10 courrier) correct, level
badges match registry. No answer error found.

## Dates/weekdays (date -d, Europe/Paris)
2026-12-21 Monday, 22 Tuesday, 23 Wednesday, 24 Thursday, 25 Friday,
26 Saturday, 27 Sunday; also verified 2026-11-27 Friday, 12-02 Wednesday,
12-11 Friday, 12-12 Saturday, 12-13 Sunday, 12-16 Wednesday, 12-18 Friday,
12-19 Saturday, 12-20 Sunday, 12-31 Thursday, 2027-01-01 Friday, 01-02
Saturday, 01-03 Sunday, 01-04 Monday, 01-06 Wednesday, 2027-04-18 Sunday,
2027-05-02 Sunday. Every weekday printed in French and Spanish matches.

## Geometry / cards / PDFs
- occlusion_audit.py (selftest 6 classes fired): 0 flags.
- boxtitle_check.py: 39 titles, 289 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 33 boxes, 0 SPILL / 108 OBSERVE (adjacent-column observes,
  visually adjudicated clean on cards).
- All 8 cards viewed individually: no overflow, overlap, footer intrusion or
  clipped text; P1 badge line ends close to the right column but fully
  readable (occlusion 0). Images match captions and carry credits as core
  (Colmar Tangopaso public domain; Serre Chevalier public domain;
  Strasbourg rue des Orfèvres Valentin R. CC0; Les Menuires Markfox2 public
  domain). P8 answers legible, clear of footer.
- Print and web PDFs: 8 pages each. pdftotext print vs web byte-identical:
  48,879 B, sha256 44f92f17799585727f6633b11e96d8adeb2962b32955043f561b107fe72719dc
  both. Web q85 compression is pre-licensed (render diff 0.000141 recorded
  in KIT); text layer unaffected, verified above. pdffonts: Newsreader +
  UnifrakturMaguntia embedded, reader layer Latin, no tofu on cards.

## ABSTRACT
Single Spanish line, 331 B, zero ASCII double quotes; native Spanish,
contains this issue's real topics (Navidad en viernes, menos regalos pero
más caros, mercados de Estrasburgo, rugby domingo 27 de diciembre, Miss
France 2027, encuestas presidenciales), 150 ejercicios, A2 a B2,
21–27 diciembre 2026. No template substitution, no invented fact.

## Findings
None. Zero issues in this full independent round.

Verdict: FINAL
