# Proofread round 2 — independent — 2026-w51-pt-zh-tw

- Edition: `2026-w51-pt-zh-tw` (target pt, reader zh-tw), VOL.8, 14–20 Dec 2026.
- Proofreader: independent round-2 (dispatched 2026-12-08). Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-zh-tw-r2-dec08/`
- Core reference: `core-pt`, round-3 FINAL. The shipped core P8 SVG on disk now
  hashes `aba91276…` (recovered 2026-12-08 23:38 UTC); freeze baseline below
  reproduces it 8/8, so all comparisons use the recovered core.
- Round-1 self-check (`proofread-round1-self.md`, CLEAN) was read but **not**
  relied on: every gate below was re-run independently from scratch.

## 0. SHA verification (all four match the dispatch brief — PASS)

| file | bytes | sha256 | match |
|---|---|---|---|
| `2026-w51-pt-zh-tw.text.md` | 50,481 | `32d224e7ec5b0c4f96a9f14946344f96722f90cbf32be61f4573daadc219a395` | ✓ |
| `Lucerna-VOL8.pdf` (print) | 11,122,557 | `4041a70fcdcc5b399a9ccfa0a2308c8953f2ab2a8956fb46211d291729aed94b` | ✓ |
| `Lucerna-VOL8.web.pdf` (web) | 1,427,487 | `d98c0a8e23af0371afc41672268ebfdf8296bd380917b3ab976d55859ee7a288` | ✓ |
| `ABSTRACT.txt` | 490 | `df19859a1d7caa25c414105f986f26c567e2dab4b1ef6129e09426056cfac840` | ✓ |

Note: the KIT §4 lists the pre-fix text.md SHA (`35d97524…`, 50,515 B);
the FIX-LOG records the Q150 export fix and the post-fix SHA above, which
is the one verified here. Print/web/ABSTRACT SHAs are unchanged by the fix.

## 1. Mechanical gates (all re-run independently — see scratch logs)

- **freeze baseline** (core rebuild in scratch copy): **8/8 byte-identical**,
  core SVGs unchanged by the run (`freeze-baseline.log`). Recovered core p8
  `aba91276…` reproduces exactly.
- **freeze diff** (core-rebuild vs edition): +63/+61/+76/+58/+70/+44/+99/+829
  strings per page; **total added CJK 2,842** (matches KIT). Own adjudication
  (`freeze-adjudication-r2.log`): every added/removed string traces to the
  map new/old side, a core re-wrap fragment, or a P8 key+note composite —
  **0 unexplained**, except one string that resolves to the map itself
  (`87. B — WHO …`, the Q87 note, present verbatim in `map.json`). Added CJK
  is legitimate reader-layer Traditional Chinese (target is pt, not zh);
  `--strict-cjk` does not apply here. PASS.
- **p8 compare**: **CLEAN** — core 150 noted, edition 150 noted,
  missing=[], extra=0, keydiff=[] (`p8-compare.log`).
- **p8 extract** (fresh): noted set 150/150 (`p8-extract-r2.log`).
- **occlusion audit**: selftest OK (all 6 planted classes fired); edition
  **0 flags**, core 0 flags (`occlusion.log`, `occlusion-core.log`).
- **boxtitle check**: 20 titles, 291 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal** (`boxtitle.log`).
- **spill sweep**: 31 boxes, 83 candidates, **0 SPILL, 83 OBSERVE**
  (`spill.log`).
- **pdftotext print vs web**: byte-identical, plain and `-layout`
  (48,434 B each). Both PDFs 8 pages, 1462.5×2025 pt.
- **P8 true last baseline** (measured twice, independently): SVG max
  non-footer `<text y>` = **2535.2 px**; PDF span origins max non-footer =
  1901.4 pt = **2535.2 px**; footer rule y=2596 px → **60.8 px clear**.
  P8 min font **10.125 pt** (same as core; above the 9.75 pt floor, below
  the 11.25 pt target — no action, same as core).
- **Three-way key check** (own script, `three-way-r2.log`):
  (a) registry vs core (n/page/level/key): **150/150**;
  (b) registry vs printed P8 keys: **149/149**, Q150 prints `✓` by design;
  (c) key-in-article, token-aware: 149 checked; the 7 apparent misses are
  all correct conjugated forms whose infinitive is in the article
  (Q18 recebemos←receber, Q40 anunciaram←anunciar, Q76/77 sairá←sair,
  Q78 sairão←sair, Q79/140 começará←começar — each infinitive verified
  present, `key-in-article-closeout.log`).
- **Answers-zone raw-key scan** (`answers-scan.log`): 150 lines, numbering
  1–150 continuous; every line matches `{n}. [{level}] {Chinese type} — {key}
  ({Chinese note})` except Q150 (`150. ✓ 範文在下方（100 個單字）`).
  **No other raw-key exposure**: `Texto modelo abaixo` occurs 0 times in
  text.md and 0 times in the PDF text layer. All MC keys are A/B/C, all
  true/false keys Verdadeiro/Falso, all matching keys a/b/c/d, all notes
  contain Chinese. No U+FFFD. Simplified-character spot check
  (为/着/泄/劳/龙/贝/达/说/国/学/过/还/这/时/来/对/发/见/长/东/车/马/门/问/间/实/头/乐/义/会/电/话): **0**.
- **Model text (Q150)**: **100 words** counted identically from content8.py
  MODELO, text.md, and the PDF text layer (`model-words.log`).
- **content8.py:139**: `if e_["type"] == "寫作":` — matches :111's type
  `"寫作"`; Q150 prints `150. ✓ 範文在下方（100 個單字）` on the rendered
  P8 (seen on the P8 card and in D2 crop j34). The FIX-LOG Q150 defect is
  fixed and verified in both text.md (:1333) and PDF.
- **TO-FILL**: exactly 1 occurrence, P3 article
  `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` — carried
  unchanged from core, no numbers invented (ceremony 9 Dec, after the
  7 Dec press time).

## 2. Full read (text.md, 1,333 lines + all 8 cards)

- All 150 exercises read against their answers; all 150 answers re-checked
  against stems, articles, and charts. Numbering 1–150 continuous; levels
  A2 48 / B1 71 / B2 31; pages 10/18/18/18/18/18/12/38 — all match the
  registry and the KIT.
- **Dates/weekdays** verified with `date -d` (America/Sao_Paulo): 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri, 26 Sat,
  31 Thu, 2027-01-01 Fri; 9 Dec Wed, 13 Dec Sun, 6 Dec Sun, 7 Dec Mon,
  5 Dec Sat, 4 Dec Fri, 3 Dec Thu, 2 Dec Wed, 10 Dec Thu, 21 Nov Sat,
  30 Nov Mon, 20 Nov Fri, 27 Nov Fri, 2027-01-24 Sun — all as printed.
- **Facts re-checked against live sources** (search, 2026-12-08):
  Avengers: Doutor Destino Brazil premiere Wed 16 Dec (Disney Brasil) and
  Duna: Parte Três Thu 17 Dec, "Dunesday" nickname; Mega da Virada draw
  Fri 1 Jan 2027 11h Brasília, Espaço da Sorte, bets until 22h 31 Dec,
  simple bet R$ 6,00, prize > R$ 1 bi, non-accumulating → quina (Q123
  answer B confirmed); Palmeiras 2–1 Grêmio, Copa final Sun 6 Dec,
  Mané Garrincha, Flaco López + Jhon Arias 1st half, Wallace 2nd half,
  first single-match final, 67,072 spectators, 5th title (1998/2012/2015/
  2020), Cruzeiro 6, Supercopa 24 Jan 2027; Multishow Wed 9 Dec, Farmasi
  Arena, Tadeu Schmidt + Kenya Sade, 19 categories, public vote in all 19
  first time, Anitta 10 nominations, João Gomes 6, Jão 5; Fuvest 2nd phase
  Sun 6 + Mon 7 Dec, essay themes verbatim, 31,682 called for 8,147 places,
  10 Portuguese questions + essay day 1, 12 specific day 2, gates 12h–13h,
  4 hours, 6.5% absence day 1, 1st call 26 Jan 2027; Unesp 2nd phase
  13–14 Dec, 65,706 candidates for 5,850 places, 36 discursive + essay,
  same 35 cities, final result 27 Jan 2027; Enem reapplication Tue 15 +
  Wed 16 Dec (45+45+essay in 5h30 day 1; 90 questions in 5h day 2),
  request deadline 20 Nov, scores 18 Jan 2027; InfoGripe bulletin Thu
  3 Dec, ten states + DF, covid 50.4% of SRAG deaths with identified virus
  in 4 weeks, 8,193 SRAG deaths in 2026; Bolsa Família minimum R$ 691,
  December payment unified to 10 Dec (previous calendar 10/11/14);
  Sandy & Junior residency "Nada É Por Acaso", 6 nights Nubank Parque
  (1/3/9/11/23/25 Jul 2027), 363k+ virtual-queue peak, pre-sale out in
  < 2h, +6 dates (29/31 Jul Nubank Parque; 24/26/30 Sep, 2 Oct MorumBIS),
  20 years after the duo ended, "Nossa História" 2019; summer solstice
  Mon 21 Dec 17h50 Brasília. All match the printed text.
  Not independently re-verified (core FINAL facts, searches did not cover
  them): Unesp Medicina 90→105 places expansion; Portugal codfish +34%
  / Christmas basket € 60.22. No reason to doubt them; recorded as scope,
  not as issues.
- **P7 golden sentences**: all 8 verified verbatim against the articles,
  with correct page attributions (Página 1/1/2/3/4/5/6/7).
- **P7 attributions** sit inside their column, tight to the quotes (seen
  on the P7 card).
- **Cross-refs**: NESTA EDIÇÃO pages/levels correct; EM POUCAS PALAVRAS
  "(Página 2)" correct; P2 "E VOCÊ?" points to P7 reader letters, correct;
  P7 letters box carries the VOL.7→VOL.9 promise correctly; P8 C Rafael
  story is consistent with the articles (Unesp result Mon 7 Dec, etc.).
- **Furniture (F1), line by line from the SVGs**: footer on all 8 pages
  `A Lucerna 葡萄牙語週報 VOL.8 葡萄牙語正文 繁體中文講解 第 N 版／共 8 版`
  (N = 1–8, correct); masthead line `TODA SEMANA EM PORTUGUÊS 每週一期
  葡萄牙語正文與繁體中文講解`; kicker `葡萄牙語週報 VOL.8 O CINEMA O 13º
  A MEGA DA VIRADA`; learners' line `葡萄牙語正文 繁體中文講解 — 為繁體中文
  讀者編寫的版本`; P8 separators `— 第 N 頁 —` × 8. Gloss prefix `譯註｜`
  on all 5 gloss boxes (P2–P6); P1's word line is an `f.bridge` call, so
  it correctly carries no prefix. `譯注｜` (W50 form): 0 occurrences.
  The `譯註｜` vs W50 `譯注｜` difference is content-equivalent, recorded
  only — not a defect.
- **Gloss grounding** (SOP §8.1: glossed words must really appear in the
  article): all gloss terms verified in their page's article — except
  issue 2 below. `quina` is grounded via the P8 Q123 exercise options
  (the gloss is what lets the learner answer Q123), so it is not an issue.
- **D2 junctions** (own scan, `d2_scan_r2.py`, `d2-r2.log`): 256 junctions
  measured — identical count to the builder; 36 gap 0 px, 3 gap 1 px.
  All 39 cropped at 3× and viewed (`d2-crops/`, `d2-sheet1–4.png`):
  **distinct, non-touching glyphs with a clear visible gap in every case**
  (U+3000 separators, punctuation 、：（）「」, scan-band artefacts).
  **0 touching junctions. D2 PASS.**
- **8 cards viewed** (p1–p8): no overflow, overlap, truncation, orphan,
  wrong image, or footer intrusion. Photos and captions correct on all
  pages (Washoe Theater; Roberto Carlos, Budapest 2021; library students;
  Thomas Nast 1881; Copacabana 1927–1933). P6 chart bars 50.4/49.6 sum to
  100. P8 answers zone complete to the last row, 60.8 px clear of the
  footer rule.

## 3. Issues

### Issue 1 — Q98: number-agreement error in a printed exercise stem (BLOCKING)

- **Location**: P6, section D «AS PALAVRAS DA PROVA», exercise 98.
  Source: `core-pt/content56.py:234-235` (inherited byte-identically into
  this edition); `2026-w51-pt-zh-tw.text.md:777`; P6 card, bottom right;
  registry Q98; PDF P6.
- **Printed stem**: `As ___ por covid-19 estão crescendo em dez estados.`
  **Key**: `internação` (singular). **Word bank**: `internação · linhagem ·
  adesão · reforço` (all singular).
- **Problem**: filling in the key produces `As internação por covid-19 estão
  crescendo em dez estados.` — plural article `As` + singular noun
  `internação` + plural verb `estão`. Ungrammatical Portuguese. The
  article's own sentence is `as internações … estão crescendo`.
- **Verification**: agreement scan over all 74 完成句子 stems/keys
  (`agreement-scan.log`) flags exactly this one item; the other 73 are
  clean. The defect is in the core source, so it is present in core-pt
  itself and in every fan-out that inherited P6 section D.
- **Fix suggestion** (minimal, keeps key + word bank + registry unchanged):
  change the stem to singular —
  `A ___ por covid-19 está crescendo em dez estados.`
  Alternative: change the key/word-bank entry to plural `internações`
  (bigger change; touches the gloss and the answer note).
  The fix belongs in the core (`core-pt/content56.py:235`); the coordinator
  should check the other W51 pt fan-outs for the same inherited stem.

### Issue 2 — P1 bridge gloss: `bolão` is glossed but never used anywhere (minor)

- **Location**: P1 word line, `core-pt/content12.py:41` (inherited);
  `2026-w51-pt-zh-tw.text.md:45`; P1 card, under the headline article.
  Printed: `… · bolão — 集體下注 · quina — 在 Mega 中猜中五個號碼。`
- **Problem**: SOP §8.1 requires each glossed word to really appear in the
  article text. `bolão` occurs nowhere else in the edition — not in any
  article, not in any exercise (verified by grep + per-page gloss check,
  `gloss-check2.log`). The definition itself is correct; the word is
  simply ungrounded. (`quina` in the same line is used in the P8 Q123
  options, so its gloss serves the edition and is not an issue.)
- **Fix suggestion**: either use `bolão` once in the P1 Mega paragraph
  (e.g. mention group bets when giving the R$ 6,00 simple-bet price), or
  drop `bolão — 集體下注` from the P1 bridge line. Core-level fix
  (`core-pt/content12.py:41`); same sibling check as issue 1.

## 4. Observations (not defects, not counted)

- Q87 answer note reads `WHO 從 11 月 19 日起監測 PJ.2.1 變異株。` — the
  English acronym WHO inside a Traditional Chinese note, where the article
  says `Organização Mundial da Saúde` (PT: OMS). Understandable, not wrong;
  aligning the note to `OMS …` would match the article's term. Left to the
  coordinator; not a defect.
- Bolsa Família unification: the edition follows the Caixa/g1 version (all
  families paid 10 Dec). One secondary source describes the unification as
  emergency-municipalities-only with the rest on 10/11/14 — conflicting
  secondary reporting, not a contradiction established against the edition.
  Recorded only.
- P8 min font 10.125 pt and the `譯註｜` prefix difference are as recorded
  in §1/§2; no action.

## 5. What was verified clean (for the record)

SHA ×4 · freeze baseline 8/8 · freeze diff 0 unexplained (2,842 added CJK
adjudicated) · p8 compare CLEAN · occlusion 0 flags · boxtitle 0 DEFECT ·
spill 0 SPILL · print/web text byte-identical · P8 last baseline 2535.2 px,
60.8 px clear · P8 min font 10.125 pt · three-way keys 150/150 + 149/149 +
key-in-article closed · Answers scan 150 lines, no other raw-key exposure ·
Q150 ✓ in text.md and on the rendered P8 · model text 100 words (3 sources
agree) · TO-FILL preserved · all dates/weekdays via `date -d` · headline
facts re-checked against live sources · all 8 golden sentences verbatim ·
furniture line-by-line · D2 0 touching (39/39 crops viewed) · 8/8 cards
viewed, no geometry defects.

**Verdict: NOT FINAL — 2 issues.**
