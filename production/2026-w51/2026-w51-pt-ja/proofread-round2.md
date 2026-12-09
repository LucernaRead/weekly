# Proofread — round 2 (independent) — 2026-w51-pt-ja

**Scope:** SOP §8 full round, from scratch. Edition `2026-w51-pt-ja` (target Portuguese, reader Japanese). Proofreader: independent round-2 agent, 2026-12-08. Builder self-round (round 1) claimed CLEAN; this round re-did every gate independently and does not take the builder's conclusions on trust.

## SHA verification (4/4 match — checked before any other work)

| File | Size | SHA-256 (expected = actual) |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 52,047 B | `85eb012ed6b1d5bbbdfe2e5966f0c07efc7346aab4132324104f7334bf00d721` ✓ |
| `Lucerna-VOL8.pdf` (print) | 12,761,027 B | `7d8ac4e1de69d98442fcd9ef755b0ed81da8eb08de8471edc56b5742953c5f31` ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,370,271 B | `14910de4881a6cb7578c684715db93b8dce2d93a8c06020ecf6c8bad893fa14b` ✓ |
| `ABSTRACT.txt` | 493 B | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` ✓ |

## Q150 type-check fix — re-verification (task item 1)

- `content8.py:111` (label), `:112` (`instr`), `:139` (type check) — all three are `"作文"` ✓ consistent.
- Both PDF text layers, P8: `150. ✓ モデル文は下（100語）` ✓ (print and web, `-layout` and plain extraction). P8 SVG contains `モデル文は下`, no `Texto modelo abaixo` ✓. The print branch works.
- Model text word count re-counted independently: 101 space-split tokens − 1 standalone `—` = **100 words** ✓.
- **`text.md:1333` does NOT match the required form** — see Issue 1 below. The registry key `Texto modelo abaixo` is still exposed there instead of `✓`.

## Gates re-run (all independent, logs in my scratch `scratch-proof-pt-ja-r2-dec08/`)

- `freeze.py baseline` (shipped core SVGs): **8/8 byte-identical, rc=0** — core integrity re-hash unchanged. (Note: `core-pt/svg/p8-avaliacao.svg` on disk is now `aba91276…`, matching KIT §4 as the coordinator verified; the stale-p8 item is NOT re-raised.)
- `freeze.py diff` (core → edition, non-strict): added CJK **3885**, added Latin **284** — exactly the builder's numbers. `--strict-cjk` returns rc=1, which is **not applicable** here: the flag is for CJK-*target* editions; this edition's target is Portuguese and the added CJK is the Japanese explanation layer by design. Not a defect.
- `p8.py compare` (core p8 vs edition p8, total 150): **CLEAN, missing=[] extra=0 keydiff=[]**, rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: 20 titles, 301 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep.py`: 31 boxes, 82 candidates, **0 SPILL, 82 OBSERVE** (all observes only).
- `pdftotext` print vs web: **byte-identical** (plain 50,865 B; `-layout` 106,705 B).
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (above the 9.75 pt floor), true last baseline **1968.0 / 2025 pt** (57 pt spare), **0 spans with origin y > 1977** (none in the footer band).
- `8.147` fix: `8.147 vagas` present once in `text.md:555`; **zero** `8.747` in `text.md`, `content*.py`, `svg/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`.

## Full read (text.md 1,333 lines, P1–P8 + Answers 1–150)

- Read in full. Portuguese core text, facts, numbers, dates: no drift from the core KIT §2. All weekday/date pairs re-checked with `date -d` (14–21 Dec 2026, 25/26/31 Dec, 1/18/24/26/27 Jan 2027, 21 Nov, 2–10 Dec, Advent Sundays 29 Nov / 6 / 13 / 20 Dec) — **all correct**. December solstice: 21 Dec 2026, 20:50 UTC = **17:50 São Paulo time** — the printed `17h50` is correct (verified against timeanddate / Royal Observatory Greenwich).
- Fuvest/Unesp/Enem numbers (31.7k / 8,147; 65,706 / 5,850; reaplicação 15–16 Dec), covid chart (50.4% + 49.6% = 100%; 8,193 deaths; 10 states listed = 10), Palmeiras/Flamengo (2×1, 82/75 pts, Pedro 21 goals), Multishow TO-FILL preserved verbatim (1 occurrence in text.md) — all consistent between articles, exercises and answers.
- Exercise counts per page re-counted mechanically from the body: **10/18/18/18/18/18/12/38 = 150**; appendix 1–150 continuous; levels A2 48 / B1 71 / B2 31 ✓. All 150 MCQ/matching/completion answers spot-verified against article facts while reading; no wrong key found.
- P7: 8 golden sentences, all from this issue's own articles, attributions in-column; 4 error-clinic items; Readers' Corner disclosure present; NEXT WEEK (VOL.9) dates/weekdays correct.

## Japanese explanation layer — read in full (task item 2)

