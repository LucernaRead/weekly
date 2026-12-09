# Proofread round 2 (independent) — 2026-w51-pt-ru

- Date: 2026-12-08 (UTC). Reader: independent proofreader (round 2, fresh dispatch, skeptical view).
- Scope: FULL re-proof from scratch — full read of `2026-w51-pt-ru.text.md` (1,333 lines), all 8 rendered cards (`cards/*.png`), all gates re-run by me (builder logs not reused for any verdict).
- Method: SOP §8 full round. Answers 1–150 re-verified against stems/articles; dates/weekdays re-checked with `date -d`; token-aware key-in-article check over all 150 keys (own script); freeze diff / p8 compare / occlusion / boxtitle / spill / gates_core / print-vs-web all re-run; P8 last baseline from PDF span origins (not flow cursor, not bbox-bottom); D2 junctions re-measured in SVG + PNG pixels; furniture labels checked.
- No git operations, no edits to the edition (this report is the only file added), no content\*.py module imported (render sources untouched).

## 0. SHA verification (from dispatch; all match)

| File | Expected SHA-256 | Size | Result |
|---|---|---|---|
| `2026-w51-pt-ru.text.md` | `51c17e101d4fea8db41076cda164cf7be2f2d4f06763ad869923325ee31005cc` | 59,586 B | MATCH |
| `Lucerna-VOL8.pdf` (print) | `54f1714f0cc93c3d1160c6b6ac5e7f182af6088580102f29a13df5481ff39061` | 9,805,733 B | MATCH |
| `Lucerna-VOL8.web.pdf` | `b8276ad269bc02d338b19a3db18bfb391fb465d155aa94308c551f3ff760a780` | 1,181,603 B | MATCH |
| `ABSTRACT.txt` | `55bee87061c35ad636c2b8cd78ec522fe40053dc25cabefeb3702bdf112bfb25` | 780 B | MATCH |

Core inheritance: on-disk `core-pt/svg/p8-avaliacao.svg` is `aba91276…` (KIT §4, correct build — not the stale `2e39c005…`); all 8 on-disk core SVGs match KIT §4.

## 1. Full read (text.md, 1–150)

- Exercises: `EXERCISE:` lines 138 + 12 match questions (Q25–28, Q52–55, Q141–144) = 150. Answer lines 150, numbers 1–150 continuous, no duplicates. Levels: A2 48 / B1 71 (70 bracketed + Q150) / B2 31. Types: Дополнить предложение 74 / Выбрать ответ 49 / Подобрать слово 12 / Составить предложение 7 / Переписать 4 / Верно или неверно 3 / Написать 1 — all match KIT §5.4.
- All 150 answers re-verified against stems and articles. Spot-verified tricky ones: Q32/Q118 (4th candle purple, pink on the 13th), Q59 (`21 < 82: menos`, arithmetically correct as written), Q123 (prize → quina when nobody hits six — correct Mega rule), Q126 (four candles: three purple, one pink), Q128 (Thomas Nast = desenhista, C), Q137–140 (tense rewrites: venceu / vai estrear / subiu / começará — all correct), Q149 (obrigado). No wrong answer found.
- Dates/weekdays re-checked with `date -d` (America/Sao_Paulo): 6 Dec Sun, 7 Dec Mon, 9 Dec Wed, 14 Dec Mon, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 21 Dec Mon, 25 Dec Fri, 26 Dec Sat, 31 Dec Thu, 1 Jan 2027 Fri, 21 Nov Sat, 19 Nov Thu, 3 Dec Thu, 24 Jan 2027 Sun, 26 Jan 2027 Tue, 27 Jan 2027 Wed, 18 Jan 2027 Mon — every date/weekday pairing in the issue is correct.
- Model text (P8 section H): exactly 100 words by the strict count (standalone em dash excluded), matching the "80–100 palavras" task and the `(100 слов)` note.
- TO-FILL: exactly 1, inherited from FINAL core (P3 Prêmio Multishow 2026 winners, ceremony 9 Dec after 7 Dec press time; KIT §11). No other placeholder.
- ABSTRACT.txt: single Russian line + trailing newline, no ASCII double quotes, facts all from this issue (cinema double premiere, 13º second part, Mega > R$ 1 bi, Palmeiras penta, Flamengo title, Fuvest 2nd phase, covid rise, 150 exercises A2–B2, answers p. 8, 14–20 Dec 2026, VOL.8).
- W50 promises (§9 of KIT): all honoured — 4th Advent candle purple 20 Dec, summer 21 Dec 17h50, Enem reapplication 15+16 Dec, cinema 17 Dec, Encontro de Natal 26 Dec Palco Rio Copacabana, Christmas 25 Dec, reader-letter example + disclosure with VOL.9 carry.

