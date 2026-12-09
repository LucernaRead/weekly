# Independent Proofread — Round 3 — 2026-w51-pt-ru

Edition: 2026-w51-pt-ru (target Portuguese, reader Russian), VOL.8, issue 2026-12-14 – 2026-12-20.
Round: 3, fully independent re-read of the whole edition (not a re-check of FIX2 only).
Proofreader: independent subagent, 2026-12-08/09. Context: R2 was FINAL; FIX2 fixed in-map Q98 (singular → plural `internações`) and both P4 strip dates (Grêmio Dom 06.12 → Qua 02.12, Benfica Dom 06.12 → Sáb 05.12); core-pt untouched.

**Verdict: FINAL — 0 issues.**

## Verified SHAs (checked before any other work — all four match)

| File | Size | SHA-256 |
|---|---|---|
| `2026-w51-pt-ru.text.md` | 59,589 B | `bf4f645c97a7a6da3ad496ba9571e96404b99bc2e62686f99a2eb5be4e5f1968` |
| `Lucerna-VOL8.pdf` (print) | 9,805,737 B | `18b136891af1eb8c6969f155f54689671ef3c4c11c94da5ccfc2f4a69857986d` |
| `Lucerna-VOL8.web.pdf` | 1,181,604 B | `4eb2b64983c3b868369a75c4fdeffb91b801123c9a951c7dacdbd91ad7032bec` |
| `ABSTRACT.txt` | 780 B | `55bee87061c35ad636c2b8cd78ec522fe40053dc25cabefeb3702bdf112bfb25` (unchanged) |

## Gates — all pass

- **Freeze baseline (own run): 8/8 SVGs byte-identical** (repointed files: none). On-disk core SVGs verified against core KIT §4 first (p1 `f892af34…`, p2 `5f5b0501…`, p3 `b34c7ce2…`, p4 `41b795cb…`, p5 `b0a63655…`, p6 `4654e703…`, p7 `0f4f6704…`, p8 `aba91276…`).
- **Freeze diff (own run):** p1 +77/−24, p2 +73/−30, p3 +113/−39, **p4 +75/−33**, p5 +84/−35, p6 +23/−23, p7 +110/−39, p8 +1422/−196; added CJK = 1 × U+3000 (P1 only); added Latin strings 284. P4 vs R2 is exactly +2/−2: removed `Dom 06.12` ×2 (the two pre-fix dates), added `Qua 02.12` and `Sáb 05.12` — the FIX2 correction and nothing else. All other removed strings are explanation layer (PT furniture/instructions/gloss fragments replaced by Russian); p8 removed strings are the core's PT notes (replaced by RU notes), incl. core `98. internação` removed for the plural edition note. No article text removed on any page.
- **p8 extract: 150/150** noted. **p8 compare: CLEAN**, missing=[], extra_count=0, **keydiff=[98] only** — the deliberate documented Q98 plural deviation; accepted.
- **Occlusion audit (real run, not --selftest):** selftest OK (all 6 planted classes fired, clean controls silent); edition 0 flags; core 0 flags; NEW vs core: 0.
- **boxtitle_check: 20 titles, 345 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.**
- **spill_sweep: 31 boxes, 68 candidates, 0 SPILL, 68 OBSERVE** (near-box texts only; visually confirmed clean on all 8 cards).
- **Print vs web `pdftotext`: byte-identical** — 55,767 B default mode, 54,763 B `-raw` mode; 8 pages, 1462.5 × 2025 pt, both PDFs.
- **P8 last baseline (own measurement from PDF span origins, footer excluded): 2538.98 px** (Q115 key line, col 2) — inside the 2560 guide. **P8 min font 10.125 pt** (floor 9.75). Q150 (col 3) at 2416 px.
- **gates_core: 13 PASS + 4 FAIL** — the same 4 adjudicated PT-core-string FAILs, each re-verified in its Russian form by me:
  1. P1 VOL.8 + week dates: `VOL. 8` + `14–20 ДЕКАБРЯ 2026 ГОДА` present on P1 (print PDF text).
  2. Footer + page line: `ПОРТУГАЛЬСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.8` footer and `Страница N из 8` on all 8 pages (checked per page).
  3. P1 top-strip gap ≥ 40 px: kicker `ТЕКСТЫ И ОБЪЯСНЕНИЯ НА РУССКОМ` and date `14–20 ДЕКАБРЯ 2026 ГОДА` share one baseline row (y 55.4–72.7 pt); horizontal advance gap 241 px (≈291 px ink-to-ink). Passes by a wide margin.
  4. Readers-corner disclosure: PT example `«Vou guardar a segunda parcela do 13º para a ceia de Natal. Boas festas!» — EXEMPLO DA REDAÇÃO` verbatim; disclosure and label in Russian by design (`Примечание редакции:`); VOL.9 carry present.
