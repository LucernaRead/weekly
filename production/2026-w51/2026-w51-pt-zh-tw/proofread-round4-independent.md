# Proofread round 4 — independent — 2026-w51-pt-zh-tw

- Edition: `2026-w51-pt-zh-tw` (target pt, reader zh-tw), VOL.8, 14–20 Dec 2026.
- Proofreader: independent round-4 (dispatched 2026-12-08). Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-zh-tw-r4-dec08/`
- Core reference: `core-pt`, round-3 FINAL. Shipped core P8 SVG on disk hashes
  `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985` (verified
  directly, not from a snapshot); freeze baseline below reproduces it 8/8.
- Context: R3 was FINAL. This round follows the parent-ordered pre-push fix
  (2026-12-09 00:35 UTC): P4 strip dates corrected in-map, core untouched.
  `FIX3-LOG.md` and `proofread-round3-independent.md` were read but **not**
  relied on: every gate below was re-run independently from scratch, the
  full text was re-read in full, all 8 cards were re-viewed, and the two
  strip dates were re-verified against the web with fresh searches this run.

## 0. SHA verification (all four match the dispatch brief — PASS)

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | 50,414 | `ba97c3c8d38992d2b12a3b903baecac9742948b01f52e1972f57a6b899b8f8b4` | ✓ |
| `Lucerna-VOL8.pdf` (print) | 11,121,964 | `baa31a9248be67e35144d07e952f4543756ae65e8c58feb8cc4db6dd0376b4c9` | ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,426,719 | `28ba11ad495b0ddf86b1a6ccb2224c176fb202a3aa93a2edc98e1062dba2763c` | ✓ |
| `ABSTRACT.txt` | 490 | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` | ✓ |

## 1. The FIX3 strip correction — independently verified

- **Benfica 4 × 0 Nacional — Saturday 5 December 2026, not Sunday 6 Dec.**
  Fresh searches this run: Sportradar lists "Nacional da Madeira vs SL
  Benfica — Regular Season, Matchday 13 | Saturday, 5 December 2026 …
  0–4"; sportmetrics.org "Kick-off Saturday 5 December 2026, 15:30 UTC ·
  Finished, Nacional 0–4 Benfica"; stadiro.com "Saturday 5 December 2026,
  15:30 Portuguese time"; Sky Sports live commentary dated 05.12.2026,
  final Nacional 0–4 Benfica; OneFootball reports published
  2026-12-05T17:27–17:41Z. `date -d 2026-12-05` = Saturday. ✓
- **Grêmio 1 × 0 Mirassol — Wednesday 2 December 2026, not Sunday 6 Dec.**
  Fresh searches this run: Sportradar "Brasileiro Serie A 2026 — Regular
  Season, Matchday 38 on Wednesday, 2 December 2026 … Winner: Gremio,
  1-0"; FIFA match centre "Regular Season · 02 Dec 2026, Grêmio 1 · 0
  Mirassol"; Flashscore 02.12.2026 19:30, 1-0 FT; OneFootball "beat
  Mirassol 1-0 on Wednesday" (published 2026-12-03T02:32:12Z, Gustavo
  Martins 67'). `date -d 2026-12-02` = Wednesday. ✓
- text.md strip now reads (verified by grep): `Qua 02.12` row carries the
  merged Grêmio clause; `Sáb 05.12` row carries the merged Benfica clause;
  `Dom 06.12` occurs **once** in the strip (the Palmeiras Copa-final row,
  :455). The P4 article body (:417–:423) is consistent: "Na jornada do fim
  de semana de 5 e 6 de dezembro, … o Benfica goleou o Nacional por 4 a 0"
  and the Palmeiras final "no domingo, 6" (6 Dec 2026 is a Sunday — `date
  -d` confirmed). The strip note ("…os jogos de novembro e de 2 de
  dezembro já tinham acontecido…") is consistent with the corrected rows.
- **Line-number shift is not a defect**: the strip edit deleted 12 lines,
  so Q98's Answers line is now at :1217 (was :1229) and Q150 at :1321 (was
  :1333); both lines are byte-identical in content. Q98 :1217 =
  `98. [B2] 完成句子 — internações (internações = 住院治療)` (plural key
  + plural note, as fixed in FIX2 — not re-litigated). Q150 :1321 =
  `150. ✓ 範文在下方（100 個單字）`.