## 2. Q150 — the known pt-family defect class (special check)

- text.md line 1333 reads exactly: `150. ✓ Текст-образец ниже (100 слов)` ✓
- Print PDF P8 answers area prints: `150. ✓ Текст-образец ниже (100 слов)` (pdftotext: `150. ✓Текст-образец ниже (100 слов)` — the ✓ is present; the missing space after ✓ is a pdftotext extraction artifact, the SVG has the ✓ as its own run) ✓
- `content8.py:139` condition is `== "Написать"`, in sync with the `:111` `f.ex("B1", "Написать", …)` type ✓
- Same-class sweep: Q150 is the only `Написать` / open-question item in the registry (1 of 150); the only `✓` among the 150 answer lines is Q150; no other answer line lacks a level bracket or a key. No sibling of this defect exists in this edition.

## 3. Token-aware key-in-article check — all 150 keys (own script, not the builder's 64/64)

- Method: each answer key tokenized (Unicode word tokens, lowercased) and checked against the token set of the body text (everything before `## Answers`). Letter-only answers (74× A/B/C/a/b/c/d) excluded from the token test — their option existence was verified by reading each stem.
- Result: 142 keys have their first token present in the body. 8 keys do not — all are **verb conjugations the exercise asks the learner to produce**, and every one is morphologically correct with its infinitive in the stem/article:
  - Q16 `compara` (Você ___ (comparar)), Q18 `recebemos` (Nós ___ (receber)), Q40 `anunciaram` (Sandy & Junior ___ (anunciar)), Q76/Q77 `sairá`, Q78 `sairão`, Q79/Q140 `começará` (future of sair/começar).
- No invented key: every key is grounded in the issue (word/number in the article, or a correct conjugation of a stem verb). The builder's "64/64" was a hole (it only covered lookup-type keys); this check closes it over all 150 and finds no defect.

## 4. Gates re-run (all by me, in my scratch dir)

