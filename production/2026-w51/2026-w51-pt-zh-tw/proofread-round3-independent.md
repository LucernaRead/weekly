# Proofread round 3 — independent — 2026-w51-pt-zh-tw

- Edition: `2026-w51-pt-zh-tw` (target pt, reader zh-tw), VOL.8, 14–20 Dec 2026.
- Proofreader: independent round-3 (dispatched 2026-12-08). Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-zh-tw-r3-dec08/`
- Core reference: `core-pt`, round-3 FINAL. Shipped core P8 SVG on disk hashes
  `aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985` (verified
  directly, not from a snapshot); freeze baseline below reproduces it 8/8.
- Round-2 report (`proofread-round2.md`, NOT FINAL — 2 issues) and `FIX2-LOG.md`
  were read but **not** relied on: every gate below was re-run independently
  from scratch, and every fixed item was re-verified against the shipped files.

## 0. SHA verification (all four match the dispatch brief — PASS)

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | 50,456 | `effde7701e083da5bf4ea1a0956ffb13db04c1f167f245db9307574f0b8b9532` | ✓ |
| `Lucerna-VOL8.pdf` (print) | 11,122,006 | `ef68bdf456274e6aeda4ea33b0ce1145b473c23c6d907c315148c19114fd1aa5` | ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,426,760 | `a2bde5b5d5b843f6c086352633d6d0277ccd495de5df6191f5984771d8e10823` | ✓ |
| `ABSTRACT.txt` | 490 | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` | ✓ |

## 1. Mechanical gates (all re-run independently — see scratch logs)

- **freeze baseline** (core rebuild in scratch copy): **8/8 byte-identical**,
  shipped core SVGs unchanged by the run (`freeze-baseline.log`). Core p8
  `aba91276…` reproduces exactly.
- **freeze diff** (core-rebuild vs edition): +60/+61/+76/+58/+70/+44/+99/+829
  strings per page; **total added CJK 2,838** (matches FIX2-LOG). Own
  adjudication (`freeze-adjudication-r3.log`, script `adjudicate.py`):
  606 added strings contain CJK; every one traces by character to the
  fan-out map new side, the furniture tables, or a core re-wrap fragment —
  **0 unexplained**. `--strict-cjk` is not a pass/fail criterion for this
  edition per the 2026-12-08 23:41 UTC ruling; the map-trace adjudication
  is the criterion used, and it passes.
- **p8 compare**: **CLEAN** — core 150 noted, edition 150 noted,
  missing=[], extra=0, **keydiff=[98]** (`p8-compare.log`). The [98] diff
  is the deliberate in-map correction recorded in FIX2-LOG.md: core key
  singular `internação` vs edition key plural `internações`; verified
  against the shipped files (see §2) and accepted, same pattern as the
  ko-fr R2 keydiff. Not a defect.
- **p8 extract** (fresh): noted set **150/150** (`p8-extract.log`).
- **occlusion audit**: selftest OK (all 6 planted classes fired, clean
  controls silent); edition **0 flags** (`occlusion.log`).
- **boxtitle check**: 20 titles, 291 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal** (`boxtitle.log`).
- **spill sweep**: 31 boxes, 83 candidates, **0 SPILL, 83 OBSERVE**
  (`spill.log`).
- **pdftotext print vs web**: byte-identical, plain and `-layout`
  (48,410 B each). Both PDFs 8 pages, 1462.5×2025 pt.
- **P8 true last baseline** (measured twice, independently): SVG max
  non-footer `<text y>` = **2535.2 px**; PDF span origins max non-footer =
  1901.4 pt = **2535.2 px**; footer rule y=2596 px → **60.8 px clear**.
  P8 min font **10.125 pt** (same as core; above the 9.75 pt floor).
- **Answers-zone scan** (own script, `answers-scan-r3.log`): Answers zone
  (`text.md:1034–1333`) holds exactly 150 non-empty lines, numbering 1–150
  continuous; all 149 conform to `{n}. [{level}] {type} — {key} ({note})`
  and Q150 is `150. ✓ 範文在下方（100 個單字）`. **No other raw-key
  exposure**: `Texto modelo abaixo` occurs 0 times in text.md and 0 times
  in the PDF text layer. All notes contain Chinese. No U+FFFD.
  Simplified-character spot check (为/着/泄/劳/龙/贝/达/说/国/学/过/还/
  这/时/来/对/发/见/长/东/车/马/门/问/间/实/头/乐/义/会/电/话): **0**.
  Levels A2 48 / B1 71 / B2 31; pages 10/18/18/18/18/18/12/38 — all match
  the registry and the KIT.