- P4 card viewed: the strip renders 5 rows, all dates and scores legible,
  merged Qua/Sáb rows each on one line with room to spare, no truncation,
  no overlap with the note below, no footer intrusion.

## 2. Mechanical gates (all re-run independently — see scratch logs)

- **freeze baseline** (core rebuild in scratch copy): **8/8 byte-identical**,
  shipped core SVGs unchanged by the run (`freeze-baseline.log`). Core p8
  `aba91276…` reproduces exactly.
- **freeze diff** (core-rebuild vs edition): p1 +60/−30, p2 +61/−33,
  p3 +76/−42, **p4 +60/−42**, p5 +70/−38, p6 +44/−27, p7 +99/−43,
  p8 +829/−204; total added CJK **2,838** (identical to R3), added Latin
  318 (R3: 316). Own adjudication (`freeze-adjudication-r4.log`): the
  R3→R4 delta is **exactly** the strip fix and nothing else — the only
  strings that differ between the R3 and R4 diffs are on P4: added the 2
  merged rows; removed the 4 superseded bare rows + `Dom 06.12` ×2 +
  `Brasileirão` ×1 + `Portugal` ×1. Every other page's added/removed
  string sets are byte-identical to R3. 0 unexplained.
- **p8 compare**: **CLEAN** — core 150 noted, edition 150 noted,
  missing=[], extra=0, **keydiff=[98]** (`p8-compare.log`). The [98] diff
  is the deliberate in-map correction recorded in FIX2-LOG.md: core key
  singular `internação` vs edition key plural `internações`; verified
  against the shipped files (see §1) and accepted as documented. Not a
  defect.
- **p8 extract** (fresh): noted set **150/150** (`p8-extract.log`).
- **occlusion audit**: selftest OK (all 6 planted classes fired, clean
  controls silent); edition **0 flags** (`occlusion.log`).
- **boxtitle check**: 20 titles, 291 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal** (`boxtitle.log`).
- **spill sweep**: 31 boxes, 83 candidates, **0 SPILL, 83 OBSERVE**
  (`spill.log`).
- **pdftotext print vs web**: byte-identical, plain and `-layout`
  (48,368 B each). Both PDFs 8 pages, 1462.5×2025 pt. Print text layer:
  `Dom 06.12` occurs 1× (only the Palmeiras Copa-final row); `Qua 02.12`
  and `Sáb 05.12` each 1×, each followed by its merged row (print.txt
  :992 and :998).
- **P8 true last baseline** (measured twice, independently): SVG max
  non-footer `<text y>` = **2535.2 px**; PDF span origins max non-footer =
  1901.4 pt = **2535.2 px**; footer rule y=2596 px → **60.8 px clear**.
  P8 min font **10.125 pt** (same as core; above the 9.75 pt floor).
- **Answers-zone scan** (own script, `answers-scan-r4.log`): Answers zone
  holds exactly 150 lines, numbering 1–150 continuous; all 149 conform
  to `{n}. [{level}] {type} — {key} ({note})` and Q150 is
  `150. ✓ 範文在下方（100 個單字）`. **No other raw-key exposure**:
  `Texto modelo abaixo` occurs 0 times in text.md and 0 times in the PDF
  text layer. All notes contain Chinese. No U+FFFD. Simplified-character
  spot check (为/着/泄/劳/龙/贝/达/说/国/学/过/还/这/时/来/对/发/见/长/
  东/车/马/门/问/间/实/头/乐/义/会/电/话): **0**. Levels A2 48 / B1 70
  (+ Q150, counted B1 in the registry) / B2 31 — matches the registry
  (A2 48 / B1 71 / B2 31).
- **Model text (Q150)**: 100 words by the edition's own rule
  (`content8.py:109`: split tokens minus the standalone em dash; naive
  split is 101 tokens, of which `×` and `—` are non-words, `—` excluded
  → 100). `Texto modelo:` in text.md and in the PDF text layer agree.
- **content8.py:139**: `if e_["type"] == "寫作":` — matches :111's type
  `"寫作"`; Q150 prints `150. ✓ 範文在下方（100 個單字）` on the rendered
  P8 (seen on the P8 card and in the PDF text layer).
- **TO-FILL**: exactly 1 occurrence, P3 article
  `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` —
  carried unchanged from core, no numbers invented (ceremony 9 Dec, after
  the 7 Dec press time). Inherited from the FINAL core; recorded as a
  known pending item, not a defect introduced by this edition.
