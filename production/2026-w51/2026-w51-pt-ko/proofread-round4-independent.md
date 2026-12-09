# Proofread — Round 4 (independent) — 2026-w51-pt-ko

- Edition: 2026-w51-pt-ko (target pt, reader ko), VOL.8, issue 2026-12-14 – 2026-12-20
- Round: R4, full fresh independent round (not a re-check of FIX5 only)
- Date: 2026-12-09 (UTC)
- Basis: post-FIX5 render. R3 was FINAL, 0 issues, on pre-FIX5 SHAs. FIX5 fixed in-map, core-pt untouched: Q98 key singular → plural `internações`, and both P4 strip dates (Grêmio Dom 06.12 → Qua 02.12, Benfica Dom 06.12 → Sáb 05.12, rows reordered chronologically).
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-ko-r4-dec08/`

## 1. SHA verification — all four match

| File | Bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ko.text.md` | 52,814 | `237e575de1d6f446ba35d11c06c2bc369a6cf54a992c63d052c04170b83153e5` |
| `Lucerna-VOL8.pdf` (print) | 13,158,607 | `9515ed455676feb1298f31111a08b577fcf4c93e007fc1406cdd09d6e37fcd68` |
| `Lucerna-VOL8.web.pdf` | 1,312,751 | `e069572e4baff2c44d1a1241d46e787bd99a39b4757ed5daae158765cf6da4bf` |
| `ABSTRACT.txt` | 403 | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` (unchanged) |

## 2. Gates — all re-run independently on the new render

| Gate | Result |
|---|---|
| `freeze.py baseline` (edition) | **8/8 SVGs byte-identical** (p8 `18b1c3c0fa939d8e…`) |
| `freeze.py baseline` (core-pt) | **8/8** (p8 `aba91276bff825bb…`, matches core KIT §4 hash) |
| `freeze.py diff` core-vs-edition | added CJK **3,540**, added Latin **284**, removed **368** (identical to FIX5) |
| `p8.py compare` core-p8 vs edition-p8 | **CLEAN**, core 150 noted, edition 150 noted, missing=[], extra_count=0, **keydiff=[98]** only (the deliberate documented Q98 plural deviation — accepted) |
| `p8.py extract` edition P8 | noted set **150/150** |
| `occlusion_audit.py` (real run) | selftest OK (all 6 planted classes fired), **0 flags** |
| `boxtitle_check.py` | 20 titles, 467 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** |
| `spill_sweep.py` | 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE** |
| `pdftotext` print vs web | **byte-identical** raw (51,297 B) and `-layout` (108,436 B); both PDFs 8 pages, 1462.5 × 2025 pts |
| P8 geometry | true last baseline max non-footer text y **2537.09** (22.91 inside 2560 guide); min font **10.125 pt** (SVG 13.5 px × 0.75; same as core, above §1.1 floor 9.75 pt) |
| D2 junctions (R3's script, re-run) | **163 junctions, 0 at ≤1 px, 0 unmeasured** |

## 3. Q98 and Q150 — no regression

- Q98: `text.md:1229` `98. [B2] 문장 완성 — internações (internações = …)`; P8 SVG y=1953.2 `98. internações — internações = …`; print text line 2469; registry key `internações`, note `internações = 치료를 위해 병원에 입원하기`; `content56.py:234` plural confirmed. Word-bank gloss (`content56.py:126`) and bridge (`:231`) stay singular citation form (deliberate, per FIX5).
- Q150: `text.md:1333` exactly `150. ✓ 아래 모범 글 (100단어)`; print + web text layer line 2629 identical; P8 SVG y=2371.8 identical; exactly 2 `✓` nodes in P8 SVG (header legend + Q150); `Texto modelo abaixo` **0 occurrences** in text.md and both PDF text layers; `content8.py:139` still `if e_["type"] == "글쓰기":`. Model text **100 words** (101 whitespace tokens minus standalone `—`, same convention as core KIT; counted independently).

## 4. P4 strip dates — verified independently via the web (own searches, not the fix agent's sources)

Strip order in `text.md:437-473` and `content34.py:153-158` is chronological: 21.11 → 02.12 → 02.12 → 05.12 → 05.12 → 06.12 → 24.01. Print text layer confirms row-date pairing (`Qua 02.12` ×2, `Sáb 05.12` ×2, `Dom 06.12` ×1, Palmeiras row only). All weekdays confirmed with `date -d` (America/Sao_Paulo).

| Row | Verification |
|---|---|
| Sáb 21.11 Palmeiras 1×1 Flamengo, title decided | Sportradar (matchday 36, Sat 21 Nov 2026, 1–1, Nubank Parque) + OneFootball ("drew 1–1 with Palmeiras this Saturday (21)… clinched the 2026 Brasileirão") |
| Qua 02.12 Flamengo 0×0 Chapecoense, trophy party at Maracanã | Sportradar + OneFootball (Wed 2 Dec 2026, round 38, 0–0, trophy lifted; Flamengo finish 82 pts) |
| Qua 02.12 Grêmio 1×0 Mirassol | Sportradar (round 38, Wed 2 Dec 2026, Arena do Grêmio) + OneFootball (Gustavo Martins 67', published 2026-12-03T02:32:12Z) + FIFA match centre (02 Dec 2026) |
| Sáb 05.12 Braga vence; Porto 2×2 Santa Clara | Sportradar (Santa Clara 2–2 Porto, Sat 5 Dec 2026, matchday 13) + Sky Sports; Braga 3–2 Arouca Sat 5 Dec 2026 (Sportradar, Sky Sports; Gabri Martínez 17'/35', Gabriel Silva 79') |
| Sáb 05.12 Benfica 4×0 Nacional | sportmetrics ("Benfica won 4–0 away at Nacional… on Saturday 5 December 2026", matchday 13, 15:30 UTC, Estádio da Madeira) + Sky Sports live commentary 05.12.2026 + OneFootball (Pavlidis hat-trick, published 2026-12-05T17:29:16Z) + Wikipedia 2026–27 S.L. Benfica season |
| Dom 06.12 Palmeiras 2×1 Grêmio, Copa final, penta, Mané Garrincha | Sportradar (Final, Sun 6 Dec 2026, Palmeiras 2–1) + Brazil Minute (6 Dec 2026, Mané Garrincha, 5th title, Flaco López + Jhon Arias first half, Wallace second half) + official Palmeiras YouTube. Note: one source (Stadiro) lists the venue as "Arena do Grêmio" — conflicts with the majority; the strip follows the majority |
| Dom 24.01 Flamengo × Palmeiras, Supercopa 2027 (prévia) | CBF 2027 calendar via OneFootball (Supercopa Rei January 24); Flamengo (league champion) vs Palmeiras (cup winner) confirmed by multiple sources; 2027-01-24 = Sunday (`date -d`) |

## 5. Full read of text.md (lines 1–1333) + independent fact checks

Counts confirmed: exercises 150, continuous 1–150; by page 10/18/18/18/18/18/12/38; A2 48 / B1 71 / B2 31. All 150 answers re-checked against stems/articles. Weekdays verified with `date -d` (America/Sao_Paulo): Nov 29 Sun, Dec 3 Thu, Dec 4 Fri, Dec 5 Sat, Dec 6 Sun, Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 21 Mon, Dec 25 Fri, Dec 26 Sat, Dec 31 Thu, Jan 1 2027 Fri, Jan 24 2027 Sun — every weekday named in the text matches.

Independently verified via own web searches (all pass):

- **Cinema (P1 lead):** «Vingadores: Doutor Destino» Brazil Dec 16 (Disney Brazil Nov 23 trailer announcement, "in theaters across the country starting on December 16"; also IMDb/CineSum/SuperHeroHype). Note: some sources list Dec 17 as the official Brazilian date with Dec 16 previews; the edition follows Disney's latest announcement and the majority of current listings — not a defect. «Duna: Parte Três» Brazil Thu Dec 17 (Warner Bros. Pictures Brazil, official trailer; early screenings Dec 15–16).
- **Fuvest 2nd phase Dec 6–7:** 31,682 called ("cerca de 31,7 mil"), 8,147 USP places, 10 discursive PT questions + essay day 1 (100 pts), 12 questions day 2 (100 pts), gates 12:00–13:00, 4h, 6.5% day-1 abstention, 1st call Jan 26 2027; essay topics (mortality dissertation / 1st-person narrative describing G.H., Clarice Lispector, who does not describe her in the novel).
- **Unesp 2nd phase Dec 13–14:** 35 cities, 65,706 / 5,850, 36 discursive + essay, 1st-phase result Dec 7, final result Jan 27 2027; Medicine Botucatu 90 → 105 places (85 via Vestibular Unesp 2027).
- **Enem reaplicação Dec 15–16:** request window Nov 16–20, results Jan 18 2027, day 1 = 45 linguagens + 45 humanas + redação (5h30), day 2 = 90 questions (45 math + 45 nature, 5h), only the missed day retaken, logistical/infectious-disease grounds incl. covid/influenza. (The edition's "resultado saiu em 27 de novembro" for the reaplicação request result was not explicitly confirmed by the sources found; not contradicted either — see Observation O4.)
- **InfoGripe Fiocruz bulletin Thu Dec 3 2026 (epi week 47):** covid SRAG hospitalizations rising in exactly the 10 states listed (BA, MT, MS, GO, MG, SP, RJ, ES, PR, SC) + DF; 50.4% of virus-identified SRAG deaths in last 4 weeks; 8,193 SRAG deaths in 2026; PJ.2.1 WHO risk evaluation Nov 19. The edition's causal phrasing "A alta está ligada à circulação da linhagem PJ.2.1" is editorial linkage; not contradicted by sources found, not counted as a defect. Ministry of Health WhatsApp/GOV.BR vaccination messages (started week of Nov 23, announced Nov 26; elderly booster every 6 months).
- **Sandy & Junior residency "Nada É Por Acaso":** 6 nights Nubank Parque 1/3/9/11/23/25 July 2027 + 6 extras (29/31 July Nubank Parque; 24/26/30 Sept, 2 Oct MorumBIS), 363k+ virtual-queue peak, pre-sale sold out <2h, 20 years after duo ended, 8 years after 2019 "Nossa História" tour.
- **Multishow 2026:** Dec 9, Farmasi Arena, hosts Tadeu Schmidt + Kenya Sade, Anitta 10 nominations (Artist/Album «Equilibrivm I e II»/Hit «Desgraça»), João Gomes 6, Jão/Marina Sena/Jota.pê 5 each, Alceu Valença Special Award, 19 categories, first time public votes in all 19. Alceu Valença turned 80 in 2026 (b. 1 July 1946).
- **Concerts:** Slayer Dec 17 Nubank Parque, Reign in Blood 40 years (1986); Roberto Carlos Dec 18 Ginásio do Corinthians; Lionel Richie Dec 19 Nubank Parque + Dec 20 Sala São Paulo; Ed Sheeran Dec 5–6 Nubank Parque, Dec 5 sold out; Primavera Sound Dec 5–6 Interlagos (Gorillaz, The Strokes, FKA twigs, Lily Allen); Djavan Dec 12 AND 13 Pacaembu, 50 years.
- **Sócrates Brasileiro:** premiered Fri Dec 4 on Globoplay, Walter Salles, 5 episodes, 15 years after Sócrates' death (Dec 4, 2011).
- **Mega da Virada 2026 (contest 3100):** draw moved to Fri Jan 1 2027, 11h, Espaço da Sorte, São Paulo; prize estimated >R$ 1 bilhão; simple bet R$ 6.00; bets until 22h Dec 31; 90% sena / 5% quina / 5% quadra (no accumulation → quina). Q123 B (quina) correct.
- **Bolsa Família December:** unified payment Dec 10 for all (announced Dec 2 by MDS/Caixa); previous calendar 10/11/14 Dec by NIS; minimum R$ 691/family since Oct 2026 (raised from R$ 600).
- **Portugal women's NT:** lost to Iceland 2–1 (Dec 1, Guimarães) and 3–1 (Dec 5, Reykjavík), 5–2 aggregate, missed 2027 Women's World Cup.
- **Encontro de Natal:** Sat Dec 26, Palco Rio, Copacabana, Zeca Pagodinho + Alcione + Jorge Aragão, free, "O Maior Encontro do Samba" (prefeitura.rio official release).
- **Summer solstice:** Mon Dec 21, 17h50 Brasília (USNO).
- **Pedro artilheiro:** 21 goals, tied with Kevin Viveros (Athletico-PR), Troféu Roberto Dinamite (CBF official); Pedro 27 goal participations (21+6 assists).
- **Bacalhau / Christmas basket (Portugal):** DECO Proteste Dec 2 reading — basket €60.22 (record), bacalhau graúdo €22.42/kg vs €16.71 a year ago, +34.2%; oil +20%, cabbage +14% (all match the P2 article).
- **13º salary:** 2nd installment legal deadline Dec 20, which falls on a Sunday in 2026 → pay by Fri Dec 18 (Lei 4.749/1965; predominant reading, Serasa/Gazeta Mercantil); IR exemption on 13º up to R$ 5,000 (Lei 15.270/2025); INSS 7.5%–14% range.
- **Answers spot-checks (all correct):** conjugations incl. `sairão` (feminine-plural `As notas`), `respondeu` (feminine `a covid`), `esgotou`/`acendeu` (feminine `a pré-venda`/`a vela`); numbers (82 pts, 75 pts, 21 goals, R$ 691, 34%, 50.4%/49.6% = 100%, 8,193 deaths, 65,706/5,850, 31.7 mil/8,147); matching keys Q25–28, Q52–55, Q141–144; comparatives Q56–59; Q112 B (`estrear`, future subjunctive); Q126 A (four Advent candles, three purple + one pink); Q128 C (Thomas Nast, desenhista).
- **P7 FRASES DA SEMANA 8/8** verbatim from this issue's own articles with correct page refs (P1 headline, P1 Mega R$ 1 bilhão, P2 13º, P3 Sandy & Junior headline, P4 Pedro artilheiro, P5 Fuvest redação, P6 covid, P7 Papai Noel × Pai Natal).
- **P7 "A PRÓXIMA SEMANA (VOL.9)" footer:** all dates verified (summer Dec 21 17h50, Natal Dec 25, Encontro de Natal Dec 26, Réveillon Dec 31, Mega draw Jan 1 11h).

### Registry + key-in-article check (own scripts, scratch)

- Fresh-process registry dump (`dump_registry_r4.py`, sanctioned `runpy` pattern; no edition module imported directly; SVG hashes byte-identical after the dump): **150 entries**; by page 10/18/18/18/18/18/12/38; levels A2 48 / B1 71 / B2 31; types 문장 완성 74 / 객관식 49 / 단어 연결하기 12 / 문장 만들기 7 / 참·거짓 3 / 다시 쓰기 4 / 글쓰기 1; Q150 unchanged; **all 150 notes contain Hangul**.
- Token-aware key-in-article check (`keycheck_r4.py`, pre-Answers region = text.md lines 1–1030): total 150 → full coverage 57, partial 2, zero 17, N/A 74 (choice letters A/B/C/a/b/c/d and Q150 model key). Adjudications, all resolved as non-defects:
  - 10 numeric keys (Q1–6: 16/17/18/6/2/82; Q21: 18; Q22: 7,5; Q23: 691; Q24: 34) — numerals verified present in article body (e.g. Q4 stem "A final da Copa foi Palmeiras ___ × 1 Grêmio" → 2; Q5 "A aposta simples custa R$ ___" → 6 from R$ 6,00; Q22 INSS 7,5%; Q23 Bolsa Família R$ 691; Q24 bacalhau +34%).
  - 5 conjugation keys (Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`, Q76–79 `sairá/sairão/começará`) — lemma/infinitive given in the stem or article (e.g. Q16 stem `(comparar)`; Q18 `receber` in P2 article line 191); correct conjugated forms, need not appear verbatim in articles.
  - Q140 partial: `O verão começará na segunda, 21.` — tokens o/verão/na/segunda present; `começará` is the future-tense rewrite of article "o verão começa" (line 911, Monday 21 Dec, 17h50); correct.
  - Q150 partial: registry key only, not printed; allowed existence per brief.
  - Every key's number line present in the Answers list (missing: none).

