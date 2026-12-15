# FINAL — independent proofreading round 2, 2026-w52-pt-nl (VOL.9), 2026-12-14

Verdict: **FINAL** — one complete independent round, zero findings.
Read-only except this report; no source changed, no insert/commit/push.

## Scope actually done

- Read SOP (`/home/hatch/workspace/weekly-direct/SOP.md`), repo AGENTS.md,
  proofreader brief, edition WEEKLY-KIT.md, builder `proofread-round1.md`,
  SYNC-LOG.md.
- Full Dutch explanation layer checked string-by-string against the
  Portuguese core via complete text diff
  (core `2026-w52-pt-pt.text.md` vs edition `2026-w52-pt-nl.text.md`,
  every changed line read): masthead/footer furniture, P1 vocabulary
  bridge, gloss boxes P2–P6, exercise bridges/labels/type names, P7
  teaching bridges, word of the week (P1+P7), `En jij?` prompts P2–P5,
  captions P1/P2/P3/P5/P7/P8, reader-letter label + disclosure, P8 head,
  all 150 answer notes, ABSTRACT.txt. Unchanged Portuguese core layer
  (articles, stems, options, matching rights, keys, fact boxes, error
  clinic, quotes, preview, model text) verified unchanged by the same
  diff + freeze diff removed-string set (Portuguese explanation
  originals only).
- Shorten/qualifier sweep: no Dutch string drops a qualifier that
  changes meaning. Spot-verified the dispatched items:
  `feriado prolongado` = `een lang weekend` (P1 bridge and Q116 note
  agree); `ano letivo` = `het schooljaar` (P2, P5, Q15);
  `gratuito` = `zonder entreekaartje te betalen` (P3 gloss, Q37; Q31
  `gratis` in note); `aposta simples` = `een enkelvoudige inzet`
  (Q5, Q148 — qualifier retained). Inclusive ends `tot en met`
  (masthead 21–27 Dec, Q48 transfer window to 2 Mar, Q85 El Niño to
  February). Dutch numbers consistent (44,6%, 0,4%, `55 duizend`,
  `R$ 103,7 miljard`, `1 op 50.063.860`, `R$ 6,00`). One string per
  tense/modal form (`tegenwoordige tijd`, `verleden tijd (pretérito
  perfeito)`, `ir + infinitief` / nabije toekomst, `futuro do
  subjuntivo`). Elliptical answer notes (Q65, Q80–82, Q130–132) drop
  only the repeated verb; meaning fully recoverable from the question.
  P2 short `varejo` gloss `winkels voor het publiek` vs fuller P6/Q28/Q98
  form: correct Dutch, recorded by builder, not a defect.
- Gloss headwords all occur in the body text (lemma forms for
  `aproveitar`/`mercado da bola` across line breaks).
- Dates/weekdays re-verified with `date -d`: 2026-12-16 Wed, 12-18 Fri,
  12-21 Mon, 12-24 Thu, 12-25 Fri, 12-26 Sat, 12-27 Sun, 12-29 Tue,
  12-31 Thu, 2027-01-01 Fri, 2027-01-04 Mon — all as printed in Dutch
  notes and Portuguese core.
- 150 exercises: P8 printed keys equal core (see p8 gate below,
  keydiff=[]); numbering continuous 1–150 across pages
  10/18/18/18/18/18/12/38; Q150 model 86 words as printed.
- TO-FILL = 2, verbatim from core, matching KIT list (Intercontinental
  final result 16 Dec; Liga Portugal results 21/22/27 Dec). Registered
  pending items, not defects; no exercise depends on either.
- ABSTRACT.txt: Dutch, single line, no ASCII double quote, facts match
  core abstract (summer Mon 21, Christmas Fri 25, ceia/panetone,
  Gramado/Lisbon, Copacabana, football, El Niño, Mega > R$ 1 miljard,
  150 exercises A2–B2, answers p.8).

## SHA recomputed (all match dispatch and KIT)

Core-pt: text `9becced3ab6fad5d721184995cbdb2eb24cf06545864113dd6c4624e951138d0`
51,695 B · print `ee624410e9011675b0d3207d9fcb9e3c23f7cc6589af3fb8f125ff01394d6f06`
960,965 B · web `19e2a5495686fea6424cc32dfd27bb1aec6be214659307aff836eae4d2f4c1a0`
400,870 B · ABSTRACT `76ad746eb882d9a8f3d1ba0b51ab599c25804ebe9404e5a8315cf6b9a148725d`
407 B.

Edition pt-nl: text `8f30578bdf82fb9c67788d49f59dd403563074183b402dd053cb313ae97be9bd`
52,005 B · print `6a1c525bf40f95edfb791b8688fb343c7fffa4e1f7550d5efbe325d199e25542`
961,830 B · web `0fdf11fc85fdca410403d7a7d5d50a7910b6f347b5408718796b776a70af9adf`
401,755 B · ABSTRACT `4ca1bc286ab5c03cbcc887fae789609ec97f95b3e0d54ed7a999231f209b5394`
428 B.

## Mechanical gates re-run by this proofreader

- `p8.py compare --total 150`: CLEAN — core 150 noted, edition 150
  noted, missing=[], extra_count=0, uncertain=[], **keydiff=[]**.
- `occlusion_audit.py` (edition svg, `--core` core-pt svg): selftest OK,
  **0 flags**, NEW vs core 0.
- `boxtitle_check.py`: 20 titles, 224 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 62 OBSERVE (same as core).
- `freeze.py diff` core vs edition: p1 +29/−27, p2 +33/−32, p3 +38/−36,
  p4 +32/−32, p5 +35/−35, p6 +25/−25, p7 +38/−37, p8 +189/−190;
  added CJK = 1 × U+3000 (masthead furniture) only.
- `pdftotext` print vs web: 53,072 B each, byte-identical (`cmp` clean).
  Both PDFs 8 pp, 1462.5×2025 pt.

## Visual (all 8 cards viewed)

P1–P8: no overflow, overlap, footer intrusion, clipped caption, or
image/caption mismatch. Section-band subtitle right-edge sweep: every
band subtitle (incl. longest P5 `NÍVEL B1 · Cinema, férias e o primeiro
fim de semana`, P6, P8) ends inside the right margin with clear gap to
the `A Lucerna` masthead above; no collision. Matching label
`Verbind woord–betekenis` (P2/P4/P8) clears the adjacent column
(P4 Q58 `menos)` gap now clear). P8 answers end well above the footer.

## Findings

None. Zero issues in this complete round.
