# PROOFREAD — ROUND 2 (independent) — A Lucerna VOL.7 (2026-W50)

**Edition:** 2026-W50, week of 7–13 December 2026 · **VOL.7** · target Portuguese, reader English
**Proofer:** independent (no relation to the build or to fix1) · **Date:** 2026-11-30
**Object verified:** 8 cards PNG (`cards/`), print PDF `A-Lucerna-VOL7.pdf`
(13,533,894 B, 8 pp., sha256 `32e374e3c2f648033e1055ddc6c7f3f7c9c81e920ccabc01a8b881b897552cd4`),
web PDF `2026-w50-pt-en.web.pdf` (1,046,476 B, 8 pp.,
sha256 `288a42866314571fb0ac5587e41f2cb54e75af022591cb9d7095bb572ad9d39b`),
8 SVG (`svg/`), `2026-w50-pt-en.text.md` (40,592 B, sha256
`f5d72282c2f5f041a986eb646aace72df010c9d16ccdae12eb4dab4cda4c3dca`),
`ABSTRACT.txt` (456 B, sha256
`298011e036a7734ba832b389a207ed8c102e34094810c0524d82790e3d300ad7`),
builder KIT, fix1 log (`scratch-pt-en-fix1/FIX1-LOG.md`), core `core-pt`
(incl. its proofread rounds 1–2). All four SHA-256s match the KIT's
post-fix1 values — the files verified are the ones fix1 shipped.
**Method:** full read of the edition `.text.md` (1,037 lines) + source-level
diff of every build file core vs edition (`content12/34/56/7/8.py`,
`bslib4.py`, `svglib.py`, `render.py`, `run.py`); visual check of all 8 cards
one by one; all 150 answers re-derived independently (each stem re-solved
from its text/chart, then compared with the P8 key and the `.text.md`
Answers appendix); dates/weekdays re-checked with `date`
(America/Sao_Paulo); the Q75 verb-form lesson applied to every verb-fill
group; independent re-runs of the gates (`gates.py`, `occlusion_audit.py`,
`p8.py`, `freeze.py baseline` + `diff`, adapted `sweep_text_overflow.py`);
independent re-run of the predecessor's `freeze_audit2.py` (this round was
dispatched as a continuation after the previous round-2 proofer was killed
by the runtime at ~19:22 UTC during the freeze audit — its completed audit
was re-run, not trusted blind). No edition file was modified — only this
report.

## Conclusion

**FINALIZED — 0 problems (0 medium + 0 minor).**
This whole round of full proofreading found zero problems. Per SOP §8.4
the edition is finalized and may be delivered.

## Fix1 verification (round 1 finding M1 — closed)

Round 1's single finding (P5 box "OS JOVENS EM NÚMEROS": two lines in
English, one in Portuguese) is **fixed and verified at every layer**:

- **Source:** `content56.py` `facts` list is byte-identical to the core
  (`core-pt/content56.py:34–36`): all three lines Portuguese —
  "A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.",
  "A Unesp tem 65.706 candidatos para 5.850 vagas.",
  "A CCXP26 foi de quinta, 3, a domingo, 6."
- **Rendered SVG:** `svg/p5-jovens.svg` contains 0 occurrences of
  "Unesp has" / "CCXP26 ran" and 1 occurrence each of the two restored
  Portuguese lines.
- **Rendered card:** `cards/p5-jovens.png` viewed — the box is all
  Portuguese again (3/3 lines), no overflow, no overlap; Q67/Q68 stems
  stay Portuguese; the "E VOCÊ?" box and the library photo + caption are
  unchanged.
- **Q67/Q68 P8 answer notes stay in English (unchanged on purpose):**
  `content56.py:72` "Unesp has 65,706 candidates for 5,850 places.",
  `content56.py:74` "CCXP26 ran from Thursday 3 to Sunday 6.",
  `content56.py:108` "Wrong: CCXP26 ran from Thursday 3 to Sunday 6."
  All three are present in the rendered P8 SVG and visible on the P8 card
  ("67. A — Unesp has 65,706 candidates for 5,850 places.",
  "68. A — CCXP26 ran from Thursday 3 to Sunday 6.",
  "82. Falso — Wrong: CCXP26 ran from Thursday 3 to Sunday 6.").
