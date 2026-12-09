# Proofread round 3 (independent) — 2026-w51-pt-de

**Verdict: NOT FINAL — 1 issue.**

Independent proofreader, round 3, 2026-12-08. Fan-out of core-pt (round-3 FINAL,
2026-12-07). Target Portuguese, reader German. Fresh full re-proofread per SOP
§8 (not a re-check of the round-2 word only): SHA check, full text read (1,333
lines), all gates re-run, all 8 cards viewed, strict key-in-article check
re-implemented independently, facts re-checked against live sources, D2
boundary re-measured. Only the report is written here; nothing in the edition
was modified.

## SHA verification (all 4 match the task exactly)

- `2026-w51-pt-de.text.md` (51,640 B):
  `fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c` ✓
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42` ✓
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc` ✓
- `ABSTRACT.txt` (235 B):
  `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d` ✓

## Issue 1 — text.md:1333 exposes the raw Portuguese registry key for Q150 (export layer; PDF itself is correct)

- **Location:** `2026-w51-pt-de.text.md:1333` (Answers section, last line):
  `150. [B1] Schreiben — Texto modelo abaixo (Modelltext unten (100 Wörter))`
- **Problem:** the raw Portuguese registry key `Texto modelo abaixo` is exposed
  to German readers, and the `✓` marker is missing. The printed P8 (both PDFs
  and the SVG) is correct: `150. ✓ Modelltext unten (100 Wörter)` (print.txt
  line 2650; SVG `p8-avaliacao.svg`, baseline y=2283.26 px). The core's
  text.md:1984 has the correct form for its own language:
  `150. ✓ Texto modelo abaixo (100 palavras)`.
- **Root cause (same class as the pt-ja defect found in pt-ja round 2):** the
  fan-out export (`export_text_fanout.py`) prints all 150 answers uniformly as
  `{n}. [{level}] {type} — {key}`, with no open-question branch; the registry
  key for Q150 is the internal placeholder `Texto modelo abaixo`, while the
  printed key is `✓` by design (the RESPOSTAS header promises
  `Das ✓ markiert die offene Frage.`).
- **Why it matters:** the text.md is the site body (readers and search engines
  see it, per repo AGENTS.md); a German reader meets unexplained Portuguese
  `Texto modelo abaixo` where the printed page shows `✓ Modelltext unten`.
- **Fix:** change text.md:1333 to `150. ✓ Modelltext unten (100 Wörter)`
  (the export must apply the open-question branch for Q150). Re-export only;
  no SVG/PDF rebuild is needed for this line (PDFs already correct), but per
  SOP §8 the fix still requires a fresh full proofread round afterwards, and
  the text.md SHA must be re-pinned at insert time.

## Same-class scan of the Answers section (all 150 lines, no other exposure)

Independent comparison script (`answers_key_compare.py`): parsed all 150
text.md answer keys and compared each against the printed P8 keys extracted
by `p8.py extract --json` from the edition SVG.

- text.md answer lines parsed: **150, numbers 1–150 continuous**.
- Mismatches text.md-key vs printed-key: **exactly 1 — Q150 only**
  (text.md `Texto modelo abaixo` vs printed `✓`). The other 149 keys match
  the printed keys exactly (numbers, letters, verb forms, composed sentences,
  tense rewrites). No other raw-key exposure in the Answers section.

## Round-2 fix re-verified (ABSTRACT "die Covid-Welle" — confirmed fixed)

- `ABSTRACT.txt` now reads `... die Fuvest und die Covid-Welle; 150 Übungen
  (A2–B2) ...` — single line, 235 B, 0 ASCII double quotes, SHA as tasked.