### ABSTRACT.txt

Korean, 1 line, 0 ASCII double quotes; masthead + target name + A2–B2 + 150 exercises, topics from this issue, week dates 14–20 Dec 2026. Pass.

## 6. 8-card visual check (cards/*.png, all read)

- **P1 capa:** clean; lead headline, gloss strip, "A SEMANA EM NÚMEROS", quiz relâmpago Q7–10, footer `제 1 면 / 총 8 면`. No overflow/overlap.
- **P2 vida:** clean; timeline strip QUA 16 / SEX 18 / SÁB 19 / DOM 20, exercises 11–28, footer present.
- **P3 cultura:** clean layout, no overflow/overlap; Roberto Carlos photo + caption fine. **The Maria Rita sentence (Issue 1) is visible in print** in the second column.
- **P4 esporte:** strip visually confirmed — 7 rows, chronological, correct dates; production note "esta edição fechou em 7 de dezembro" present; exercises 47–64 clean.
- **P5 jovens:** clean; "O PLANO DA ESPERA" box dates correct (Fuvest 1ª chamada Jan 26, Unesp final Jan 27, Enem notas Jan 18 2027); library photo + caption fine; exercises 65–82.
- **P6 aprofundamento:** clean; SRAG chart bars proportional (Covid-19 50,4% slightly longer than Outros vírus 49,6%); "O CAMINHO ATÉ A ALTA" box numbers match the article; exercises 83–100; Q98 stem visible.
- **P7 língua:** clean; FRASES DA SEMANA 8/8 with page refs; Thomas Nast image + caption ("«Merry Old Santa Claus», 1881"); "CARTAS DOS LEITORES" correctly labelled as an editorial example ("편집부의 예시 글이며, 실제 편지가 아닙니다"); VOL.9 preview strip dates all verified.
- **P8 avaliação:** clean; exercises 113–150, Q150 model text present, Answers list complete 1–150 with Q98 `internações` and Q150 `✓ 아래 모범 글 (100단어)`; tail ends inside the page, footer present.

