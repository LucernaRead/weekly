**Verdict: FINAL — 0 issues.**

# Proofread round 5 — independent — 2026-w51-pt-zh-tw

- Edition: `2026-w51-pt-zh-tw` (target pt, reader zh-tw), VOL.8, 14–20 Dec 2026.
- Proofreader: independent round-5 (dispatched 2026-12-10). Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-zh-tw-r5-dec10/`
- Context: round 4 was FINAL — 0 issues on the pre-fix render. This round
  proofreads the FIX4-corrected render (SC → TC font fix + 8 Chinese
  line-break violations fixed layout-only). `FIX4-LOG.md` and
  `proofread-round4-independent.md` were read but **not** relied on: every
  gate below was re-run independently from scratch, the full text was
  re-read in full, all 8 cards were re-viewed from fresh renders of the
  installed PDFs, and the key facts were re-verified against the web with
  fresh searches this run.

## 0. SHA verification (all four match the dispatch brief — PASS)

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | 50,414 | `ba97c3c8d38992d2b12a3b903baecac9742948b01f52e1972f57a6b899b8f8b4` | ✓ |
| `Lucerna-VOL8.pdf` (print) | 708,208 | `d6168a05df5eb1f6bc31f5fcfff0dbabf97019aa9f20dc7ff691aadf2369cdd0` | ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 847,898 | `4d9f1e7db7135654a44de948e01a4e83bed76f32cedec566c9c55684fa588771` | ✓ |
| `ABSTRACT.txt` | 490 | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` | ✓ |

Both PDFs 8 pages, 1462.5 x 2025 pt. Print < 1 MB.

## 1. The FIX4 correction — independently verified

- **Font fix**: `svglib.py` at import (tools venv): `_IDX` = **3 for all
  four TTCs** (Serif/Sans, Regular/Bold); `_FAMILY` = `Noto Serif CJK TC`
  / `Noto Sans CJK TC`. The single `CJK SC` string left in `svglib.py`
  (:114) is a generic comment ("Noto Sans CJK SC/TC"), not a font
  reference. SVGs: 0 `CJK SC` refs.
- **pdffonts (own re-run)**: print 4 CJK faces, **all TC**
  (`NotoSansCJKtc-Bold/Regular`, `NotoSerifCJKtc-Bold/Regular`), **0 SC**;
  web 18 CJK faces, **all TC** (`LucernaNotoSansCJKTC-*`,
  `LucernaNotoSerifCJKTC-*`), **0 SC**.
- **Glyph spot-check (own, on the PDF text layer)**: 0 Simplified-only
  code points from a ~150-char SC-only list (为/说/国/学/过/还/这/时/
  来/对/发/见/长/东/车/马/门/问/间/实/头/乐/义/会/电/话/龙/贝/达/劳/
  泄/着/…); 0 Japanese-only ー (U+30FC) / ヶ (U+30F6); 0 katakana,
  0 hiragana. Traditional forms present: 週 16, 選 6, 編 7, 燭 7, 國 2,
  學 7, 說 3, 這 1, 時 7, 來 19, 對 0, 發 2, 見 2, 長 1, 門 4, 問 0,
  間 7, 實 2, 頭 2, 樂 2, 義 3, 會 5, 電 9, 話 4 (2,475 CJK chars total
  in the text layer).
