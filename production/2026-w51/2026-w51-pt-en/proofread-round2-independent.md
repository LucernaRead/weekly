# Proofread — Round 2 (independent) — 2026-w51-pt-en

- **Edition:** 2026-w51-pt-en (target Portuguese × native English)
- **Round:** 2, independent (fresh, skeptical view)
- **Date:** 2026-12-08 (press time 7 Dec 2026)
- **Scope:** SOP `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/SOP-2026-w51.md` §8; brief `brief-proofreader.md`
- **Edition dir:** `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-en/`
- **Core reference:** `/home/hatch/workspace/weekly-git/production/2026-w51/core-pt/`
- **Scratch (logs/evidence):** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-en-r2-dec08/`

## 1. SHA verification — all four match

Verified 2026-12-08 by `sha256sum`:

| File | SHA-256 | Size | Result |
|---|---|---|---|
| `2026-w51-pt-en.text.md` | `41e1b6a369b9f2cb0ba9039ad5c55d06d68c45a3d076ab1805757fcbd97b4620` | 51,134 B | ✓ match |
| `Lucerna-VOL8.pdf` (print) | `277b4c517983001e2ece72ec2706313044a07fc59219c81dd8e4300781b58a53` | 9,428,613 B | ✓ match |
| `Lucerna-VOL8.web.pdf` (web) | `ec0c56c0314aeb9bc4c60cc182684fdb9dd9ec1054400865ba241ffa13fca076` | 936,139 B | ✓ match |
| `ABSTRACT.txt` | `0f6cb04de4cc20633f524635c6724d074a55de799670d12a857f0db900a2abb5` | 297 B | ✓ match |

## 2. Edition completeness — verified

8 SVGs in `svg/` (p1-capa, p2-vida, p3-cultura, p4-esporte, p5-jovens, p6-aprofundamento, p7-lingua, p8-avaliacao), 8 PNG cards in `cards/`, 5 assets, both PDFs, text.md, ABSTRACT.txt, WEEKLY-KIT.md, FIX-LOG.md, proofread-round1-self.md, content\*.py, bslib4.py, svglib.py, run.py, render.py, dump_reg.py, gates_core.py. SVG SHAs (current disk): p1 `b5cb6237…`, p2 `d0defeba…`, p3 `ddbbd93f…`, p4 `3eff2baf…`, p5 `cb0ecd67…`, p6 `acf1e6e8…`, p7 `5e89992d…`, p8 `cf801b2a…`. Core-pt `svg/p8-avaliacao.svg` on current disk is `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`, matching KIT §4 (the stale `2e39c005…` value does not appear on disk).

## 3. Gate re-runs — all passed (logs in scratch)

- **`freeze.py diff` core-pt/svg vs edition svg: rc=0.** Per-page +/−: p1 +29/−27, p2 +31/−30, p3 +37/−38, p4 +29/−30, p5 +36/−35, p6 +22/−23, p7 +39/−39, p8 +182/−196 — exactly reproduces the builder's build-2 numbers. Added CJK total = 1 × U+3000 (P1 masthead). Full added/removed string lists eyeballed (`freeze-strings-r2.txt`, 728 lines): every added string is English explanation-layer (or an unchanged Portuguese key whose note changed); every removed string is its Portuguese original; no article text changed. (`freeze-diff-r2.log`, `freeze-diff-r2.json`)
- **`p8.py compare`: CLEAN** — core 150 noted, edition 150 noted, missing=[], extra_count=0, keydiff=[]. (`p8-compare-r2.log`)
- **`occlusion_audit.py` edition svg `--core` core-pt/svg: rc=0**, selftest OK (all 6 classes fired once; clean controls silent), 0 flags; core 0 flags; NEW vs core 0. (`occlusion-r2.log`)
- **`boxtitle_check.py`: 0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles, 227 body lines). (`boxtitle-r2.log`)
- **`spill_sweep.py`: 0 SPILL, 69 OBSERVE** (same class as builder/core; all below-threshold candidates). (`spill-r2.log`)
- **`freeze.py baseline` (edition build dir → fresh rebuild in scratch): 8/8 SVGs byte-identical** (p1–p8 hashes match current disk exactly); shipped edition SVGs unchanged by the run. (`freeze-baseline-ed-r2.log`)
- **`pdftotext` print vs web: byte-identical**, plain and `-layout`, 48,079 bytes each. (`print.txt`, `web.txt`, `print-layout.txt`, `web-layout.txt`)
- **P8 true last baseline (PyMuPDF): max span origin y = 1968.0 pt** (footer "A Lucerna", 12.75 pt; page height 2025 pt) — matches KIT. **Min font whole doc 10.125 pt; P8 min font 10.125 pt** (floor 9.75 pt). SVG max text-node y = 2624.0 on all 8 pages (footer line; page height 2700).
- **`tables.py vol 2026-w51` → vol 8 ✓.** (`tables.py` furniture for native `en` errors with "no established furniture column for native 'en'" — a tool gap, not an edition defect; `freeze --strict-cjk` does not apply to this pt-target edition.)

## 4. Task-specific checks (round-2 brief)

- **Q150 (known defect class, export script open-question branch):** text.md:1333 = `150. ✓ Model text below (100 words)` ✓. P8 SVG contains `150.` + `✓` + `Model text below (100 words)` as separate text runs ✓. Print PDF pdftotext line 2616: `150. ✓ Model text below (100 words)` ✓. `content8.py:139` is `== "Writing"` and in sync with the `"Writing"` type at `:111` ✓. Model text is 100 words by the code's rule (split, exclude standalone "—") ✓. Full Answers section of text.md read in full (all 150 answers checked against their stems).
- **"Escreva" ×3 — all legitimate, verified, not leakage.** `content8.py:112` — Q150 stem `«O fim de ano no Brasil» Escreva 80–100 palavras: um cartão de Natal…`, instr="Write" (Portuguese target-language writing prompt); text.md:1023 same stem ✓; print PDF pdftotext exactly 1 occurrence, line 2222, the same stem ✓.
- **Token-aware key-in-article check — all 150 keys, my own run** (registry extracted by AST-parsing content\*.py as text, never imported; `keycheck-r2.py` / `keycheck-r2.txt`): 140/150 keys verbatim clean; 8 prefix-only, all legitimate verb conjugations whose infinitive/stem appears in the body (Q16 compara~comparar, Q18 recebemos~receber, Q40 anunciaram~anunciar, Q76/77 sairá~sair, Q78 sairão~sair, Q79 começará~começar, Q140 começará~começar); Q22 key `7,5` confirmed present as substring in body (tokenizer artifact, not absent); Q150 key "Texto modelo abaixo" — "abaixo" absent from body, but the key is a meta-pointer (model text below), not article content — not a defect. **Zero genuine missing keys.** (The builder's three-way (c) check covered only 64 keys by first word; this run covers all 150 by token.)
- **Keys vs core: all 150 registry keys byte-identical to core-pt answers.**
- **Furniture labels (F1 class):** all Portuguese box titles retained byte-identical to core (A SEMANA EM NÚMEROS, AGORA VOCÊ, NESTA EDIÇÃO, QUIZ RELÂMPAGO, ERROS COMUNS, CARTAS DOS LEITORES, FRASES DA SEMANA, A PRÓXIMA SEMANA, OS DOMINGOS DO ADVENTO, PALAVRAS DA MÚSICA, etc.). ED-only all-caps titles are masthead furniture only (14 TO 20 DECEMBER 2026, EIGHTH EDITION, EVERY WEEK IN PORTUGUESE, PORTUGUESE TEXT, PORTUGUESE TEXT/ENGLISH EXPLANATIONS, PORTUGUESE WEEKLY, THE 13TH SALARY, THE CINEMA, THE MEGA DA VIRADA) — legitimate English furniture; no box title translated wholesale. Glosses/instructions are English ("Fill in", "Write", "Answer", "Match word to definition", "Build the sentence", "Rewrite", "The answers are on page 8"). ✓
- **Leakage scan** (SVG text nodes, base64 stripped): TO-FILL ×1 (P3, legitimate placeholder — see below), VOL.7 ×1 (P7, legitimate); TODO/FIXME/2026-w50/VOL.6/W50/W49 = 0 in text nodes. P1 has 3 non-U+3000 CJK chars, all inside the moth logo's `<title>Lucerna 三色蛾</title>` (non-rendered accessibility title, identical in core) — not a defect. U+3000 counts per SVG 8–13 (full-width space separators per SOP §1.1); text.md has 50 U+3000.
- **D2 junction / masthead:** "VOL. 8　EIGHTH EDITION" with U+3000 separator renders correctly on the P1 card; no eaten space observed anywhere.
- **Weekday verification (`date -d`, TZ America/Sao_Paulo):** 2026-11-19, 11-20, 11-21, 11-27, 11-29, 11-30, 12-02, 12-03, 12-04, 12-05, 12-06, 12-07, 12-09, 12-12, 12-13, 12-14, 12-15, 12-16, 12-17, 12-18, 12-19, 12-20, 12-21, 12-25, 12-26, 12-31, 2027-01-01, 2027-01-18, 2027-01-24, 2027-01-26, 2027-01-27. All weekday claims in the text match (e.g. Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 31 Thu, Jan 1 2027 Fri, Jan 24 2027 Sun, Jan 26 2027 Tue, Jan 27 2027 Wed, Nov 21 2026 Sat, Nov 29 2026 Sun).
- **Cross-references:** all 8 P7 "FRASES DA SEMANA" quotes appear verbatim in the issue with correct source pages; P7 "A PRÓXIMA SEMANA (VOL.9)" dates consistent with P1/P3; P1–P7 cross-references consistent (day strips, "O PLANO DA ESPERA", chart 50.4+49.6=100, "A SEMANA EM NÚMEROS").

## 5. External fact spot-checks (web search, 2026-12-08) — all verified except the two strip dates in §6

- **Copa do Brasil final:** Palmeiras 2–1 Grêmio, Sun 6 Dec 2026, Mané Garrincha, first single-match final, 38th edition, 5th title (1998, 2012, 2015, 2020, 2026), goals Flaco López + Jhon Arias 1st half, Wallace 2nd half, 67,072 attendance, Palmeiras finished a man down. Sources: CBF, palmeiras.com.br, Wikipedia.
- **Brasileirão 2026:** Flamengo 82 pts champions (title decided 21 Nov, 1–1 vs Palmeiras; 0–0 Chapecoense round 38), Palmeiras 75, Botafogo + Internacional relegated (Inter lost 3–2 Cruzeiro, Botafogo lost 4–0 Santos), Grêmio saved beating Mirassol 1–0 (Wed 2 Dec, Gustavo Martins header; Grêmio 16th, 44 pts), Pedro 21 goals tied with Viveros; club counts 10 titles incl. 1987 Copa União vs 9 official.
- **Fuvest:** 2nd phase Sun 6 + Mon 7 Dec; essay options exactly as printed ("O ser humano é mortal, mas suas criações, nem sempre" / 1st-person narrative of G.H.'s appearance, undescribed by Lispector); 31,682 called (~31.7 mil), 8,147 places; 10 discursive Portuguese + essay day 1, 12 specific-subject day 2; gates 12h–13h, 4h; 6.5% absence day 1; 1st call 26 Jan 2027.
- **InfoGripe/Fiocruz bulletin Thu 3 Dec (SE 47, 22–28 Nov):** covid SRAG admissions rising in exactly the paper's ten states + DF (Bahia, MT, MS, Goiás, MG, SP, RJ, ES, PR, SC + DF); PJ.2.1 WHO-monitored since 19 Nov (WHO risk evaluation dated 19 Nov); 50.4% of virus-identified SRAG deaths in last 4 weeks; 8,193 SRAG deaths in 2026.
- **Mega da Virada:** draw Fri 1 Jan 2027, 11h, Espaço da Sorte, São Paulo; first-time date change; prize over R$ 1 billion; bets until 22h Dec 31; exclusive sales from Dec 16; prize does not accumulate — goes to quina (90% sena / 5% quina / 5% quadra) — Q123 confirmed.
- **Sandy & Junior:** residency "Nada É Por Acaso", 6 nights Nubank Parque (1, 3, 9, 11, 23, 25 July 2027) + 6 extra dates (29, 31 July Nubank Parque; 24, 26, 30 Sept, 2 Oct MorumBIS); 363k virtual-queue peak; pre-sale sold out in under 2 hours (1 Dec); 20 years after duo ended (2007), 8 years after "Nossa História" tour (2019). Extra dates announced Fri 4 Dec, before 7 Dec press time.
- **Multishow 2026:** Wed 9 Dec, Farmasi Arena, Rio; hosts Tadeu Schmidt + Kenya Sade; Anitta leads with 10 nominations (Artista do Ano, Álbum do Ano «Equilibrivm I e II», Hit do Ano «Desgraça»); João Gomes 6, Jão 5; Alceu Valença special trophy for 80 years; 19 categories, public voted in all for first time.
- **13th salary:** 2nd instalment by Fri 18 Dec (legal deadline 20 Dec = Sunday); 1st instalment by 30 Nov, half salary, no deductions; 2nd carries INSS + IRRF.
- **Bolsa Família:** December payment unified from Dec 10, no NIS wait; minimum R$ 691 per family (new floor since Oct 2026, Decree 13.120/2026, +15.04% from R$ 600); previous calendar's first dates 10, 11, 14 Dec consistent with staggered NIS calendar.
- **Dune/Avengers ("Dunesday"):** Avengers: Doutor Destino Brazil premiere Wed 16 Dec (Disney Brasil; pre-screenings from 15 Dec); Dune: Parte Três Thu 17 Dec, advance sessions 15–16 Dec; Russo brothers, RDJ as Doom, Chris Evans back as Steve Rogers; Dune adapts «Duna: Messias», Timothée Chalamet.
- **Unesp:** 2nd phase Sun 13 + Mon 14 Dec, same 35 cities; 36 discursive questions + essay; 65,706 candidates, 5,850 places; Medicine 90 → 105 places; 1st-phase result Mon 7 Dec; final result 27 Jan 2027.
- **Enem retake:** Tue 15 + Wed 16 Dec, approved requests only (Inep result 27 Nov; request window 16–20 Nov); Tue = 45 linguagens + 45 humanas + redação (different theme), 5h30; Wed = 90 questions (45 math + 45 nature), 5h; grades 18 Jan 2027.
- **Portugal football weekend 5–6 Dec:** Braga 3–2 Arouca (won by the minimum), Santa Clara 2–2 Porto (Sat 5 Dec), Nacional 0–4 Benfica (Sat 5 Dec — see Issue 3). Portugal women's team loss to Iceland not separately confirmed.
- **Not re-verified in this round** (core round-3 FINAL covered them; noted as not re-checked, not as issues): 2026 IR exemption for 13th up to R$5k/month (phrased cautiously "em regra" in the paper); retirees' early 13th payment Apr–Jun; INSS 7.5–14% range; cod +34% / basket €60.22 / cod €22.42/kg (Deco Proteste); concert dates (Slayer 17 Dec, Roberto Carlos 18 Dec, Lionel Richie 19–20 Dec, Natal das Estrelas 19–20 Dec); Sócrates doc 4 Dec Globoplay; Encontro de Natal 26 Dec; Supercopa 24 Jan 2027; Thomas Nast 1881; Marina Sena nomination count; summer solstice Mon 21 Dec 17h50; Advent candle sequence.

## 6. Issues — 3

### Issue 1 — Q98 answer key does not fit its stem (number agreement)

- **Location:** P6, section D "AS PALAVRAS DA PROVA"; stem in `content56.py` (P6 D, 2nd item), text.md, and print PDF p.6: "As ___ por covid-19 estão crescendo em dez estados." Answer key 98 (registry; text.md Answers section; P8 RESPOSTAS "— Page 6 —"): "internação".
- **Problem:** the blank follows plural "As", so the sentence requires plural "internações" (the article itself says "as internações … estão crescendo"). The printed key "internação" (singular lemma) makes the completed sentence ungrammatical ("As internação por covid-19 estão crescendo") and marks a learner who writes the correct plural wrong.
- **Evidence:** agreement check over all 150 registry entries (AST-parsed) found exactly this one noun-agreement mismatch (plus one false positive, Q120, whose key is the MC letter "A" for "é às ___ da sexta" — not a noun case). Sibling keys in the same exercise fit their blanks (Q97 linhagem, Q99 adesão, Q100 reforço), and the same exercise family elsewhere inflects keys to fit (Q72 "convocados", Q73 "vagas", Q75 "portões" — all plural to match their blanks). The P6 D word box gives lemmas, but the paper's own convention is that the key is the form that fits the blank.
- **Provenance:** inherited from core-pt: key byte-identical to core (core text.md:1889 "98. internação — internação = ficar no hospital para tratamento"; core stem identical at core text.md:1280). Core round-3 report does NOT mention internação/Q98 — not adjudicated, a latent inherited defect. It still ships in this edition, so it counts against this edition.
- **Fix suggestion (for coordinator/fix agent, NOT applied by me):** change the Q98 registry key to "internações" (and adjust its note/gloss accordingly, e.g. "internações = hospital stays for treatment"); this requires a core fix + fan-out rebuild since the key is inherited byte-identical from core-pt. Alternatively the coordinator may adjudicate the lemma-as-answer reading — but the sibling-key convention and the ungrammatical completed sentence argue for the fix.

### Issue 2 — P4 day strip misdates Grêmio 1 × 0 Mirassol as "Dom 06.12"

- **Location:** P4, "O FIM DA TEMPORADA, DIA A DIA" table, row "Dom 06.12 — Brasileirão — Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter caem" (text.md:435–465 area; `svg/p4-esporte.svg`, text node at y=1385).
- **Problem:** the match was played **Wednesday 2 December 2026** (round 38), not Sunday 6 December. The strip contradicts itself: the other round-38 game, Flamengo 0 × 0 Chapecoense, is correctly dated "Qua 02.12" in the same table — all round-38 fixtures were played on Dec 2.
- **Evidence:** onefootball ("nesta quarta-feira (2), na Arena"), VAVEL ("Na noite desta quarta-feira (2)"), bolavip ("nesta quarta-feira (2)") all place the match on Dec 2; multiple sources confirm the Brasileirão ended on Wednesday Dec 2 with the title/relegation decided that night (Grêmio 16th, 44 pts, saved by Gustavo Martins' header). The strip's own footnote says "os jogos de novembro e de 2 de dezembro já tinham acontecido", which is consistent with the Grêmio game being a Dec 2 game.
- **Provenance:** inherited from core-pt (core text.md:720–760 strip is identical). Core round 3 checked only that the weekday labels match the printed dates ("21/11 sáb · 02/12 qua · 05/12 sáb · 06/12 dom · 13/12 dom — todos batem com o impresso ✓") — it did not check whether the events actually happened on those dates. The P4 article body itself is correct (it gives no date for the Grêmio–Mirassol game); the error is strip-only.
- **Fix suggestion:** change the row date to "Qua 02.12" (it will then share the date with the Flamengo–Chapecoense row, which is correct — both are round-38 games on the same day). Requires a core fix + fan-out rebuild.

### Issue 3 — P4 day strip misdates Benfica 4 × 0 Nacional as "Dom 06.12"

- **Location:** P4, "O FIM DA TEMPORADA, DIA A DIA" table, row "Dom 06.12 — Portugal — Benfica 4 × 0 Nacional" (text.md:435–465 area; `svg/p4-esporte.svg`, text node at y=1297).
- **Problem:** the match was played **Saturday 5 December 2026**, not Sunday 6 December. The strip contradicts itself: the same round's other games, Braga 3–2 Arouca and Porto 2–2 Santa Clara, are correctly dated "Sáb 05.12" in the row directly above.
- **Evidence:** probascore results listing places "CD Nacional, 0–4, SL Benfica" under Saturday 05 Dec 2026 (its Sunday 06 Dec listing has Famalicão, Estoril, Amadora, Rio Ave — no Benfica); oddscalendar: "05 DEC, FT, Nacional, Benfica, 0 4"; contemporary match reports place Benfica's win "earlier the same day" as Porto's Saturday Dec 5 game. The P4 article body itself is correct (it dates the Portugal games only as "the weekend of 5 and 6 December"); the error is strip-only.
- **Provenance:** inherited from core-pt (core text.md:720–760 strip is identical). Same core-round-3 gap as Issue 2 (weekday labels checked, event dates not checked).
- **Fix suggestion:** change the row date to "Sáb 05.12" (the fix agent may merge it into the existing "Sáb 05.12 — Portugal — Braga vence; Porto 2 × 2 Santa Clara" row or list it as a separate row on the same date). Requires a core fix + fan-out rebuild.

## 7. Non-issues (checked, adjudicated, not defects)

- Q150 ✓ in text.md/SVG/PDF; `content8.py:139 == "Writing"` in sync with `:111`.
- "Escreva" ×3: Q150 Portuguese writing stem only — legitimate target-language content.
- P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` — carried from core (ceremony Wed 9 Dec, after 7 Dec press time); printed placeholder, expected.
- VOL.7 ×1 (P7 reader-letters disclosure: "the best texts from VOL.7 did not arrive before press time") — legitimate.
- P7 A2 column repeats the «em»-with-date point twice — deliberate recapitulation, core round 3.
- P3 «PALAVRAS DA MÚSICA» and «Nota» boxes use «·» as list separator — established glossary-box style, core round 2.
- Q56–59 comparatives compare goals to points — number-only practice, core round 2.
- Q22 key `7,5` vs English note `7.5%` — English decimal-point convention in the reader-language note, intentional, round 1.
- Large white gap between P7 "FRASES DA SEMANA" and the "A PRÓXIMA SEMANA (VOL.9)" band — layout whitespace, not a defect.
- P1 masthead U+3000 separators render with correct spacing; no D2 eaten-space defect.