- **Own token-aware key-in-article check (all 150 keys, own script):** answer lines 150, numbers 1–150 continuous, no duplicates; types 74 fill-in / 49 choose / 12 match / 7 build / 4 rewrite / 3 true-false + Q150 `Написать`; levels A2 48 / B1 71 (70 bracketed + Q150) / B2 31. Keys whose first token is absent from the body: 7 — Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`, Q76/77 `sairá`, Q78 `sairão`, Q79 `começará` (Q140 `começará` is a sentence key whose first token `O` trivially matches; its operative word is the same future-conjugation class). All are correct verb conjugations the exercise asks the learner to produce, with the infinitive in the stem. No invented key, no wrong key.
- **Own model-text count: exactly 100 words** (strict count, standalone em dash excluded) — matches the `(100 слов)` note and the "80–100 palavras" task.
- **Own counts:** EXERCISE lines 138 + 12 match questions (24 MATCH lines) = 150; TO-FILL = exactly 1 (inherited from FINAL core — P3 Prêmio Multishow 2026 winners, ceremony Wed 9 Dec, after 7 Dec press time); ABSTRACT.txt is a single Russian line, no ASCII double quotes, all facts from this issue.
- **Own D2 Latin↔Cyrillic junction scan of the print-PDF text layer:** exactly 1 glued adjacency — Q131 `результатUnesp`. Verified in the SVG: `результат` run ends x=1656.9, a standalone space `<text>` at x=1724.0, `Unesp.` at x=1727.3, same baseline — the space advance is genuinely present; the merge is a pdftotext extraction artifact, not a defect.

## Full read — text.md (1,333 lines), all 150 answers re-verified

All 150 answers re-checked against their stems and articles; no wrong answer found. Q98 reads `internações (internações = лечение в больнице)` and matches the article ("as internações … estão crescendo"); the word-bank box keeps the singular citation form `internação` at `content56.py:126` and the bridge at `:231`, as briefed. Q150 line 1333 reads exactly `150. ✓ Текст-образец ниже (100 слов)`; `content8.py:139` untouched (`if e_["type"] == "Написать":`).

Spot-verified grammar: P7 "Vencer é regular no perfeito: eu venci, ele venceu"; B2 futuro do subjuntivo `chegar/ganhar/for/tiver`; B1 `vencer → venceu; marcar → marcou; descontar → descontou`. P7 FRASES DA SEMANA: all 8 quotes verbatim against their articles with page tags. P7 ERROS COMUNS corrections all correct. P7 reader letter: PT example verbatim + Russian disclosure + VOL.9 carry.

## Independent strip-date verification (own web searches + `date -d`, not the fix agent's sources)

Strip (`content34.py:153-159`, rendered P4, print PDF p4) is chronological: Sáb 21.11 < Qua 02.12 = Qua 02.12 < Sáb 05.12 = Sáb 05.12 < Dom 06.12 < Dom 24.01.

| Row | Verified |
|---|---|
| Sáb 21.11 Palmeiras 1×1 Flamengo — title decided | Sportradar Matchday 36, Sat 21 Nov 2026, 1-1; OneFootball "Flamengo empata na casa do Palmeiras e é decacampeão brasileiro" (21/11, 36ª rodada). `date -d` 2026-11-21 = Saturday. |
| Qua 02.12 Flamengo 0×0 Chapecoense — trophy party at Maracanã | Sportradar Matchday 38, Wed 2 Dec 2026, 0-0; flamengo.com.br "goalless draw against Chapecoense on Wednesday, December 2nd, in matchday 38 … lifted the tenth championship trophy"; CBF same. |
| Qua 02.12 Grêmio 1×0 Mirassol — Grêmio saved; Botafogo and Inter relegated | Sportradar Matchday 38, Wed 2 Dec 2026, W 1-0; OneFootball "GRÊMIO 1 x 0 MIRASSOL, Campeonato Brasileiro – 38ª rodada, 02/12/2026 (quarta-feira), 21h30"; VAVEL same. `date -d` 2026-12-02 = Wednesday. |
| Sáb 05.12 Braga vence; Porto 2×2 Santa Clara | fifa-2026.com "FT, 05 Dec, Braga, 3-2, Arouca"; Sportradar Santa Clara vs FC Porto Matchday 13, Sat 5 Dec 2026, D 2-2; poste.pt "Santa Clara 2–2 FC Porto, I Liga · 13.ª jornada"; scoremondo 5 Dec 2026. |
| Sáb 05.12 Benfica 4×0 Nacional | Sportradar "Nacional da Madeira vs SL Benfica — Matchday 13, Saturday, 5 December 2026, 0–4"; Wikipedia 2026–27 S.L. Benfica season "5 December 2026, Nacional 0–4 Benfica"; Sky Sports live commentary 05.12.2026; sportmetrics.org "Kick-off Saturday 5 December 2026, 15:30 UTC"; stadiro "Saturday 5 December 2026, 15:30 Portuguese time". `date -d` 2026-12-05 = Saturday. |
| Dom 06.12 Palmeiras 2×1 Grêmio — Copa penta, Mané Garrincha | Sportradar Copa do Brasil Final, Sun 6 Dec 2026, winner Palmeiras 2-1; CBF "derrotou o Grêmio por 2 a 1 e conquistou o pentacampeonato … neste domingo (6), na Arena Elo Mané Garrincha"; palmeiras.com.br same. `date -d` 2026-12-06 = Sunday. |
| Dom 24.01 Supercopa 2027 Flamengo × Palmeiras (prévia) | Wikipedia Supercopa Rei de 2027 "Data: 24 de janeiro … Flamengo, campeão do Campeonato Brasileiro de 2026 e o Palmeiras, campeão da Copa do Brasil de 2026"; brasileirao.com.br "marcada para domingo, 24 de janeiro de 2027". `date -d` 2027-01-24 = Sunday. Venue TBD — strip correctly says "(prévia)". |

Other facts independently re-verified by my own searches (all confirmed): Fuvest 2nd phase Dec 6–7 (31,682 convocados, 8,147 vagas — the 8,747 figure in one source is an outlier), Unesp 2nd phase Dec 13–14 (65,706 candidates, 5,850 vagas), Enem reaplicação Dec 15–16 (approved requests only), Prêmio Multishow 2026 Wed 9 Dec (Farmasi Arena; Anitta 10 nominations), InfoGripe/Fiocruz bulletin Thu 3 Dec 2026 (SE 47: covid 50.4% of virus-identified SRAG deaths; 8,193 SRAG deaths in 2026; rise in 10 states + DF), Sandy & Junior residency dates and 363k queue, Bolsa Família unified payment Dec 10 (minimum R$691), 13º salary (Lei 15.270/2025; 2nd parcela 18 Dec because 20 Dec is a Sunday), «Vingadores: Doutor Destino» Dec 16 / «Duna: Parte Três» Dec 17, summer begins Mon 21 Dec 17h50 Brasília, Mega da Virada concurso 3100 (prize > R$1 bilhão; draw Fri 1 Jan 2027 11h; 90/5/5 split, non-accumulating — Q123 quina correct), Portugal women's team lost 3-1 in Iceland (Sat 5 Dec), bacalhau +34% YoY / DECO basket €60.22.

## 8-card visual check (all cards read in full)

- P1: masthead, kicker, top strip, headline, gloss strip, Washoe Theater photo + RU caption + credit, quiz 7–10, footer "Страница 1 из 8" — clean. (Caption "Washoe Theater | в Монтане" spacing is tight but present; 5 white px columns — not a defect.)
- P2: day boxes, gloss box, E VOCÊ?, exercises 11–28, footer — clean.
- P3: Advent box, show photo + RU caption + CC0 credit, TO-FILL (inherited), exercises 29–46, footer — clean.
- P4: FIX2 strip renders correctly — Sáb 21.11, Qua 02.12 ×2, Sáb 05.12 ×2, Dom 06.12, Dom 24.01, chronological, no overflow/overlap; press-time Nota present; exercises 47–64, footer — clean.
- P5: library photo + RU caption + CC0 credit, exercises 65–82, footer — clean.
- P6: timeline, 50.4%/49.6% bars (lengths match the values), chart labels clear, exercises 83–100, footer — clean.
- P7: three grammar columns, ERROS COMUNS, A PALAVRA, CARTAS DOS LEITORES (PT example + RU disclosure + VOL.9 carry), Santa image + caption + credit, FRASES DA SEMANA with page tags, A PRÓXIMA SEMANA (VOL.9), footer — clean.
- P8: sections A–H, exercises 113–150, Q150 prints `150. ✓ Текст-образец ниже (100 слов)`, model text, Copacabana photo + RU caption + credit, all 150 answers present incl. Q98 `internações` (plural), footer "Страница 8 из 8" — clean.

Images + credits 5/5 (P1 cinema, P3 show, P5 study, P7 natal, P8 Copacabana). No overflow, overlap, or footer intrusion on any page.

## Known non-defects (inherited from FINAL core, recorded, not re-raised)

- The single TO-FILL (P3 Prêmio Multishow winners; ceremony after press time).
- P1 gloss strip lists `bolão`/`quina` not in the P1 article (theme-vocabulary strip).
- P7 A2 column repeats the «em»-with-date point (deliberate recapitulation).
- P3 `PALAVRAS DA MÚSICA` / `Nota` boxes use `·` as list separator (established glossary-box style).
- P5 `E VOCÊ?` masculine-generic `сдавал` (generic 2nd-person singular).
- Q131 `результатUnesp` in the pdftotext layer (space advance present in the SVG; extraction artifact).
- P1 caption "Washoe Theaterв" tight spacing (space present, ~5 white px columns).

## Issues

None. 0 issues found in this full independent round.

## Scratch / logs

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-ru-r3-dec08/`: `freeze-baseline-r3.log`, `freeze-diff-r3.log`, `freeze-diff-r3.json`, `p8-extract-r3.log/json`, `p8-compare-r3.log/json`, `occlusion-selftest-r3.log`, `occlusion-r3.log/json`, `occlusion-core-r3.log/json`, `boxtitle-r3.log`, `spill-r3.log`, `gates-core-r3.log`, `print-r3.txt`, `web-r3.txt`, `print-raw-r3.txt`, `web-raw-r3.txt`, `pg1–pg8-r3.txt`, `keycheck_r3.py`, `measure_r3.py`, `measure2_r3.py`.
