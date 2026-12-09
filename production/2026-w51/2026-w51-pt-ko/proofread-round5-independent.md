# Independent proofread — 2026-w51-pt-ko, round 5 (R5)

Edition: Portuguese target × Korean reader, VOL.8, week 14–20 December 2026.
Proofreader: independent (fresh full round, SOP §8). Date: 2026-12-09.
Scope: re-confirm FINAL after FIX6 (Maria Rita out of the «Natal das Estrelas»
lineup, P3) + re-verify FIX5 items intact. Core-pt NOT touched, nothing in the
edition dir modified except this report. No git operations, no publish.

## 1. SHA verification (recomputed with sha256sum — all 4 match the brief)

| File | sha256 | Bytes | Match |
|---|---|---|---|
| `2026-w51-pt-ko.text.md` | `b2975e581ee3ba58c90d2f83ef4310138a9183584666c3acb47211606a10a1df` | 52,802 | YES |
| `Lucerna-VOL8.pdf` (print) | `2016aca8bf49289522470713a5a70d45f0594d24b9f0ffa559df0bc9f2a36a46` | 13,158,596 | YES |
| `Lucerna-VOL8.web.pdf` | `b9d315a1384386758171e9845c9f61028084b0fed1559cdd772f8c820357c871` | 1,312,735 | YES |
| `ABSTRACT.txt` | `b9be4fcfa2da951f0173eef92f80218913e4dacb9316babefb86643d55381fec` | 403 | YES (unchanged) |

## 2. FIX6 verification — Maria Rita (independent web checks, own fresh searches)

Weekdays confirmed with `date -d` (America/Sao_Paulo): Fri 11 Dec 2026,
Sat 19 Dec 2026, Sun 20 Dec 2026.