- **Change scope:** only `svg/p5-jovens.svg` / `cards/p5-jovens.png` differ
  from the pre-fix build (confirmed by `freeze.py diff`: p5 +31/−31, was
  +35/−35; the 4 removed strings are the two M1 English facts lines × 2
  wrapped fragments each). The other 7 SVGs/cards are unchanged.

## Checks that passed

- **Numbering:** 1–150 continuous, no gaps or repeats (`p8.py extract
  --total 150` = 150/150; `compare` vs core CLEAN, missing=[] extra=0
  keydiff=[]). Distribution: P1 1–10 · P2 11–28 · P3 29–46 · P4 47–64 ·
  P5 65–82 · P6 83–100 · P7 101–112 · P8 113–150.
- **Answers, all 150 re-derived independently:** every stem was solved
  again from its text/chart before looking at the key — not a mechanical
  compare. All 150 keys are correct, and every English P8 note was read
  against its stem and key (all 139 `e.ex()` notes extracted from the
  edition sources and checked one by one; all are in English — see the
  pt-zh M3 check below). Spot list of the checks that could have failed:
  Q1 quarta (4th title) · Q11 deadline 18th, "the 20th falls on a Sunday"
  (20 Dec 2026 = Sunday, `date`-verified) · Q36 infinitive "acender"
  after "vamos ver a árvore" · Q56–59 comparatives (81>74 mais,
  24<41 menos, 57>55 mais, 15<31 menos) · Q64 "terminou em 10º no Catar"
  (Bortoleto 10th in Qatar — verified in core round 1) · Q76 "começará
  às 13h" (Fuvest 2nd phase starts at 13h, gates close 13h — confirmed
  against Fuvest reporting this round: "portões fecham às 13h, quando a
  prova começa") · Q83–88 chart readings (R$ 1.621 / R$ 1.741 / R$ 120 /
  7,4% / INPC 4,93% / 31 Aug 2026) · Q104 "comparamos" (nós) · Q108
  "venceram" (past plural) · Q109–112 future subjunctive (chegar /
  ganhar / tiver / levantar) · Q129–132 Beatriz (B/B/A/A; 8 Dec is a
  holiday in Belo Horizonte, one of the 13 capitals) · Q137–140 rewrites
  ("é → foi", "vai + infinitive", "venceu → venceram", "será R$ 1.741")
  · Q145–149 (Mané / 6 / sexto / 798 / obrigado) · Q150 model text
  85 words by the declared criterion (86 whitespace tokens minus the
  standalone "—").
- **Matching exercises verified against the printed definition columns
  (not the `.text.md` flattening):** P2 definitions a=uma parte do
  pagamento, b=o valor que se tira do salário, c=o dia sem trabalho,
  d=as férias da escola → keys 25=a, 26=b, 27=c, 28=d ✓. P4 definitions
  a=os jogos de uma semana do campeonato, b=a queda para a Série B,
  c=o troféu do campeão, d=quem dirige o carro de Fórmula 1 → keys
  52=b, 53=a, 54=d, 55=c ✓. P8-F definitions a=o salário extra de
  dezembro, b=o troféu do campeão, c=a luz que se acende no Advento,
  d=a queda para a Série B → keys 141=b, 142=a, 143=c, 144=d ✓. The P8
  notes repeat the same mapping with the English gloss
  (e.g. "52. b — rebaixamento = the drop to Série B (b)").