- **Model text (Q150)**: 100 words by the edition's own rule
  (`content8.py:109`: split tokens minus the standalone em dash; naive
  split is 101 tokens, of which `×` and `—` are non-words, `—` excluded
  → 100). `Texto modelo:` in text.md and in the PDF text layer agree.
- **content8.py:139**: `if e_["type"] == "寫作":` — matches :111's type
  `"寫作"`; Q150 prints `150. ✓ 範文在下方（100 個單字）` on the rendered
  P8 (seen on the P8 card and in the PDF text layer, line 2598).
- **TO-FILL**: exactly 1 occurrence, P3 article
  `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` — carried
  unchanged from core, no numbers invented (ceremony 9 Dec, after the
  7 Dec press time).
- **D2 junctions** (own scan `d2_scan_r3.py`, `d2-r3.log`): 256 junctions
  measured — identical rows to R2; 36 gap 0 px, 3 gap 1 px. All 39 cropped
  at 3× and viewed by me (`d2-crops-r3/`, `d2-sheet-r3-1–4.png`):
  **distinct, non-touching glyphs with a clear visible gap in every case**
  (U+3000 separators, punctuation 、：（）「」). **0 touching. D2 PASS.**
- **Furniture (F1)**: footer on all 8 pages verified from the SVGs —
  `A Lucerna 葡萄牙語週報 VOL.8 葡萄牙語正文 繁體中文講解 第 N 版／共 8 版`
  (N = 1–8, correct); masthead line
  `TODA SEMANA EM PORTUGUÊS 每週一期 葡萄牙語正文與繁體中文講解`;
  kicker `葡萄牙語週報 VOL.8 O CINEMA O 13º A MEGA DA VIRADA`;
  learners' line `葡萄牙語正文 繁體中文講解 — 為繁體中文讀者編寫的版本`.
  Chinese labels retained, only the English gloss translated — no Chinese
  label translated away. Gloss prefix `譯註｜` on all 5 gloss boxes
  (P2–P6); P1's word line is an `f.bridge` call, so it correctly carries
  no prefix. P8 separators `— 第 N 頁 —` × 8.
- **ABSTRACT.txt**: Traditional Chinese, single line, real topics
  (Vingadores/Duna premieres, 13º second installment, Sandy & Junior,
  Palmeiras penta, Fuvest/Enem, covid rise), VOL.8, dates 14–20 Dec 2026,
  A2–B2, 150 exercises. Facts match the edition.

## 2. Round-2 fixes re-verified independently (not trusted from FIX2-LOG)

- **Q98 (R2 issue 1)**: text.md:777 stem
  `As ___ por covid-19 estão crescendo em dez estados.` (plural, correct);
  text.md:1229 answer
  `98. [B2] 完成句子 — internações (internações = 住院治療)` (plural key
  + plural note). P8 SVG prints
  `98. internações — internações = 住院治療` (y=1893.48, seen on the P8
  card and in the PDF text layer, line 2483). Filling the key now gives
  `As internações por covid-19 estão crescendo em dez estados.` —
  grammatical, and identical to the article's own sentence
  (text.md:661 `as internações … estão crescendo`). Consistent with Q93
  `As internações ___ (estar)` → `estão`. Word-bank citation form
  (text.md:773 `internação · linhagem · adesão · reforço`) and P6 gloss
  (text.md:669 `internação — 住院治療 · …`) remain singular — correct,
  they cite the lemma. **Fixed and verified.**
- **bolão (R2 issue 2)**: `bolão` occurs **0 times** in text.md, in all 8
  SVGs, and in both PDF text layers. P1 bridge line (text.md:45) now ends
  `… desconto — 從薪水中扣除的金額 · quina — 在 Mega 中猜中五個號碼。`
  (seen on the P1 card). `quina` retained and grounded: used in P8 Q123
  options (text.md:945 `B. a quina`) and in the P1 Mega paragraph context.
  **Fixed and verified.**
