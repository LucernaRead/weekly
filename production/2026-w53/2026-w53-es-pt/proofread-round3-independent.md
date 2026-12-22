FINAL

# Independent proofread round 3 — La Lucerna VOL.10, es-pt (2026-W53)

Fresh full round, suspicious perspective, on the rendered product.
Scope: SOP (`weekly-direct/SOP.md`) full text; W53 proofreader brief
followed item by item; es-pt WEEKLY-KIT.md, proofread-round2-independent.md
(NOT FINAL, 3 findings) and FIX-LOG-round2.md; furniture compared with
W52 es-pt (same slug); core-es as frozen baseline. All visible text read
page by page (`2026-w53-es-pt.text.md` in full), 8 cards viewed full
size, all 150 answers re-derived against prompts/body/charts, dates
re-verified with `date -d` (Europe/Madrid), mechanical gates re-run by
me. No edition file changed, nothing published. Scratch:
`hidden_files/w53/scratch-reproof-es-pt/` (gate logs/JSON there, qc/).

## Round-2 findings — all 3 closed

1. P4 LA CARRERA box now reads `19:55/19:56 — salida internacional,
   2.000 plazas (elite em duas vagas de partida)` — elite + two start
   waves, both qualifiers kept; old `(internacional em vagas)` occurs
   0 times. Visible on the P4 card, no overflow from the extra wrap.
2. P8 note 96 now reads `96. B — uma diferença de 0,1 pontos entre
   estimativa e valor final é normal` — singular subject, agreement
   restored. Visible on the P8 card.
3. P2 LAS UVAS box now reads `2,95 — euros/kilo, la blanca más barata
   en línea (a branca mais barata online)` — online channel qualifier
   kept. Visible on the P2 card.
- Note 148 re-verified: `148. A — ¿dónde está la Puerta del Sol? Onde
  fica a Puerta del Sol?`; `la plaza` occurs 0 times in .text.md,
  `Puerta del Sol` ×6.

## Four SHA-256 (recomputed, all match brief and KIT exactly)

- text `2026-w53-es-pt.text.md`: 53,286 B,
  `cf797625e80dc205d718bb7d1610c2da0153a792c91cfa406012b7791ee8ffd9` ✓
- print `La-Lucerna-VOL10-es-pt.pdf`: 550,125 B,
  `9ac4768ecdf6d6009fb7f772c2a2b687331f1f35ed14b480a3d4ebf46e8ffb07` ✓
- web `La-Lucerna-VOL10-es-pt-web.pdf`: 302,408 B,
  `f51058720e71b2f1de47bdfda5342cc7b07bd576afb8500c57a4824397d8895b` ✓
- ABSTRACT.txt: 304 B,
  `eca3e532fb10bc0423765abe6a5987a6e771ac9af87c70b4c94cd34b73925a3f` ✓

## Mechanical gates (re-run by me)

- occlusion_audit: selftest OK (6 planted classes fired), **0 flags**,
  NEW vs core 0.
- p8.py extract: noted set **150/150** both core and edition.
  p8.py compare: status CLEAN, missing=[], extra_count=0,
  uncertain=[], **keydiff=[137, 138]** — adjudicated as expected:
  translation keys are Portuguese model answers («Uma uva por
  badalada.» / «Na quinta-feira abre a Porta Santa.»). P8 note-set
  equality 150/150.
- freeze.py diff core-es vs es-pt: added CJK characters 9, all U+3000
  furniture separators (per page 2/1/1/1/1/1/1/1); added Latin strings
  463 (Portuguese explanation layer).
- Spanish freeze, source-level (my AST literal check over all *.py):
  every non-CJK string literal of core-es is present in es-pt with at
  least the same multiplicity; only differences are the two PDF
  filenames, the render.py docstring, and the P1 masthead middle line
  (furniture). Spanish body/prompts/keys verbatim frozen, zero drift;
  sole intended exceptions are translation prompts/keys 137–140 and
  note 148.
- boxtitle_check: 48 titles, 307 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 38 boxes, 148 candidates, 0 SPILL.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 (A2 40 /
  B1 76 / B2 25) mismatch 0, CJK visible 0; font minima P1/P3/P5/P7
  11.62 pt, P2/P4/P6 12.75 pt, P8 10.12 pt (≥ SOP §1.1 floor 9.75 pt).
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: 54,291 B each, byte-identical (cmp);
  both PDFs 8 pages; web fonts all emb/sub/uni.
- .text.md internal-semantics grep, all classes 0: SOP / proofread /
  occlusion / freeze / geometry / internal / saved, / wrap /
  placeholder / lorem / TODO (case-sensitive; lowercase hits are the
  Spanish word todo) / FIXME / core-es / scratch / lint / registry /
  fanout / in-map / keydiff / cover / excerpt / abstract / donor /
  insert / commit / push all 0 (TO-FILL 11 is the designed marker;
  VOL.11 is the printed next-issue promise). No consecutive duplicate
  lines, no wrap-duplicate lines; CJK ideographs 0.