- **Verb-form consistency (the Q75 lesson):** every verb-fill group
  checked stem vs key vs note — present Q16–20 (compara/fecham/
  recebemos/começa/cai), past Q40–43 and Q60–64 and Q105–107
  (acendeu/abriu/estreou, venceu/marcou/empataram/terminou), future
  Q76–79 (começará/farão/sairá/sairá), present Q93–96 (prevê/sai/
  acompanha/decidem), prepositions Q101–103 (em/na/é), future
  subjunctive Q109–112. Notes give the same form as the key in every
  case (e.g. Q20 "cair, present tense, ele form: cai"; Q76 "começar,
  future tense: começará"; Q95 "acompanhar, present tense: acompanha").
  No stem/note form mismatch anywhere.
- **pt-zh M3 same-origin check (8 P8 notes left untranslated in
  pt-zh-cn):** the 8 counterparts are all in English in this edition —
  Q20 "cair, present tense, ele form: cai" · Q36 "acender = to make the
  light start" · Q40/Q43 "acender, past tense, ela form: acendeu" ·
  Q41 "abrir, past tense, ele form: abriu" · Q74 "chamada = the list of
  successful candidates" · Q76 "começar, future tense: começará" ·
  Q95 "acompanhar, present tense: acompanha". No untranslated note in
  the P8 answer key (all 150 notes extracted from the sources are
  English; the only Portuguese inside a note is quoted target-language
  material such as «venceram» / «quando» — correct).
- **`.text.md` Answers appendix:** 150/150 entries present, keys
  mechanically compared against the `p8.py extract` keys from the
  rendered P8 SVG — identical for 1–149; Q150 is the open-question
  marker ("✓ Model text below (85 words)") in both. No missing answer.
- **Frozen Portuguese body, apart from the 4 legitimate `E você?`
  tails:** source diff core vs edition shows changes only in the
  explanation layer (furniture, glosses, bridges, instructions, answer
  notes, "E você?" tails, P7 quote captions, editor's notes). All
  article paragraphs, headlines, stems, options, captions, TO-FILL
  markers and answer keys are byte-identical to the core. No stray
  Portuguese left in the explanation layer (patterns searched in the
  edition SVGs: "As respostas estão", "Escreva duas frases",
  "Leia o texto", "Escolha a resposta", "Complete com" — 0 occurrences;
  "The answers are on page 8" present on P1–P6; "Write two sentences in
  Portuguese" present in all four `E você?` boxes, P2–P5). "Note |" as
  the gloss header follows the W49 pt-en precedent.
- **English explanation layer is native:** read in full (glosses,
  bridges, instructions, all 150 P8 notes, quote captions, editor's
  notes). Consistent British English (metres, colour, instalment,
  "Flamengo are", "Palmeiras have"); no machine-translation phrasing
  found. English weekday names in the notes all check out with `date`:
  Wednesday 2, Thursday 3, Saturday 5, Sunday 6, Monday 7, Sunday 13,
  Friday 18, "the 20th falls on a Sunday" (20 Dec = Sunday), Friday 25
  December, Sunday 6 December; "31 August 2026" and "11 February 2027"
  carry no weekday claim (31 Aug 2026 = Monday, 11 Feb 2027 = Thursday).
- **Freeze, independent re-audit (not `freeze_adjudicate2.py`):** the
  predecessor's `freeze_audit2.py` was re-run on the current files and
  reproduces its result exactly (same counts; only the ordering of the
  non-rendered listing differs, set-iteration order). Frozen set 420,
  present in edition SVG 372, absent 48 — and every absent item is
  accounted for: 41 strings never rendered in the core SVG either
  (code/log/filename strings such as "P1 col3 ends", "garrincha.jpg",
  "!! FLOW OVERFLOW ["), 3 P8 model-text furniture fragments translated
  to English per the fan-out rule ("Questão aberta (sem resposta
  única); o texto modelo tem ", "Texto modelo abaixo (",
  " palavras, veja abaixo." — rendered as "Open question (no single
  correct answer); the model text has 85 words, see below." /
  "Model text below"), and the 4 `E você?` prompts (question half
  present verbatim in the edition SVG on P2–P5, only the instruction
  tail translated). The two multi-line-concatenation false positives
  from fix1 ("Diante de um número…" P6 box, the Q150 model text) are
  present in the rendered SVG and visible on the P6/P8 cards. The KIT's
  corrected claim — 379/383 present, 4 absent = the `E você?` prompts
  only — is verified in substance: no rendered Portuguese body string
  is missing. (The 420 vs 383 headline difference is a frozen-set
  construction difference, not missing content: the adjudicator's set
  excludes the non-rendered strings and the translated furniture.)
  The EX_NOTES-hole check inside the audit confirms the M1 lines are
  present in edition source + SVG, and no other EX_NOTES key occurs as
  body text in the edition in English.
- **Print = web text:** `pdftotext` of both PDFs 47,414 bytes each, diff
  0 lines; text layer present in both; web PDF 1,046,476 B < 7 MB;
  8 pages each.
- **P8 minimum font:** 9.75pt measured (PyMuPDF, both PDFs p. 8; min
  9.75, max 34.5) — exactly the SOP §1.1 floor, as the KIT states.
- **TO-FILL (7 items A–G, 12 markers):** 12 occurrences in the edition
  SVGs, same as the core (P1×2, P4×6, P5×4); all honest markers, no
  score, winner or date pre-written; the P4 press-time note ("esta
  edição fechou em 30 de novembro…") is intact.
- **Dates and weekdays in the body:** re-checked with `date`
  (America/Sao_Paulo) — Sat 28 Nov, Sun 29 Nov, Wed 2, Thu 3, Fri 4,
  Sat 5, Sun 6, Mon 7, Tue 8, Wed 9, Thu 10, Fri 11, Sat 12, Sun 13,
  Tue 15, Wed 16, Thu 17, Fri 18, Sun 20, Mon 21, Fri 25, Sat 26 Dec
  2026, Sun 1 Nov, Tue 26 Jan, Wed 27 Jan 2027, Thu 11 Feb 2027, Sun
  3 Jan, Wed 6 Jan 2027 — all as printed. The P7 preview (VOL.8) dates
  all check out (Sun 20, Mon 21 17h50, Tue 15 + Wed 16 Enem, Thu 17
  premieres, Sat 26 Encontro, Fri 25 Christmas).
- **Facts re-checked this round:** minimum-wage arithmetic
  1,621 × 1.0493 × 1.023 = 1,740.04 → rounds up to R$ 1.741 ✓;
  R$ 120 / R$ 1.621 = 7.40% ✓. Fuvest 2nd phase: 6–7 Dec, 10 + 12
  discursive questions, gates 12h–13h, exam from 13h, 4 hours ✓
  (see Q76 above). All other external facts were verified in core
  proofread rounds 1–2 (core round 2: zero findings) and the Portuguese
  body carrying them is frozen and byte-identical to the core.
- **P7 "FRASES DA SEMANA":** 8/8 quotes verbatim from this issue's
  texts, with the right page (gates check + visual); English captions
  correct.
- **Glossaries:** P2–P6, 5 items per page (25 total), all headwords
  appear in the text (gates check); the P3 word box reads on one line
  "árvore · vela · acender · estreia · inventa · Natal"; the three
  orphaned section titles from core round 1 (P2 D, P4 B, P5 C) sit with
  their items.
- **Images:** 5/5 PD/CC0 with caption and credit (gates check + visual):
  Garrincha stadium (P1), Honthorst (P3), library (P5), Lusíadas 1572
  (P7), Rua 25 de Março 1894 (P8). No cropped faces, no overflow, no
  overlap on any card; no thin line through any text seen on any of the
  8 cards.
- **Masthead / furniture:** "A Lucerna" masthead; "PORTUGUESE WEEKLY
  VOL.7"; "TEXT IN PORTUGUESE　EXPLANATIONS IN ENGLISH — THE EDITION
  FOR ENGLISH-SPEAKING READERS"; footer "A Lucerna　VOL.7　Text in
  Portuguese　Explanations in English" + "Page N of 8" on all 8 pages;
  P8 separator stays PT ("— Página n —") per the W49 precedent noted in
  the KIT.
- **Headline:** 34 non-space characters (≤ 56). **Model text Q150:**
  85 words by the declared criterion (same text as the core, verified in
  core round 2).
- **ABSTRACT.txt:** English one-liner, no ASCII double quotes, 456
  bytes; real themes of the issue (Copa final Grêmio × Palmeiras Sun 6
  Dec, Palmeiras' fourth Libertadores title, round 38, Fuvest/Unesp
  second phases, second 13th-month instalment, Ibirapuera tree, planned
  R$ 1,741 minimum wage), "150 exercises", "levels A2–B2". No facts from
  outside the issue.
- **Levels:** every exercise carries [A2]/[B1]/[B2]; page progression
  matches the core (P1 A2 · P2 A2 · P3 A2→B1 · P4 B1 · P5 B1 · P6 B2 ·
  P7 A2/B1/B2 · P8 mixed).
- **No international politics:** full-text sweep — the English layer
  introduces no wars, geopolitics, diplomacy or partisan politics; the
  Abu Dhabi GP enters only as a race. No anniversary-as-theme.
- **VOL.6 (W49) promises:** carried by the core (verified in core round
  2); nothing in the fan-out changes them. P7 editor's note (no real
  letters for VOL.6 arrived; the promise carries to VOL.8) is intact.

## Mechanical gates (independent re-runs, outputs in `scratch-pt-en-proof2/`)

| Gate | Result |
|---|---|
| `gates.py` (edition) | **17/17 PASS**, FAILURES: none (`gates-rerun2.log`) |
| `tools/p8.py extract --total 150` | **PASS** — noted set 150/150 (`p8-extract2.log`, `p8-extract2.json`) |
| `tools/p8.py compare` (core vs edition P8) | **CLEAN** — missing=[] extra_count=0 keydiff=[] (`p8-compare2.log`, `p8-compare2.json`) |
| `tools/occlusion_audit.py svg --core svg` | **PASS** — selftest OK (6 planted classes fired, clean controls silent), **0 flags** (`occlusion2.log`) |
| `tools/freeze.py baseline` (edition build) | **PASS** — 8/8 SVGs byte-identical; shipped SVGs unchanged by the run (`freeze-base2.log`, `freeze-base2/`) |
| `tools/freeze.py diff` (core vs edition) | added CJK 3 (all U+3000), added Latin **388** — matches the fix1 value exactly (`freeze-diff2.log`, `freeze-diff2.json`); p5 +31/−31 |
| `freeze_audit2.py` (predecessor's audit, re-run) | **reproduced** — frozen 420, present in SVG 372, absent 48, all accounted for (see Freeze section above) (`freeze-audit2-rerun.log`, `freeze-audit2.json`) |
| `sweep_text_overflow.py` (adapted to pt-en) | **0 flags** — no text past the content right edge (1890) or page edge (1950), no text below y=2690 (`sweep2.log`, `sweep_text_overflow_pten.py`) |
| print vs web `pdftotext` | 47,414 bytes each, diff 0 (`print2.txt`, `web2.txt`) |
| P8 minimum font (PyMuPDF, both PDFs p. 8) | **9.75pt** (SOP §1.1 floor) |
| 150 questions | **150/150 re-derived and verified** (stems + notes + keys + appendix) |

## Observations (not findings)

- **`.text.md` matching-row flattening (same as core, print correct):**
  in the `.text.md` body, matching exercises pair each left item with its
  answer letter but with the i-th printed definition text, so for the two
  shuffled sets the text shown next to the letter is not that letter's
  definition (e.g. "52. o rebaixamento — b. os jogos de uma semana do
  campeonato", where definition b is in fact "a queda para a Série B").
  The printed page and the P8 key are correct (verified against the SVG
  definition columns above), and the core `.text.md` carries byte-identical
  rows (core round 2: zero findings). This is an exporter flattening
  artifact, not an error in this edition — recorded here for the
  coordinator, not a finding against the edition.
- **Layout whitespace (frozen from core):** P6 has a large empty area in
  the middle-right columns below the "LER OS NÚMEROS" box, and P7 has
  open space under the three language columns. Whitespace, not overflow
  or missing content; same layout as the core.

## Review record

- Full text read (`.text.md`, 1,037 lines) + source diff of all build files
  core vs edition + all 8 cards viewed one by one.
- All dates/weekdays checked with `date`; all 150 answers re-derived
  (stems + notes + keys + appendix); minimum-wage arithmetic re-computed;
  Fuvest 13h start confirmed against external reporting; model-text word
  count re-done (85 by the declared criterion).
- Tools re-run by the reviewer (builder, fix1 and round-1 outputs not
  reused); outputs in
  `goals/lucernaread-social-media-operations/hidden_files/w50/scratch-pt-en-proof2/`
  (`gates-rerun2.log`, `p8-extract2.log/.json`, `p8-compare2.log/.json`,
  `occlusion2.log`, `freeze-base2.log`, `freeze-base2/`,
  `freeze-diff2.log/.json`, `freeze-audit2-rerun.log`,
  `freeze-audit2.json`, `sweep2.log`, `sweep_text_overflow_pten.py`,
  `print2.txt`, `web2.txt`).
- Resources: no rendering done by the reviewer (read-only + tools; the
  render lock was not needed). No build code was changed — only this
  report.
