FINAL

# Proofread round 2 (independent) — 2026-w53-pt-it — FINAL, zero findings

Date: 2026-12-21. Independent proofreader, fresh skeptical full round on
the rendered edition (Portuguese target, Italian reader). No source
edited, no git, no publish. Read in full: SOP.md, brief-proofreader.md,
this edition's WEEKLY-KIT.md + proofread-round1.md + SYNC-LOG.md,
core-pt WEEKLY-KIT.md. Scratch:
`hidden_files/w53/scratch-proof-pt-it-ind/` (gate logs, pdftotext
outputs, freeze-diff.json; baseline run in a scratch copy, copy removed
after; QC frames none needed beyond the shipped cards, viewed directly).

## Four SHA (recomputed at start and at close, identical both times)

- text `2026-w53-pt-it.text.md` 52,346 B
  `a38cb7a0d71171ad47b3c7797a8745b1c43a6b70889e351c31659fac4fbe02a4`
- print `A-Lucerna-VOL10.pdf` 880,079 B
  `50e40d07e08295365c3de08d3b44db1da728229fcdec8b5333e1c591be30732e`
- web `2026-w53-pt-it.web.pdf` 381,663 B
  `04c7068174f7479fb64642d25c52c7536cb8253c5c74607cdedf1db80f37674e`
- `ABSTRACT.txt` 473 B
  `331ccb5ad221b192439158cf0019582a0f8815528e7db89592af8022058e29fd`

All four match the dispatch/KIT values. Core-pt four SHA also recomputed
read-only and match the core KIT (text 52,161 B `2a171e79…`, print
880,475 B `e76e4681…`, web 382,043 B `008da2f6…`, ABSTRACT 448 B
`244e9be1…`).

## Hard gates (self-run, shared tools)

- `freeze.py baseline` (scratch copy): **8/8 SVGs byte-identical**,
  shipped SVGs unchanged by the run.
- `freeze.py diff` core vs edition: p1 +29/−26, p2 +32/−32, p3 +37/−36,
  p4 +28/−29, p5 +36/−36, p6 +24/−24, p7 +40/−40, p8 +186/−185 (string
  counts); added CJK = 1 × U+3000 only (P1 masthead furniture). Every
  removed string adjudicated in full: Portuguese furniture, gloss
  definitions, instruction bridges, captions, E-tu prompts, P7 teaching
  bridges, reader-letter label/disclosure, P8 answer notes and
  separators only. No article, headline, stem, option, matching right,
  key, fact box, model text or TO-FILL text removed. Every added string
  on P1–P7 read: all Italian explanation/furniture/captions (Portuguese
  only as cited headwords/forms, e.g. «em 31 de dezembro»,
  `futuro do subjuntivo`).
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**
  (missing=[], extra_count=0, uncertain=[], **keydiff=[]**) — P8
  note-set equality with core holds.
- **Keys 150/150 zero-change, no translation-question exception: TRUE.**
  keydiff=[] proves every printed key identical to core; the edition has
  no translation exercise (types: completare 74, scelta multipla 49,
  abbinare 12, formare frasi 7, trasformare 4, vero/falso 3, scrivi 1),
  so no key exception is needed or present. Q150 prints
  `150. ✓ Testo modello qui sopra (90 parole)`; model text recount = 90
  words (80–100 asked).
- `occlusion_audit.py` (with `--core`): selftest OK (all six planted
  classes fired), **0 flags**, NEW vs core 0. In particular P8
  `Abbina alla definizione` (×3: P2 25–28, P4 52–55, P8 141–144) has
  **no TEXTX** and clears the model-text column on the rendered card.
- `boxtitle_check.py`: 20 titles, 228 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 31 boxes, 0 SPILL, 61 OBSERVE (= core).
- `style_check.py`: rc 0, 8 pages, P8 min font 10.12 pt (≥ 9.75 pt
  floor), CJK visible chars 0, badge mismatches none.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- `pdftotext` print vs web: 53,391 B each, **byte-identical** plain and
  `-layout` (112,921 B each). Both PDFs 8 pp, 1462.5×2025 pt.
- `pdffonts` print and web: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK SC, emb/sub/uni = yes on every font.

## Content, full round

