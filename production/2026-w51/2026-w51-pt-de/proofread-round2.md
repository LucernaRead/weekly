# Proofread round 2 (independent) — 2026-w51-pt-de

**Verdict: NOT FINAL — 1 issue.**

Independent proofreader, round 2, 2026-12-08. Fan-out of core-pt (round-3 FINAL,
2026-12-07). Target Portuguese, reader German. Full re-do per SOP §8: SHA check,
full text read (1,333 lines), all gates re-run, all 8 cards viewed, strict
key-in-article check re-implemented independently, facts re-checked against live
sources. Only the report is written here; nothing in the edition was modified.

## SHA verification (all 4 match the task exactly)

- `2026-w51-pt-de.text.md` (51,640 B):
  `fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c` ✓
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42` ✓
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc` ✓
- `ABSTRACT.txt` (235 B):
  `52d9782828ce661f831b501c1c0255a7a8aca903aa6b9a53c820b09eba8cbb1d` ✓

## Issue 1 — ABSTRACT.txt calls the covid story a flu wave (German layer, factual)

- **Location:** `ABSTRACT.txt`, full text:
  `Lucerna VOL.8 — Portugiesisch für deutschsprachige Leser: Kino (Avengers, Dune),
  das 13. Gehalt, die Mega da Virada, die Fuvest und die Grippewelle; 150 Übungen
  (A2–B2) mit allen Antworten auf Seite 8. 14. bis 20. Dezember 2026.`
- **Problem:** `die Grippewelle` = flu/influenza wave. The issue's P6 is about
  covid, not flu: headline «A covid volta a subir», and the core abstract says
  «a volta da covid». The word `Grippe` appears nowhere else in the edition; the
  only `gripe` in the core is the bulletin name `InfoGripe`. Influenza appears in
  the issue only as one example disease in the Enem re-sit eligibility list (P5).
  The abstract therefore mislabels a main topic to German readers (and to search
  engines, since the abstract feeds frontmatter/SEO).
- **Fix:** replace `die Grippewelle` with `die Covid-Welle` (or `der Covid-Anstieg` /
  `die Rückkehr von Covid`). One word in `ABSTRACT.txt`; the frontmatter abstract
  at insert time must match the corrected text. No other file needs changing for
  this issue; per SOP §8 the fix still requires a rebuild + a fresh full
  proofread round.

## Q150 fix re-verified (F1 — confirmed fixed, no recurrence)

- Fresh print PDF text: `150. ✓ Modelltext unten (100 Wörter)` (print.txt:853);
  web PDF identical line. Old defect line `150. Texto modelo abaixo — …`:
  **0 hits** in print, web, SVG and text.md.
- SVG `p8-avaliacao.svg`: `150. ` + `✓` + ` Modelltext unten (100 Wörter)` at
  baseline y=2283.26 (same elements as core's Q150, core y=2491.16 — different
  column position only, German notes are shorter).
- P8 card viewed: `150. ✓ Modelltext unten (100 Wörter)` visible at the bottom
  of the answers column, above the footer, nothing clipped.
- Model text (Q150) is 100 words by the core's counting (101 whitespace tokens
  minus the standalone em-dash `—`), byte-identical to the core model text
  (freeze diff shows no added/removed strings for it).

## Gates re-run (all independent, current disk)