- `Grippewelle`: **0 hits** in ABSTRACT.txt, text.md, both PDFs, all SVGs
  (only occurrence in the whole edition directory is the FIX2-LOG.md fix
  record itself, which documents the old wording — a history record, not a
  deliverable; this report's own quotation likewise).
- `Grippe` in the edition text: 0 times (only `InfoGripe` as the bulletin
  name); P6 is the covid story, as the abstract now says.

## Gates re-run (all independent, current disk)

Core reference used: the builder's core-rebuild snapshot
`scratch-fanout-pt-de-dec08/core-rebuild/svg/` (P8 sha `aba91276…`, the KIT
§4 correct build-2 reference). Note: `core-pt/svg/p8-avaliacao.svg` on disk
is currently sha `2e39c005…` (the stale standalone-run artifact named in the
KIT, mtime 2026-12-08 23:22 UTC) — per the task note this is an old snapshot,
not re-raised; all comparisons below use the core-rebuild reference.

| Gate | Result |
|---|---|
| `p8.py extract` | noted set **150 of 150** |
| `p8.py compare` (core-p8 = core-rebuild, sha `aba91276…`) | **CLEAN** — missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `freeze.py diff` (core-rebuild vs edition) | added CJK = **6 × U+3000 only** (one per page P1–P6); added Latin strings **421** — all 319 distinct strings read in full: German explanation layer / glosses / re-wrap fragments / P8 German notes only, **no non-German leakage, no English** |
| `occlusion_audit.py` | **0 flags** (selftest OK, 6 classes fired; core 0; NEW vs core 0) |
| `boxtitle_check.py` | **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles, 237 body lines) |
| `spill_sweep.py` | **0 SPILL**, 71 OBSERVE (all below-threshold, same class as core's) |
| print vs web `pdftotext` | **48,680 bytes each, byte-identical** (plain and `-layout`) |
| P8 min font (PyMuPDF, fresh print PDF) | **10.125 pt** (floor 9.75 pt; = core's 10.125 pt); whole-doc min 10.125 pt |
| P8 true last answer baseline (SVG text nodes / PDF span origins, not flow cursor) | **2535.2 px** (Q39/Q118) / **1901.4 pt**; footer band starts 2580 px / 1935 pt — clear by ~45 px / ~34 pt; Q150 key span at y=1712.4 pt, well above the footer; all 150 key spans present |
| P6 chart bars (SVG rect widths) | Covid 352.8 vs Outros 347.2 — ratio 1.0161 = 50.4/49.6 exactly; bars proportional |

Logs/scripts in
`hidden_files/w51/scratch-proof-pt-de-r3-dec08/` (`p8-extract.log`,
`p8-compare.log`, `p8-keys-r3.json`, `freeze-diff.log`,
`freeze-diff-r3.json`, `freeze-added-strings.txt`, `occlusion.log`,
`boxtitle.log`, `spill.log`, `key-in-article-r3.log`,
`key-in-article-core-r3.log`, `key_in_article_r3.py`,
`answers_key_compare.py`, `answers_key_compare2.log`, `d2_check.py`,
`d2_check.log`, `p8_baseline.py`, `p8_baseline.log`, `dates-r3.log`,
`print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt`).

## D2 boundary re-measured (CJK↔Latin, eaten space = defect)

The 6 added U+3000 separators (one per page P1–P6) were located by diffing
core-rebuild vs edition SVG text-node multisets (`d2_check.py`):

- P1: masthead/kicker separators (`JEDE WOCHE…` ↔ `TEXTE UND…`,
  `PORTUGIESISCHE WOCHENZEITUNG` ↔ `VOL.8` ↔ `DAS KINO` ↔ `DAS 13. GEHALT`
  ↔ `DIE MEGA DA VIRADA`, `PORTUGIESISCHER TEXT` ↔ `DEUTSCHE ERKLÄRUNGEN…`).
- P2–P6: one each after the `HINWEIS` box label, before the glossary line
  (`parcela — …`, `dupla — …`, `penta — …`, `vestibular — …`,
  `internação — …`). (P7/P8 have no added U+3000; their footer separators
  are inherited from core.)
- Print-PDF text: all 5 `HINWEIS` lines read `HINWEIS <gloss>` with the space
  present; eaten-space probe (`HINWEIS` directly glued to a letter):
  **0 occurrences**. Cards P2–P6 viewed: the space after `HINWEIS` renders
  visibly. No eaten space, no doubled space. **D2: pass.**

## Strict key-in-article check (re-implemented independently, all 150, no skips)

Method (own script `key_in_article_r3.py`): keys parsed from each file's own
Answers section; body = text.md before the `RESPOSTAS` line; lowercase,
accent-folded, digit-separator-normalised (65.706 → 65706, 7,5 → 75), tokenised;
key must occur as a contiguous token subsequence in the body. Same method run
on core-pt's text.md for comparison (core keys parsed from its own RESPOSTAS
section, format `N. <key> — <note>`, column-interleaved order).

- Edition keys: **150, misses 11**. Core keys: **150, misses 12**. Key sets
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
  - Q150 `Texto modelo abaixo` — writing placeholder; the model text itself is
    printed in full below the key line, which prints `✓` by design. (This is
    the same Q150 whose text.md export line is Issue 1 above; the key itself
    is not missing from the edition, only its export rendering is wrong.)
- Core's one extra miss, Q137 `O Palmeiras venceu o Grêmio.`, is an artifact of
  the core text.md export's column-interleaved line order (the sentence's tokens
  are split across interleaved columns in the export); the sentence is in the
  core's P1 lead and in this edition's body contiguously. Not a defect in
  either file.

