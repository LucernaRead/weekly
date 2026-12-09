# Proofread round 5 (independent) — 2026-w51-pt-de

**Verdict: FINAL — 0 issues.**

Independent proofreader, round 5, 2026-12-09. Fan-out of core-pt (round-3 FINAL,
2026-12-07). Target Portuguese, reader German. Fresh full re-proofread per SOP
§8 after the round-4 fix (Q98 key plural + P4 strip dates, FIX4-LOG): SHA check,
full text read (1,333 lines), all gates re-run, all 8 cards viewed, strict
key-in-article check re-implemented independently, both strip dates re-verified
against the web by me, D2 boundary re-measured, same-class raw-key scan of the
whole Answers section. Only this report was written here; nothing in the
edition was modified.

## SHA verification (all 4 match the task exactly)

- `2026-w51-pt-de.text.md` (51,606 B):
  `adf058a0e9c80f53d2bb0581d9764b34bfa9597debe60ef221e4b1bbd92211c8` ✓
- `Lucerna-VOL8.pdf` (9,430,379 B):
  `f3dbd0021ab5549264755b3ac8f25c19461c7b5a5801dd145ca63f3202178e2f` ✓
- `Lucerna-VOL8.web.pdf` (937,917 B):
  `b875ebfe83d3834636ccad5d45f308aaf822832dc08aa119e4746ba826f8349f` ✓
- `ABSTRACT.txt` (235 B, unchanged):
  `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d` ✓

## Round-4 fix verified (Q98 + P4 strip dates)

- Q98: `text.md:1229` reads
  `98. [B2] Satz vervollständigen — internações (internações = Krankenhausaufenthalt)` ✓.
  Printed P8 agrees verbatim: SVG `p8-avaliacao.svg` has
  `98. internações — internações = Krankenhausaufenthalt`, and the P8 card shows
  it in the answers column; `print.txt` contains `internações` 6×.
- Strip: text.md / print PDF / P4 SVG / P4 card all show
  `Sáb 05.12 — Portugal — Benfica 4 × 0 Nacional` and
  `Qua 02.12 — Brasileirão — Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem`,
  each on its own row. The only remaining `Dom 06.12` in the strip is the Copa
  final (correct — 6 Dec 2026 was a Sunday). The other 5 strip rows unchanged.
- Word-bank citation forms stay singular (`internação · linhagem · adesão · reforço`,
  P6 gloss box + exercise-D box) — as documented in FIX4-LOG, NOT a defect.
- Deliberate deviation accepted: `p8.py compare` keydiff=[98] only (see gates).

## Strip dates independently re-verified against the web (my own searches)