| Gate | Result |
|---|---|
| `p8.py extract` | noted set **150 of 150** |
| `p8.py compare` (core-p8 = **current disk** `core-pt/svg/p8-avaliacao.svg`, sha `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`) | **CLEAN** — missing=[] extra_count=0 uncertain=[] keydiff=[] |
| `freeze.py diff` (current disk core SVG vs edition SVG) | added CJK = **6 × U+3000 only** (one per page P1–P6, standalone `<text>　</text>` separator elements, same class as core's 73); added Latin strings **421** — all 368 distinct strings read in full: German explanation layer / German glosses / re-wrap fragments only, **no non-German leakage, no English** |
| `occlusion_audit.py` | **0 flags** (selftest OK, 6 classes fired; core 0; NEW vs core 0) |
| `boxtitle_check.py` | **0 DEFECT**, 0 OBSERVE, 0 marginal (20 titles, 237 body lines) |
| `spill_sweep.py` | **0 SPILL**, 71 OBSERVE (all below-threshold, same class as core's) |
| print vs web `pdftotext` | **48,680 bytes each, byte-identical** (plain and `-layout`) |
| P8 min font (PyMuPDF, fresh print PDF) | **10.125 pt** (floor 9.75 pt; = core's 10.125 pt); whole-doc min 10.125 pt |
| P8 true last answer baseline (SVG text nodes / PDF span origins, not flow cursor) | **2535.2 px** (Q39/Q118) / **1901.4 pt**; footer at 2624 px / 1968 pt; footer band starts 2580 px — clear by ~45 px |
| P6 chart bars (SVG rect widths) | Covid 352.8 vs Outros 347.2 — ratio 1.0161 = 50.4/49.6 exactly; bars proportional |

Logs/scripts in
`hidden_files/w51/scratch-proof-pt-de-r2-dec08/` (`p8-extract.log`,
`p8-compare.log`, `freeze-diff.log`, `freeze-diff-r2.json`,
`freeze-added-strings.txt`, `occlusion.log`, `boxtitle.log`, `spill.log`,
`key-in-article-r2.log`, `key_in_article_r2.py`, `dump-reg-pt-de.log`,
`print.txt`, `web.txt`).

## Strict key-in-article check (re-implemented independently, all 150, no skips)

Method (own script `key_in_article_r2.py`): keys parsed from each file's own
Answers section; body = text.md before the `RESPOSTAS` line; lowercase,
accent-folded, digit-separator-normalised (65.706 → 65706, 7,5 → 75), tokenised;
key must occur as a contiguous token subsequence in the body. Same method run on
core-pt's text.md for comparison (core keys parsed from its own RESPOSTAS
section, format `N. <key> — <note>`).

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
    printed in full below the key line, which prints `✓` by design.
- Note vs the builder's count (13 misses): my token-aware check finds 7 further
  keys present in the body that the builder listed as misses — Q44/Q45/Q135 in
  their own exercise word banks (P3/P8 `sandy & junior / voltam / em julho`,
  `a quarta vela / é / roxa`, `a mega / tem / mais de r$ 1 bilhão`), Q133 in the
  P7 teaching example (`o 13º chega na sexta, 18`), Q136/Q137 in article prose
  (P3 `o Natal é na sexta, 25 de dezembro`; P1 `o Palmeiras venceu o Grêmio por
  2 a 1`), Q81/82 `Falso` in the P6 exercise header `VERDADEIRO OU FALSO?`.
  These are real presences under the stated body rule, so the edition's miss
  count is 11, not 13. Either way the conclusion is the same: zero edition-only
  misses, zero true missing keys.
- Core's one extra miss, Q137 `O Palmeiras venceu o Grêmio.`, is an artifact of
  the core text.md export's column-interleaved line order (the sentence's tokens
  are split across interleaved columns in the export); the sentence is in the
  core's P1 lead. Not a defect in either file.

## Full text read (1,333 lines, P1–P8 + all 150 answers)

- Portuguese articles, headlines, stems, keys: no spelling/grammar errors found;
  all 150 answers re-checked against stem + article (numbers 82/75 pts, 21 goals,
  65,706/5,850, 8,193, 50.4%/49.6%, R$ 691, +34%, 363k, 31.7k/8,147; dates and
  weekdays below).
- German explanation layer read in full (glosses, instructions, type names
  — `Satz vervollständigen / Mehrfachauswahl / Wörter zuordnen / Sätze bilden /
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

## Facts re-checked (dates by `date -d`; events against live sources)

- Weekdays: Mon 14 – Sun 20 Dec 2026; Wed 16, Thu 17, Fri 18, Sun 20, Mon 21,
  Fri 25, Sat 26, Fri 1 Jan 2027, Sun 24 Jan 2027, Tue 26 Jan 2027, Wed 9 Dec,
  Thu 3 Dec, Sun 6 Dec, Mon 7 Dec, Mon 30 Nov, Thu 19 Nov, Sat 21 Nov — all as
  printed.
- Summer start `segunda, 21, às 17h50`: solstice is 20:50 UTC 21 Dec 2026 =
  **17:50 BRT** (São Paulo UTC−3) — correct.
- Copa do Brasil final: Palmeiras 2–1 Grêmio, Sun 6 Dec 2026, Mané Garrincha,
  first single-match final, Flaco López + Jhon Arias first half, Wallace
  descontou second half, Palmeiras down to ten (Vitor Roque sent off), 67,072
  attendance («mais de 67 mil»), 5th title (1998/2012/2015/2020), level with
  Grêmio and Flamengo on 5, Cruzeiro 6 — confirmed (palmeiras.com.br, CBF,
  VAVEL, CONMEBOL TV).
- Sandy & Junior residency «Nada É Por Acaso»: 6 nights Nubank Parque
  1/3/9/11/23/25 July 2027, 363k simultaneous in the virtual queue, pre-sale
  sold out in under two hours, 6 extra dates (29/31 July Nubank Parque;
  24/26/30 Sept + 2 Oct MorumBIS), 20 years after the duo ended, «Nossa
  História» 2019 — confirmed (Ticketmaster, Wikipedia, Omelete).
- Mega da Virada: draw Fri 1 Jan 2027, 11h, Espaço da Sorte, first time moved
  off 31 Dec; prize over R$ 1 billion, does not accumulate (goes to quina);
  exclusive sales from Wed 16 Dec; bets until 22h 31 Dec; simple bet R$ 6,00
  — confirmed (Caixa calendar via multiple sources).
- `Reign in Blood` 40 years (1986 → 2026) ✓; Sócrates died 4 Dec 2011, 15 years
  in 2026 ✓; Advent Sundays 29 Nov / 6 / 13 / 20 Dec 2026 ✓; Flamengo 10th
  title by club count incl. Copa União 1987, 9 official (STF recognises Sport
  as sole 1987 champion) ✓; Supercup meetings Flamengo × Palmeiras twice, one
  win each (2021, 2023) ✓.

## 8 cards viewed (post-fix render)

P1–P8, no overflow, overlap, truncation, orphan, wrong image, or footer
intrusion. P1 masthead + photo + quiz; P2 day strip + exercises 11–28; P3 photo
+ TO-FILL visible in the article + exercises 29–46; P4 day strip + exercises
47–64; P5 library photo + exercises 65–82; P6 chart (bars proportional, verified
above) + exercises 83–100; P7 three level columns + Thomas Nast image +
`FRASES DA SEMANA` + `A PRÓXIMA SEMANA`; P8 exercises 113–150, model text in
full, Copacabana photo, RESPOSTAS 1–150, Q150 `✓` verified on the card.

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

## Files verified (SHA-256)

- `2026-w51-pt-de.text.md` (51,640 B):
  `fb7a3f3b27f9612d1204663a9fe247c539d666d3843aaa1f050056ec2f1f006c`
- `Lucerna-VOL8.pdf` (9,430,376 B):
  `21ab40c913a28ffee95add0a45dc1aa924da389dcd1fc2374f099f9a574d3c42`
- `Lucerna-VOL8.web.pdf` (937,923 B):
  `9ca92e5f31d340069713cdd932b7e7f0b98e275bfb6095303d6a79159de2a8fc`
- `ABSTRACT.txt` (235 B):
  `52d9782828ce661f831b501c1c0255a7a8aca903aa6b9a53c820b09eba8cbb1d`

**Verdict: NOT FINAL — 1 issue.**
