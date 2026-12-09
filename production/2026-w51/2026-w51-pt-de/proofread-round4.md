# Proofread round 4 (independent) — 2026-w51-pt-de

**Verdict: FINAL — 0 issues.**

Independent proofreader, round 4, 2026-12-08. Fan-out of core-pt (round-3 FINAL,
2026-12-07). Target Portuguese, reader German. Fresh full re-proofread per SOP
§8 (not a re-check of the round-3 line only): SHA check, full text read (1,333
lines), all gates re-run, all 8 cards viewed, strict key-in-article check
re-implemented independently, facts re-checked, D2 boundary re-measured,
same-class raw-key scan of the whole Answers section. Only this report was
written here; nothing in the edition was modified.

## SHA verification (all 4 match the task exactly)

- `2026-w51-pt-de.text.md` (51,603 B):
  `36e57fea81145fa473205c5fd14a53b4d85ff6b6c72c5572487d62bac2738881` ✓
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42` ✓
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc` ✓
- `ABSTRACT.txt` (235 B):
  `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d` ✓

## Round-3 fix verified (Q150) + same-class scan of the whole Answers section

- `text.md:1333` now reads `150. ✓ Modelltext unten (100 Wörter)` ✓.
- Diff vs the pre-fix text.md (`scratch-fix-pt-de-q150-export-dec08/
  text.md.before-fix3`): **only line 1333 differs** (`1333c1333`, both files
  1,333 lines). No other line touched.
- `Texto modelo abaixo`: **0 hits** in the new text.md (was the only raw-key
  exposure).
- Printed P8 agrees verbatim: SVG `p8-avaliacao.svg` has `✓` + `Modelltext
  unten (100 Wörter)` on baseline y=2283.26 px, and `print.txt` contains
  `150. ✓ Modelltext unten (100 Wörter)`; verified on the P8 card as well
  (bottom-right answers column, above the footer, nothing clipped).
- Same-class scan (own script `answers_key_compare_r4.py` + `p8.py extract`,
  all 150 text.md answer lines vs printed P8 keys; `p8.py compare` keydiff
  is empty): **no other raw-key exposure**. The other 149 text.md keys match
  the printed keys exactly. The one apparent mismatch in the first
  comparison pass was a parser artifact of the `✓`-marker line itself
  (printed key for Q150 is `✓` by design); the full-line comparison shows
  text.md and the printed page identical.

## Round-2 fix re-verified (ABSTRACT "die Covid-Welle" — still in place)

- `ABSTRACT.txt` reads `... die Fuvest und die Covid-Welle; 150 Übungen
  (A2–B2) ...` — single line, 235 B, 0 ASCII double quotes, SHA as tasked.
- `Grippewelle` / `Grippe`: **0 hits** in ABSTRACT.txt, text.md, print
  PDF text, and all SVGs.

## Gates re-run (all independent, current disk; core = restored core-pt)

Core reference used: `production/2026-w51/core-pt/svg/` on disk — its P8
sha is `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`,
the KIT §4 correct version restored by the coordinator 2026-12-08 23:38 UTC.
All comparisons below use this restored core directly (no stale snapshot,
no second build-copy loaded in the same process).