- **No non-Japanese leakage found in the Japanese layer.** Independent checks: (a) all 206 map pairs verified — **0 stale old (Portuguese) display strings remain** in the edition SVGs; the 4 "missing-new" hits are code fragments (filename, f-string template), not display text. (b) Residue grep over `content*.py` + `text.md` for 16 Portuguese furniture strings — 0 hits (the single `Escreva` in `content8.py:112` is the Portuguese exercise stem, i.e. core content, not furniture). (c) Simplified-Chinese-only character scan — 0 real hits (`当` in 当てる, `在` in 現在形 are correct Japanese). (d) ASCII-word inventory of all 204 Japanese map strings — only intentional Portuguese terms/proper nouns/acronyms (`INSS`, `SRAG`, `PJ.2.1`, `WhatsApp`, `WHO` — all standard in Japanese usage) and the kicker topics kept Portuguese by the W51 family convention.
- All 5 map-review fixes confirmed present in the print text layer: P7 B2 bridge `«quando»・«se»・«quem»`, note 90 (WhatsApp message), ワショー, ロベルト・カルロス, サンディ＆ジュニア.
- The 彼/彼女/彼ら person labels in verb notes (e.g. Q41 `彼女：esgotou`) are faithful translations of the core's own `(ele)/(ela)` labels — convention, not an error.
- Q22 note writes `7.5%` (decimal point) while the key keeps Portuguese `7,5` — documented pt-en precedent, explanatory note only; not an issue.
- `óbito — 記録された死` matches the core's own gloss `óbito — a morte registrada`; faithful, not an error.

## Key-in-article — full 150, token-aware (task item 3)

Independent script (`key_in_article.py`, registry cross-checked against the text.md appendix parse: **diff []**), body-only (text before `## Answers`), numeric keys **not** skipped:

- **141 VERBATIM** (every token of the key in the body) — including all 10 numeric keys (16, 17, 18, 6, 2, 82, 18, 7,5, 691, 34).
- **8 LEMMA** — verb-conjugation items whose key is an inflected form the student must produce (Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`, Q76/77 `sairá`, Q78 `sairão`, Q79 `começará`, Q140 `O verão começará…`): the infinitive or another inflection of the same verb is in the body. Grounded, not missing.
- **1 MISSING** — Q150 only: registry key `Texto modelo abaixo`, token `abaixo` absent from the body. This is the known pointer-key: the key is not article content (same in the core and en-ja); the printed answer is `✓` + note and the 100-word model text is printed in full on P8. It is the same underlying fact as Issue 1, not a second defect.

## 8-card visual check (task: cards in builder scratch, viewed P1–P8)

**8/8 pass** — masthead/kicker/date, articles, gloss lines, photos + Japanese captions, day-by-day strip/table, exercise sections with Japanese instructions, P7 three columns + error clinic + readers' corner + golden sentences, P8 battery A–H + model text + Copacabana image + answers flow. No overflow, overlap, truncation, wrong image or footer intrusion on any page. P5 card visibly shows `8.147 vagas na USP`. P8 crops (H section; keys column 4) re-checked at 2× zoom: `150. ✓ モデル文は下（100語）` legible with a clean gap above the footer.
- D2 re-test: CJK↔Latin junctions show correct spacing in the rendered cards and extracted text (footer, kicker `VOL. 8　第8号`, gloss lines, P8 keys `—` separators). No eaten spaces.

## ABSTRACT.txt

Japanese, single line, no ASCII double quotes, 493 B. Facts match the issue (Avengers/Dune two-day opening, 13th 2nd instalment, Mega >R$1bn, Sandy & Junior return, Fuvest 2nd phase, covid resurgence, 150 questions A2–B2, answers p. 8). ✓

## Issues

### Issue 1 (blocking) — text.md:1333 still shows the Q150 registry key instead of `✓`

- **Location:** `2026-w51-pt-ja.text.md:1333` (Answers appendix, last line).
- **Actual:** `150. [B1] 作文 — Texto modelo abaixo (モデル文は下（100語）)`
- **Required (task item 1; core precedent):** `150. ✓ モデル文は下（100語）`
- **Evidence:** the printed P8 in both PDFs (and the P8 SVG) shows `150. ✓ モデル文は下（100語）` — the `content8.py:139` branch works in print. But the text export (`export_text_fanout.py`, appendix lines `f"{n}. [{level}] {type} — {key} ({note})"`) never applies the 作文 → `✓` branch, so the appendix exposes the raw Portuguese registry key `Texto modelo abaixo`. The core's own text export does apply it (core `text.md:1984`: `150. ✓ Texto modelo abaixo (100 palavras)`). The builder's "documented artifact" note does not cure it: `text.md` is the site-facing body text, so a Japanese reader on the site sees unexplained Portuguese in the Japanese answers list, while the printed PDF shows `✓` — the same answer rendered two different ways in one edition.
- **Fix suggestion:** apply the same rule as `content8.py:139` in the text export — for type `作文`, write the appendix line as `150. ✓ モデル文は下（100語）` (matching the core's export form) — then re-export `text.md` and re-verify its SHA. Per SOP §8.4, the changed `text.md` then needs a fresh full proofread round before insertion.

## Observations (non-blocking, polish only)

- **Q112 note wording:** `«quando»＋未来形は接続法の«estrear»をとる` is awkward next to siblings Q109–111 (`«quando»＋未来の接続法：chegar`). Meaning is intact and the answer (B, `estrear`) is correct; the core note is `«quando» + futuro pede o subjuntivo «estrear»`. Suggested polish in the fix round: `«quando»＋未来の接続法は«estrear»をとる`. Not a blocking defect on its own.
- **freeze diff `--strict-cjk` rc=1** is a misapplied flag for a Portuguese-target fan-out (see Gates section); the non-strict diff matches the builder's numbers exactly. Not a defect.

## Verdict

**Verdict: NOT FINAL — 1 issue.**