## Content checks

- **Portuguese layer, page by page (European Portuguese)**: telemóvel,
  passagem de ano, saldos, talão, grainha, feriado, cortejo, secção,
  prémio, desporto, dérbi, «gostaria de», «gozar com alguém»,
  conjuntivo terminology — consistent EuPT, no Brazilian forms.
  Furniture matches W52 es-pt (SEMANÁRIO ESPANHOL, TEXTOS EM ESPANHOL /
  EXPLICAÇÕES EM PORTUGUÊS, Página N de 8, «Nota |» bridge prefix,
  type names Completar frases / Múltipla escolha / Emparelhamento /
  Verdadeiro ou falso). Number formats Portuguese (5,3%, 3,5%, 4,0%,
  2,6%, 28,67; thousands 1.286 / 40.000 / 18.004; +3,5% no space in
  notes). Gloss headwords all occur in the body. Qualifiers kept
  throughout (até 42 mil, cerca de 15 milhões, no máximo 40.000,
  costume de outros anos ≠ anúncio, preço de 20 de dezembro, palavra
  de um agricultor não média oficial, aguarda ratificação, elite em
  duas vagas de partida, a branca mais barata online).
- **Answers three-way 150/150**: core P8 keys vs edition P8 keys
  identical except 137/138 (Portuguese translation keys, above);
  .text.md answer list keys identical to printed P8 for all 150
  (150 = ✓ model text in both, machine-compared, 0 mismatch). All
  150 re-derived against stems/body/charts: numbering continuous,
  per page 10/18/18/18/18/18/12/38, levels A2 43 / B1 79 / B2 28.
  Arithmetic re-checked: 1.286−1.221 = 65, 65/1.221 = 5,3%;
  1.286×14 = 18.004; 1,29/0,045 = 28,67; 40.000+2.000 = 42.000;
  MEI 0,17+0,83 = 1,00. Model text 83 words (prompt 80–100).
  Golden sentences P7: 8 quotes verbatim from P1–P6, each occurring
  twice in .text.md (body + P7, whitespace-normalised count 2/2 ×8).
- **TO-FILL**: 11 markers in .text.md and 11 in SVG, equal in value
  and order to core-es (machine-compared list identical: audiencia /
  Puerta Santa / taquilla / San Silvestre / jornada 18 / tras la
  carrera / [bare] / San Silvestre y jornada 18 / [bare] / IPC
  adelantado / [bare]), none pre-filled. Matches KIT §5 list.
- **excerpt / exercises**: KIT excerpt «El jueves 31 de diciembre,
  España come doce uvas a medianoche. Una uva por cada campanada, un
  deseo por cada mes.» is verbatim the published donor es-en
  frontmatter excerpt (issues/2026-w53/2026-w53-es-en, read directly);
  exercises=150 in donor frontmatter and in this edition.
- **Dates/weekdays** `date -d` Europe/Madrid: 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu, 07-25 Sun. All printed
  weekday/date pairs agree, Spanish and Portuguese alike.
- **Cards P1–P8 viewed full size**: no overflow, overlap, footer
  intrusion; images and credits present and matching captions (P1
  Paret 1773 PD, P3 Puerta Santa CC0, P5 editorial microphone line
  drawing labelled as illustration, P7 book of hours PD, P8 swan pen
  PD). The three round-2 fixes are visible in place (P2 online, P4
  elite em duas vagas de partida, P8 note 96 uma diferença…).
  Spanish captions/credits retained as core layer (family
  convention, KIT §9).

## Observations (retained, not findings)

- Cognate tautologies where Portuguese = Spanish form (brindar,
  brindar; uva=uva; abrirá (abrirá); veremos (veremos); brindamos
  (presente: brindamos); uvas = uvas) — accurate, if unhelpful.
- P7 quote translations are one-line abbreviations following the
  core's own abbreviated glosses (e.g. quote 4 omits the 31 Dec 2027
  closing in the Portuguese line; the Spanish quote above it is
  complete).
- Box titles shortened for boxtitle (Cinco chaves, Jovens, Três
  planos, Os números, Preços, A evitar) — disclosed in KIT §9, full
  sense kept in box body/notes.
- P7 example letter (Marta, Pekín) is core text, labelled exemplo;
  promise carried to VOL.11 in both languages.

## Verdict

FINAL — zero findings this round. Round-2's 3 findings closed and
verified in the rendered product; all gates, SHA, freeze, answers,
TO-FILL, excerpt and dates pass as recorded.
