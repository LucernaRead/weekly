# Proofread — round 2 (independent, 2026-12-08)

Edition `2026-w51-pt-es` (target pt, reader es), VOL.8, week Dec 14–20, 2026.
Independent round-2 proofread on the RENDERED product (SHAs below).
Method: full read of `2026-w51-pt-es.text.md` (1333 lines) end to end, all 8 cards
viewed, all gates re-run on the shipped artifacts, key-in-article check redone
independently for all 150 keys, facts/dates re-verified (`date -d` + web sources),
core-vs-edition multiset diff, map (203 entries) scanned for leakage.

## SHA verification (all 4 match the task sheet — checked first, before any work)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-es.text.md` | 53,025 | `58bc5bdf…c60ead` ✓ |
| `Lucerna-VOL8.pdf` (print) | 9,429,425 | `b6610177…deb137a` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 936,818 | `a386bd8f…1c502` ✓ |
| `ABSTRACT.txt` | 444 | `a14ea964…76b576` ✓ |

## Gates re-run (all on the shipped artifacts)

| gate | result |
|---|---|
| `freeze.py diff` vs true core (`scratch-fanout-pt-es-dec08/core-rebuild/svg`) | rc=0. P1–P7 balanced translation churn (+28/−26, +29/−29, +37/−38, +29/−29, +33/−33, +22/−22, +36/−38); P8 +186/−189, balanced. Added CJK = 1 (U+3000, same as pt-en/pt-de). All P8 removed strings are PT answer notes, all added strings their ES translations with identical keys (verified pair by pair from `freeze-true.json`). |
| `freeze.py diff` vs shipped core SVG | rc=0. P1–P7 identical to above; P8 +234/−105 (known stale shipped core p8 SVG inflation — NOT re-raised here per task brief; core p8 SVG sha on disk `aba91276…` matches the coordinator-verified value). |
| `p8.py extract` (edition P8 SVG) | noted set 150/150, rc=0. |
| `p8.py compare` vs true core P8 | **CLEAN**, missing=[], extra_count=0, keydiff=[150] (see Issue 1 — the keydiff is the visible symptom). |
| `occlusion_audit.py` | selftest OK (all 6 classes fired), **0 flags**, rc=0. |
| `boxtitle_check.py` | 20 titles, 226 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal, rc=0. |
| `spill_sweep.py` | 31 boxes, 68 candidates, **0 SPILL**, 68 OBSERVE, rc=0. |
| `pdftotext` print vs web | byte-identical, 50,075 bytes each. |
| P8 true last baseline (SVG text-node max y, excl. footer 2624; PDF span origins, excl. footer 1968) | SVG 2554.37 / PDF 1915.78 pt, last span `114. A — El 13.º se paga en dos cuotas: noviembre y diciembre.` Clearance to footer rule 31.22 PDF pt. Q150 baseline SVG 2491.16. Min font whole doc 10.125 pt (floor 9.75 pt). |
| D2 | `→ ___` ×7 in print text, all with spaces; only unspaced `→` are the `A2→B1` / `A2→B2` level badges (by design, same as core). No glued tokens. |

## F1–F3 re-verification (all confirmed correct)

- **F1 — P8 bridge.** SVG `p8-avaliacao.svg`: two text nodes, y=531.62 `Pregunta abierta (sin respuesta única); el` + y=561.35 `modelo, de 100 palabras, está abajo.` (20.5pt). 2 lines as claimed; P8 image/answers flow ends unchanged (P8 last baseline 2554.37, clearance 31.22 pt). Model text word count re-counted: 100 words excluding the standalone em dash (`—`), so `(100 palabras)` is correct.
- **F2 — match_set instr.** `Relaciona cada palabra` is a single text node in `p2-vida.svg` (x=1635.5), `p4-esporte.svg` (x=734.5), `p8-avaliacao.svg` (x=1185.0), all 19.5pt. Measured on the rendered print PDF: ends 15.1 pt inside the column right edge on all three pages (P2 col 1079.6–1396.5, P4 col 403.9–720.8, P8 col 741.8–1058.6). No overflow.
- **F3 — P8 answer notes.** All 9 shortened notes print as single `N. KEY — note` lines in the P8 SVG (Q13, Q15, Q23, Q32, Q80, Q89, Q98, Q104, Q116 — each found as exactly one text node). Meanings checked against the core notes in `freeze-true.json`: no information lost (Q13 `Imposto de Renda` → `IR` is the standard abbreviation; Q98/Q104/Q116 shortenings preserve all facts).

## Full-text read + Spanish-layer check

