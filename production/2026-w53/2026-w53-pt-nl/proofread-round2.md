# proofread-round2 — 2026-w53-pt-nl (independent, FINAL)

Verdict: **FINAL** — one full independent proofreading round, zero findings.
Independent proofreader, 2026-12-21. No files changed except this report
(and scratch); no git, no insert, no index.json.

## Scope read in full
SOP (`weekly-direct/SOP.md`), proofreader brief, edition WEEKLY-KIT.md,
ABSTRACT.txt, proofread-round1.md, SYNC-LOG.md, core-pt WEEKLY-KIT.md.
All visible text read page by page (text.md + freeze-diff added/removed
strings), all 150 answer notes checked against stems/body/chart, all
8 cards viewed one by one.

## Four SHA recomputed (match dispatch + KIT exactly)
- text `2026-w53-pt-nl.text.md` 52,211 B
  `a651d5818818612289f51b7d6fdae072cc98503f6852d5e6600afc29bb202e56`
- print `A-Lucerna-VOL10.pdf` 881,502 B
  `157ccf764105fb91df922bf390edb22f02411a2192782e88fc0bf8649824c04d`
- web `2026-w53-pt-nl.web.pdf` 383,091 B
  `72f458e1c8180458a47474c2c0c344f8d211a4dbd7ae37fa5ce5fd6957cbbcba`
- ABSTRACT 552 B
  `d8e8253b936b28f295a4cc2dda83bc6778b34e828c1fad63b8ff21eb541599d3`
- Core four also recomputed, match core KIT: text 52,161 B `2a171e79…`,
  print 880,475 B `e76e4681…`, web 382,043 B `008da2f6…`,
  ABSTRACT 448 B `244e9be1…`.

## Dutch explanation layer (page by page)
- P1 furniture/bridge/gloss/word-of-week/caption/quiz bridge, P2–P6
  glosses, instruction bridges, type labels (Vul in / Koppel aan de
  definitie / Maak de zin / Antwoord), `En jij?` prompts, captions,
  P7 three teaching bridges + word box + reader-letter label/disclosure,
  P8 answers head, open-question bridge, all 150 notes, ABSTRACT:
  read in full. de/het correct throughout (het strand/zand/feest/
  vuurwerk/aftellen/laagste loon/officiële begin/juiste antwoord/
  kader/water/woord/voorbeeld; de jaarwisseling/staking/uitslag/
  wedstrijd/transferperiode/vertoning/kans/trekking/
  feestdag/derby/prijs/aanvoegende wijs/verleden tijd/redactie/
  belofte). Verb position correct incl. inversions in captions
  («op donderdag de 31e wachten zo'n 2,5 miljoen mensen…»,
  «…is op hetzelfde plein aan de rivier het feest…»,
  «…verwelkomen de Braziliaanse bioscopen…») and subordinate clauses
  («het laagste loon dat de wet toestaat», «als werknemers het werk
  neerleggen», «Als niemand alle zes goed heeft, gaat de prijs…»).
  Prepositions correct (op donderdag de 31e, om 11.00 uur, in het wit,
  op het strand, naar de redactie, bij de datum, voor de dag).
  Dutch decimal comma (2,5 miljoen; R$ 6,00; R$ 15,80; 51,79%) and
  thousands dots (R$ 1.743; 1 op 50.063.860); Dutch time notation
  11.00/20.45 uur in notes. No English calque found.
- English-residue grep on text.md = 0 (the/and/with/from/answers/
  exercises/choose/because/which/will/would/should/weekday and month
  names in English, fill in / true or false / model text / open
  question / word of the week / next week — all zero; the Q120 note
  now reads «De Mega-trekking is op vrijdag 1 januari om 11.00 uur.»).
- Adjudicated acceptable, not defects: gloss shorthand pair
  «feriado — vrij bij wet · ponto facultativo — vrij voor ambtenaren»
  (parallel elliptical glosses); «Redactienoot» (regular Dutch
  compound); Q84 «49% plus 32% is samen 81%» (sum as one quantity);
  Portuguese terms cited inside Dutch bridges («passagem de ano»,
  «futuro do subjuntivo») are the terms being taught.
- ABSTRACT: Dutch, single line, no ASCII double quote, practice
  framing («150 oefeningen bij de onderwerpen van deze week»),
  A2–B2, real topics named, no internal semantics.

