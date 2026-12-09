# Proofread — round 3 (independent, 2026-12-08)

Edition `2026-w51-pt-es` (target pt, reader es), VOL.8, week Dec 14–20, 2026.
Independent round-3 full re-proofread on the RENDERED product (fresh, per SOP §8 —
not a re-check of the round-2 fix only). Method: SHA verification first; full read
of `2026-w51-pt-es.text.md` (1333 lines) end to end; all 8 cards viewed; all gates
re-run on the shipped artifacts; key-in-article check redone independently for all
150 keys; facts/dates re-verified (`date -d`); core-vs-edition multiset diff read
in full; map (203 entries) scanned for leakage; Q150 verified independently on the
rendered P8 (SVG nodes, both PDFs' text layers, text.md).

Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-es-r3-dec08/`
(all logs / scripts / intermediates there; nothing in /tmp).

## SHA verification (all 4 match the task sheet — checked first, before any work)

| file | bytes | sha256 |
|---|---|---|
| `Lucerna-VOL8.pdf` (print) | 9,429,592 | `d5bbb8d3d3b1c7f7599a12330ba1e5f614202a10a701e2db72dd4efe2b20ce25` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 937,141 | `0f1498d553ac02a0da83d63615eea702f753ed728e269cc9c1d4225c7e2471d8` ✓ |
| `2026-w51-pt-es.text.md` | 52,987 | `b1d94da1d493cd1d003ed8e1dbeda6604da6b45514cf32935d45c70a9fe74c3b` ✓ |
| `ABSTRACT.txt` | 444 | `a14ea964edcc00a3cf82acba2405647821675d7c576abbd41ab922f57976b576` ✓ |

## Round-2 fix verification (independently, on the rendered product)

Q150 ✓ is in place, in all four places:

- P8 SVG `p8-avaliacao.svg`, y=2491.16, as four runs of one line:
  `150. ` + `✓` + ` ` + `Texto modelo abajo (100 palabras)` — the ✓ glyph is a
  real text node (Noto Serif CJK SC, 13.5), not a drawing.
- Print PDF text layer, line 2633: `150. ✓ Texto modelo abajo (100 palabras)`.
- Web PDF text layer: same line, same position.
- `2026-w51-pt-es.text.md:1333`: `150. ✓ Texto modelo abajo (100 palabras)`.
- Source: `content8.py:139` now reads `if e_["type"] == "Redacción":` (was `"Escreva"`).

Note on wording: the printed/exported note is Spanish `Texto modelo abajo`
("abajo", not the core's Portuguese "abaixo") — that is the translated answer
note, consistent with all other 149 translated notes; the core's PT form is
what `p8.py compare` matches against, and it reports keydiff=[] (see below).
FIX2-LOG.md quotes the line with "abaixo" — a slip in that log file only, not
in the edition (see Notes).

Answers-zone scan for the same defect class: all 150 lines in the `## Answers`
section conform to `N. [level] type — key (note)` except Q150, which conforms
to the open-question form `150. ✓ <note>`; numbering is continuous 1–150; no
other line exposes a raw Portuguese registry key; the old broken Q150 shape
(`Texto modelo abaixo — …`, no ✓) occurs 0 times in text.md, SVG, and both
PDF text layers.

## Gates re-run (all on the shipped artifacts)

| gate | result |
|---|---|
| `freeze.py baseline` (edition rebuild) | rc=0. **8/8 SVGs byte-identical.** Core SVGs re-hashed unchanged by the run. |
| `freeze.py diff` vs restored core SVG (`core-pt/svg`, sha `aba91276…` for p8) | rc=0. P1 +28/−26, P2 +29/−29, P3 +37/−38, P4 +29/−29, P5 +33/−33, P6 +22/−22, P7 +36/−38, P8 **+186/−186** (was +186/−189 pre-fix — the 3 fewer removed strings are the old Q150 line's fragments, as FIX2 predicted). Added CJK = 1 (the single U+3000 separator, same as pt-en/pt-de). All removed strings read in full (349 lines, `freeze-removed-scan.txt`): every one is explanation-layer (furniture, bridges, glosses, captions, instr labels, PT answer notes) — no article text, headline, stem, or key removed. |
| `p8.py extract` (edition P8 SVG) | noted set **150/150**, rc=0. |
| `p8.py compare` vs restored core P8 | **CLEAN**, missing=[], extra_count=0, **keydiff=[]**, rc=0. (Round-2 keydiff=[150] is gone.) |
| `occlusion_audit.py` (real audit, not --selftest) | selftest OK (all 6 classes fired), **0 flags**, rc=0. |
| `boxtitle_check.py` | 20 titles, 226 body lines, **0 DEFECT, 0 OBSERVE**, 0 marginal, rc=0. |
| `spill_sweep.py` | 31 boxes, 68 candidates, **0 SPILL**, 68 OBSERVE, rc=0. |
| `pdftotext` print vs web | **byte-identical, 50,055 bytes each.** Both PDFs 8 pages, 1462.5×2025 pt. |
| P8 true last baseline (SVG text-node max y excl. footer 2624; PDF span origins excl. footer) | SVG **2554.37** / PDF 1915.78 pt, last span `114. A — El 13.º se paga en dos cuotas: noviembre y diciembre.` Clearance to footer rule 31.22 PDF pt. **Unchanged from pre-fix** (SVG 2554.37). Q150 baseline SVG 2491.16. Min font whole doc 10.125 pt (floor 9.75 pt). |
| D2 (CJK↔Latin boundary / glued tokens) | `→ ___` ×7 in print text, all with spaces; only unspaced `→` are the `A2→B1` / `A2→B2` level badges (by design, same as core). No glued tokens. U+3000 separators extract as spaces in the PDF text. |
| `gates_core.py` (PT-core gate, re-run on this fan-out) | rc=1 with exactly the **4 known false FAILs**; each Spanish equivalent verified independently below. All other checks PASS, incl. same-baseline ink collisions = 0, page-frame ink crossings = 0 (min margins L/R/T/B = 47.0/46.9/36.0/32.0), P6 chart-label coverage 0.0, gloss headwords 0 missing, P7 quotes 8/8 with page tags, images + credits 5/5, P1 headline 30 chars (≤56). |

### gates_core.py — the 4 FAILs are false (Spanish equivalents verified by me)

1. **P1 VOL.8 + week dates** — gate looks for PT `14 A 20 DE DEZEMBRO DE 2026`.
   Edition P1 carries the correct Spanish `14 A 20 DE DICIEMBRE DE 2026` + `VOL. 8`;
   the PT string occurs 0 times.
2. **footer+page line 8/8** — gate looks for the PT footer furniture string.
   Edition footer `Página N de 8` occurs exactly once on each of the 8 pages
   (verified per page in the SVGs).
3. **P1 top-strip gap ≥ 40px** — gate measures the PT centre string, absent here.
   Re-measured on the Spanish strings with the gate's own PIL method:
   centre `CADA SEMANA EN PORTUGUÉS` ink ends x=880.4, right
   `14 A 20 DE DICIEMBRE DE 2026` ink starts x=1546.3 → **gap 665.9 px** (≥40).
4. **readers corner disclosure** — gate looks for the PT disclosure verbatim.
   Edition P7 carries the Spanish disclosure verbatim:
   `Nota de la redacción: las cartas reales y los mejores textos del VOL.7 no
   llegaron antes del cierre — queda el ejemplo, y la promesa pasa al VOL.9.`
   (PT disclosure occurs 0 times.)

## F1–F3 re-verification (all confirmed correct)

- **F1 — P8 bridge.** SVG `p8-avaliacao.svg`: two text nodes, y=531.62
  `Pregunta abierta (sin respuesta única); el` + y=561.35
  `modelo, de 100 palabras, está abajo.` (20.5pt). 2 lines; P8 flow end
  unchanged (last baseline 2554.37, clearance 31.22 pt). Model text word count
  re-counted: **100 words** excluding the standalone em dash (`—`).
- **F2 — match_set instr.** `Relaciona cada palabra` is a single text node in
  `p2-vida.svg` (x=1635.5), `p4-esporte.svg` (x=734.5), `p8-avaliacao.svg`
  (x=1185.0), all 19.5pt. No overflow (same measurements as round 2; the fix
  touched only P8 answers).
- **F3 — P8 answer notes.** All 9 shortened notes print as single
  `N. KEY — note` lines in the P8 SVG (Q13, Q15, Q23, Q32, Q80, Q89, Q98,
  Q104, Q116 — each exactly one text node). Meanings match the core notes; no
  information lost.

## Full-text read + Spanish-layer check

- Read the full `.text.md` end to end (P1–P8 + 150 answers). Portuguese article
  text, headlines, stems, keys: no spelling/accent/punctuation defects found;
  8/8 `FRASES DA SEMANA` quotes verbatim from this issue's own articles with
  correct page attributions (P1, P1, P2, P3, P4, P5, P6, P7).
- Spanish explanation layer read as Spanish: bridges, glosses, instr labels
  (`Completa / Construye / Reescribe / Escribe / Responde / Relaciona cada
  palabra`), type names (`Completar la frase / Opción múltiple / Relacionar las
  palabras / Construir la frase / Verdadero o falso / Reescribir / Redacción`),
  E VOCÊ? boxes, P7 Readers' Corner + disclosure, P8 bridge, ANSWERS subtitle,
  `— Página N —`, footers — all natural Spanish.
- Map scan (203 entries, `scan_map.py`): 0 identity pairs; heuristic scan
  returned 37 hits, all false positives (Spanish words colliding with the
  patterns, e.g. `página`, `para`, `próxima`; Portuguese words correctly quoted
  as target content inside Spanish notes, e.g. `«quando»`, `mais`/`menos` as
  answer keys). No genuine non-Spanish leakage.
- Answers re-verified against stems/articles while reading: spot-checked every
  section's keys; all 150 answers are correct against their stems and the
  articles (incl. Q123 quina, Q126 four candles / three purple + one pink,
  Q128 Nast = desenhista, Q137–140 tense rewrites, Q141–144 match keys b/a/c/d).
- TO-FILL: 1, carried over byte-identical in source (`content34.py`) and in
  the rendered P3 (`[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de
  dezembro]`); ceremony Dec 9 is after the Dec 7 press time — correctly left
  open. (The core `.text.md` export wraps the marker across lines; the edition
  export does not. Export wrapping only, not a content difference.)

## Key-in-article check — all 150, redone independently

Script `keycheck150-r3.py` (in my scratch; R2's script adapted only to accept
the new Q150 `✓` line form — the R2 script's answer regex required ` — ` and
parsed 149/150 after the fix). Article zone = body before `## Answers` with
EXERCISE/MATCH lines removed; MCQ/match letter keys resolved to their
option/definition text; numbers checked as digit sequences; words checked
accent-insensitive exact or by ≥4-char common-prefix stem.

- Parsed exercises: 150. Parsed answers: 150.
- Flags: **8/150**, each adjudicated below — all correct, none a defect:
  - Q76/77 `sairá`, Q78 `sairão` — future of `sair`; article has present `sai`
    (`A primeira chamada sai em 26 de janeiro`); stems give the infinitive
    `(sair)`. Correct conjugations.
  - Q81 V/F statement `…que faltou` — `faltou` paraphrases the article's
    `perdeu a prova`; key Falso is correct (retake only for approved requests).
  - Q141 definition `a primeira exibição de um filme` — `exibição` is the
    correct paraphrase of `estreia`; same gloss in Spanish.
  - Q142 definition `o salário extra de dezembro` — `extra` is the correct
    paraphrase (13º = extra December salary).
  - Q149 option `obrigado` — formulaic `Muito obrigado` reply to `Bom filme!`;
    correct by language use, not article-grounded.
  - Q150 label `abaixo` — directional label by design (the printed note is
    Spanish `abajo`); the model text itself is present in P8. Flagged only
    because the script checks the PT registry label against the article zone.
- Q40 `anunciaram` and Q128 `desenhista` (round-2 loose passes) both pass the
  stem rule this round with no flag; both keys are correct in any case (Q40's
  infinitive is given in the stem; Q128 is right by elimination and fact — the
  core's own note calls Nast `o desenhista`).
- Numeric keys (incl. `7,5`, `8.193`, `65.706`, `50,4`, `691`, `6,00`) all
  grounded; no number skipped.

## Facts & dates

- Weekdays re-verified with `date -d` (America/Sao_Paulo) for all 28 dated
  claims in the issue (Nov 19, 21, 29; Dec 2–7, 9, 12–21, 25, 26, 31; Jan 1,
  18, 24, 26, 27): **28/28 correct** (e.g. Dec 16 Wed, Dec 18 Fri, Dec 20 Sun,
  Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 31 Thu, Jan 1 2027 Fri,
  Jan 24 2027 Sun, Jan 26 2027 Tue, Jan 27 2027 Wed).
- Facts re-checked against the round-2 fresh-source verification (Palmeiras
  2–1 Grêmio Dec 6, penta 1998/2012/2015/2020/2026; Flamengo 82 pts, title
  decided Nov 21, trophy after 0–0 Chapecoense Dec 2; Mega da Virada prize
  > R$ 1 bilhão, draw Fri Jan 1 2027 11h, simple bet R$ 6.00; Bolsa Família
  unified Dec 10, minimum R$ 691; Fuvest 8.147 vagas) — all still match the
  printed text; no fact changed in the fix (the fix touched only the Q150
  line). Core is FINAL round-3, 0 issues.
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, real topics
  (Dunesday, 13.º, Mega da Virada, Palmeiras penta, Flamengo, Fuvest, covid),
  150 exercises, A2–B2, answers p.8. Correct.

## Visual check — 8/8 cards viewed (post-fix render, 23:33 UTC)

P1: masthead + Spanish kicker/tagline, lead, gloss line, Washoe photo + Spanish
caption, quiz with Spanish bridge, footer `Página 1 de 8` — clean. P2: gloss
box, E VOCÊ? in Spanish, timeline, `Relaciona cada palabra` on one line —
clean. P3: TO-FILL visible in article, concert photo + Spanish caption, Advent
box — clean. P4: timeline table, PT `Nota:` footnote (target content, same as
core), match_set fits — clean. P5: library photo + Spanish caption, V/F
`Responde` labels, `8.147 vagas` legible — clean. P6: 50.4%/49.6% chart,
timeline box, Spanish instr — clean. P7: three language columns with Spanish
bridges, Nast image + Spanish caption, ERROS COMUNS `→` corrections, FRASES DA
SEMANA attributions tight to quotes and in-column, VOL.9 band — clean. P8:
exercises A–H, 2-line bridge, model text + Copacabana photo + Spanish caption,
answers 150/150 with `— Página N —` headers, **Q150 line visibly reads
`150. ✓ Texto modelo abajo (100 palabras)`**, footer `Página 8 de 8` intact,
answers end well above footer — clean.

## Issues

None. 0 issues.

## Notes (not issues)

- KIT staleness: `WEEKLY-KIT.md` header/measurements still list the pre-fix
  SHAs and sizes (print 9,429,425 B / `b6610177…`, text layer 50,075 bytes).
  The correct post-fix SHAs are recorded in `FIX2-LOG.md` §4 in the same
  directory. The edition artifacts themselves are correct; only the KIT's
  numbers need refreshing someday.
- FIX2-LOG.md §3/§4 quotes the new Q150 line with "abaixo" (the core's
  Portuguese form); the artifact actually prints/exports Spanish "abajo".
  The artifact is right per the translation design; only the log's quotation
  is off by one word.
- Core `.text.md` wraps the TO-FILL marker across lines; the edition export
  keeps it on one line. Export wrapping only — source and rendered text are
  byte-identical.

**Verdict: FINAL — 0 issues.**