- Read the full `.text.md` end to end (P1–P8 + 150 answers). Portuguese article text, headlines, stems, keys: no spelling/accent/punctuation defects found; 8/8 `FRASES DA SEMANA` quotes verbatim from this issue's own articles with correct page attributions.
- Spanish explanation layer read as Spanish (not via the map): bridges, glosses, instr labels (`Completa / Construye / Reescribe / Escribe / Responde / Relaciona cada palabra`), type names (`Completar la frase / Opción múltiple / Relacionar las palabras / Construir la frase / Verdadero o falso / Reescribir / Redacción`), E VOCÊ? boxes, P7 Readers' Corner + disclosure, P8 bridge, ANSWERS subtitle, `— Página N —`, footers — all natural Spanish.
- Map scan (203 entries, independent script): 0 identity pairs; heuristic scan for PT/EN/DE/NL markers in target strings returned 37 hits, all false positives (Spanish words colliding with the patterns, e.g. `página`, `para`, `próxima`; Portuguese words correctly quoted as target content inside Spanish notes, e.g. `«quando»`, `mais`/`menos` as answer keys). No genuine non-Spanish leakage.
- Captions are in Spanish (5/5). This contradicts the KIT's "captions NOT translated" line — but the map deliberately translates them and sibling pt-en does the same (`The hall of an old cinema, the Washoe Theater…`), so the KIT line is a documentation error, not an edition defect. Credits stay Portuguese (`Domínio público`), same as pt-en. No action on the edition.
- Q150 label: see Issue 1.

## Key-in-article check — all 150, redone independently (builder checked 64)

Script `keycheck150.py` (in my scratch): article zone = body before `## Answers`
with EXERCISE/MATCH lines removed; MCQ/match letter keys resolved to their
option/definition text from the stem; numbers checked as digit sequences
(separators stripped); words checked accent-insensitive exact or by ≥4-char
common-prefix stem (verb conjugations). 150/150 parsed and checked.

- Registry keys vs core registry: **150/150 byte-identical** (page and level also identical).
- Flags: **8/150**, each adjudicated below — all correct, none a defect:
  - Q76/77 `sairá`, Q78 `sairão` — future of `sair`; article has present `sai` (`A primeira chamada sai em 26 de janeiro`); stems give the infinitive `(sair)`. Correct conjugations.
  - Q81 V/F statement `…que faltou` — `faltou` paraphrases the article's `perdeu a prova`; key Falso is correct (retake only for approved requests).
  - Q141 definition `a primeira exibição de um filme` — `exibição` is the correct paraphrase of `estreia`; same gloss in Spanish.
  - Q142 definition `o salário extra de dezembro` — `extra` is the correct paraphrase (13º = extra December salary).
  - Q149 option `obrigado` — formulaic `Muito obrigado` reply to `Bom filme!`; correct by language use, not article-grounded.
  - Q150 label `abaixo` — directional label by design; the model text itself is present in P8.
- Two loose passes recorded honestly (prefix-collision artefacts of my stem rule, not real grounding): Q40 `anunciaram` matched only via `anúncio` (advertisement); Q128 `desenhista` matched only via `desejo` (wish). Both keys are nevertheless correct — Q40's infinitive is given in the stem and the conjugation is right; Q128 is right by elimination and fact (the core's own note calls Nast `o desenhista`, and the options `jogador`/`compositor` are wrong).
- Numeric keys (incl. `7,5`, `8.193`, `65.706`, `50,4`, `691`, `6,00`) all grounded; no number skipped.

## Facts & dates

- Weekdays re-verified with `date -d` (America/Sao_Paulo) for all 28 dated claims in the issue (Nov 19, 21, 29; Dec 2–7, 9, 12–21, 25, 26, 31; Jan 1, 18, 24, 26, 27): **28/28 correct** (e.g. Dec 16 Wed, Dec 18 Fri, Dec 20 Sun, Dec 21 Mon, Jan 1 2027 Fri, Jan 24 2027 Sun).
- Web spot-checks (fresh sources): Palmeiras 2–1 Grêmio, Dec 6 2026, Mané Garrincha, penta (1998/2012/2015/2020/2026), first single-match final, 67,072 attendance, goals Flaco López + Jhon Arias (1st half), Wallace (2nd half), one man down — all confirmed (CBF, palmeiras.com.br). Flamengo 82 pts, title decided Nov 21 (1–1 Palmeiras), trophy after 0–0 Chapecoense (round 38, Dec 2), Palmeiras 75, Botafogo + Internacional relegated, club count 10 incl. 1987 / official 9 — all confirmed (CBF). Mega da Virada: prize > R$ 1 bilhão, draw Fri Jan 1 2027 11h, Espaço da Sorte, bets until 22h Dec 31, simple bet R$ 6.00, prize does not accumulate → quina — all confirmed (Caixa). Bolsa Família: unified payment Dec 10 for all NIS endings (previous calendar 10/11/14), minimum R$ 691 since Oct 2026 — confirmed (MDS/Secom reports Dec 2–3).
- TO-FILL: 1, carried over byte-identical (`[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`, P3; ceremony Dec 9 is after the Dec 7 press time — correctly left open).
- ABSTRACT.txt: Spanish, single line, no ASCII double quotes, real topics (Dunesday, 13.º, Mega da Virada, Palmeiras penta, Flamengo, Fuvest, covid), 150 exercises, A2–B2, answers p.8. Correct.