- **Line-break scan (own re-run, FIX4 `linebreak.py`, PIL measurement
  with TC TTC index 3 — the edition's own `text_w` method)**:
  **353 segments, 0 violations** (pre-fix was 8). No `:`-starting text
  elements exist in either the edition SVGs or the core-pt SVGs, so the
  brief's three `:` line-starts are not present as segments in either
  tree — nothing new to adjudicate.
- **Layout-only proof (own)**: pre-fix vs post-fix PDF text layers,
  whitespace-stripped: **byte-identical, 31,818 chars, 0 char diff**.
  SVG text: whitespace-stripped identical (31,870 chars); the only
  character-level difference is **one extra space** from a line-join
  (pre-fix `Pai` + `Natal` on separate lines → post-fix `Pai Natal` on
  one line — the inter-word space a joined line requires). No character
  added, removed or changed; no rewording. `text.md` / `ABSTRACT.txt`
  SHAs unchanged confirms the source text is untouched.
- **Core-pt untouched**: freeze baseline reproduces the shipped core
  8/8 (see §2); `content34.py` still carries the old strip rows (as
  FIX3-LOG records).

## 2. Mechanical gates (all re-run independently — see scratch logs)

- **run.py** (scratch build copy): rc=0, **TOTAL 150**, levels
  A2 48 / B1 71 / B2 31, by page {1: 10, 2: 18, 3: 18, 4: 18, 5: 18,
  6: 18, 7: 12, 8: 38}, model words 100. No overflow/error/traceback
  in the log; P8 flows end inside their boxes (exercises y=949,
  keys y=2314, bottom 2560).
- **freeze baseline** (core rebuild in scratch): **8/8 byte-identical**,
  shipped core SVGs unchanged by the run. Core p8
  `aba91276bff825bb…` reproduces exactly.
- **freeze diff** (core-rebuild vs edition): p1 +60/−30, p2 +61/−33,
  p3 +76/−42, **p4 +60/−42**, p5 +70/−38, p6 +44/−27, p7 +98/−43,
  p8 +828/−204; total added CJK **2,838** (identical to R4), added
  Latin 316 (R4: 318). The −2 vs R4 is exactly the `wrap()` pull-down
  re-segmentation (p7 −1, p8 −1 added strings; character multiset
  unchanged per §1) — 0 unexplained.
- **p8 extract**: noted set **150/150**. **p8 compare**: **CLEAN** —
  core 150 noted, edition 150 noted, missing=[], extra=0,
  **keydiff=[98]**. The [98] diff is the deliberate in-map correction
  recorded in FIX2-LOG: core key singular `internação` (verified in
  `core-pt/content8.py` this run) vs edition key plural `internações`
  (verified in the edition P8 SVG this run). Accepted as documented,
  not a defect.
- **p8 geometry (own measurement from the P8 SVG)**: max non-footer
  `<text y>` = **2535.2 px**; footer text at 2624.0 px, footer rule at
  2596 px → **60.8 px clear** (same as R4). P8 min font **10.125 pt**
  (same as core; above the 9.75 pt floor).
- **occlusion audit**: selftest OK (all 6 planted classes fired, clean
  controls silent); edition **0 flags**.
- **boxtitle check**: 20 titles, 292 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal** (R4: 291 body lines — the +1 is the pull-down adding a
  line).
- **spill sweep**: 31 boxes, 83 candidates, **0 SPILL, 83 OBSERVE**
  (same as R4).
- **gates_core.py** (the edition dir's copy — see note below):
  13 zh-tw-applicable checks PASS, including same-baseline ink
  collisions = 0, page-frame ink crossings = 0, gloss items 25 (5 per
  page P2–P6), gloss headwords 0 missing, P7 quotes 8/8 with page tags
  and ZH, images + credits 5/5, P7 quotes clear of preview box,
  P1 headline 30 chars ≤ 56, press-time note + final named.
  The 4 FAILs are **not edition defects**: the file is byte-identical
  to `core-pt/gates_core.py` — the PT-core gates, never adapted to
  zh-tw. Each failing check hard-codes Portuguese-reader furniture
  ('14 A 20 DE DEZEMBRO DE 2026'; footer
  'A Lucerna SEMANÁRIO PORTUGUÊS … EXPLICAÇÕES EM PORTUGUÊS' +
  'Página N de 8'; PT readers-corner disclosure verbatim), while this
  edition correctly carries the zh-tw furniture (2026 年 12 月 14 至
  20 日; 第 N 版／共 8 版; the Chinese disclosure — all verified on
  the cards in §4). Adjudicated as wrong-gates artifacts.
- **pdftotext print vs web**: byte-identical, plain and `-layout`
  (48,366 B / 102,318 B). Both PDFs 8 pages, 1462.5×2025 pt.
  Print text layer: `Dom 06.12` occurs 1× (only the Palmeiras
  Copa-final row); `Qua 02.12` and `Sáb 05.12` each 1×, each followed
  by its merged row.
- **Answers-zone scan (own script)**: Answers zone holds exactly
  150 lines, numbering 1–150 continuous; all 149 conform to
  `{n}. [{level}] {type} — {key} ({note})` and Q150 is
  `150. ✓ 範文在下方（100 個單字）`. **No other raw-key exposure**:
  `Texto modelo abaixo` occurs 0 times in text.md and 0 times in the
  PDF text layer. All notes contain Chinese. No U+FFFD. Simplified
  spot check on the text layer: **0** (see §1 glyph scan).
  Levels in the Answers zone: A2 48 / B1 70 / B2 31 (+ Q150, counted
  B1 in the registry = B1 71) — matches the registry.
- **Model text (Q150)**: 100 words by the edition's own rule
  (`content8.py:109`: split tokens minus the standalone em dash; naive
  split is 101 tokens, of which `×` and `—` are non-words, `—`
  excluded → 100). `Texto modelo:` in text.md and in the PDF text
  layer agree.
- **content8.py:139**: `if e_["type"] == "寫作":` — matches the type
  `"寫作"`; Q150 prints `150. ✓ 範文在下方（100 個單字）` on the
  rendered P8 (seen on the P8 card and in the PDF text layer).
- **TO-FILL**: exactly 1 occurrence, P3 article
  `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` —
  carried unchanged from core, no numbers invented (ceremony 9 Dec,
  after the 7 Dec press time). Inherited from the FINAL core; recorded
  as a known pending item, not a defect introduced by this edition.
- **Furniture (own check from the rendered cards + SVGs)**: footer on
  all 8 pages — `第 N 版／共 8 版` (N = 1–8, correct); masthead
  `TODA SEMANA EM PORTUGUÊS`, kicker `葡萄牙語週報 VOL.8`, learners'
  line `葡萄牙語正文 繁體中文講解`; gloss prefix `譯註｜` on all
  5 gloss boxes (P2–P6); P8 separators `— 第 N 頁 —` × 8.
- **ABSTRACT.txt**: Traditional Chinese, single line, real topics
  (Vingadores/Duna premieres, 13º second installment, Sandy & Junior,
  Palmeiras penta, Fuvest/Enem, covid rise), VOL.8, dates 14–20 Dec
  2026, A2–B2, 150 exercises. Facts match the edition.
- **Render diff (own re-run, FIX4 `renderdiff-noscipy.py`, FAT
  post-render vs installed slim)**:
  - Print: non-photo p1 0.000517, p2 0.000548, p3 0.000735, p4 0.000593,
    p5 0.000518, p6 0.000290, p7 0.000772, p8 0.000283 — over the
    0.0005 gate on 6 pages (p1–p5, p7), **numerically identical to
    FIX4's run**. Adjudicated **antialiasing-only**, same as
    es-zh-tw FIX2: dark-ink pixel ratios 0.9999–1.0008 (ink counts
    essentially identical — no glyph gained or lost), and 100% of
    strong-diff pixels (>0.1) lie within 1 px of existing ink on
    every page (near-ink 1.000 on all 8 pages).
  - Web: non-photo **0.000000 on all 8 pages**, full worst 0.000252
    (p1) — PASS, inside the 0.0005 gate; ink counts identical on
    every page (ratio 1.0000, 0 strong pixels).
  - Eye check (my own, on fresh 100-dpi renders of the installed
    slim print PDF): full P3 and P7 — the two worst non-photo pages
    — viewed in full: text, layout and glyphs identical to the
    text.md, no missing/tofu/shifted glyphs; only the photos are
    slightly softer from the intended A4/150 PPI downscale.

Note on the brief's "checks.py" / "three-way": no `checks.py` exists in
the current tools tree (only a stale one under `production/2026-w46/`);
its substance is covered by `gates_core.py` above, and the three-way
text comparison (text.md vs print PDF text vs web PDF text) is covered
by the pdftotext identity + the §1 pre/post comparison.

## 3. Full read (text.md, 1,321 lines + all 8 cards)

- All 150 exercises read against their answers; all 150 answers
  re-checked against stems, articles, and charts. Spot re-verification
  of every answer family: P1 fill-ins 1–6 and quiz 7–10; P2 A/B/C/D
  11–28 (matching letters a/b/c/d align with the printed definition
  order); P3 A/B/C/D 29–46 (sentence builds 44–46 grammatical);
  P4 A/B/C/D 47–64 (comparatives 56–59: mais/menos/menos... 21 < 82 →
  menos ✓); P5 A/B/C/D 65–82 (future sairá/sairão/começará ✓; V/F 80–82
  ✓); P6 A/B/C/D 83–100 (chart 50.4/49.6 ✓; Q93–96 verb forms ✓);
  P7 A2/B1/B2 101–112 (futuro do subjuntivo chegar/ganhar/tiver/estrear
  ✓); P8 A–H 113–150 (matching F 141–144 letters b/a/c/d align with
  the printed definition order on the P8 card; rewrites 137–140 ✓).
  The two P5-A questions sharing the stem `A reaplicação do Enem é...`
  (Q68 when, Q69 for whom) are distinct questions with distinct correct
  answers; the duplication is inherited from the core and is not an error.
- **Dates/weekdays** re-verified with `date -d` (America/Sao_Paulo):
  2 Dec Wed, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon, 14 Mon, 16 Wed, 17 Thu,
  18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri, 26 Sat, 31 Thu,
  1 Jan 2027 Fri, 24 Jan 2027 Sun, 21 Nov Sat, 29 Nov Sun, 13 Dec Sun
  — all as printed.
- **Facts re-verified against the web with fresh searches this run**:
  - **Benfica 4 × 0 Nacional — Saturday 5 December 2026** (not Sunday
    6 Dec): sportmetrics "Kick-off Saturday 5 December 2026, 15:30 UTC
    · Finished, Nacional 0–4 Benfica"; stadiro "Saturday 5 December
    2026, 15:30 Portuguese time"; Sky Sports live commentary dated
    05.12.2026, final Nacional 0–4 Benfica; OneFootball reports
    published 2026-12-05T17:27–17:41Z. ✓
  - **Grêmio 1 × 0 Mirassol — Wednesday 2 December 2026** (not Sunday
    6 Dec): Sportradar "Brasileiro Serie A 2026 — Matchday 38 on
    Wednesday, 2 December 2026 … Winner: Gremio, 1-0"; FIFA match
    centre "02 Dec 2026, Grêmio 1 · 0 Mirassol"; Flashscore 02.12.2026
    19:30, 1-0 FT; OneFootball "beat Mirassol 1-0 on Wednesday"
    (published 2026-12-03T02:32:12Z, Gustavo Martins 67'/68'). ✓
    The same sources confirm Botafogo + Internacional relegated and
    Flamengo champions on 82 points (gologlobal headline). ✓
  - **Palmeiras 2 × 1 Grêmio — Sunday 6 December 2026, Mané
    Garrincha**: Sportradar "Final on Sunday, 6 December 2026 …
    Winner: Palmeiras, 2-1"; multiple reports: Flaco López (penalty)
    and Jhon Arias first half, Wallace second half; 67,072 crowd;
    first single-match final in Copa history; fifth title, equalling
    Grêmio and Flamengo, only Cruzeiro ahead with six. ✓
  - **Summer solstice "O verão começa na segunda, 21, às 17h50"**:
    timejones (several Brazilian cities): December solstice Monday,
    21 December 2026, 17:50 (20:50 UTC), summer begins. ✓
  - No other factual sentence in the full read contradicts the
    articles or the R3/R4 verification (Avengers/Duna premieres, Mega
    da Virada, Palmeiras final, Multishow, Fuvest/Unesp/Enem,
    InfoGripe, Bolsa Família, Sandy & Junior, solstice). The two items
    R2 left unverified (Unesp Medicina 90→105 expansion; Portugal
    codfish +34% / basket € 60.22) remain as recorded scope — no reason
    to doubt them, and the P4/P5 numbers are internally consistent
    (82/75 points, 5 vs 6 titles, 31,682/8,147, 65,706/5,850).
- **P7 golden sentences**: all 8 verified verbatim against the
  articles, with correct page attributions (Página 1/1/2/3/4/5/6/7).
- **P7 attributions** sit inside their column, tight to the quotes
  (seen on the P7 card).
- **Cross-refs**: NESTA EDIÇÃO pages/levels correct; EM POUCAS PALAVRAS
  "(Página 2)" correct; P2 "E VOCÊ?" points to P7 reader letters,
  correct; P7 letters box carries the VOL.7→VOL.9 promise correctly;
  P8 C Rafael story is consistent with the articles (Unesp result Mon
  7 Dec, etc.); P7 "A PRÓXIMA SEMANA (VOL.9)" weekdays all check out
  (21 Mon, 25 Fri, 26 Sat, 31 Thu, 1 Jan Fri).
- **Gloss grounding** (SOP §8.1): all gloss terms verified in their
  page's article — P2 parcela/desconto/antecipar/unificar/cesta, P3
  dupla/fila/esgotar/vela/estreia, P4 penta/artilheiro/cair/rodada/
  goleou, P5 vestibular/redação/convocado/vaga/chamada, P6
  internação/linhagem/adesão/reforço/óbito (lemma citation forms where
  the article uses the plural), P1 bridge estreia/pré-estreia/parcela/
  desconto/quina. No ungrounded gloss remains.
- **8 cards viewed** (fresh 100-dpi renders of the installed print
  PDF, p1–p8; web p1 and p8 spot-viewed and identical to print): no
  overflow, overlap, truncation, orphan, wrong image, or footer
  intrusion. Photos and captions correct on all pages (Washoe Theater;
  Roberto Carlos, Budapest 2021; library students; Thomas Nast 1881;
  Copacabana 1927–1933). P6 chart bars 50.4/49.6 sum to 100. P8
  answers zone complete to the last row, 60.8 px clear of the footer
  rule. P4 strip renders the corrected 5 rows cleanly (Qua 02.12 merged
  row, Sáb 05.12, Dom 06.12 once). P3 shows the inherited [TO-FILL]
  inline in the article, as the core requires.

## 4. Issues

None.

## 5. Observations (not defects, not counted)

- Q87 answer note reads `WHO 從 11 月 19 日起監測 PJ.2.1 變異株。` — the
  English acronym WHO inside a Traditional Chinese note, where the article
  says `Organização Mundial da Saúde` (PT: OMS). Factually the same
  organisation; the stem itself uses OMS. Understandable, not wrong.
  Aligning the note to `OMS …` would match the article's term. Left to
  the coordinator; not a defect. (Same observation as R2/R3/R4.)
- Q102 stem/answer teaches `O 13º chega na conta` ("chegar na conta").
  Colloquial Brazilian usage; the standard form is `chegar à conta`.
  The article itself uses `cai na conta`. Defensible as colloquial, not
  wrong; noted only.
- Bolsa Família unification: the edition follows the Caixa/g1 version (all
  families paid 10 Dec). One secondary source describes the unification as
  emergency-municipalities-only — conflicting secondary reporting, not a
  contradiction established against the edition. Recorded only. (Same as
  R2/R3/R4.)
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
- Print render diff exceeds the 0.0005 gate on 6 pages (non-photo
  0.000517–0.000772) — adjudicated antialiasing-only with ink ratios
  0.9999–1.0008, near-ink 1.000 on all 8 pages, and my own eye check of
  full P3/P7 from the installed slim PDF; same precedent as es-zh-tw FIX2.
- `gates_core.py` in the edition dir is byte-identical to the PT-core
  gates and its 4 PT-furniture FAILs are wrong-gates artifacts (see §2);
  if the file is meant to gate this edition it should be adapted to
  zh-tw furniture. Not an edition defect.

## 6. What was verified clean (for the record)

SHA ×4 · font fix at import (_IDX = 3, TC families) · pdffonts 0 SC on
both PDFs (print 4 TC / web 18 TC faces) · glyph scan 0 SC-only code
points, 0 ー/ヶ/kana, TC forms present · line-break scan 353 segments,
0 violations · pre/post PDF text whitespace-stripped identical (31,818
chars) · SVG whitespace-stripped identical (only +1 space from a
line-join) · strip dates re-verified against the web (Benfica Sat 5 Dec,
Grêmio Wed 2 Dec, Palmeiras Sun 6 Dec, solstice 17h50) · Q98 plural key
verified against core singular · freeze baseline 8/8 · freeze diff
2,838 added CJK, delta vs R4 exactly the wrap re-segmentation · p8
compare CLEAN (keydiff=[98] deliberate, accepted) · occlusion 0 flags ·
boxtitle 0 DEFECT · spill 0 SPILL · print/web text byte-identical ·
P8 last baseline 2535.2 px, 60.8 px clear · P8 min font 10.125 pt ·
Answers scan 150 lines, no other raw-key exposure · Q150 ✓ in text.md
and on the rendered P8 · model text 100 words (text.md and PDF agree) ·
TO-FILL preserved · all changed dates/weekdays via `date -d` + fresh web
searches · all 150 answers re-checked · all 8 golden sentences verbatim ·
furniture line-by-line · 8/8 print cards viewed from fresh renders of
the installed PDFs + web p1/p8 spot-viewed · P4 strip renders 5 clean
corrected rows · bolão 0 occurrences edition-wide · core-pt untouched ·
web render diff PASS (non-photo 0.000000 all pages).

**Verdict: FINAL — 0 issues.**
