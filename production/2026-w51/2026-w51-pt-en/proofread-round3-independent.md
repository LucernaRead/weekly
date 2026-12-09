# Proofread — Round 3 (independent) — 2026-w51-pt-en

- **Edition:** 2026-w51-pt-en (target Portuguese × native English)
- **Round:** 3, independent (fresh, skeptical view)
- **Date:** 2026-12-09 (press time 7 Dec 2026)
- **Scope:** SOP `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md` §8; brief `brief-proofreader.md`
- **Edition dir:** `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-en/`
- **Core reference:** `/home/hatch/workspace/weekly-git/production/2026-w51/core-pt/`
- **Scratch (logs/evidence):** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-en-r3-dec08/`

## 1. SHA verification — all four match

Verified 2026-12-09 by `sha256sum`:

| File | SHA-256 | Size | Result |
|---|---|---|---|
| `2026-w51-pt-en.text.md` | `4c1079c7b8308124132ac70f195b84eba7f39d97b2b10cd2ff800cc2d062c961` | 51,133 B | ✓ match |
| `Lucerna-VOL8.pdf` (print) | `9f56e4d5d6c9b9a7eba466aa24cf01ecc37ac795b7510535b1460b76286ebba7` | 9,428,611 B | ✓ match |
| `Lucerna-VOL8.web.pdf` (web) | `66181345f45606acac127b29889c9b38b5bfb672b601e4fbef2e02732ee01f26` | 936,131 B | ✓ match |
| `ABSTRACT.txt` | `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` | 297 B | ✓ match |

Filenames are unsuffixed (`Lucerna-VOL8.pdf` / `Lucerna-VOL8.web.pdf`) as briefed.

## 2. Gate re-runs — all passed (logs in scratch)

- **`freeze.py diff` core-pt/svg vs edition svg: rc=0.** Per-page +/−: p1 +29/−27, p2 +31/−30, p3 +37/−38, p4 +31/−32, p5 +36/−35, p6 +22/−23, p7 +39/−39, p8 +182/−196. Added CJK total = 1 × U+3000 (P1 masthead, same as R2). p4 delta vs R2 (+29/−30 → +31/−32) is exactly the two date swaps: added `Qua 02.12` ×1, `Sáb 05.12` ×1; removed `Dom 06.12` ×2. p8 added/removed lists eyeballed in full (`freeze-p4p8-r3.txt`): the only non-translation change vs core is `98. internações — internações = hospital stays for treatment` replacing the core's `98. internação — internação = ficar no hospital para tratamento`. (`freeze-diff-r3.log`, `freeze-diff-r3.json`)
- **`p8.py compare`: CLEAN** — core 150 noted, edition 150 noted, missing=[], extra_count=0, **keydiff=[98]** (the deliberate documented Q98 plural deviation, same pattern as ko-fr [137,138,139]). No other keydiff. (`p8-compare-r3.log`)
- **`occlusion_audit.py` edition svg `--core` core-pt/svg: rc=0**, selftest OK (all 6 classes fired once; clean controls silent), **0 flags; core 0 flags; NEW vs core 0**. (`occlusion-r3b.log`; first invocation's log captured only the selftest line, so the audit was re-run in full and the complete output is in `occlusion-r3b.log`.)
- **`boxtitle_check.py`: 0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 227 body lines). (`boxtitle-r3.log`)
- **`spill_sweep.py`: 0 SPILL, 69 OBSERVE** (same class/count as R2; all below-threshold candidates). (`spill-r3.log`)
- **`freeze.py baseline` (edition build dir → fresh rebuild in scratch): 8/8 SVGs byte-identical**; p4 `bf0c0938…` and p8 `78a7fa3e…` match FIX3's post-rebuild hashes; shipped edition SVGs unchanged by the run. (`freeze-baseline-ed-r3.log`)
- **`pdftotext` print vs web: byte-identical**, plain and `-layout`, 48,078 bytes each. (`print-r3.txt`, `web-r3.txt`, `print-layout-r3.txt`, `web-layout-r3.txt`)
- **P8 true last baseline (PyMuPDF): max span origin y = 1968.0 pt** (footer, page height 2025 pt) — matches KIT. **Min font whole doc 10.125 pt; P8 min font 10.125 pt** (floor 9.75 pt). SVG max text-node y = 2624.0 on all 8 pages (footer line; page height 2700).
- **`tables.py vol 2026-w51` → vol 8 ✓.**
- **Kinsoku sweep: N/A** (native=en, not a Japanese-reader edition).

## 3. R2 fixes verified (this round, independently)

- **Q98:** text.md:1229 reads `98. [B2] Sentence completion — internações (internações = hospital stays for treatment)` ✓; `content56.py:234` key `internações` with note `internações = hospital stays for treatment` ✓; print PDF pdftotext line 2501 `98. internações — internações = hospital stays for treatment` ✓; P8 card shows the same line ✓. The stem (`As ___ por covid-19 estão crescendo em dez estados.`) now agrees in number with its key. The Q98 word-bank citation forms at text.md:669 (`internação — a stay in hospital for treatment`) and :773 (`Use the words from the box: internação · linhagem · adesão · reforço`) deliberately stay singular (lemma) per the brief — not a defect.
- **Grêmio–Mirassol strip date:** now `Qua 02.12`. Verified with my own searches (not the fix agent's sources): Sportradar lists `Gremio vs Mirassol — Matchday 38 — Wednesday, 2 December 2026, 1–0`; OneFootball match sheet `GRÊMIO 1 x 0 MIRASSOL, Campeonato Brasileiro – 38ª rodada, Data e horário: 02/12/2026 (quarta-feira), às 21h30`; VAVEL `Na noite desta quarta-feira (2)`; Bolavip `nesta quarta-feira (2)`. `date -d 2026-12-02` = Wednesday ✓.
- **Benfica–Nacional strip date:** now `Sáb 05.12`. Verified with my own searches: sportmetrics `Kick-off Saturday 5 December 2026, 15:30 UTC · Nacional 0–4 Benfica`; pitchlabstats `Nacional 0–4 Benfica · Primeira Liga · Saturday 5 December 2026`; stadiro `Saturday 5 December 2026, 15:30 Portuguese time`; livescores `Sat Dec 05 2026`; OneFootball reports published 2026-12-05. `date -d 2026-12-05` = Saturday ✓.
- **Other 5 strip rows checked, strip chronological:** Sáb 21.11 Palmeiras 1×1 Flamengo (title decided 21 Nov — R2 verified via CBF; weekday Sat confirmed by `date -d`); Qua 02.12 Flamengo 0×0 Chapecoense (round 38, same day as Grêmio — R2 verified; round 38 played Dec 2 confirmed by Sportradar); Sáb 05.12 Braga vence / Porto 2×2 Santa Clara (R2 verified; matchday-13 Saturday confirmed by my Benfica search results); Dom 06.12 Palmeiras 2×1 Grêmio Copa final (R2 verified via CBF; corroborated by my Supercopa searches, which state Palmeiras beat Grêmio 2–1 on Sunday 6 Dec at Mané Garrincha); Dom 24.01 Supercopa Flamengo × Palmeiras (verified this round: CBF calendar, Wikipedia `Supercopa Rei de 2027`, bolavip/brasileirao — single match, Sun 24 Jan 2027, first title of the year, tira-teima, third meeting, one win each). Strip order on the P4 card: 21.11 → 02.12 → 02.12 → 05.12 → 05.12 → 06.12 → 24.01 ✓ chronological. The strip footnote (`os jogos de novembro e de 2 de dezembro já tinham acontecido`) is now consistent.
- **Q150 did not regress:** text.md:1333 `150. ✓ Model text below (100 words)` ✓; `content8.py:139` is `== "Writing"` in sync with `:111` ✓; model text counted by my own run = 100 words (split, excluding standalone `—`) ✓; print PDF line 2616 identical ✓; P8 card shows `150. ✓ Model text below (100 words)` ✓.

## 4. Task-specific checks (my own runs)

- **Token-aware key-in-article check — all 150 keys** (`keycheck-r3.py` / `keycheck-r3.txt`; registry extracted by AST-parsing content\*.py as text, never imported): **134 verbatim, 16 prefix-only, 0 MISSING.** Prefix-only adjudicated one by one: Q18 `recebemos`~`receber`, Q40 `anunciaram`~`anunciar`, Q76/77 `sairá`~`sair`, Q78 `sairão`~`sair`, Q79 `começará`~`começar` (verb conjugations, infinitive/stem in body); Q44/45/133/135/136/137/139 sentence-building/transformation keys (every word in body — verified word-by-word); Q138 `«Duna» vai estrear na quinta.` / Q140 `O verão começará na segunda, 21.` (derived future forms of transformation exercises — the transformed verb is the answer itself, legitimately not verbatim in the article); Q150 `Texto modelo abaixo` (meta-pointer, not article content). **Zero genuine missing keys.** Q22 key `7,5` present verbatim in body.
- **Keys vs core, by number** (core answers are stored in shuffled order, so compared by question number, not position): only Q98 differs (`internações` vs core `internação` — the deliberate fix) and Q150's registry key vs the core's printed `✓ Texto modelo abaixo (100 palavras)` line (format difference only; p8 compare already treats it as equal, keydiff=[98] only).
- **Article-noun number agreement** (all 5 article+blank stems): `uma ___ famosa` → `dupla` ✓; `A ___ de «Sócrates Brasileiro»` → `estreia` ✓; `Os ___ fecham às 13h` → `portões` ✓; `A ___ PJ.2.1` → `linhagem` ✓; `As ___ por covid-19` → `internações` ✓ (fixed). No other agreement mismatch.
- **Answers section read in full** (text.md, all 150 answers checked against their stems): numbering 1–150 continuous (149 numbered lines + the Q150 ✓ line); every answer verified — MC letters, numbers (82, 691, 7,5, 34, 50,4%/49,6%, 8.193), conjugations, matching letters (a/b/c/d in all three matching sets), sentence-building/transformation outputs, and the Rafael P8-C set (129–132) all correct against stems and articles.
- **Weekday verification (`date -d`, TZ America/Sao_Paulo):** 2026-11-21 Sat, 12-02 Wed, 12-05 Sat, 12-06 Sun, 12-13 Sun, 12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu, 12-18 Fri, 12-19 Sat, 12-20 Sun, 12-21 Mon, 12-25 Fri, 12-26 Sat, 12-31 Thu, 2027-01-01 Fri, 2027-01-24 Sun. All weekday claims in the text match.
- **P7 `FRASES DA SEMANA`:** all 8 quotes verbatim in the issue with correct source pages (1, 1, 2, 3, 4, 5, 6, 7) ✓.
- **Cross-references:** P1–P7 strips, `O PLANO DA ESPERA` dates (Fuvest 26 Jan / Unesp 27 Jan / Enem 18 Jan), chart 50.4+49.6=100, `A SEMANA EM NÚMEROS`, P8 Rafael story dates — all consistent ✓.
- **D2 junction / masthead:** `VOL. 8　EIGHTH EDITION` with U+3000 separator renders with correct spacing on the P1 card; no eaten space anywhere.
- **Leakage scan:** text-node scan of all 8 SVGs: 0× TODO/FIXME/W50/VOL.6/2026-w50/W49 (the 18 raw `W50` hits in the SVG files are all inside base64 image blobs, not text). TO-FILL ×1 (P3, legitimate placeholder — Multishow winners, ceremony Wed 9 Dec, after 7 Dec press time); VOL.7 ×1 (P7 reader-letters disclosure, legitimate).

## 5. External fact spot-checks (web search, 2026-12-09) — all verified except Issue 1

Newly verified this round (beyond R2's list): Supercopa 24 Jan 2027 (CBF calendar; Wikipedia; bolavip); Primavera Sound São Paulo Sat 5 + Sun 6 Dec, Interlagos, Gorillaz (Sun), The Strokes/FKA twigs/Lily Allen (Sat); Ed Sheeran two shows Nubank Parque, Sat 5 sold out + Sun 6; Djavan Sat 12 + Sun 13 Dec, Pacaembu, sold out, 50 years; Slayer Thu 17 Dec Nubank Parque; Lionel Richie Sat 19 Dec Nubank Parque + Sun 20 Dec Sala São Paulo; Roberto Carlos Fri 18 Dec Ginásio do Corinthians; summer solstice Mon 21 Dec 17h50 Brasília (timeanddate-based sources; one stale source says 18h50 — the 17h50 consensus stands); `Sócrates Brasileiro` Fri 4 Dec Globoplay, 5 episodes, Walter Salles, 15 years after Sócrates' death (4 Dec 2011); Multishow counts Anitta 10 / João Gomes 6 / Jão 5 / Marina Sena 5 / 19 categories, hosts Tadeu Schmidt + Kenya Sade; DECO Proteste Christmas basket €60.22 record (16 products), cod +34% (34.2%), €22.42/kg; INSS 13th antecipado Apr–Jun 2026, late joiners (from May) paid 24 Nov–7 Dec; Portugal women's team lost to Iceland (2–1 home 1 Dec, 3–1 away, 5–2 agg), out of World Cup 2027 ✓; Natal das Estrelas Sat 19 + Sun 20 Dec, TCA Salvador, benefit for Hospital Martagão Gesteira (see Issue 1 for the lineup error).

## 6. Issues — 1

### Issue 1 — P3 article wrongly puts Maria Rita in the `Natal das Estrelas` lineup

- **Location:** P3, article paragraph 3 (`content34.py:19`; text.md:319; P3 card, middle column): “E em Salvador, o «Natal das Estrelas», no Teatro Castro Alves, reúne Ivete Sangalo, Zeca Baleiro e Maria Rita num concerto beneficente.”
- **Problem:** Maria Rita is not part of the `Natal das Estrelas` concert. The concert is two nights at the Sala Principal do Teatro Castro Alves — Sat 19 Dec, 20h, Ivete Sangalo; Sun 20 Dec, 19h, Zeca Baleiro (with Guilherme Arantes) — promoted by the OSBA for the Hospital Martagão Gesteira. Maria Rita's Salvador show is a separate event: her own `Redescobrir Vol. 2`, Fri 11 Dec, 19h, at the Concha Acústica do TCA (a different stage, eight days earlier). The paper folds her into the benefit concert's lineup, which no source supports.
- **Evidence:** TCA December programme (nv.inf.br, 3 Dec 2026): `Natal das Estrelas` 19–20 Dec with “Ivete Sangalo, Zeca Baleiro e do Coral Vozes da Vida”; Maria Rita listed separately for 11 Dec, Concha Acústica. Sympla listing for the concert: 19/12 Ivete Sangalo; 20/12 Zeca Baleiro + extra act; no Maria Rita. Alô Alô Bahia (2 Dec): Guilherme Arantes confirmed for 20 Dec alongside Zeca Baleiro. Ouviram Salvador agenda (checked 24 Nov): `Natal das Estrelas, com Ivete Sangalo` 19/12; `Natal das Estrelas, com Zeca Baleiro` 20/12; `Maria Rita, Redescobrir Vol. 2` 11/12, Concha Acústica. Minuto Zero: “Maria Rita na Concha Acústica … na sexta (11/12) … Para a semana seguinte, veja o Natal das Estrelas, com Ivete e Zeca Baleiro” — explicitly two separate events. A targeted search for `"Maria Rita" "Natal das Estrelas"` returns no source linking her to the concert.
- **Provenance:** inherited from core-pt — the sentence is byte-identical in core (`core-pt/content34.py:19`, core text.md:461). Core round 3 did not adjudicate it. It still ships in this edition, so it counts against this edition (same as R2's inherited Issues 1–3).
- **Fix suggestion (for coordinator/fix agent, NOT applied by me):** delete `e Maria Rita` from the sentence in core-pt `content34.py:19` (and fan out): “…reúne Ivete Sangalo e Zeca Baleiro num concerto beneficente.” Do not substitute Guilherme Arantes unless the coordinator wants the second night's guest named — the minimal fix is removing the wrong name. Requires a core fix + fan-out rebuild, as with R2's issues.

## 7. Non-issues (checked, adjudicated, not defects)

- All three R2 fixes verified correct (see §3).
- Q150 ✓ in text.md/SVG/PDF; `content8.py:139 == "Writing"` in sync with `:111`; model text 100 words.
- Q98 word-bank citation forms stay singular (lemma) at text.md:669/:773 — deliberate per brief.
- P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` — carried from core; ceremony Wed 9 Dec, after 7 Dec press time; printed placeholder, expected.
- VOL.7 ×1 (P7 reader-letters disclosure) — legitimate.
- P7 A2 column repeats the «em»-with-date point twice — deliberate recapitulation, core round 3.
- P3 «PALAVRAS DA MÚSICA» and «Nota» boxes use «·» as list separator — established glossary-box style, core round 2.
- Q56–59 comparatives compare goals to points — number-only practice, core round 2.
- Q22 key `7,5` vs English note `7.5%` — English decimal-point convention in the reader-language note, intentional, round 1.
- Large white gap between P7 `FRASES DA SEMANA` and the `A PRÓXIMA SEMANA (VOL.9)` band — layout whitespace, not a defect.
- P1 masthead U+3000 separators render with correct spacing; no D2 eaten-space defect.
- P3 photo caption “A concert in Budapest in 2021” (Ruda Jesień / Wikimedia Commons, CC0) — **not independently verified this round**: web search for a Roberto Carlos Budapest 2021 concert returned no confirming or contradicting source. It is inherited verbatim from core-pt and was not flagged in core rounds; without contradicting evidence I do not raise it as an issue. Recorded here as a verification limit, not a defect.