- **Benfica 4–0 Nacional — Saturday 5 December 2026**: OneFootball
  (published 2026-12-05T17:41:12Z, Estádio da Madeira, matchday 13),
  LiveScore ("Sat Dec 05 2026"), sportmetrics.org ("Saturday 5 December 2026,
  15:30 UTC"), Sporting Life (2026-12-05T15:30:00Z). `date -d 2026-12-05`
  = Saturday. Printed `Sáb 05.12` ✓.
- **Grêmio 1–0 Mirassol — Wednesday 2 December 2026**: Sportradar ("Wednesday,
  2 December 2026 … Matchday 38 … 1–0", Arena do Grêmio), OneFootball
  ("02/12/2026 (quarta-feira), às 21h30 … 38ª rodada … GRÊMIO 1 x 0 MIRASSOL",
  Gustavo Martins 22'/2ºT). `date -d 2026-12-02` = Wednesday. Printed
  `Qua 02.12` ✓.
- `date -d` also confirms: 2026-12-06 Sunday, 2026-12-21 Monday, 2026-12-25
  Friday, 2027-01-24 Sunday, 2026-12-16 Wed, 2026-12-17 Thu, 2026-12-18 Fri,
  2026-12-19 Sat, 2026-12-20 Sun, 2026-11-21 Sat, 2026-12-03 Thu,
  2026-12-09 Wed, 2026-11-30 Mon — all as printed.

## Gates re-run (all independent, current disk; core = core-pt on disk)

Core reference: `production/2026-w51/core-pt/svg/` (P8 sha
`aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`, the
restored version also used in round 4).

| Gate | Result |
|---|---|
| `p8.py extract` | noted set **150 of 150** |
| `p8.py compare` (core-p8 sha `aba91276…`) | **CLEAN** — missing=[] extra_count=0 uncertain=[] keydiff=[98] (Q98 deliberate plural, documented) |
| `freeze.py diff` (core vs edition) | added CJK = **6 × U+3000 only** (one per page P1–P6); P4 now **+35/−33** (was +33/−31 at fan-out: exactly the two date changes — added `Sáb 05.12` ×1, `Qua 02.12` ×1; removed `Dom 06.12` ×2); all other pages identical to round 4 (P1 +29/−27, P2 +33/−30, P3 +41/−39, P5 +38/−35, P6 +26/−24, P7 +44/−40, P8 +183/−199); added Latin strings **423** — all 321 distinct strings read in full: German explanation layer / glosses / re-wrap fragments / P8 German notes only, **no non-German leakage, no English** |
| `occlusion_audit.py` | **0 flags** (selftest OK, 6 classes fired; core 0; NEW vs core 0) |
| `boxtitle_check.py` | **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles, 237 body lines) |
| `spill_sweep.py` | **0 SPILL**, 71 OBSERVE (core: 68 OBSERVE, same below-threshold class; +3 are the extra German-note lines) |
| print vs web `pdftotext` | **48,683 bytes each, byte-identical** (plain and `-layout`, 102,336 bytes each) |
| P8 min font (PyMuPDF, fresh print PDF) | **10.125 pt** (floor 9.75 pt; = core's 10.125 pt); whole-doc min 10.125 pt |
| P8 true last answer baseline (SVG text nodes / PDF span origins, not flow cursor) | **2535.2 px** (Q39/Q118) / **1901.4 pt**; footer band starts 2580 px / 1935 pt — clear by ~45 px / ~34 pt; Q150 key span at y=1712.4 pt, well above the footer; all 150 key spans present (PDF answer-number lines 150/150, missing none) |
| P6 chart bars (SVG rect widths) | Covid 352.8 vs Outros 347.2 — ratio 1.0161 = 50.4/49.6 exactly; bars proportional |

Logs/scripts in
`hidden_files/w51/scratch-proof-pt-de-r5-dec08/` (`p8-extract.log`,
`p8-compare.log`, `p8-compare-r5.json`, `p8-keys-r5.json`, `freeze-diff.log`,
`freeze-diff-r5.json`, `freeze-added-strings-r5.txt`, `occlusion.log`,
`occlusion-r5.json`, `boxtitle.log`, `spill.log`, `spill-core.log`,
`key-in-article-r5.log`, `key_in_article_r5.py`,
`answers_key_compare_r5.py` (inline in `answers_key_compare_r5.log`),
`model-d2.log`, `p8-baseline.log`, `print.txt`, `web.txt`,
`print-layout.txt`, `web-layout.txt`).

## D2 boundary re-measured (CJK↔Latin, eaten space = defect)

Multiset diff of U+3000-bearing text nodes, core vs edition:

- P1–P6: exactly **one added bare U+3000 node each** (a standalone
  separator node); P7/P8: none added. Counts per page (core → edition):
  12/8/8/8/8/9/8/12 vs 13/9/9/9/9/10/8/12 — identical to rounds 3–4.
- Print-PDF text: eaten-space probe (`HINWEIS` directly glued to a letter):
  **0 occurrences**; `HINWEIS` count 5. Cards P2–P6 viewed: the space after
  `HINWEIS` renders visibly. No eaten space, no doubled space. **D2: pass.**

## Strict key-in-article check (re-implemented independently, all 150, no skips)

Method (own script `key_in_article_r5.py`): keys parsed from each file's own
Answers section (edition format `N. [LEVEL] TYPE — KEY (note)`; core format
`N. <key> — <note>`); body = text.md before the Answers header; lowercase,
accent-folded, digit-separator-normalised, tokenised; key must occur as a
contiguous token subsequence in the body.

- Edition keys: **149** (Q150 is the `✓` writing placeholder, not a key),
  misses **10**. Core keys: **149**, misses **13**. **Edition-only misses: NONE.**
- Edition misses, each adjudicated (all by design, none a true missing key):
  - Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`, Q76/77 `sairá`,
    Q78 `sairão`, Q79 `começará` — conjugated verb forms. The body holds other
    forms only (imperative `compare`, infinitive `(comparar)`; `receberam /
    recebe / recebeu`; `(anunciar)`; `sai / saem / saiu`; `começa / começam /
    começou`). The answer is the form the exercise asks the learner to produce.
  - Q138 `«Duna» vai estrear na quinta.`, Q139 `A covid subiu em dez estados.`,
    Q140 `O verão começará na segunda, 21.` — tense rewrites. The articles use
    the present (`«Duna» estreia na quinta, 17`; `a covid volta a subir`;
    `O verão começa na segunda, 21`); the rewritten future/past sentences do not
    occur verbatim, as the exercise design requires.
- Core-only misses Q134 `O Palmeiras venceu por 2 a 1.`, Q135 `A Mega tem
  mais de R$ 1 bilhão.`, Q137 `O Palmeiras venceu o Grêmio.` are artifacts
  of the core text.md export's column-interleaved line order: all three
  sentences occur contiguously in the edition body. Not a defect in either file.
- Key diffs edition vs core: **only Q98** (`internação` → `internações`) —
  the documented deliberate deviation.

## Same-class raw-key scan (Answers section vs printed P8 keys)

All 149 text.md answer keys vs the 150 printed P8 keys (`p8.py extract`):
**0 mismatches** for Q1–149. Q150 printed key is `✓` by design (writing
placeholder; model text printed in full below). `Texto modelo abaixo`:
**0 hits** in text.md. No other raw-key exposure.

## Full text read (1,333 lines, P1–P8 + all 150 answers)

- Portuguese articles, headlines, stems, keys: no spelling/grammar errors found;
  all 150 answers re-checked against stem + article (numbers 82/75 pts, 21 goals,
  65,706/5,850, 8,193, 50.4%/49.6%, R$ 691, +34%, 363k, 31.7k/8,147; dates and
  weekdays above). Spot-check of every answer group against its stem: Q1–15,
  Q16–28, Q29–46, Q47–64, Q65–82, Q83–100, Q101–112, Q113–132, Q133–150 —
  all correct, including matching exercises (Q25–28, Q52–55, Q141–144 letter
  assignments verified against the definition order on the page) and the
  Mega-da-Virada rule in Q123 (no sena → prize goes to the quina, B ✓) and the
  Advent wreath in Q126 (four candles — three purple, one pink, A ✓).
- German explanation layer read in full (glosses, instructions, type names —
  `Satz vervollständigen / Mehrfachauswahl / Wörter zuordnen / Sätze bilden /
  Richtig oder falsch / Umschreiben / Schreiben` — P7 teaching translations,
  reader-letter disclosures, `Und du?` prompts, all 150 answer notes, furniture):
  grammatical German throughout, no spelling errors.
- No non-German leakage in the printed layer: freeze added strings (321 distinct)
  all German/Portuguese-gloss/furniture; CJK scan of text.md + ABSTRACT + all
  SVGs finds only the 3 characters of the moth logo's internal SVG
  `<title>Lucerna 三色蛾</title>` on P1, inherited identically from core
  (not reader-visible text). 0 U+FFFD.
- Numbering: 1–150 continuous, no gaps/duplicates (p8 extract 150/150; Answers
  section 1–150).
- P7 `FRASES DA SEMANA`: all 8 quotes verbatim from this issue, pages correct
  (P1 ×2, P2, P3, P4, P5, P6, P7).
- P7 attribution check: A2/B1/B2 columns each end with their own exercises
  (101–104 / 105–108 / 109–112), `ERROS COMUNS` (4 items, all consistent with the
  articles), `A PALAVRA`, `CARTAS DOS LEITORES` (editor's example + German
  disclosure; VOL.7 letters not arrived, promise carried to VOL.9).
- Cross-page consistency: P1 day strip vs P3 (Lionel Richie Sat 19 Nubank Parque /
  Sun 20 Sala São Paulo; Slayer Thu 17; Roberto Carlos Fri 18); P4 day strip vs
  article (21 Nov 1–1, 2 Dec 0–0, 5–6 Dec Portugal, 6 Dec final + Grêmio 1–0
  Mirassol, 24 Jan 2027 Supercup); P5 `O PLANO DA ESPERA` dates vs article
  (Fuvest 26 Jan, Unesp 27 Jan, Enem 18 Jan 2027); P8 Rafael text vs articles.
  All consistent.
- Model text (Q150): **100 words** by the core's counting (101 whitespace tokens
  minus the standalone em-dash `—`); text.md model text identical to the
  printed model text in both the edition and core P8 SVGs.

## Facts re-checked (dates by `date -d`; events against live sources)

- Weekdays (`date -d`, America/Sao_Paulo): Mon 14 – Sun 20 Dec 2026; Wed 16, Thu 17,
  Fri 18, Sun 20, Mon 21, Fri 25, Sat 26, Fri 1 Jan 2027, Sun 24 Jan 2027, Tue 26 Jan
  2027, Wed 9 Dec, Thu 3 Dec, Sun 6 Dec, Mon 7 Dec, Mon 30 Nov, Thu 19 Nov, Sat 21
  Nov, Sun 29 Nov, Sun 13 Dec, Fri 4 Dec, Thu 1 Jul 2027, Wed 2 Dec, Fri 27 Nov,
  Fri 20 Nov — all as printed.
- Summer start `segunda, 21, às 17h50`: solstice 20:50 UTC 21 Dec 2026 =
  **17:50 BRT** (São Paulo UTC−3) — correct.
- Cinema (lead): sources diverge on `Vingadores` (AdoroCinema/Ulti: both films Thu
  17; Omelete/Foyer.digital: `Vingadores` Wed 16, `Duna` Thu 17, citing the Disney
  Brasil notice of 23/11 and a first UCI session at 00:01 on the 16th). The edition
  follows the Disney Brasil/Omelete version — a legitimate sourced position, already
  adjudicated in core-pt round 3 (FINAL); not re-litigated here. `Dunesday` as the
  phenomenon's name ✓; `Duna` pre-screenings Tue 15 ✓ (advance screenings 15–16/12).
- Primavera Sound São Paulo 2026, Interlagos, Sat 5 + Sun 6 Dec (Gorillaz, The
  Strokes, FKA twigs, Lily Allen) ✓; Ed Sheeran two shows Nubank Parque, Sat 5
  sold out, Sun 6 ✓; Djavan packed Pacaembu (Mercado Livre Arena) Sat 12 + Sun 13,
  celebrating 50 years ✓; Slayer Thu 17 Nubank Parque ✓; Lionel Richie Sat 19
  Nubank Parque ✓ (multiple December-agenda sources).
- All other facts as verified in core-pt round 3 (FINAL) and round 4 of this
  edition, spot-re-checked and unchanged: Copa final, Sandy & Junior residency,
  Mega da Virada, 13º/INSS/Bolsa Família, Fuvest/Unesp/Enem, InfoGripe 50.4% /
  8,193, Multishow nominations, Portugal cod/basket, Advent candles, Sócrates
  Brasileiro, Flamengo 9/10 titles, Supercup meetings. No new fact defect found.

## 8 cards viewed (post-fix render)

P1–P8, no overflow, overlap, truncation, orphan, wrong image, or footer
intrusion. P1 masthead + photo + quiz; P2 day strip + exercises 11–28, HINWEIS
space visible; P3 photo + TO-FILL visible in the article + exercises 29–46;
P4 day strip (corrected `Sáb 05.12` Benfica and `Qua 02.12` Grêmio–Mirassol rows
verified on the card) + exercises 47–64; P5 library photo + exercises 65–82;
P6 chart (bars proportional, verified above) + exercises 83–100, Q98 stem with
plural subject visible; P7 three level columns + Thomas Nast image +
`FRASES DA SEMANA` + `A PRÓXIMA SEMANA`; P8 exercises 113–150, model text in
full, Copacabana photo, RESPOSTAS 1–150, Q98 `98. internações — internações =
Krankenhausaufenthalt` and Q150 `150. ✓ Modelltext unten (100 Wörter)`
verified on the card, above the footer, nothing clipped.

## Notes (not defects, inherited from the FINAL core)

- P3 TO-FILL carried from core (`[TO-FILL: vencedores do Prêmio Multishow 2026,
  9 de dezembro]`): ceremony Wed 9 Dec, after the 7 Dec press time and this
  8 Dec build — honest placeholder, same class as ko-en's relegation-playoff
  TO-FILL. Fill at closing review.
- P7 A2 column repeats the «em»-with-date point (deliberate recapitulation,
  noted in core round 3). P3 «PALAVRAS DA MÚSICA» and P2 «Nota»-style boxes use
  «·» as list separator (established glossary-box style, noted in core round 2).
- Q56–59 comparatives compare goals to points (number-only practice, as core).
- P1 «(Página 2)» in EM POUCAS PALAVRAS wraps to its own line (as core round 1).
- P7 has a large white area mid-page under the B1/B2 columns (image column
  layout, as core). P4/P6 likewise carry the core's mid-page white areas.
- P7 B2 teaching example «Se o Palmeiras ganhar a Copa, é o quinto título.» is a
  grammar hypothetical (futuro do subjuntivo), not a factual claim; the final
  already happened (6 Dec) — inherited from core, not a defect.
- The single `VOL.7` hit in text.md (line 873) is the legitimate P7 reader-letter
  disclosure, not leakage.

## Files verified (SHA-256)

- `2026-w51-pt-de.text.md` (51,606 B):
  `adf058a0e9c80f53d2bb0581d9764b34bfa9597debe60ef221e4b1bbd92211c8`
- `Lucerna-VOL8.pdf` (9,430,379 B):
  `f3dbd0021ab5549264755b3ac8f25c19461c7b5a5801dd145ca63f3202178e2f`
- `Lucerna-VOL8.web.pdf` (937,917 B):
  `b875ebfe83d3834636ccad5d45f308aaf822832dc08aa119e4746ba826f8349f`
- `ABSTRACT.txt` (235 B):
  `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d`

**Verdict: FINAL — 0 issues.**
