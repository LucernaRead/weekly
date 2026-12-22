FINAL

# Proofread round 2 (independent) — 2026-w53-ru-pt

Independent full round, sceptical pass on the rendered artefacts
(print/web PDF text + geometry, 8 cards, zoom crops in scratch
`scratch-proof-ru-pt-ind/qc/`, no f-prefixed names). Zero problems
found. No edition file was modified; nothing published.

## Four SHA re-computed — verbatim match with KIT

- `2026-w53-ru-pt.text.md` 69,750 B
  `9065d9b015eb6d60a8eeb7106502501413acfad4a2345895522f2bedd9706602`
- `Lucerna-VOL10-ru-pt.pdf` (print) 575,882 B
  `c932411d8e093287c3fe3fa55eb303941dd817cd9541ba304ca70dac7551781c`
- `Lucerna-VOL10-ru-pt.web.pdf` (web) 601,592 B
  `a0d83dce82962fbcce4ae148c9fa5d1c9d46a8487781802d9e08e92c6e662634`
- `ABSTRACT.txt` 609 B, one line, no ASCII double quotes
  `01f6fdf4ba8ac8dfb36e416335af42e755756259d2ede59162943f83a1b92496`
- Core four SHA also re-verified against core KIT (text 74,218 B
  9247978c…, print 524,991 B 27be76c6…, web 566,176 B 39fe1c4f…,
  ABSTRACT 658 B 49f7d5dd…).

## Russian freeze — zero drift

- Source diff core→edition read in full (content12/34/56/7/8,
  bslib4, svglib, render, ru_textmd; run.py/dump_reg.py/check_core.py
  identical): every changed line is explanation-layer or furniture
  (bridges/glosses/notes/captions/bylines/bilingual heads/badge/
  footer/type labels/instructions). No article, headline, stem,
  option, matching left/right, key, model text or TO-FILL line
  changed. Source line «По российским СМИ, декабрь 2026 г.» verbatim
  in source and print PDF.
- freeze.py baseline (scratch out): 8/8 SVGs byte-identical on
  re-run, shipped SVGs unchanged. freeze.py diff core→edition rc 0:
  added CJK only U+3000 ×47 (furniture separators), added Latin
  457 strings = Portuguese layer.
- check_core.py: golden 8 ×2, BAD 0, gloss fails 0, orphans [];
  one same-baseline measurement note p1 'полночь' vs '»', as core,
  card clean.

## Cyrillic seams — both directions, rendered PDFs decisive

- Pattern scan of pdftotext (print and web) + text.md:
  space-before-punctuation 0, glued Latin↔Cyrillic 0,
  period-swallowed 0, comma-glued 0, parenthesis-inside-space 0,
  double-space 0. Digit-glued hits are only badges A2/B1/B2, CC0,
  A2→B1/B2. Two frozen core `___ .` fill-blank stems, identical
  in core.
- Geometry scan (PyMuPDF chars, baseline-grouped), print and web
  identical: 49 Cyrillic↔Latin space seams, width/size
  min 0.240 / median 0.243 / max 0.348, 0 collapsed; 0 direct
  Cyrillic↔Latin adjacencies without a space. P8 word spaces
  min 0.230 / median 0.243, 0 below 0.08 — the visually tight P8
  stems are byte-identical in the FINAL core and the spaces are
  geometrically present (zoom crop qc-p8-top-left vs qc-p8-core).
- Zoom crops viewed: P1 top strip, P2 word box (обещание
  definition inside its box, Memorize line clear of rules),
  P7 clinic, P8 stems and answers (incl. answer 80 region —
  spaces present). P8 note coverage full (below).

## Portuguese explanation layer

- Full read of text.md (920 lines) against the frozen Russian:
  explanation layer entirely European Portuguese (comboio,
  desporto, equipas, guarda-redes/baliza, aluguer, secção, facto,
  planeado, quilómetros, Moscovo; formal imperative
  Leia/Complete/Escolha/Forme/Ligue/Olhe/Responda/Transforme/
  Reformule/Escreva; Brazilianism scan 0). `Memorize:` is the
  Portuguese formal imperative of memorizar, not English residue.
  `Пояснение` 0 in text.md and pdftotext; gloss prefix `Nota — `
  ×8 in print. Remaining Russian is target text, bilingual heads,
  headwords, and the text.md answers-appendix marker
  `— СТРАНИЦА 8 —` (same convention in published ru-en/ru-it and
  W52 ru-pt; print P8 reads `— PÁGINA {n} —`).