## 8. Visual check — 8 cards (cards/\*.png, viewed in full)

- **P1:** masthead, photo + English caption, quiz; no overflow, overlap, truncation, or footer intrusion. ✓
- **P2:** day strip + exercises; clean. ✓
- **P3:** Roberto Carlos photo + English caption, TO-FILL visible in article text, Advent box; clean layout — the Maria Rita sentence (Issue 1) renders legibly; the defect is the fact, not the rendering. ✓ (layout)
- **P4:** day-strip table now chronological with both fixed dates (`Qua 02.12` Grêmio, `Sáb 05.12` Benfica) + numbers box; clean. ✓
- **P5:** library photo + English caption, `O PLANO DA ESPERA`; clean. ✓
- **P6:** chart bars 50.4%/49.6% proportional, timeline box; Q98 stem visibly reads `As ___ por covid-19 estão crescendo em dez estados.`; gloss box keeps singular lemma `internação` as intended. ✓
- **P7:** three level columns, ERROS COMUNS (4 items), A PALAVRA, CARTAS DOS LEITORES, FRASES DA SEMANA (8 quotes + page attributions), A PRÓXIMA SEMANA (VOL.9) band, Santa image + English caption; clean. ✓
- **P8:** sections A–H, model text, Copacabana photo + English caption, RESPOSTAS with all 150 answers, `98. internações — internações = hospital stays for treatment` and `150. ✓ Model text below (100 words)` visible; clean. ✓

**Verdict: NOT FINAL — 1 issue.**
