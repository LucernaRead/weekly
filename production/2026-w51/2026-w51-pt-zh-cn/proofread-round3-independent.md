# Independent proofread round 3 — 2026-w51-pt-zh-cn

Independent proofreader (round 3). Full fresh round from scratch; R2 (FINAL)
and the FIX2 log were treated as reference only — every gate below was re-run
by me, every fact below was re-checked by me, and every conclusion is my own.

Edition: Portuguese target × Chinese (Simplified) reader, VOL.8,
week 14–20 December 2026. Core: `core-pt` (independent proofread round 3,
FINAL — 0 issues). FIX2 (strip dates + Q98 plural) is the only delta vs R2.

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-zh-cn-r3-dec08/`

## 1. SHA verification (four files, as briefed)

| File | Bytes | sha256 | Match |
|---|---|---|---|
| `2026-w51-pt-zh-cn.text.md` | 50,654 | `4098057606d58260052b59f69e2a35e9f69422ea48264d92dc0b15573910c16a` | yes |
| `Lucerna-VOL8.pdf` (print) | 11,069,951 | `55323e5ce1373a0741e1da951600632170023e24b3754a1f5ff93ed7903769c5` | yes |
| `Lucerna-VOL8.web.pdf` | 1,318,884 | `bf8113f36c4878539aa9c2ba8b0811a17fe0f39c4d3972f1a32141b892605309` | yes |
| `ABSTRACT.txt` | 224 | `cb9a6558ba278d1860eb6fc63b338b7678c18f6f6a8c95631bf870ea532c6d83` | yes |

All four match the brief exactly (size + sha256). No stop condition hit.

## 2. Independent strip-date verification (my own sources)

Weekdays confirmed with `TZ='America/Sao_Paulo' date -d`:
21 Nov 2026 Sat, 2 Dec 2026 Wed, 5 Dec 2026 Sat, 6 Dec 2026 Sun,
24 Jan 2027 Sun. All seven strip rows verified against sources I found
myself (none taken from the fix agent's list):

- Sáb 21.11 Palmeiras 1 × 1 Flamengo — o título é decidido. Sportradar:
  "Saturday, 21 November 2026 ... Final: 1-1 draw", matchday 36; OneFootball:
  "Flamengo clinched the Brazilian league title ... with a draw against
  Palmeiras ... this Saturday (21)"; FIFA match centre 21 Nov 2026, 1–1.
- Qua 02.12 Flamengo 0 × 0 Chapecoense — a festa da taça no Maracanã.
  Sportradar: "Wednesday, 2 December 2026 ... Final: 0-0 draw ... at
  Maracana Stadium"; OneFootball: "Flamengo 0-0 Chapecoense: 10th title
  party at Maracanã in league finale ... on Wednesday (2)".
- Qua 02.12 Grêmio 1 × 0 Mirassol — o Grêmio se salva; Botafogo e Inter
  caem. Sportradar: "Wednesday, 2 December 2026 ... Matchday 38 ...
  Winner: Gremio ... 1-0"; FIFA match centre: "Regular Season · 02 Dec
  2026, Grêmio 1 · 0 Mirassol"; OneFootball (published 2026-12-03):
  "beat Mirassol 1-0 on Wednesday ... 38th round ... Grêmio finish ...
  15th ... Mirassol 16th"; gologlobal round-38 table confirms Inter and
  Botafogo relegated.
- Sáb 05.12 Braga vence; Porto 2 × 2 Santa Clara. Sportradar: "SC Braga
  vs FC Arouca ... Saturday, 5 December 2026 ... Winner: SC Braga, 3-2";
  "Santa Clara Azores vs FC Porto ... Saturday, 5 December 2026 ...
  Final: 2-2 draw"; Sky Sports live commentary 05.12.2026, "Match ends,
  Santa Clara 2, FC Porto 2".
- Sáb 05.12 Benfica 4 × 0 Nacional. Sportradar: "Nacional da Madeira vs
  SL Benfica ... Saturday, 5 December 2026 ... 0–4", matchday 13; Sky
  Sports live commentary 05.12.2026, "Match ends, CD Nacional 0,
  Benfica 4"; sportmetrics.org: "Kick-off Saturday 5 December 2026,
  15:30 UTC ... Nacional 0–4 Benfica"; Wikipedia 2026–27 S.L. Benfica
  season: "5 December 2026 13 Nacional 0–4 Benfica".
- Dom 06.12 Palmeiras 2 × 1 Grêmio — o penta, no Mané Garrincha.
  Sportradar: "Copa do Brasil 2026 — Final on Sunday, 6 December 2026
  ... Winner: SE Palmeiras SP, 2-1"; insideworldfootball: "a crowd of
  67,072 ... at the Mané Garrincha stadium in Brasília on Sunday,
  December 6. Palmeiras beat Grêmio 2-1 to win the cup for the fifth
  time". (One source, stadiro.com, lists the venue as Arena do Grêmio;
  the majority — CBF gate report, Palmeiras' own channel, Forbes Brasil
  via brazilminute — say Mané Garrincha, Brasília, as the edition does.)
- Dom 24.01 Supercopa 2027, Flamengo × Palmeiras — o primeiro título do
  ano (prévia). Preview of a future fixture, no result claimed; 24 Jan
  2027 is a Sunday. The P4 article's "já se enfrentaram duas vezes na
  Supercopa, com uma vitória para cada lado" matches the 2021 (Flamengo)
  and 2023 (Palmeiras) finals.

Strip is chronological: 21.11 < 02.12 = 02.12 < 05.12 = 05.12 < 06.12 <
24.01. Rendered P4 card shows the same order. The P4 body sentence "No
domingo, 6, o Palmeiras venceu o Grêmio" is the Copa final and is correct.

Other P1/P3 headline facts spot-verified with fresh sources: Avengers:
Doomsday opens in Brazil Wed 16 Dec 2026 (Disney Brazil via
proximaestreia.com.br; maratonapop.com: "Avengers: Doomsday opens on
December 16, while Dune: Part Three officially opens on December 17" in
Brazil); Dune: Part Three Brazil Thu 17 Dec 2026 (same sources); Slayer
& Kreator Thu 17 Dec 2026, Nubank Parque (Eventim, StubHub, Bandsintown;
40 years of Reign in Blood, 1986); Lionel Richie Sat 19 Dec Nubank
Parque + Sun 20 Dec Sala São Paulo (eventworld, ftatickets: "one day
after his concert at Nubank Parque").

## 3. Gates re-run (all by me, in my scratch)

- **freeze baseline (core)**: **8/8 SVGs byte-identical**; rebuilt core p8
  = `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`,
  matching the core KIT. Shipped core SVGs unchanged by the run.
- **freeze baseline (edition)**: **8/8 SVGs byte-identical** — shipped
  SVGs reproduce from the edited sources. Separate processes; no two
  editions' content modules were ever loaded in one process.
- **freeze diff `--strict-cjk`** (rebuilt core vs shipped edition):
  per-page added CJK 228/173/216/174/174/109/270/1583 = **2,927 total**;
  removed strings 37/33/42/36/38/27/43/204 = 376; added Latin strings 306.
  `STRICT-CJK FAIL` is the expected trip on the intended Chinese
  explanation layer. **Adjudicated PASS** (my script
  `adjudicate_freeze_r3.py`, `adjudicate-freeze-r3.log`, rc=0):
  - all **412 added CJK strings** traced (whitespace-normalised substring
    of a map new-string, or of the documented FIX2 new string
    `internações = 住院治疗`); **0 unexplained**;
  - all **376 removed strings** traced (fragment of a map old-string, a
    core P8 registry line, a core SVG text, or a furniture rendering);
    **0 unexplained**; **0 removed CJK content** (core CJK is only
    U+3000 separators);
  - all **306 added Latin strings** traced (re-wrap fragment of a core
    string, map new-string fragment, or key-prefix + translated-note
    start of an edition P8 line, e.g. `113. A — 12` → `113. A — 12月7日…`);
    **0 unexplained**.
  - Delta vs R2's freeze-diff is exactly the FIX2 change and nothing
    else: P4 added `Qua 02.12` + `Sáb 05.12`, removed `Dom 06.12` ×2;
    P8 added `98. internações — internações = `, removed the singular
    `98. internação — internação = `. (My first diff invocation pointed
    at `freeze-baseline-core/svg`, the empty repoint dir, and returned
    void numbers +231/−0 per page; I discarded it and re-ran against
    `freeze-baseline-core/build-copy/svg`, reproducing R2's numbers
    modulo the FIX2 delta.)
- **p8.py compare** (rebuilt core p8 vs edition p8): **CLEAN**,
  150/150 noted both sides, `missing=[] extra_count=0 uncertain=[]
  keydiff=[98]` — the deliberate documented Q98 plural deviation, and
  nothing else.
- **occlusion_audit.py** (real run, not selftest): selftest OK (all 6
  planted classes fired, clean controls silent); **0 flags**.
- **boxtitle_check.py**: 20 titles, 289 body lines, **0 DEFECT,
  0 OBSERVE, 0 marginal**.
- **spill_sweep.py**: 31 boxes, 82 candidates, **0 SPILL, 82 OBSERVE**.
  All 82 OBSERVE items adjudicated visually on the cards (P1 15, P2 14,
  P3 6, P4 3, P5 18, P6 19, P7 7, P8 0) — neighbouring boxes/headers,
  all inside their own boxes, no spill; the P7 A PALAVRA lines above
  the CARTAS box sit inside their own box.
- **pdftotext print vs web**: **byte-identical** (48,556 B raw;
  106,012 B `-layout`). Both PDFs 8 pages, 1462.5 × 2025 pt.
  (+3 B vs R2: Q98 plural `s` ×2 + `Sáb` á vs `Dom`.)
- **P8 last line** (PyMuPDF span origins on the print PDF, not flow
  cursor): last content baseline **y = 1912.94 pt = 2550.59 SVG px**
  (Q118 note, 2nd line); footer hline 2596 px → **45.4 px clear**.
- **P8 min font**: **10.125 pt** (PyMuPDF, p.8); whole-document min
  font also 10.125 pt (same as core).
- **Q150 did not regress**: text.md:1333
  `150. ✓ 范文见下（100 词）`; print PDF P8 line
  `150. ✓范文见下（100 词）`; SVG p8 carries the ✓. Model text:
  101 whitespace tokens, **100 words** excluding the standalone em
  dash, per the code's stated convention; MODELO byte-identical to the
  core's.
- **Q98**: text.md:1229
  `98. [B2] 完成句子 — internações (internações = 住院治疗)`; print
  PDF P8 `98. internações — internações = 住院治疗`; P6 stem
  "As ___ por covid-19 estão crescendo em dez estados." takes the
  plural, and the article itself says "as internações … estão
  crescendo". Word bank stays singular citation form (`internação`),
  as documented in FIX2-LOG.
- **Answers zone (text.md)**: 150 lines, numbering 1–150 continuous;
  exactly one ✓ form (Q150); the other 149 match
  `{n}. [LEVEL] TYPE — KEY (NOTE)`; types 完成句子 74 / 选择题 49 /
  词语配对 12 / 造句 7 / 判断正误 3 / 改写 4 / 写作 1. No
  `Texto modelo` / `modelo abaixo` anywhere in the Answers zone.
- **Three-way key check** (my own script `checks_r3.py`):
  (a) edition registry vs core registry 150/150, keydiff `[98]` only;
  (b) printed P8 keys parsed from the print PDF text 150/150,
  0 mismatches (Q150 parsed as ✓ by design);
  (c) token-aware key-in-article check (all 150 keys, first token of
  each key in its page's article tokens): 7 apparent misses, all
  conjugation exercises where the stem supplies the infinitive and the
  inflected form is the answer the learner must produce — Q16
  `compara` (stem `(comparar)`), Q18 `recebemos` (stem `(receber)`),
  Q40 `anunciaram` (stem `(anunciar)`), Q76/77 `sairá`, Q78 `sairão`,
  Q79 `começará` (stems `(sair)`/`(começar)`). Not defects.
- **Gloss headwords**: 17 answer-note headwords checked; 2 apparent
  misses, both explained — `Obrigado` (Q149 note) appears in Q149's
  own stem (P8: "Muito ___! (A. obrigado · B. tarde)"); `portão`
  (Q75 note) is the singular citation form of `portões`, which is in
  the P5 word bank (same citation-form convention as Q98).
- **D2 CJK↔Latin boundaries** (my own scans `d2_classify_r3.py`,
  `d2_gap_r3.py`): 0 tight junctions inside any SVG `<text>` node.
  In the rendered PDF text, 30 distinct CJK↔Latin adjacencies (43
  occurrences) — every one measured by PyMuPDF span bboxes as a real
  rendered gap of **2.40–3.90 pt** (masthead U+3000: 25.50 pt; footer:
  3.07 pt), e.g. `巴西说|Papai Noel` 3.75 pt, `迎来|Slayer` 3.49 pt,
  `考|Fuvest` 3.90 pt, `周报|VOL.8` 25.50 pt. The PDF-text
  adjacencies are pdftotext dropping inter-span spaces, not eaten
  spaces. No gap under 1 pt anywhere.
- **F1 furniture** (line-by-line, not trusting the map): masthead
  (`VOL. 8　第八期`, `每周一期　葡萄牙语正文　简体中文讲解`,
  `葡萄牙语周报　VOL.8　电影　13薪　跨年大奖`), footer
  (`A Lucerna 葡萄牙语周报 VOL.8 正文葡萄牙语 讲解简体中文`,
  `第{n}版／共{total}版`), gloss prefix (`译注｜`), separators
  (`— 第 {pg} 页 —`) are all Simplified Chinese. Leftover Portuguese
  furniture: `SEMANÁRIO` 0, `OITAVA EDIÇÃO` 0, `TODA SEMANA` 0,
  `EXPLICAÇÕES EM PORTUGUÊS` 0, `Nota — ` 0, `Leia a capa` 0,
  `As respostas estão` 0, `Texto modelo abaixo` 0. The 9 remaining
  `Página` occurrences are core article/attribution text
  (P1 `(Página 2)` cross-reference; P7 quote attributions
  `(Página 1)`–`(Página 7)`), correctly kept in Portuguese. No
  English leak.
- **Dates/weekdays** (`TZ='America/Sao_Paulo' date -d`, all checked):
  14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon,
  25 Fri, 26 Sat, 31 Thu; 6 Sun, 7 Mon, 13 Sun, 5 Sat, 4 Fri, 3 Thu,
  2 Wed, 9 Wed (Multishow); 29 Nov Sun (1st Advent); 21 Nov Sat,
  2 Dec Wed, 5 Dec Sat, 6 Dec Sun; 1 Jan 2027 Fri, 24 Jan 2027 Sun,
  26 Jan 2027 Tue, 27 Jan 2027 Wed, 18 Jan 2027 Mon — all match the
  edition. 50.4% + 49.6% = 100%; the 10-state list is exactly ten
  states + DF.
- **TO-FILL**: exactly **1** — P3 `[TO-FILL: vencedores do Prêmio
  Multishow 2026, 9 de dezembro]`, verbatim from the core, no winners
  filled (ceremony Wed 9 Dec, after press time). Visible on the P3 card.
- **P7 golden sentences**: 8/8 verbatim from this issue's articles,
  page attributions 1/1/2/3/4/5/6/7 all correct.
- **W50 pt promises** (§9, 7 items): 4th Advent candle Sun 20 Dec
  purple; summer Mon 21 Dec 17h50; Enem reapplication Tue 15 + Wed 16;
  cinema Thu 17 (Avengers Wed 16, Dune Thu 17); Encontro de Natal Sat
  26 Dec Palco Rio Copacabana; Christmas Fri 25 Dec; reader letters —
  editor example + disclosure, promise carries to VOL.9. All honoured.
- **ABSTRACT.txt**: one line, Simplified Chinese, no ASCII double
  quotes; facts match the issue (two films, 13th salary 18 Dec, Mega
  da Virada > R$ 1 bi, 150 A2–B2 exercises, answers p.8).
- **Mojibake**: U+FFFD 0 in text.md. **Internal labels**: no
  `SOP`/`XXX`/`TBD`/`KIT`/`Lorem`/`TODO` in any visible `<text>` node.
- **Counts**: 150 exercises; by page 10/18/18/18/18/18/12/38;
  A2 48 / B1 71 / B2 31 (registry tally, matches KIT).

## 4. Full read

Read the whole `text.md` (all 8 pages + 150 answers) and the rendered
print PDF text. Spot-verified answers against stems/articles/charts:
Q11/Q22/Q32/Q56–59/Q66/Q80–82/Q83–92/Q113–123/Q126–128/Q133–140
all correct; P8 re-test items agree with their P2–P7 originals
(Q121/Q122 vs P2 Q7/Q8; Q123 quina rule; Q130 Rafael/Unesp Mon 7).
No spelling, agreement, punctuation, truncation, or cross-reference
error found. No international politics; EN non-US rule N/A (pt target).

## 5. Eight cards viewed (p1–p8, full page)

- P1: masthead/kicker Chinese, headline, article, gloss box, numbers
  box, AGORA VOCÊ 1–6, day-by-day, directory, word box, photo +
  Chinese caption + credit, two-tempos, EM POUCAS PALAVRAS, quiz 7–10.
  Visible gap between 周报 and VOL.8 in the masthead.
- P2: article, VOCÊ SABIA? / E VOCÊ? (Chinese), gloss box, day strip,
  exercises 11–28 with Chinese instructions.
- P3: article with TO-FILL in place, show photo + Chinese caption +
  CC0 credit, Advent box, E VOCÊ?, gloss box, exercises 29–46.
- P4: article, numbers box, E VOCÊ?, gloss box, day-by-day table +
  Nota, exercises 47–64. Strip renders in chronological order with
  the two fixed dates (Qua 02.12 Grêmio, Sáb 05.12 Benfica).
- P5: article, waiting-plan + numbers boxes, E VOCÊ?, gloss box,
  library photo + Chinese caption + CC0 credit, exercises 65–82.
- P6: article, timeline + LER OS NÚMEROS boxes, gloss box, 50.4% /
  49.6% bar chart (bars correctly proportioned), numbers-say box,
  exercises 83–100. Q98 stem takes the plural; word bank cites the
  singular, as documented.
- P7: A2/B1/B2 columns with Chinese paragraphs, exercises 101–112,
  ERROS COMUNS (4 items, corrections correct), A PALAVRA box,
  CARTAS DOS LEITORES (editor example + Chinese disclosure),
  Nast image + Chinese caption, 8 quotes, VOL.9 preview band.
  Spill OBSERVE items (A PALAVRA lines above the CARTAS box) visually
  confirmed inside their own box. The P7 A2 paragraph visibly renders
  the space in "巴西说 Papai Noel".
- P8: exercises 113–150, writing task + 100-word model text,
  Copacabana photo + Chinese caption, RESPOSTAS 1–150,
  `98. internações — internações = 住院治疗` and `150. ✓ 范文见下
  （100 词）` in place, last line clear of the footer.

No overflow, overlap, truncation, orphan, wrong image, or footer
intrusion on any page.

## 6. Observations (not defects, no change made)

1. P2 gloss `cesta — 年夜饭的一桌菜` is loose: the article's `cesta
   de 16 produtos básicos de Natal` is a basket of groceries, not a
   table of dishes. Readable as written; the map's own string, and the
   exercise itself (Q28) gives the correct definition
   (`o conjunto de produtos da ceia`).
2. P6 glosses `adesão — 打疫苗的人有多少` and `óbito — 登记在案的死亡`
   are loose paraphrases of the dictionary meanings; readable, the
   map's own strings.
3. P7 B2 Chinese paragraph condenses the Portuguese
   `«quando», «se» e «quem»` to `«quando»«se»«quem»` (no enumeration
   commas). Readable as written; the condensed form is the map's own
   new-string, not a rendering defect. (Same as R2 observation 1.)
4. P1 `AGORA VOCÊ Vamos praticar` keeps the Portuguese
   `Vamos praticar` beside the box title — core design, same as
   pt-en/pt-de. (Same as R2 observation 2.)
5. Print PDF is the raw CairoSVG render (11,069,951 B), not slimmed —
   carried as a coordinator decision item from the KIT, not a
   proofread defect.

## 7. Issues

None.

**Verdict: FINAL — 0 issues.**