## Full text read (1,333 lines, P1–P8 + all 150 answers)

- Portuguese articles, headlines, stems, keys: no spelling/grammar errors found;
  all 150 answers re-checked against stem + article (numbers 82/75 pts, 21 goals,
  65,706/5,850, 8,193, 50.4%/49.6%, R$ 691, +34%, 363k, 31.7k/8,147; dates and
  weekdays below).
- German explanation layer read in full (glosses, instructions, type names —
  `Satz vervollständigen / Mehrfachauswahl / Wörter zuordnen / Sätze bilden /
  Richtig oder falsch / Umschreiben / Schreiben` — P7 teaching translations,
  reader-letter disclosures, `Und du?` prompts, all 150 answer notes, furniture):
  grammatical German throughout, no spelling errors. `Schreiben` is the correct
  German label for the writing exercise (not a leak). Photo captions correctly
  translated (Washoe Theater, Roberto Carlos Budapest 2021, library, Thomas Nast,
  Copacabana 1927–1933).
- No non-German leakage in the printed layer: English-word scan of text.md hits
  only export metadata (`## Answers`, header lines) and the band name
  `The Strokes`; 0 U+FFFD.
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
  minus the standalone em-dash `—`), byte-identical to the core model text.

## Facts re-checked (dates by `date -d`; events against live sources)

- Weekdays (`date -d`, America/Sao_Paulo): Mon 14 – Sun 20 Dec 2026; Wed 16, Thu 17,
  Fri 18, Sun 20, Mon 21, Fri 25, Sat 26, Fri 1 Jan 2027, Sun 24 Jan 2027, Tue 26 Jan
  2027, Wed 9 Dec, Thu 3 Dec, Sun 6 Dec, Mon 7 Dec, Mon 30 Nov, Thu 19 Nov, Sat 21
  Nov, Sun 29 Nov, Sun 13 Dec, Fri 4 Dec, Wed 1 Jul 2027, Wed 2 Dec — all as printed.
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
  layout, as core).
- P7 B2 teaching example «Se o Palmeiras ganhar a Copa, é o quinto título.» is a
  grammar hypothetical (futuro do subjuntivo), not a factual claim; the final
  already happened (6 Dec) — inherited from core, not a defect.
- The single `VOL.7` hit in text.md (line 873) is the legitimate P7 reader-letter
  disclosure, not leakage.

## Files verified (SHA-256)

- `2026-w51-pt-de.text.md` (51,640 B):
  `fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c`
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42`
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc`
- `ABSTRACT.txt` (235 B):
  `c5d626994fdf3840bf888bc6f3f2b2247fdfcdd14bd19ada7c939e73677ec87d`

**Verdict: NOT FINAL — 1 issue.**