| Gate | Result |
|---|---|
| `p8.py extract` | noted set **150 of 150** |
| `p8.py compare` (core-p8 sha `aba91276…`) | **CLEAN** — missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `freeze.py diff` (restored core vs edition) | added CJK = **6 × U+3000 only** (one per page P1–P6); added Latin strings **421** — all 319 distinct strings read in full: German explanation layer / glosses / re-wrap fragments / P8 German notes only, **no non-German leakage, no English** (English-word scan hits were false positives: German `in`, Portuguese grammar term `for`) |
| `occlusion_audit.py` | **0 flags** (selftest OK, 6 classes fired; core 0; NEW vs core 0) |
| `boxtitle_check.py` | **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles, 237 body lines) |
| `spill_sweep.py` | **0 SPILL**, 71 OBSERVE (all below-threshold, same class as core's) |
| print vs web `pdftotext` | **48,680 bytes each, byte-identical** (plain and `-layout`, 102,333 bytes each) |
| P8 min font (PyMuPDF, fresh print PDF) | **10.125 pt** (floor 9.75 pt; = core's 10.125 pt); whole-doc min 10.125 pt |
| P8 true last answer baseline (SVG text nodes / PDF span origins, not flow cursor) | **2535.2 px** (Q39/Q118) / **1901.4 pt**; footer band starts 2580 px / 1935 pt — clear by ~45 px / ~34 pt; Q150 key span at y=1712.4 pt, well above the footer; all 150 key spans present |
| P6 chart bars (SVG rect widths) | Covid 352.8 vs Outros 347.2 — ratio 1.0161 = 50.4/49.6 exactly; bars proportional |

Logs/scripts in
`hidden_files/w51/scratch-proof-pt-de-r4-dec08/` (`p8-extract.log`,
`p8-compare.log`, `p8-compare-r4.json`, `p8-keys-r4.json`, `freeze-diff.log`,
`freeze-diff-r4.json`, `freeze-added-strings.txt`, `occlusion.log`,
`boxtitle.log`, `spill.log`, `key-in-article-r4.log`,
`key-in-article-core-r4.log`, `key_in_article_r4b.py`,
`key-in-article-r4-summary.log`, `answers_key_compare_r4.py`,
`answers_key_compare_r4.log`, `dates-r4.log`, `print.txt`, `web.txt`,
`print-layout.txt`, `web-layout.txt`).

## D2 boundary re-measured (CJK↔Latin, eaten space = defect)

Multiset diff of U+3000-bearing text nodes, restored core vs edition:

- P1–P6: exactly **one added bare U+3000 node each** (a standalone
  separator node); P7/P8: none added. Counts per page (core → edition):
  13/9/9/9/9/10/8/12 vs 12/8/8/8/8/9/8/12 — identical to round 3.
- Print-PDF text: eaten-space probe (`HINWEIS` directly glued to a letter):
  **0 occurrences**; `HINWEIS` count 5. Cards P2–P6 viewed: the space after
  `HINWEIS` renders visibly. No eaten space, no doubled space. **D2: pass.**

## Strict key-in-article check (re-implemented independently, all 150, no skips)

Method (own script `key_in_article_r4b.py`): keys parsed from each file's own
Answers section with balanced-paren note stripping; body = text.md before
the Answers header; lowercase, accent-folded, digit-separator-normalised,
tokenised; key must occur as a contiguous token subsequence in the body.
Same method run on core-pt's text.md for comparison (core keys parsed from
its own `## Avaliação e respostas` section, format `N. <key> — <note>`).

- Edition keys: **150, misses 11**. Core keys: **150, misses 14**. Key sets
  **identical 150/150**. **Edition-only misses: NONE.**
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
  - Q150 `Modelltext unten` — writing placeholder; the model text itself is
    printed in full below the key line, which prints `✓` by design.
- Core-only misses Q134 `O Palmeiras venceu por 2 a 1.`, Q135 `A Mega tem
  mais de R$ 1 bilhão.`, Q137 `O Palmeiras venceu o Grêmio.` are artifacts
  of the core text.md export's column-interleaved line order: all three
  sentences occur contiguously in the edition body (Q134 at text.md:851,
  Q135 via the P8 word bank at :975 `a mega / tem / mais de r$ 1 bilhão`,
  Q137 at :43 and :417). Not a defect in either file.

## Full text read (1,333 lines, P1–P8 + all 150 answers)

- Portuguese articles, headlines, stems, keys: no spelling/grammar errors found;
  all 150 answers re-checked against stem + article (numbers 82/75 pts, 21 goals,
  65,706/5,850, 8,193, 50.4%/49.6%, R$ 691, +34%, 363k, 31.7k/8,147; dates and
  weekdays below). Spot-check of every answer group against its stem: Q1–15,
  Q16–28, Q29–46, Q47–64, Q65–82, Q83–100, Q101–112, Q113–132, Q133–150 —
  all correct, including matching exercises (Q25–28, Q52–55, Q141–144 letter
  assignments verified against the definition order on the page).
- German explanation layer read in full (glosses, instructions, type names —
  `Satz vervollständigen / Mehrfachauswahl / Wörter zuordnen / Sätze bilden /
  Richtig oder falsch / Umschreiben / Schreiben` — P7 teaching translations,
  reader-letter disclosures, `Und du?` prompts, all 150 answer notes, furniture):
  grammatical German throughout, no spelling errors. `Schreiben` is the correct
  German label for the writing exercise (not a leak). Photo captions correctly
  translated (Washoe Theater, Roberto Carlos Budapest 2021, library, Thomas Nast,
  Copacabana 1927–1933).
- No non-German leakage in the printed layer: freeze added strings (319 distinct)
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
- Model text (Q150): 100 words by the core's counting (101 whitespace tokens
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
- All other facts as verified in core-pt round 3 (FINAL) and round 2 of this
  edition, spot-re-checked and unchanged: Copa final, Sandy & Junior residency,
  Mega da Virada, 13º/INSS/Bolsa Família, Fuvest/Unesp/Enem, InfoGripe 50.4% /
  8,193, Multishow nominations, Portugal cod/basket, Advent candles, Sócrates
  Brasileiro, Flamengo 9/10 titles, Supercup meetings. No new fact defect found.

## 8 cards viewed (post-fix render)

P1–P8, no overflow, overlap, truncation, orphan, wrong image, or footer
intrusion. P1 masthead + photo + quiz; P2 day strip + exercises 11–28, HINWEIS
space visible; P3 photo + TO-FILL visible in the article + exercises 29–46;
P4 day strip + exercises 47–64; P5 library photo + exercises 65–82; P6 chart
(bars proportional, verified above) + exercises 83–100; P7 three level columns +
Thomas Nast image + `FRASES DA SEMANA` + `A PRÓXIMA SEMANA`; P8 exercises
113–150, model text in full, Copacabana photo, RESPOSTAS 1–150, Q150
`150. ✓ Modelltext unten (100 Wörter)` verified on the card, above the footer,
nothing clipped.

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

- `2026-w51-pt-de.text.md` (51,603 B):
  `36e57fea81145fa473205c5fd14a53b4d85ff6b6c72c5572487d62bac2738881`
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42`
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc`
- `ABSTRACT.txt` (235 B):
  `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d`

**Verdict: FINAL — 0 issues.**