- text.md read line by line (1,099 lines) and all 8 cards viewed one by
  one: no overflow, overlap, footer intrusion, clipped caption or
  truncated sentence. Captions match their pictures and credits:
  Copacabana beach (P1, Wilfredor CC0), Ipanema/Leblon (P2, Wilfredor
  CC0), Terreiro do Paço 1662 painting (P3, Dirk Stoop, Domínio
  público), Washoe Theater auditorium (P5, Historic American Buildings
  Survey, Domínio público), Copacabana at night (P7, Wilfredor CC0),
  Copacabana 1927–1933 (P8, Instituto Moreira Salles, Domínio público).
- Explanation layer fully Italian: furniture verbatim from
  `tables.py furniture it --target pt --week 2026-w53` (badge, footer,
  `Pagina {n} di 8`, `Nota — `, `— PAGINA {n} —` all match); gloss
  definitions P1–P6, instruction bridges/labels (Completa / Forma la
  frase / Riscrivi / Scrivi / Rispondi / Abbina alla definizione),
  P7 three teaching bridges, word-of-the-week, E-tu bodies, captions,
  reader-letter label + disclosure, P8 head and all 150 answer notes.
  Portuguese retained only where the architecture keeps it (articles,
  heads, stems/options, matching rights, error clinic, example letter,
  P7 quotes + their Portuguese glosses, preview, model text).
- **Q120 note Italian, no English residue: TRUE** —
  `120. A — L'estrazione della Mega è alle 11 di venerdì 1º gennaio.`
  English-residue grep independently re-run on text.md (wide word list:
  the/and/answers/page/word/week/choose/match/write/true/false/reading/
  exercise/model text/definition/sentence …): **0 hits**. (A looser grep
  hits only Portuguese `COMPLETE` section heads and the verb form `for`.)
- 150 exercises checked one by one against stems, articles and chart:
  numbering continuous 1–150 (10/18/18/18/18/18/12/38 by page), levels
  and cross-page references agree, every key correct, matching sets
  (25–28, 52–55, 141–144) each a clean bijection, Marina reading
  (129–132) and dialogue items (145–149) verified against their texts.
- Arithmetic redone: 1.743−1.621=122 (≈7,5%); 49+32=81; 49−32=17;
  51,79+48,21=100,00; 90+5+5=100. Chart bars (49% / 32%) proportional.
- Weekdays rechecked with `date -d`, America/Sao_Paulo: 28/12 Mon,
  29 Tue, 30 Wed, 31 Thu, 1/1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed,
  7 Thu, 11 Mon, 18 Mon — every printed weekday agrees.
- Gloss headwords all occur in the body/exercise text (counts checked
  against core; `aproveitar` via «aproveite» in the P5 article, as in
  core; `placar`/`dublagem` counts identical to core).
- P7 quotes (8/8) verbatim Portuguese with correct page attributions;
  occurrence counts in the edition equal core for all eight, including
  «Réveillon no Brasil, passagem de ano em Portugal» (quote-list entry
  verbatim; its P7 A2 bridge citation is explanation layer and is
  rendered in Italian, as recorded in the KIT).
- TO-FILL: **14 markers / 13 items**, extracted from the SVG text nodes
  in page order — **verbatim, equal to core, same order**; nothing
  pre-written, no exercise depends on any pending result. VOL.9 reader
  promises carried correctly (derby, São Silvestre, Réveillon, Mega,
  Portugal classes/transfer window, letters example + disclosure with
  the promise passed to VOL.11; preview matches).
- ABSTRACT.txt: Italian, single line, no ASCII double quote; carries
  masthead, target language, real topics (Copacabana/Salvador/Fortaleza/
  São Paulo, fogos silenciosos, Mega da Virada, São Silvestre, Copinha,
  derby Benfica × Sporting, R$ 1.743, 42 ore), 150 esercizi da A2 a B2,
  answers on page 8. No fact beyond the issue.
- No internal-process semantics on the reader surface (grep hits only
  the Italian word «sopra»); pairing badge on P1 and footer pairing on
  all 8 pages; VOL.10 consistent everywhere.

## Findings

None. Zero problems in this full independent round.

Verdict: **FINAL**.