## Visual check — 8/8 cards viewed

P1: masthead + Spanish kicker/tagline, lead, gloss line, Washoe photo + Spanish caption, quiz with Spanish bridge, footer `Página 1 de 8` — clean. P2: gloss box, E VOCÊ? in Spanish, timeline, `Relaciona cada palabra` on one line — clean. P3: TO-FILL visible in article, concert photo + Spanish caption, Advent box — clean. P4: timeline table, PT `Nota:` footnote (target content, same as core), match_set fits — clean. P5: library photo + Spanish caption, V/F `Responde` labels — clean (mid-page white space matches core layout). P6: 50.4%/49.6% chart, timeline box, Spanish instr — clean. P7: three language columns with Spanish bridges, Nast image + Spanish caption, ERROS COMUNS `→` corrections, FRASES DA SEMANA attributions tight to quotes and in-column, VOL.9 band — clean. P8: exercises A–H, 2-line bridge (F1), model text + Copacabana photo + Spanish caption, answers 150/150 with `— Página N —` headers, last line Q150, footer `Página 8 de 8` intact, answers end well above footer — clean except Issue 1 (visible on the card: no ✓ on the Q150 line).

## Issues

### Issue 1 — Q150: the `✓` open-question mark is missing (type-name translation broke the core's special-case)

**Location:** `content8.py:139` (condition) + `content8.py:111` (Q150 registration); visible on P8 answers zone, SVG `p8-avaliacao.svg` y=2491.16, and on the P8 card.

**What the page shows:** the answers header (y=1302) says `Cada pregunta trae una nota corta. El ✓ marca la pregunta abierta.` ("The ✓ marks the open question"), but the Q150 line reads `150. Texto modelo abaixo — Texto modelo abajo (100 palabras)` — **no ✓ anywhere on the Q150 line**. The only ✓ on the page is the one inside the header sentence itself.

**Root cause (verified in source):** the answers renderer special-cases the open question on the exercise type name:

```python
txt = f"{e_['n']}. {e_['key']} — {e_['note']}"
if e_["type"] == "Escreva":
    txt = f"{e_['n']}. ✓ {e_['note']}"
```

The map translated Q150's type name (`Escreva` → `Redacción`, content8.py:111, and in the registry) but did **not** translate the condition at line 139, so the condition never fires and the line falls through to the generic format, printing the Portuguese label `Texto modelo abaixo` in the key position. The core prints `150. ✓ Texto modelo abaixo (100 palavras)`; pt-de and pt-fr translated the condition too (`== "Schreiben"`, `== "Écriture"`, both verified in their content8.py:139) and print the ✓. pt-en has the same latent bug (condition still `== "Escreva"`, type `Writing`).

**Why it is a real defect, not an adjudicated variant:** the header's stated convention is visibly unfulfilled on this page; the deviation from the FINAL core and from pt-de/pt-fr is caused by an incomplete translation, not a deliberate choice; and the KIT's adjudication (`Q150 prints as ✓ <note> by design`) misdescribes this artifact — the edition does not print a ✓ on Q150. (The `p8.py compare` CLEAN verdict with keydiff=[150] is the tool reporting the symptom, not a pass on the rendering.)

**Fix suggestion (for the fix agent, not done here):** in `content8.py:139` change the condition to `e_["type"] == "Redacción"` (mirroring pt-de/pt-fr), then re-render P8. Expected line: `150. ✓ Texto modelo abajo (100 palabras)` — shorter than the current line, so no reflow/overflow risk (P8 answers flow ends 2507, last baseline 2554.37, 31.22 pt clearance). Per SOP §8.4 the re-render triggers a fresh full proofread round. Note for the coordinator: pt-en carries the identical bug and may want the same one-line fix.

## Notes (not issues)

- KIT doc inconsistency: the KIT's "captions NOT translated" list is wrong — the map translates all 5 captions and pt-en does the same. The edition is right; only the KIT sentence needs correcting someday.
- Core p8 SVG staleness (N1 in FIX-LOG): not re-raised per task brief; my p8/freeze comparisons used the true core rebuild, so it did not affect this verdict.

**Verdict: NOT FINAL — 1 issue.**