- **Q150 (FIX-LOG defect class, swept whole-edition)**: text.md:1333 is
  `150. ✓ 範文在下方（100 個單字）`; PDF P8 answers zone also shows the ✓
  line (seen on the P8 card, PDF text layer line 2598). Whole-edition sweep
  for the same class (raw Portuguese registry key exposed in the Answers
  zone): 0 other occurrences — all 149 other answer lines carry a Chinese
  note (§1). **Fixed and verified; no recurrence.**
- **Core inheritance**: core-pt `content56.py` / `content12.py` untouched by
  the fix (freeze baseline 8/8 reproduces the shipped core; the edition's
  Q98/bolão changes are in-map only, as FIX2-LOG claims).

## 3. Full read (text.md, 1,333 lines + all 8 cards)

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
- **Dates/weekdays** verified with `date -d` (America/Sao_Paulo): 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri, 26 Sat,
  31 Thu, 2027-01-01 Fri; 6 Dec Sun, 7 Dec Mon, 9 Dec Wed, 13 Dec Sun,
  3 Dec Thu, 19 Nov Thu, 26 Jan 2027 Tue, 27 Jan 2027 Wed, 18 Jan 2027
  Mon, 24 Jan 2027 Sun, 21 Nov Sat, 30 Nov Mon, 20 Nov Fri, 27 Nov Fri,
  4 Dec Fri, 5 Dec Sat, 12 Dec Sat — all as printed.
- **Facts**: R2 re-checked the headline facts against live sources on
  2026-12-08 (Avengers/Duna premieres, Mega da Virada, Palmeiras final,
  Multishow, Fuvest/Unesp/Enem, InfoGripe, Bolsa Família, Sandy &
  Junior, solstice); I re-read every factual sentence in the full read
  and found no internal contradiction and no conflict with the R2
  verification. The two items R2 left unverified (Unesp Medicina 90→105
  expansion; Portugal codfish +34% / basket € 60.22) remain as recorded
  scope — no reason to doubt them, and the P4/P5 numbers are internally
  consistent (82/75 points, 5 vs 6 titles, 31,682/8,147, 65,706/5,850).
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
  footer rule.

## 4. Issues

None.

## 5. Observations (not defects, not counted)

- Q87 answer note reads `WHO 從 11 月 19 日起監測 PJ.2.1 變異株。` — the
  English acronym WHO inside a Traditional Chinese note, where the article
  says `Organização Mundial da Saúde` (PT: OMS). Factually the same
  organisation; the stem itself uses OMS. Understandable, not wrong.
  Aligning the note to `OMS …` would match the article's term. Left to
  the coordinator; not a defect. (Same observation as R2.)
- Bolsa Família unification: the edition follows the Caixa/g1 version (all
  families paid 10 Dec). One secondary source describes the unification as
  emergency-municipalities-only — conflicting secondary reporting, not a
  contradiction established against the edition. Recorded only. (Same as R2.)
- P8 min font 10.125 pt (below the 11.25 pt target, above the 9.75 pt
  floor) is the same as the core; no action.
- The P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]`
  is inherited from the FINAL core and preserved unchanged, as the core
  requires; it is a known pending item, not a defect introduced by this
  edition.

## 6. What was verified clean (for the record)

SHA ×4 · freeze baseline 8/8 · freeze diff 0 unexplained (2,838 added CJK
adjudicated) · p8 compare CLEAN (keydiff=[98] deliberate, accepted) ·
occlusion 0 flags · boxtitle 0 DEFECT · spill 0 SPILL · print/web text
byte-identical · P8 last baseline 2535.2 px, 60.8 px clear · P8 min font
10.125 pt · Answers scan 150 lines, no other raw-key exposure · Q150 ✓ in
text.md and on the rendered P8 · model text 100 words (text.md and PDF
agree) · TO-FILL preserved · all dates/weekdays via `date -d` · all 150
answers re-checked · all 8 golden sentences verbatim · furniture
line-by-line · D2 0 touching (39/39 crops viewed) · 8/8 cards viewed, no
geometry defects · Q98 plural key verified in text.md, P8 SVG and PDF ·
bolão 0 occurrences edition-wide · quina retained and grounded.

**Verdict: FINAL — 0 issues.**