- **«Natal das Estrelas» 2026, Sala Principal do TCA, Salvador (OSBA benefit
  for Hospital Martagão Gesteira), two nights:** Sat 19 Dec, 20h — Ivete
  Sangalo; Sun 20 Dec, 19h — Zeca Baleiro + Guilherme Arantes. Sources
  (fresh searches this round): Sympla listing
  (https://bileto.sympla.com.br/event/130445 — "19/12 – Ivete Sangalo;
  20/12 – Zeca Baleiro e atração extra a ser anunciada");
  aloalobahia 2026-12-02
  (https://aloalobahia.com/noticias/2026/12/02/guilherme-arantes-e-confirmado-em-concerto-beneficente-da-osba-no-tca/
  — "O artista se apresenta no dia 20 de dezembro, ao lado de Zeca Baleiro";
  "A abertura acontece em 19 de dezembro, às 20h, com Ivete Sangalo como
  atração principal"); bahiasocialvip
  (https://bahiasocialvip.com.br/2026/12/guilherme-arantes-se-junta-a-osba-e-zeca-baleiro-no-natal-das-estrelas-2026/
  — "19 de dezembro (sábado), às 20h, com Ivete Sangalo; 20 de dezembro
  (domingo), às 19h, com Guilherme Arantes e Zeca Baleiro");
  anotabahia, brumadoverdade, nv.inf.br 2026-12-03
  (https://nv.inf.br/2026/12/03/tca-anuncia-shows-de-ivete-sangalo-e-maria-rita-em-dezembro/
  — the Natal das Estrelas paragraph lists Ivete Sangalo, Zeca Baleiro and
  Coral Vozes da Vida only). **Maria Rita is NOT in the benefit lineup.**
- **Maria Rita's show is a separate event:** «Redescobrir Vol. II»,
  Fri 11 Dec, 19h, Concha Acústica do TCA. Sources: Sympla listing
  (https://bileto.sympla.com.br/event/126867 — "Data: 11 de Dezembro de
  2026; Horário: 19 horas … Local: Concha Acústica do TCA");
  aloalobahia 2026-12-04
  (https://aloalobahia.com/noticias/2026/12/04/maria-rita-apresenta-novo-show-redescobrir-vol-2-em-salvador-ingressos-custam-a-partir-de-r-150/
  — "retorna a Salvador no dia 11 de dezembro (sexta-feira) com o
  espetáculo 'Redescobrir Vol. 2' … às 19h, na Concha Acústica do Teatro
  Castro Alves (TCA)"); nv.inf.br (same URL as above); ouviram.com.br
  agenda table ("11/12 (sex) | Maria Rita, Redescobrir Vol. 2 | Concha
  Acústica | 19h").
- **Fix confirmed on disk:** text.md:319 now reads "…reúne Ivete Sangalo e
  Zeca Baleiro num concerto beneficente." — only the two correct names.
  `Maria Rita` occurrences: text.md **0**, print pdftotext **0**, web
  pdftotext **0**, svg/ + content*.py **0**. Fixed sentence present once in
  svg/p3-cultura.svg and in both PDFs' text layers (print.txt:618).
  Rendered P3 card visually confirmed: second column reads the fixed
  sentence, no overflow/overlap. The P1 "A SEMANA, DIA A DIA" line
  ("Sáb 19 — … o Natal das Estrelas em Salvador.") names no artist and
  needs no change. The P3 Multishow `[TO-FILL: vencedores do Prêmio
  Multishow 2026, 9 de dezembro]` placeholder is still present verbatim
  (text.md:317, ×1 in text.md) — intentionally left per KIT §8 / FIX6.

## 3. FIX5 items re-verified intact

- **Q98 plural:** text.md:1229 `98. [B2] 문장 완성 — internações
  (internações = 치료를 위해 병원에 입원하기)`; print pdftotext:2469 same
  line; registry dump Q98 key `internações`. Stem (P6 D) "As ___ por
  covid-19 estão crescendo em dez estados." demands the plural; article
  P6:661 "as internações … estão crescendo" agrees. ✓
- **P4 strip dates (independent web checks, own fresh searches):**
  Benfica 4 × 0 Nacional — **Sat 5 Dec 2026**, Primeira Liga matchday 13,
  Estádio da Madeira (OneFootball published 2026-12-05T17:31:38Z;
  flashscore 05.12.2026 12:30; pitchlabstats "Saturday 5 December 2026").
  Grêmio 1 × 0 Mirassol — **Wed 2 Dec 2026**, Brasileirão round 38, Arena
  do Grêmio, Gustavo Martins 67' (sportradar "Wednesday, 2 December 2026";
  OneFootball published 2026-12-03T02:32:12Z, "beat Mirassol 1-0 on
  Wednesday"). Strip on the rendered P4 card, chronological:
  Sáb 21.11 Palmeiras 1 × 1 Flamengo; Qua 02.12 Flamengo 0 × 0
  Chapecoense; Qua 02.12 Grêmio 1 × 0 Mirassol; Sáb 05.12 Braga/Porto;
  Sáb 05.12 Benfica 4 × 0 Nacional; Dom 06.12 Palmeiras 2 × 1 Grêmio;
  Dom 24.01 Supercopa. Other 5 rows unchanged. Print pdftotext:
  `Sáb 05.12` ×2, `Qua 02.12` ×2, `Dom 06.12` ×1 (Palmeiras row only). ✓
- **Q150:** print pdftotext:2629 `150. ✓ 아래 모범 글 (100단어)`;
  content8.py:139 still `if e_["type"] == "글쓰기":`; registry Q150
  `{type: 글쓰기, key: Texto modelo abaixo, note: 아래 모범 글 (100단어)}`;
  raw key `Texto modelo abaixo` occurs **0**× in print pdftotext. ✓

## 4. Full-text read (text.md, 1333 lines, all pages)

- Numbering 1–150 continuous, no gaps/duplicates; answers list has a line
  for every number (keycheck: missing-number-lines []).
- All 150 keys re-checked against stems/articles (token-aware keycheck,
  same script as R4, re-run): total 150 → full coverage 57, partial 2,
  zero 17, N/A 74 — identical to R4. Adjudications (all non-defects, same
  as R4): 10 numeric keys (Q1–6: 16/17/18/6/2/82; Q21: 18; Q22: 7,5;
  Q23: 691; Q24: 34) — numerals verified present in article bodies;
  5 conjugation keys (Q16 `compara`, Q18 `recebemos`, Q40 `anunciaram`,
  Q76–79 `sairá/sairão/começará`) — lemma/infinitive given in the stem
  or article, conjugated forms correct, need not appear verbatim;
  Q140 partial (`O verão começará na segunda, 21.` — future-tense
  rewrite of article "o verão começa", correct); Q150 partial (registry
  key only, not printed; allowed existence per brief).
- Spot-verified answers against stems/articles: Q93 `estão` (plural
  subject), Q59 `menos` (21 < 82), Q76/77 `sairá`, Q78 `sairão` (plural
  "notas"), Q79 `começará`, Q97 `linhagem` (singular stem "A ___ PJ.2.1"),
  Q112 `estrear` (futuro do subjuntivo after "Quando"), Q123 `quina`
  (Mega da Virada rolls to quina), Q126 four candles (3 purple + 1 pink,
  consistent with P3 "a rosa acendeu no domingo, 13"), Q128 Thomas Nast
  `desenhista`, Q137–140 rewrites correct. Matching sets Q25–28, Q52–55,
  Q141–144 map to the printed definition order a/b/c/d. ✓
- Dates/weekdays re-checked with `date -d`: Dec 14 Mon, 15 Tue, 16 Wed,
  17 Thu, 18 Fri, 19 Sat, 20 Sun; 13º deadline "o dia 20 cai num domingo"
  ✓; Advent Sundays Nov 29 / Dec 6 / 13 / 20 ✓ (text.md P3 box);
  Multishow "na quarta, 9" (Dec 9 = Wed) ✓; «Sócrates Brasileiro» "na
  sexta, 4" (Dec 4 = Fri) ✓, 15 years since Sócrates' death (4 Dec 2011)
  ✓; summer "na segunda, 21, às 17h50" (Dec 21 = Mon) ✓; Natal "na
  sexta, 25" ✓; Encontro "sábado, 26" ✓; Mega draw "sexta, 1º de janeiro
  de 2027, 11h" (Jan 1 2027 = Fri) ✓; Supercopa "domingo, 24 de janeiro
  de 2027" ✓; title decided "21 de novembro" (Sat) ✓, strip "Sáb 21.11" ✓;
  InfoGripe "quinta, 3 de dezembro" ✓; Fuvest Sun 6 / Mon 7, Unesp Sun
  13 / Mon 14, Enem reaplicação Tue 15 / Wed 16 ✓.
- Cross-page consistency: P1 directory pages/levels match P2–P8;
  P7 «FRASES DA SEMANA» all 8 quotes verbatim from this issue's own
  articles with correct page refs (P1 ×2, P2, P3, P4, P5, P6, P7);
  P7 next-week box (Mon 21 summer 17h50, Fri 25 Natal, Sat 26 Encontro,
  Thu 31 Réveillon, Fri Jan 1 11h Mega draw) matches P1/P3;
  model text (Q150) dates/events match the week's articles;
  P8 section C Rafael story matches P1/P3/P5 facts (Unesp result Mon 7,
  «Vingadores» Wed 16, 4th candle Sun 20). ✓
- Glossaries: every glossed word occurs in its article; all 150 registry
  notes contain Hangul (notes-without-hangul: []). ABSTRACT.txt (Korean,
  403 B) names the real contents (Avengers/Dune, 13º 2nd instalment,
  Mega > R$ 1 bi, Palmeiras Copa penta, Fuvest 2nd phase, covid rise,
  150 exercises, A2–B2). ✓
- No new TO-FILL beyond the one Multishow placeholder (×1).

## 5. Gates re-run (all on the FIX6 render; logs in scratch-proof-pt-ko-r5-dec08)

- **freeze.py baseline (edition): 8/8 SVGs byte-identical**
  (repointed files: dump_reg.py). p3 hash now `1360b64c…` (FIX6 render).
- **freeze.py diff core-vs-edition:** added CJK **3,540** (unchanged vs
  FIX5/FIX6), added Latin **286** (was 284 in FIX5 — the +2 is exactly
  the FIX6 sentence change on p3: +221/−44 strings vs R4 +219/−42; all
  other pages identical to R4). Korean-reader added CJK is the expected
  explanation layer; no added target-language text.
- **p8.py compare core-vs-edition: CLEAN**, core 150 noted, edition 150
  noted, missing=[], extra_count=0, **keydiff=[98] ONLY** — the deliberate
  documented Q98 plural deviation, accepted per brief (do NOT flag).
- **p8.py extract (edition P8): noted set 150/150.**
- **occlusion_audit.py:** selftest OK (all 6 planted classes fired),
  real run **0 flags**.
- **boxtitle_check.py:** 20 titles, 467 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal**.
- **spill_sweep.py:** 31 boxes, 94 candidates, **0 SPILL, 94 OBSERVE**.
- **pdftotext print vs web:** byte-identical raw (51,285 B) and `-layout`
  (108,435 B); both PDFs 8 pages, 1462.5 × 2025 pts.
- **P8 geometry (true last baseline, SVG text nodes, not flow cursor):**
  max non-footer text y **2537.09** (22.91 inside the 2560 guide);
  min font 13.5 px = **10.125 pt** (same as core, above §1.1 floor
  9.75 pt). P8 SVG shows `98. internações` and
  `150. ✓ 아래 모범 글 (100단어)` printed.
- **D2 junctions (CJK↔Latin, re-measured on the final render cards):
  163 junctions, 0 at ≤1 px, 0 unmeasured; min gap 4 px.**
- **Registry dump (separate process, R4 script re-run): 150 entries**;
  levels A2 48 / B1 71 / B2 31; by page 10/18/18/18/18/18/12/38; types
  문장 완성 74 / 객관식 49 / 단어 연결하기 12 / 문장 만들기 7 / 참/거짓 3 /
  다시 쓰기 4 / 글쓰기 1; model words 100; SVGs byte-identical before and
  after the dump. Key mismatches vs core: only Q98 (deliberate plural).

## 6. Visual check — all 8 rendered cards (cards/*.png, read directly)

- **P1:** clean — masthead, headline, numbers box, day-by-day, directory,
  word of the week, photo + caption + attribution, quiz. No overflow.
- **P2:** clean — article, boxes, money strip (QUA 16 / SEX 18 / SÁB 19 /
  DOM 20), exercises A–D. No overflow.
- **P3:** clean — fixed sentence renders "reúne Ivete Sangalo e Zeca
  Baleiro num concerto beneficente."; TO-FILL Multishow line verbatim;
  photo + caption + attribution; Advent box; exercises. No overflow.
- **P4:** clean — strip chronological with the FIX5 dates (Qua 02.12
  Grêmio, Sáb 05.12 Benfica, Dom 06.12 once); exercises. No overflow.
- **P5:** clean — Fuvest/Unesp/Enem article, plan box, numbers box,
  photo + caption + attribution, exercises A–D. No overflow.
- **P6:** clean — covid article, timeline box, 50.4%/49.6% chart (bars
  near-equal, correct), chart source line, exercises. Q98 stem shows the
  plural "As ___ por covid-19 estão crescendo". No overflow.
- **P7:** clean — three level columns, common-errors box (all corrections
  agree with the articles), Santa image + caption + attribution, reader
  letter box (clearly marked editorial example, VOL.7 note carried to
  VOL.9), quotes, next-week box. No overflow.
- **P8:** clean — test A–H, model text, photo + caption + attribution,
  answers 1–150 with per-page separators, Q98 `internações`, Q150
  `✓ 아래 모범 글 (100단어)`. Last baseline well above the footer. No
  overflow, no overlap, footers intact on all 8 pages.
- P7 attributions: every image caption sits directly under its image
  with its source (P1 Historic American Buildings Survey, P3 Ruda Jesień
  CC0, P5 Gary Todd CC0, P7 Thomas Nast public domain, P8 Instituto
  Moreira Salles).

## 7. Issues

None. 0 issues.

Note (not an issue, for the parent's awareness only): the identical wrong
Maria Rita sentence remains in core-pt and therefore in the other 10 pt
reader editions — FIX6 fixed pt-ko in-map only, per the standing rule.
Whether/how to fix the other editions is a parent decision, not this
round's.

**Verdict: FINAL — 0 issues.**