## 8. Visual check — 8 cards (cards/\*.png, viewed in full)

- **P1:** masthead, photo + English caption, quiz; no overflow, overlap, truncation, or footer intrusion. ✓
- **P2:** day strip + exercises; clean. ✓
- **P3:** Roberto Carlos photo + English caption, TO-FILL visible in article text, Advent box; clean. ✓
- **P4:** day-strip table + numbers box; clean layout — the two misdated rows (Issues 2–3) render legibly and are visually fine; the defect is the dates, not the rendering. ✓ (layout)
- **P5:** library photo + English caption, "O PLANO DA ESPERA"; clean. ✓
- **P6:** chart bars 50.4%/49.6% proportional, timeline box; Q98 stem visibly reads "As ___ por covid-19 estão crescendo em dez estados." ✓ (layout; the defect is the answer key, Issue 1)
- **P7:** three level columns with English translations tight under Portuguese paragraphs, ERROS COMUNS (4 items), A PALAVRA, CARTAS DOS LEITORES (editor's example + VOL.7 disclosure + VOL.9 promise), FRASES DA SEMANA (8 quotes + page attributions), A PRÓXIMA SEMANA (VOL.9) band, Santa image + English caption; clean. ✓
- **P8:** sections A–H, model text, Copacabana photo + English caption, RESPOSTAS with all 150 answers, "150. ✓ Model text below (100 words)" visible; clean. ✓

**Verdict: NOT FINAL — 3 issues.**