## 7. Issues

### Issue 1 — P3 article names Maria Rita in the «Natal das Estrelas» benefit concert; she is not in it

**Location:** `text.md:319` (P3 article, second column); source `content34.py:19`. Also visible in the printed P3 card. No exercise mentions Maria Rita (grep confirms only `content34.py:19`); the P1 "A SEMANA, DIA A DIA" line 85 ("Sáb 19 — Lionel Richie no Nubank Parque; o Natal das Estrelas em Salvador.") names no artist and needs no change.

**Printed text:** "E em Salvador, o «Natal das Estrelas», no Teatro Castro Alves, reúne Ivete Sangalo, Zeca Baleiro e Maria Rita num concerto beneficente."

**Evidence (own searches):**

- Natal das Estrelas 2026 runs Dec 19–20 at TCA Sala Principal: **Ivete Sangalo Dec 19 (20h)**; **Zeca Baleiro + Guilherme Arantes Dec 20 (19h)**. Sources: aloalobahia Dec 2 ("Guilherme Arantes é confirmado em concerto beneficente da OSBA no TCA" — "se apresenta no dia 20 de dezembro, ao lado de Zeca Baleiro"); bahiasocialvip ("confirmado na segunda noite… domingo, 20 de dezembro… dividindo a apresentação com Zeca Baleiro"); anotabahia; brumadoverdade; pautaenoticias Nov 20 (Dec 20 = "Zeca Baleiro e uma atração surpresa" — the surprise guest, revealed Dec 2 as Guilherme Arantes). Plus Coral Vozes da Vida and pianist Erika Ribeiro on both nights (nv.inf.br Dec 3).
- **Maria Rita is not in that concert.** She has her own separate TCA show, "Redescobrir Vol. II", **Fri Dec 11, 19h, Concha Acústica** (a different hall of the same complex): Sympla listing (Dec 11, 19h–21h, Concha Acústica); aloalobahia Dec 4; minutozero ("Sexta (11/12), 19h: Maria Rita na Concha Acústica"); ouviram.com.br event table (11/12 Maria Rita, Redescobrir Vol. 2, Concha Acústica; 19/12 Natal das Estrelas with Ivete; 20/12 Natal das Estrelas with Zeca Baleiro — Maria Rita listed nowhere under Natal das Estrelas).
- The edition's close date is Dec 7 (P4 production note), and Guilherme Arantes was confirmed **Dec 2** — before the close — so the correct lineup was knowable when the edition was written.
- Likely mechanism: the TCA December programme announcement lists Ivete, Zeca, Maria Rita and Jau together (nv.inf.br headline: "TCA anuncia shows de Ivete Sangalo e Maria Rita em dezembro"); the edition grouped Maria Rita into the benefit concert instead of her own Dec 11 show.