- Qualifiers preserved, grep-verified: `cerca de 5,2 milhões`
  (Q65), `a partir dos seis anos` (Q30), `até 27 de junho`,
  `até 10 de janeiro` (Q33/Q146), `mais tarde do que o habitual`
  (P2 caption), `um dia de descanso transferido`,
  `ainda não é um facto` (запланировано gloss),
  `Valores federais definidos por lei; as pensões não mudam em
  janeiro`, `Sem cartas verdadeiras: exemplos da redação.
  Promessa: VOL.11.`, ABSTRACT `mais de cinco milhões`.
- Furniture matches precedents: footer `SEMANÁRIO RUSSO VOL.10
  TEXTO EM RUSSO EXPLICAÇÕES EM PORTUGUÊS` + `Página {n} de 8`
  (W52 ru-pt VOL.9→10; de-pt same frame), ABSTRACT frame as de-pt.

## Answers — three-way 150/150

- Registry (dump_reg.py both dirs): 150 each, sequence 1–150,
  page/level/key identical 150/150 except #150 key label
  translated (open task). By page 10/18/18/18/18/18/12/38;
  A2 41 / B1 84 / B2 25; types Completar 54 / Escolha 55 /
  Associação 20 / Frases 12 / Transformar 4 / Reformular 4 /
  Redação 1; notes non-empty 150/150. Keys re-checked against
  stems/text/chart (incl. 28 935 − 27 093 = 1 842 = 6,8 %).
- p8.py compare vs core: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] — P8 note-set equal to
  core, full coverage.
- text.md answers appendix: 150 lines under `## Respostas`.

## Mechanical gates (self-run)

- occlusion_audit.py svg: selftest OK (6 planted classes fired),
  0 flags.
- boxtitle_check.py: 77 titles, 856 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- spill_sweep.py: 37 boxes, 188 candidates, 0 SPILL.
- pdf_edge_scan.py (print PDF): 8 pages, 0 TOUCH, 0 NEAR
  (min ink distance ≥53.6 pt every edge).
- style_check.py: 8 pages, paper #fbfaf6 present, P8 min font
  9.75 pt, badges 135 (A2 38 / B1 75 / B2 22), badge mismatches
  none, CJK visible chars 0. Fills outside the §1.1 palette are
  the identical 12 values in the FINAL core (chart/illustration
  colours), not an edition deviation.
- pdftotext print vs web byte-identical, 64,856 B each; both
  PDFs 8 pages, 1462.5×2025 pts; pdffonts 53 (print) / 58 (web)
  subsets, all embedded.

## TO-FILL, text.md hygiene, excerpt, dates, cards

- TO-FILL ×10 in text.md and pdftotext; extracted markers
  byte-identical to core and in the same order; none pre-filled.
- text.md internal-semantics grep 0: word-boundary serif/sans,
  colour codes, font names (Newsreader/Noto/Unifraktur/CJK),
  `saved,`, `exercises so far`, `TOTAL exercises`, `MODEL words`,
  wrap literal, SOP/proofread/lint/scratch/occlusion/freeze.
  Adjacent duplicate lines 0.
- Excerpt for insert identical in published donor ru-en and ru-it
  frontmatter, verbatim: "В четверг, 31 декабря, Новый год придёт
  одиннадцать раз. Сначала полночь наступит на Камчатке. Последним
  Новый год встретит Калининград."; exercises: 150 in both donors.
- Weekdays `date -d` Europe/Moscow: 28 Dec Mon, 29 Tue, 30 Wed,
  31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 7 Thu, 9 Sat, 10 Sun,
  11 Mon, 14 Thu — all as printed.
- 8 cards viewed in full: no overflow, overlap, footer intrusion
  or image/credit mismatch (P1 Red Square snow CC0, P2 rink
  pavilion CC0, P7/P8 Bilibin Morozko public domain; captions in
  Portuguese match the images).

Verdict: FINAL — whole independent round, zero problems.
