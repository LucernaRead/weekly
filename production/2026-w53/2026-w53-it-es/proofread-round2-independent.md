FINAL

# Independent proofread round 2 — 2026-w53-it-es (Italian target, Spanish readers)

Date: 2026-12-21. Independent proofreader, sceptical pass. Scope: full
visible text of all 8 pages read in the text export (1,853 lines);
all 150 exercises checked against stems, articles, tables and chart;
all 150 P8 answer notes read; Spanish explanation layer checked for
native wording, accents, agreement and tú address throughout;
8 cards inspected page by page; mechanical gates re-run by the
proofreader (outputs in scratch
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-it-es-ind/`).
No source file changed, no git, nothing published.

## Four SHA — recomputed, all match the assignment and KIT §5

- text `2026-w53-it-es.text.md` 51,596 B
  `867cec3fb3e0c376907e2427052a40fe9a041f76d3c17d4bb5b3b86a817cf044`
- print `Lucerna-VOL10-it-es.pdf` 456,896 B
  `5d72a57b7b17d43bf77597c0664e4cc3d3b14fae4c57a9ba674931aeb2235277`
- web `Lucerna-VOL10-it-es.web.pdf` 379,202 B
  `2a18fbee25f922fbaf55c59da6d397e336fe058a43261e3139b2d647780a5dae`
- `ABSTRACT.txt` 350 B
  `481b70063379bd1c1585153a66d0998a884f30d70ccc1a6c848737838a396c23`

## Gates re-run by the proofreader

- Freeze diff (core-it svg vs edition svg): added CJK is only
  U+3000, 36 in total (P1 7, P2 4, P3 3, P4 5, P5 4, P6 4, P7 6,
  P8 3); added Latin 361 strings = the Spanish explanation layer.
  Every removed string was read and adjudicated: explanation layer,
  furniture, instructions, captions, matching definitions and P8
  answer notes only — no Italian article/headline/exercise text
  removed. Italian core layer frozen.
- `p8.py compare`: CLEAN, core 150 noted, edition 150 noted,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent), 0 flags.
- `boxtitle_check.py`: 24 titles, 201 body lines, 0 DEFECT,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE
  (head/band texts near box edges, same geometry as core).
- `checks.py`: PASS (8 FRASI quotes verbatim with counts
  [1,1,2,2,1,1,1,1]; footer ×8; badge ×1; page lines 1–8 ×1;
  TO-FILL == 11; 2026-w53 / W53 / TODO / standalone "cover" all 0).
- pdftotext print vs web: plain byte-identical (52,791 B);
  `-layout` byte-identical (112,527 B). Both PDFs 8 pages,
  1462.5×2025 pt.
- pdffonts: all fonts subset-embedded with ToUnicode (Newsreader,
  UnifrakturMaguntia, plus CJK faces from shared furniture for the
  U+3000 separators; no other CJK text printed), print and web.
- P8 min answer font 9.75 pt (both PDFs, PyMuPDF spans); last
  answer baseline 1902.3 pt on a 2025 pt page, well above the
  footer (1968 pt) — the builder's fix1 shortening holds, no
  footer intrusion (also seen on the P8 card).

## Content checks

- 150 exercises, numbering continuous 1–150 (P1 1–10, P2 11–28,
  P3 29–46, P4 47–64, P5 65–82, P6 83–100, P7 101–112,
  P8 113–150), level badges present; every answer re-derived from
  stem/article/table/chart, including arithmetic
  (57,78 − 33,27 = 24,51; 582 + 679 = 1.261) and the matching sets
  (25–28, 52–55, 141–144). Model text in P8 H: 88 words, inside
  the 80–100 requirement. No wrong key found.
- Spanish layer: instructions, glosses, captions/credits, matching
  definitions, P7 notes, error-clinic explanations, FRASI glosses,
  reader-letters disclosure, P8 answer notes, furniture and
  ABSTRACT all in native Spanish; accents correct (Página/PÁGINA,
  Epifanía, Milán, Bolonia, Tíber, RELÁMPAGO, EJERCICIOS,
  DEFINICIÓN); tú address throughout (Escribe/Envía/Lee/Elige/
  Encuentra/Mira/Pon/Corrige, ¿Y TÚ? boxes, ABSTRACT "si celebras",
  answer note 24 "te quedas"). Grep for usted/ustedes/vosotros/
  vosotras: none. No residual Italian explanation found; Italian
  remains only as frozen core text, quoted terms, gloss word lists
  and verb-form answer notes (e.g. "mangiare: noi mangiamo le
  lenticchie", "dirigere al futuro: dirigerà"), and the grammar
  term in "Completa con el futuro semplice" — all per the it-fr /
  ja-es reference convention stated in the assignment and KIT §8.
- Known design points verified as stated: P3 band is the single
  word CULTURA (identical in Italian and Spanish, no duplicated
  bilingual head); Italian section headings carry Spanish bilingual
  heads (VITA　VIDA COTIDIANA, SPORT　DEPORTE, GIOVANI　JUVENTUD,
  APPROFONDIMENTO　DOSIER, LINGUA　LENGUA,
  VALUTAZIONE E RISPOSTE　EJERCICIOS Y RESPUESTAS, plus in-page
  bilingual heads); masthead badge TEXTOS EN ITALIANO
  EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES
  HISPANOHABLANTES; footer and "Página {n} de 8" correct on all
  8 pages.
- Dates/weekdays verified with `date -d` (Europe/Rome):
  28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun,
  5 Tue, 6 Wed Jan 2027; 16 Tue, 20 Sat Feb 2027 — all as printed
  in articles, calendar, programme boxes and exercises.
- TO-FILL: exactly 11 printed occurrences, matching the core and
  KIT §7 (P1 ×2, P3 ×1, P4 ×5, P5 ×1, P6 ×2); no cast, crowd,
  rating, box-office, result, score, vote outcome or presidential
  message pre-written anywhere; Tuffo nel Tevere printed as
  expected («atteso»).
- Reader letters: editors' example printed with Spanish disclosure
  ("ninguna carta verdadera llegó a tiempo. Envía la tuya: las
  mejores saldrán en el VOL.11"), promise rolled to VOL.11, as in
  the core.
- No internal semantics on the printed pages: no week code, no
  TODO, no standalone "cover", no process language.
- 8 cards inspected: no overflow, overlap, clipped caption or
  footer intrusion on any page; photos match captions and credits
  (Politeama PD, Asti spumante PD, Capecchi/Fenice PD, Bormio
  CC0, Mina/Sanremo PD, Manzoni/Hayez PD, Vermeer PD); P6 chart
  single scale with real sourced data as labelled; P8 answer flow
  ends clear of the footer.

## Findings

None. This was a full independent round with zero findings.

Verdict: FINAL.