**Fix suggestion (in-map, core-pt untouched, per parent decision 2026-12-09 00:35 UTC):** in `content34.py:19` + `text.md:319`, replace "reúne Ivete Sangalo, Zeca Baleiro e Maria Rita num concerto beneficente" with "reúne Ivete Sangalo, Zeca Baleiro e Guilherme Arantes num concerto beneficente" (or drop Maria Rita from the sentence). Re-render P3, re-run gates, then a fresh full proofread round. No exercise, key, or other page depends on this sentence.

## 8. Observations (not defects)

- **O1 — [TO-FILL] for Multishow winners (P3, carried from R3).** "Pela primeira vez, o público vota em todas as 19 categorias. [TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]" is verbatim core text, present in core export/SVG. The awards were Dec 9, after the edition closed Dec 7, so the winners were unknowable at close. Not counted as a defect (same call as R3). The winners are now knowable; filling it in-map alongside the Issue 1 fix is possible but is the coordinator's call, not this round's verdict driver.
- **O2 — P1 gloss word `bolão` (carried from R3).** Appears only in the gloss strip itself. Core verbatim; not a defect.
- **O3 — Q112 Korean note wording (carried from R3).** Says `«quando» + 미래형` where Q109–111 say `미래 접속법`. Loose wording, not wrong; not a defect.
- **O4 — P7 B2 example counterfactual (carried from R3).** `«Se o Palmeiras ganhar a Copa, é o quinto título.»` is counterfactual as a real-world statement (Palmeiras already won, Dec 6). Grammar example, core verbatim; not a defect.
- **O5 — Enem reaplicação request-result date.** The edition's "o resultado saiu em 27 de novembro" was not explicitly confirmed by the sources found; not contradicted either. Not counted as a defect.
- **O6 — Avengers Brazil date.** Some sources list Dec 17 as the official Brazilian date with Dec 16 previews; the edition's Dec 16 follows Disney Brazil's Nov 23 trailer announcement and the majority of current listings. Not a defect.
- **O7 — Stadiro venue conflict (P4 strip).** One source lists the Dec 6 Copa final venue as "Arena do Grêmio"; the majority (Sportradar, Brazil Minute, Palmeiras) say Mané Garrincha, Brasília. The strip follows the majority. Not a defect.

## 9. Verdict

**Verdict: NOT FINAL — 1 issue.**

One real factual error (Issue 1, Maria Rita in the Natal das Estrelas lineup). Everything else in this full fresh round passes: all four SHAs match, all gates green, keydiff=[98] only, Q98/Q150 verified, all 7 strip rows independently verified, all 150 keys checked, all 8 cards visually clean, ABSTRACT correct.