## Furniture verbatim
`tables.py furniture nl --target pt --week 2026-w53` re-run: badge
`TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR
NEDERLANDSTALIGE LEZERS`, footer `A Lucerna　PORTUGEES WEEKBLAD VOL.10
　TEKSTEN IN HET PORTUGEES　UITLEG IN HET NEDERLANDS`, page line
`Pagina {n} van 8`, gloss prefix `Uitleg — ` — all verbatim in the
edition (badge P1, footer ×8, Pagina 1–8 van 8, Uitleg ×5 pages).

## Portuguese frozen / keys / TO-FILL
- freeze.py diff vs core-pt: p1 +28/−26, p2 +34/−32, p3 +38/−37,
  p4 +30/−31, p5 +37/−36, p6 +25/−25, p7 +42/−40, p8 +190/−188;
  added CJK 1×U+3000 only (masthead furniture), visible CJK 0.
  Every removed string adjudicated: Portuguese explanation/furniture
  originals only; no article, headline, stem, option, key, fact,
  quote or model-text string removed. Portuguese core zero-change.
- p8.py extract: noted set 150/150. compare vs core: **CLEAN**,
  missing=[], extra=0, uncertain=[], **keydiff=[]** — keys 150/150
  identical. Q150 registry key stays Portuguese `Texto modelo acima`
  (content8.py), printed note Dutch `150. ✓ Modeltekst hierboven
  (90 woorden)`; open-question bridge `Open vraag (geen eenduidig
  antwoord); modeltekst: 90 woorden.` Model text 90 words (80–100).
- TO-FILL: 14 markers / 13 items, same SVG order as core (P1 Mega;
  P2 ponto facultativo; P3 atração, serviços mínimos; P4 campeões,
  placares, resultado do dérbi, resultado da final, resultados da
  Liga, resultados-resumo; P5 estreia; P6 decreto, acórdão, hora da
  posse), verbatim Portuguese, nothing pre-written, no exercise
  depends on them.

## Answers, arithmetic, dates, gloss
- All 150 notes rechecked against stems, body and P6 chart
  (49% forte / 32% muito forte); numbering continuous 1–150,
  page bands 10/18/18/18/18/18/12/38, cross-references
  (Páginas 4 e 6; pagina 7 Cartas; pagina 8 answers) correct.
- Arithmetic: 1743−1621=122 (≈7,5%); 49+32=81; 49−32=17;
  51,79+48,21=100,00. All agree with printed notes.
- Weekdays `date -d` America/Sao_Paulo: 2026-12-28 Mon, 29 Tue,
  30 Wed, 31 Thu, 2027-01-01 Fri, 02 Sat, 03 Sun, 04 Mon, 05 Tue,
  11 Mon, 18 Mon — every printed weekday (Portuguese body and Dutch
  notes) agrees.
- Gloss headwords all occur in the body (réveillon, contagem
  regressiva, fogos silenciosos, bolão, desejo, virada, feriado,
  ponto facultativo, destino, busca, escala, palco, gratuito, greve,
  kit, placar, dérbi, janela, estreia, dublagem, inscrição,
  salário mínimo, jornada, perspectiva, probabilidade, posse;
  aproveitar via «aproveite» on P5, as in core).
- No internal semantics on the public pages (no week/language codes,
  SOP/proofread/geometry wording; TO-FILL placeholders are the
  carried core markers, as specified).

## Mechanical gates re-run by proofreader (scratch-proof-pt-nl/gates.log)
- freeze.py diff: as above, rc 0.
- p8.py extract 150/150; compare CLEAN keydiff=[], rc 0.
- occlusion_audit.py: selftest OK, **0 flags** (core 0, NEW 0).
- boxtitle_check.py: 20 titles, 229 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep.py: 31 boxes, **0 SPILL**, 63 OBSERVE — the two extra
  vs core are the Dutch P2/P5 caption lines; on the cards they sit in
  their own column under the photo, non-spill. Adjudicated clean.
- style_check.py: rc 0, 8 pages, P8 min font 10.12 pt, visible CJK 0,
  badge mismatches none.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical: plain 53,231 B each,
  -layout 113,530 B each; both PDFs 8 pp; pdffonts embedded
  (emb/sub/uni yes).

## Visual (8 cards, one by one)
P1 Copacabana beach, P2 Ipanema/Leblon, P3 Terreiro do Paço 1662
painting, P5 Washoe Theater auditorium, P7 Copacabana at night,
P8 Copacabana 1927–1933 — captions (Dutch) match pictures, credit
lines unchanged. No overflow, overlap, footer intrusion, clipped
caption or badge error on any page; P8 answers end well above the
footer.

## Findings
None. Zero problems in this full round.

**FINAL.**