| Gate | Result |
|---|---|
| `freeze.py diff` (on-disk core-pt/svg vs edition svg/) | PASS — numbers identical to KIT §5.6: p1 +77/−24, p2 +73/−30, p3 +113/−39, p4 +73/−31, p5 +84/−35, p6 +23/−23, p7 +110/−39, p8 +1422/−196; added CJK = 1 × U+3000 (P1 kicker separator, SOP §1.1); added Latin 282. Removed strings inspected in full: all explanation layer (furniture, bridges, glosses, captions, type names, P8 PT notes) — no article text removed. Added pure-Latin strings p1–p7 are re-wrap fragments of translated explanation sentences and retained proper names (`Washoe Theater`, `Slayer`, `Fuvest`, `VOL.7`, `«Merry Old Santa Claus»`); p8 additions are the re-segmented P8 key lines (PT keys, RU notes). No new article text. |
| `p8.py extract` (edition) | PASS — 150/150 noted. |
| `p8.py compare` vs core | PASS — CLEAN, missing=[], extra_count=0, keydiff=[]. |
| `occlusion_audit.py` | PASS — selftest OK (all 6 planted classes fired, clean controls silent); 0 flags on the edition. |
| `boxtitle_check.py` | PASS — 20 titles, 345 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal. |
| `spill_sweep.py` | PASS — 31 boxes, 68 candidates, 0 SPILL, 68 OBSERVE. |
| Print vs web `pdftotext` | PASS — byte-identical. Default mode 55,764 B both; `-raw` mode 54,760 B both (the KIT's 54,760 B figure is the `-raw` count — same content, same verdict). 8 pages, 1462.5×2025 pt. |
| P8 last baseline (PDF span origins, footer excluded) | PASS — 2538.98 px (Q115 key line, col 2), exactly the KIT figure; inside the 2560 guide, 21 px slack. (My first cut at 2510.09 px was a too-tight <1900 pt filter that clipped Q115/Q39/Q78; re-measured with the footer alone excluded.) Q150 (col 3) sits at 2416 px. |
| P8 min font size (print PDF) | PASS — 10.125 pt (floor 9.75, target 11.25; same as core). |
| `gates_core.py` | 13 PASS + 4 FAIL — the same 4 adjudicated PT-core-string FAILs, each re-verified in its Russian form below (§5). |

## 5. gates_core.py 4 FAILs — Russian equivalents verified by me

1. **P1 VOL.8 + week dates**: gate expects PT `14 A 20 DE DEZEMBRO DE 2026`. RU equivalent present on P1: `14–20 ДЕКАБРЯ 2026 ГОДА` + `VOL. 8` + `ВОСЬМОЙ ВЫПУСК` ✓
2. **footer+page line 8/8**: gate expects PT footer + `Página {n} de 8`. RU footer (`A Lucerna　ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8　ТЕКСТЫ НА ПОРТУГАЛЬСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ`) + `Страница {n} из 8` present on all 8/8 pages (checked per page in the print PDF) ✓
3. **P1 top-strip gap ≥ 40 px**: gate returns sentinel −999 (searches PT/CJK strings). Measured by me on the y=92 baseline with PIL true-ink boxes (same method as the gate): adjacent clearance between `ТЕКСТЫ И ОБЪЯСНЕНИЯ НА РУССКОМ` (ink ends 1313.1) and the date line `14–20 ДЕКАБРЯ 2026 ГОДА` (ink starts 1604.6) = **291.5 px ink-to-ink** (335.3 px advance-based). The KIT's 303.1 px sits between the ink and advance measures — method difference only; all three are ≫ 40 px. No collision. ✓
4. **readers corner disclosure**: gate expects the PT disclosure verbatim. PT example IS verbatim (whitespace-normalized check: `Vou guardar a segunda parcela do 13º para a ceia de Natal. Boas festas!` + `EXEMPLO DA REDAÇÃO`); VOL.9 carry IS present; the disclosure and label are in Russian by design (`Пример от редакции…`, `Примечание редакции: … обещание переходит в VOL.9`, VOL.7 cited) — explanations in the reader's native language. ✓

## 6. D2 junctions (Latin↔Cyrillic) — re-measured, not trusted

- Whole-text-layer scan (print PDF): exactly **1** glued Latin↔Cyrillic adjacency — Q131 `результатUnesp`, same as the builder reported.
- Q131 re-measured in the SVG: the key line has a standalone space `<text>` at x=1724.0 and `Unesp.` at x=1727.3. The space advance is genuinely present (3.28 px at 13.5 pt; `результат` advance ends at 1724.01 = the space run's x). My ink measurement gives a 3.4 px ink gap (builder's 1.59 px uses a different font/class for the Cyrillic run; the conclusion is the same — the gap is small but real, and pdftotext merges it below its ~2 pt word-break threshold). At 2× zoom the words are visibly separated. **Not a defect** — same verdict as the en-ru FINAL core.
- P1 photo caption `Washoe Theater | в` junction (looked glued at thumbnail scale): measured in PNG pixels — 5 consecutive white columns (x 472–476) between `Theater` ink and `в` ink; the same line's other inter-word gaps are 7–10 px. The space is in the layout (trailing space inside the `Washoe Theater ` run, advance 146.39 px ending at 472.59; `в` run starts at 474.7). Narrow-space rendering, not glued. **Not a defect.**
- No other junction in the issue is affected.

## 7. Furniture labels (F1-class spot check)

- Band/section titles stay in the target language, untranslated: VIDA, CULTURA, ESPORTE, JOVENS, APROFUNDAMENTO, LÍNGUA, AVALIAÇÃO E RESPOSTAS, RESPOSTAS, plus all section heads (`A SEMANA DO CINEMA E DO 13º!`, `O 13º e o Bolsa Família`, etc.) — all PT, no Cyrillic in any band title.
- CJK inventory of the edition SVGs: U+3000 ×74 (full-width-space separators per SOP §1.1) + `三` `色` `蛾` ×1 each (the Lucerna moth brand mark, also present in core). No Chinese labels anywhere; nothing that should have stayed in Chinese was translated away. The Russian layer translates only bridges, glosses, captions, type/instruction names and P8 notes, as specified.

## 8. Visual check — 8 cards, viewed in full

- **P1**: clean. Masthead, kicker, top strip, headline, gloss strip, photo + RU caption + credit, quiz 7–10, footer `Страница 1 из 8`. No overflow/overlap.
- **P2**: clean. Day boxes, gloss box, `E VOCÊ?`, match set D (25–28, shortened `Подобрать слово` label per F3), footer clear.
- **P3**: clean. TO-FILL placeholder visible in the article (inherited, expected — §1). Advent box, photo + RU caption + CC0 credit, exercises 29–46.
- **P4**: clean. Timeline table, `Nota` press-time note, gloss box, match set B (52–55), comparatives, footer clear.
- **P5**: clean. `O PLANO DA ESPERA`, library photo + RU caption + CC0 credit, V/F section (80–82).
- **P6**: clean. Timeline, 50.4%/49.6% chart bars, `LER OS NÚMEROS`, chart-label coverage confirmed by gates_core (0.0). No overlap.
- **P7**: clean. Three level columns in-column; ERROS COMUNS; A PALAVRA; CARTAS DOS LEITORES (PT example verbatim + RU disclosure + VOL.9 carry); FRASES DA SEMANA — 8 quotes, each with its page tag, all verbatim against their articles; A PRÓXIMA SEMANA (VOL.9) band; footer clear.
- **P8**: clean. Exercises 113–150, model text (100 words), Copacabana image + RU caption + credit, RESPOSTAS 1–150 all present with `150. ✓ Текст-образец ниже (100 слов)`; last key line (Q115) well above the footer; no footer intrusion.

## 9. Checked non-defects (verified, not issues — recorded so they are not re-raised)

1. P1 gloss strip lists `bolão` and `quina`, which do not occur in the P1 article (quina is tested in Q123; bolão occurs only in its own gloss). This is inherited FINAL-core content: the core's own gloss audit scoped P2–P6 (25 items, 0 headwords missing), and the P1 strip is a theme-vocabulary strip for the Mega da Virada, not an article annotation. Both words are correctly glossed, real Mega terms, no reader harm. Not a defect.
2. P7 A2 column repeats the «em»-with-date point twice — deliberate recapitulation, inherited from core (core round 3 non-defect).
3. P3 `PALAVRAS DA MÚSICA` / `Nota` boxes use `·` as list separator — established glossary-box style, inherited from core.
4. P5 `E VOCÊ?` uses masculine-generic `сдавал` — generic second-person singular, acceptable.
5. `54,760 B` (KIT) vs `55,764 B` (my default pdftotext count) — the KIT number is the `pdftotext -raw` count; print==web byte-identical under both modes.
6. Top-strip gap 303.1 px (KIT) vs my 291.5 px ink / 335.3 px advance — measurement-method difference; all ≫ 40 px.
7. Q131 ink gap 1.59 px (builder) vs my 3.4 px — font/class method difference; space advance 3.3 px confirmed, words visibly separated.

## Issues

None. 0 issues found in this full independent round.

**Verdict: FINAL — 0 issues.**