- **D2 junctions** (own re-run of the R3 scan method, `d2-r4.log`): 256
  junctions measured — the row list is **byte-identical to R3's**; 36 gap
  0 px, 3 gap 1 px. The strip change added no new junctions (the strip
  rows are Latin-only). I spot-viewed 2 of R3's 3× gap-0 crops
  (`00_gap0_p1-capa_y92`, `11_gap0_p4-esporte_y1885`): distinct,
  non-touching glyphs with a clear visible gap in both cases (the "0"
  is the measurement's treatment of the U+3000 ideographic-space
  separator). **0 touching. D2 PASS.**
- **Furniture (F1)** (`furniture.log`): footer on all 8 pages verified
  from the SVGs — `第 N 版／共 8 版` (N = 1–8, correct); masthead
  `TODA SEMANA EM PORTUGUÊS`, kicker `葡萄牙語週報 VOL.8`, learners' line
  `葡萄牙語正文 繁體中文講解`; gloss prefix `譯註｜` on all 5 gloss
  boxes (P2–P6); P8 separators `— 第 N 頁 —` × 8.
- **ABSTRACT.txt**: Traditional Chinese, single line, real topics
  (Vingadores/Duna premieres, 13º second installment, Sandy & Junior,
  Palmeiras penta, Fuvest/Enem, covid rise), VOL.8, dates 14–20 Dec 2026,
  A2–B2, 150 exercises. Facts match the edition.
- **Core inheritance**: core-pt untouched by the fix — `content34.py`
  still carries the old `Dom 06.12` rows at :156/:158 (mtime 7 Dec) and
  the freeze baseline reproduces the shipped core 8/8. The edition's
  strip fix is in-map only, as FIX3-LOG claims.

## 3. Full read (text.md, 1,321 lines + all 8 cards)

- All 150 exercises read against their answers; all 150 answers re-checked
  against stems, articles, and charts. Numbering 1–150 continuous.
  Spot re-verification of every answer family: P1 fill-ins 1–6 and quiz
  7–10; P2 A/B/C/D 11–28 (matching letters a/b/c/d align with the printed
  definition order); P3 A/B/C/D 29–46 (sentence builds 44–46 grammatical);
  P4 A/B/C/D 47–64 (comparatives 56–59: mais/menos/menos... 21 < 82 →
  menos ✓); P5 A/B/C/D 65–82 (future sairá/sairão/começará ✓; V/F 80–82
  ✓); P6 A/B/C/D 83–100 (chart 50.4/49.6 ✓; Q93–96 verb forms ✓);
  P7 A2/B1/B2 101–112 (futuro do subjuntivo chegar/ganhar/tiver/estrear
  ✓); P8 A–H 113–150 (matching F 141–144 letters b/a/c/d align with the
  printed definition order on the P8 card; rewrites 137–140 ✓).
  The two P5-A questions sharing the stem `A reaplicação do Enem é...`
  (Q68 when, Q69 for whom) are distinct questions with distinct correct
  answers; the duplication is inherited from the core and is not an error.
- **Dates/weekdays** re-verified with `date -d` (America/Sao_Paulo) for
  the changed items (2 Dec Wed, 5 Dec Sat, 6 Dec Sun) and spot-checked
  against R3's full list (14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat,
  20 Sun, 21 Mon, 25 Fri, 26 Sat, 31 Thu, 2027-01-01 Fri; 21 Nov Sat,
  24 Jan 2027 Sun) — all as printed.
- **Facts**: the two strip dates were re-verified against the web with
  fresh searches this run (§1). One additional spot-check from my own
  read: the summer solstice "O verão começa na segunda, 21, às 17h50"
  (P3 and P7 "A PRÓXIMA SEMANA") — timeanddate.com and timejones.com
  both give the December solstice 2026 as Mon 21 Dec, 17:50 BRT
  (20:50 UTC). Correct. No other factual sentence in the full read
  contradicts the articles or the R3 verification (Avengers/Duna
  premieres, Mega da Virada, Palmeiras final, Multishow, Fuvest/Unesp/
  Enem, InfoGripe, Bolsa Família, Sandy & Junior, solstice). The two
  items R2 left unverified (Unesp Medicina 90→105 expansion; Portugal
  codfish +34% / basket € 60.22) remain as recorded scope — no reason to
  doubt them, and the P4/P5 numbers are internally consistent (82/75
  points, 5 vs 6 titles, 31,682/8,147, 65,706/5,850).
