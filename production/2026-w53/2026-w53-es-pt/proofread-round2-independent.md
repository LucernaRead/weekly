NOT FINAL

# Independent proofread round 2 — La Lucerna VOL.10, es-pt (2026-W53)

Fresh full round, suspicious perspective, on the rendered product.
Scope: SOP (`weekly-direct/SOP.md`) full text; W53 proofreader brief
followed item by item; es-pt WEEKLY-KIT.md + proofread-round1.md;
furniture compared with W52 es-pt (same slug); core-es as frozen
baseline. All visible text read page by page
(`2026-w53-es-pt.text.md` in full, 1,999 lines), 8 cards viewed full
size, all 150 answers re-derived against prompts/body/charts, dates
re-verified with `date -d` (Europe/Madrid), mechanical gates re-run
by me. No edition file changed, nothing published. Scratch:
`hidden_files/w53/scratch-proof-es-pt/` (gate logs/JSON there).

## Findings (3)

1. **P4, box LA CARRERA, third line — mistranslated gloss.**
   Printed: `19:55/19:56 — salida internacional, 2.000 plazas
   (internacional em vagas)`. Core gloss is 精英组分波出发 (the elite
   group starts in waves; body: «la élite femenina sale a las 19:55
   y el resto, a las 19:56»). «internacional em vagas» reads as
   "international in vacancies/places" and loses both qualifiers
   (elite, waves). Sibling editions render it correctly (es-en
   "elite waves", es-de "Elite, zwei Wellen", es-fr "départs en
   vagues, élite"). Should be e.g. `(elite em duas vagas de
   partida)`. Note the edition itself uses «vaga de partida» for
   oleada in answer 52, so the vocabulary was available; this looks
   like a shortening for FLOW OVERFLOW that corrupted the meaning
   (SYNC-LOG: P4 gloss shortened).

2. **P8, answer note 96 — Portuguese subject/verb agreement.**
   Printed: `96. B — 0,1 pontos entre estimativa e valor final é
   normal`. Plural subject «0,1 pontos» with singular «é». Core
   note: 预估与定版差 0.1 个百分点属正常. Should be e.g. `uma
   diferença de 0,1 pontos entre estimativa e valor final é
   normal`.

3. **P2, box LAS UVAS, second line — qualifier dropped in gloss.**
   Printed: `2,95 — euros/kilo, la blanca más barata en línea (a
   branca mais barata)`. Core gloss 线上最便宜白葡萄价 keeps the
   online channel, which is the qualifier distinguishing this price
   (cf. P6 «Blanca en línea 2,95 €» vs Aledo 3,99). The Portuguese
   parenthetical drops it. Should be `(a branca mais barata
   online)`.

Everything else below passed; the three items above are the only
findings of this round. Fixing them changes text/PDF bytes, so a
further full round is required after re-render (SOP §8.4).

## Four SHA-256 (recomputed, all match brief and KIT exactly)

- text `2026-w53-es-pt.text.md`: 53,253 B,
  `09a43f5503c6bdafb4792d3b7cf2939ecdea1473fecc641310c0a74fab12f564` ✓
- print `La-Lucerna-VOL10-es-pt.pdf`: 550,086 B,
  `2087e998edca1faf1498a57456ec50acee44ba10426a4ae8d86fb6509eef93a8` ✓
- web `La-Lucerna-VOL10-es-pt-web.pdf`: 302,373 B,
  `a34e6a3e52a900330c25b7be90f47fedb5223bc6983f295d1a1d6af0392b7ac4` ✓
- ABSTRACT.txt: 304 B,
  `eca3e532fb10bc0423765abe6a5987a6e771ac9af87c70b4c94cd34b73925a3f` ✓

## Mechanical gates (re-run by me)

- occlusion_audit: selftest OK (6 planted classes fired), **0
  flags**, NEW vs core 0.
- p8.py extract: noted set **150/150** both core and edition.
  p8.py compare: status CLEAN, missing=[], extra_count=0,
  uncertain=[], **keydiff=[137, 138]** — adjudicated as expected:
  translation keys are Portuguese model answers («Uma uva por
  badalada.» / «Na quinta-feira abre a Porta Santa.»). P8 note-set
  equality 150/150.
- freeze.py diff core-es vs es-pt: added CJK characters 9, all
  U+3000 furniture separators (per page 2/1/1/1/1/1/1/1); added
  Latin strings 461 (Portuguese explanation layer).
- Spanish freeze, source-level (my AST literal check over all
  *.py): every non-CJK string literal of core-es is present in
  es-pt with at least the same multiplicity; only differences are
  the two PDF filenames, the render.py docstring, and the P1
  masthead middle line (furniture). Spanish body/prompts/keys
  verbatim frozen, zero drift; sole intended exceptions are
  translation prompts/keys 137–140 and note 148 (below).
- boxtitle_check: 48 titles, 306 body lines, 0 DEFECT / 0 OBSERVE
  / 0 marginal. spill_sweep: 38 boxes, 147 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 (A2 40 /
  B1 76 / B2 25) mismatch 0, CJK visible 0; font minima P1/P3/P5/P7
  11.62 pt, P2/P4/P6 12.75 pt, P8 10.12 pt (≥ SOP §1.1 floor
  9.75 pt). pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: 54,262 B each, byte-identical (cmp);
  both PDFs 8 pages; web fonts all emb/sub/uni.
- .text.md internal-semantics grep, all classes 0: SOP /
  proofread / occlusion / freeze / geometry / internal / saved, /
  wrap / placeholder / lorem / \bTODO\b / FIXME / core-es /
  scratch / lint / registry / fanout / in-map / keydiff / cover /
  excerpt / abstract / donor / insert / commit / push all 0
  (TO-FILL 11 is the designed marker, see below; VOL.11 ×3 is the
  printed next-issue promise). No consecutive duplicate lines, no
  wrap-duplicate lines; CJK ideographs 0.

## Content checks

- **Note 148**: printed `148. A — ¿dónde está la Puerta del Sol?
  Onde fica a Puerta del Sol?`, matching prompt «¿Dónde está la
  ___ del Sol? (A. Puerta · B. Liga)» and key A. `la plaza`
  occurs **0** times in .text.md; `Puerta del Sol` ×6.
- **Portuguese layer, page by page (European Portuguese)**:
  telemóvel, passagem de ano, saldos, talão, grainha, feriado,
  cortejo, secção, prémio, desporto, dérbi, «gostaria de»,
  «gozar com alguém», conjuntivo terminology — consistent EuPT,
  no Brazilian forms found. Furniture matches W52 es-pt (SEMANÁRIO
  ESPANHOL, TEXTOS EM ESPANHOL / EXPLICAÇÕES EM PORTUGUÊS, Página
  N de 8, «Nota |» bridge prefix, type names Completar frases /
  Múltipla escolha / Emparelhamento / Verdadeiro ou falso).
  Number formats Portuguese (5,3%, 3,5%, 4,0%, 2,6%, 28,67;
  thousands 1.286 / 40.000 / 18.004; +3,5% no space in notes).
  Gloss headwords all occur in the body (campanada, cuartos,
  preuvas, brindar; inocentada, monigote, uva, pepita, atasco;
  Año Santo, Puerta Santa, peregrino, credencial, sello; oleada,
  dorsal, acreditar, derbi, jornada; propósito, rebajas, cuesta
  de enero, tique; salario mínimo, pensión, cotizar/cotizados,
  jubilación, convalidar/convalidación). Qualifiers otherwise
  kept (até 42 mil, cerca de 15 milhões, no máximo 40.000, costume
  de outros anos ≠ anúncio, preço de 20 de dezembro, palavra de um
  agricultor não média oficial, aguarda ratificação). Findings
  1–3 above are the exceptions.
- **Answers three-way 150/150**: core P8 keys vs edition P8 keys
  identical except 137/138 (Portuguese translation keys, above);
  .text.md answer list 1–149 keys identical to printed P8, 150 =
  ✓ model text in both. All 150 re-derived against stems/body/
  charts: numbering continuous, per page 10/18/18/18/18/18/12/38,
  levels A2 43 / B1 79 / B2 28. Arithmetic re-checked: 1.286−1.221
  = 65, 65/1.221 = 5,3%; 1.286×14 = 18.004; 1,29/0,045 = 28,67;
  40.000+2.000 = 42.000; MEI 0,17+0,83 = 1,00. Model text 83
  words (prompt 80–100). Golden sentences P7: 8 quotes verbatim
  from P1–P6, each occurring twice in .text.md (body + P7).
- **TO-FILL**: 11 markers in .text.md and 11 in SVG, equal in
  value and order to core-es (audiencia / Puerta Santa / taquilla
  / San Silvestre / jornada 18 / tras la carrera / [bare] /
  San Silvestre y jornada 18 / [bare] / IPC adelantado / [bare]),
  none pre-filled. Matches KIT §5 list.
- **excerpt / exercises**: KIT excerpt «El jueves 31 de diciembre,
  España come doce uvas a medianoche. Una uva por cada campanada,
  un deseo por cada mes.» is verbatim the published donor
  es-en frontmatter excerpt (issues/2026-w53/2026-w53-es-en);
  exercises=150 in donor frontmatter and in this edition.
- **Dates/weekdays** `date -d` Europe/Madrid: 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-04 Mon, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu,
  07-25 Sun; also 2026-12-23 Wed (inscription close), 2026-11-20
  Fri (credencial presented). All printed weekday/date pairs
  agree, Spanish and Portuguese alike.
- **Cards P1–P8 viewed**: no overflow, overlap, footer intrusion;
  images and credits present and matching captions (P1 Paret
  1773 PD, P3 Puerta Santa CC0, P5 editorial microphone line
  drawing labelled as illustration, P7 book of hours PD, P8 swan
  pen PD). P1 top centre line no longer collides with the date
  line. Spanish captions/credits retained as core layer (family
  convention, KIT §9).

## Observations (retained, not findings)

- Cognate tautologies where Portuguese = Spanish form (brindar,
  brindar; uva=uva; abrirá (abrirá); veremos (veremos); brindamos
  (presente: brindamos); uvas = uvas) — accurate, if unhelpful.
- P7 quote translations are one-line abbreviations following the
  core's own abbreviated glosses (e.g. quote 4 omits the
  31 Dec 2027 closing in the Portuguese line; the Spanish quote
  above it is complete).
- Box titles shortened for boxtitle (Cinco chaves, Jovens, Três
  planos, Os números, Preços, A evitar) — disclosed in KIT §9,
  full sense kept in box body/notes.
- P7 example letter (Marta, Pekín) is core text, labelled
  exemplo; promise carried to VOL.11 in both languages.

## Verdict

NOT FINAL — 3 findings above (P4 gloss mistranslation, P8 note 96
agreement, P2 gloss qualifier). All gates, SHA, freeze, answers,
TO-FILL, excerpt and dates pass as recorded.