- **P7 golden sentences**: all 8 verified verbatim against the articles,
  with correct page attributions (Página 1/1/2/3/4/5/6/7).
- **P7 attributions** sit inside their column, tight to the quotes (seen
  on the P7 card).
- **Cross-refs**: NESTA EDIÇÃO pages/levels correct; EM POUCAS PALAVRAS
  "(Página 2)" correct; P2 "E VOCÊ?" points to P7 reader letters, correct;
  P7 letters box carries the VOL.7→VOL.9 promise correctly; P8 C Rafael
  story is consistent with the articles (Unesp result Mon 7 Dec, etc.);
  P7 "A PRÓXIMA SEMANA (VOL.9)" weekdays all check out (21 Mon, 25 Fri,
  26 Sat, 31 Thu, 1 Jan Fri).
- **Gloss grounding** (SOP §8.1): all gloss terms verified in their page's
  article — P2 parcela/desconto/antecipar/unificar/cesta, P3
  dupla/fila/esgotar/vela/estreia, P4 penta/artilheiro/cair/rodada/goleou,
  P5 vestibular/redação/convocado/vaga/chamada, P6
  internação/linhagem/adesão/reforço/óbito (lemma citation forms where the
  article uses the plural), P1 bridge estreia/pré-estreia/parcela/desconto/
  quina. No ungrounded gloss remains.
- **8 cards viewed** (p1–p8): no overflow, overlap, truncation, orphan,
  wrong image, or footer intrusion. Photos and captions correct on all
  pages (Washoe Theater; Roberto Carlos, Budapest 2021; library students;
  Thomas Nast 1881; Copacabana 1927–1933). P6 chart bars 50.4/49.6 sum to
  100. P8 answers zone complete to the last row, 60.8 px clear of the
  footer rule. P4 strip renders the corrected 5 rows cleanly.

## 4. Issues

None.

## 5. Observations (not defects, not counted)

- Q87 answer note reads `WHO 從 11 月 19 日起監測 PJ.2.1 變異株。` — the
  English acronym WHO inside a Traditional Chinese note, where the article
  says `Organização Mundial da Saúde` (PT: OMS). Factually the same
  organisation; the stem itself uses OMS. Understandable, not wrong.
  Aligning the note to `OMS …` would match the article's term. Left to
  the coordinator; not a defect. (Same observation as R2/R3.)
- Bolsa Família unification: the edition follows the Caixa/g1 version (all
  families paid 10 Dec). One secondary source describes the unification as
  emergency-municipalities-only — conflicting secondary reporting, not a
  contradiction established against the edition. Recorded only. (Same as
  R2/R3.)
- P8 min font 10.125 pt (below the 11.25 pt target, above the 9.75 pt
  floor) is the same as the core; no action.
- The P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`
  is inherited from the FINAL core and preserved unchanged, as the core
  requires; it is a known pending item, not a defect introduced by this
  edition.
- The same two wrong strip dates still stand in core-pt and, by
  inheritance, in the other pt editions of W51 (core-pt `content34.py`
  :156/:158 untouched per the parent decision); this edition's in-map fix
  does not change that. Recorded for the coordinator's sibling-fix
  tracking, not a defect in this edition.

## 6. What was verified clean (for the record)

SHA ×4 · strip dates re-verified against the web (Benfica Sat 5 Dec,
Grêmio Wed 2 Dec) · Q98 plural key at :1217, Q150 ✓ at :1321 · freeze
baseline 8/8 · freeze diff R3→R4 delta exactly the strip fix, 0
unexplained (2,838 added CJK) · p8 compare CLEAN (keydiff=[98]
deliberate, accepted) · occlusion 0 flags · boxtitle 0 DEFECT · spill
0 SPILL · print/web text byte-identical · P8 last baseline 2535.2 px,
60.8 px clear · P8 min font 10.125 pt · Answers scan 150 lines, no other
raw-key exposure · Q150 ✓ in text.md and on the rendered P8 · model text
100 words (text.md and PDF agree) · TO-FILL preserved · all changed
dates/weekdays via `date -d` + solstice 17h50 verified · all 150 answers
re-checked · all 8 golden sentences verbatim · furniture line-by-line ·
D2 rows identical to R3, 0 touching (2 gap-0 crops spot-viewed) · 8/8
cards viewed, no geometry defects · P4 strip renders 5 clean corrected
rows · bolão 0 occurrences edition-wide · core-pt untouched.

**Verdict: FINAL — 0 issues.**
