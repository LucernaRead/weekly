**Verdict: NOT FINAL — 2 issues.**

# W51 pt-ja — Independent proofread, round 6 (2026-12-10)

Proofreader: independent round-6 proofer (not the FIX5 fix agent). Basis: the
rendered product as shipped after the SC→JP font correction (print PDF
`Lucerna-VOL8.pdf`, web PDF `Lucerna-VOL8.web.pdf`, 8 SVG + 8 card PNG).
Every check below was re-run or re-read by this proofer; the FIX5 log was
used only as a pointer to what to verify, never as evidence.

Scratch (all logs, dumps, scripts): `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-pt-ja-r6-dec09/`

## 1. Fix verification (SC→JP font correction landed)

- SHAs re-computed, all four match the brief exactly:
  - `2026-w51-pt-ja.text.md` 51,956 B `e82f0b32452883db0fe77df43e8bb1376b64062a1fdf898a046bc4154f877caa`
  - print `Lucerna-VOL8.pdf` 12,756,384 B `979e13277cf899dd0f2631b7f98b787f2ce465c788efa08daeb7cbb99f8f0b24`
  - web `Lucerna-VOL8.web.pdf` 785,816 B `49a19cb0012fee617dbc5d87d2fe5e37093d33f7cd674eab06478000a07a818a`
  - `ABSTRACT.txt` 493 B `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab`
- Text and ABSTRACT unchanged from pre-fix (SHAs identical to the pre-fix
  values in FIX5-LOG); only the two PDFs changed. `svglib.py` in the edition
  dir uses `_jp_index` / `Noto Serif CJK JP` / `Noto Sans CJK JP`; core-pt
  untouched.
- `pdffonts`, re-run: print **18 CJKjp subsets, 0 CJKsc**; web **18 CJKJP, 0
  CJKSC**.
- SVG font families, counted fresh: Noto Sans CJK JP **294** + Noto Serif
  CJK JP **367**, **0 SC** (Newsreader 1879, UnifrakturMaguntia 1).
- Glyph spot-check, independent script (`jp_spotcheck_r6.py`, PIL + Noto
  TTC faces JP idx 0 vs SC idx 2, ±3 px alignment search, crops located from
  the SVG text runs): 語 (P1, serif bold 34) card-vs-JP 0.114 vs card-vs-SC
  0.157 — JP; 曜 (P5, serif 21.5) 0.134 vs 0.179 — JP; 本 (P7, serif 21.5)
  0.225 vs 0.227 — JP (thin margin; the JP-vs-SC reference distance for 本
  is 0.052, and at 21.5 pt rasterizer noise dominates — the decisive evidence
  remains the embedded JP subsets + JP SVG families, which are unambiguous).
- Web PDF: 8 pages, 5/5 images JPEG (DCTDecode), 0 Flate — slim verified.
  `pdftotext -layout` print vs web **byte-identical** (107,481 B each).
- `.text.md` vs print text: Q150 shipped form `150. ✓ モデル文は下（100語）`
  matches the print text layer exactly; `Texto modelo abaixo` 0× in print.
  Numbering: exercises 1–150 continuous in the body; the 5 extra `N. ` lines
  (1–5) are the P5 "O PLANO DA ESPERA" list and the Answers appendix, not
  numbering errors.

## 2. Mechanical gates — independently re-run

- `tools/p8.py compare` (edition P8 vs rebuilt core P8): **CLEAN**,
  150/150 noted both sides, missing=[] extra_count=0, keydiff=**[98]** only.
- `tools/p8.py extract` (both SVGs): 150/150 noted each. Printed keys vs
  the `.text.md` Answers appendix: **150/150 match** (re-parsed and compared
  by this proofer, including Q150 ✓). Core-vs-edition keydiff is only [98]:
  core prints singular `internação`, edition prints plural `internações` —
  the exercise is `As ___ por covid-19 estão crescendo`, so the plural is
  grammatically required; the edition's form is correct and deliberate.
- `tools/occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real audit **0 flags** on the edition SVGs.
- `tools/freeze.py baseline` (core-pt, re-run by this proofer): **8/8 SVGs
  byte-identical**; core integrity re-hashed unchanged. Note: the baseline
  tool writes the rebuilt SVGs to `<out>/build-copy/svg/`; the `<out>/svg/`
  directory is empty — diffing against it gives the bogus 3938/1438 totals
  (the same trap FIX5 hit once). Diff run against the correct dir:
- `tools/freeze.py diff` (true rebuilt core vs edition): **added CJK 3865,
  added Latin 286 strings**, per-page +61/−30, +61/−33, +69/−42, +62/−36,
  +72/−38, +42/−26, +86/−43, +678/−204 — **identical to FIX4/FIX5**. The
  removed strings are re-segmentation (core strings re-split around the
  Japanese layer; P8 answers re-laid with Japanese notes), not lost core
  text: every removed P1–P7 string's words are present in the edition, and
  the P8 set equality is proven by the p8 gate above. The added CJK is the
  Japanese explanation layer by design (strict-cjk rc=1, expected for a
  ja-reader edition).
- Kinsoku sweep (method re-run fresh, `kinsoku_sweep_r6.py`, visual-line
  grouping): **1,390 visual lines, 0 violations** (line-start closing
  punctuation / line-end opening bracket class), **2 strict-notes** — see §4.
  My `all-lines-r6.tsv` is **byte-identical** to both the FIX5 dump and the
  pre-fix backup dump: the two notes are pre-existing wraps, unchanged by
  the font fix.
- Simplified-residue scan (re-run, `scan_simplified_r6.py`, OpenCC s2t +
  EUC-JP refinement): rendered text (280 distinct CJK, 3,210 occurrences)
  **0 chars, 0 occurrences**. Build sources: 21 s2t-changing chars, 19 of
  them legitimate Japanese kanji in EUC-JP; the 2 not in EUC-JP are
  non-rendered code text only — `帯` in a `svglib.py` comment and `語` in a
  `gates_core.py` check string (that file is not imported by the build).
  0 occurrences in any SVG / `.text.md` / ABSTRACT.

## 3. Full proofread of the rendered product (read end to end)

- Read the full `.text.md` (P1–P8 + all 150 answers) and all 8 cards
  page by page. Portuguese spelling, accents, agreement, conjugation,
  punctuation: no errors found. Japanese explanation layer: every glossed
  word occurs in the body text; no fact outside the core is introduced;
  the layer is entirely Japanese (plus the Portuguese headwords it glosses).
- All 150 answers re-checked against question stem, body text and charts:
  no wrong key. Spot-verified arithmetic: P6 chart 50.4% + 49.6% = 100%;
  10 states listed (Bahia, Mato Grosso, Mato Grosso do Sul, Goiás, Minas
  Gerais, São Paulo, Rio de Janeiro, Espírito Santo, Paraná, Santa
  Catarina) + DF; P4 Palmeiras titles 1998/2012/2015/2020 + 2026 = 5th;
  Flamengo 82 / Palmeiras 75 points consistent on P1 and P4; P5 Fuvest
  31.7 mil / 8,147 vagas, Unesp 65,706 / 5,850, Enem 45+45 / 90 questions;
  P3 Sandy & Junior 6 + 6 dates, Multishow Anitta 10 / João Gomes 6 /
  Jão & Marina Sena 5, 19 categories.
- Weekdays verified with `date` (America/Sao_Paulo): 2026-12-06 Sun,
  12-07 Mon, 12-13 Sun, 12-14 Mon, 12-15 Tue, 12-16 Wed, 12-17 Thu,
  12-18 Fri, 12-19 Sat, 12-20 Sun, 12-21 Mon, 12-25 Fri, 12-26 Sat,
  12-31 Thu, 2027-01-01 Fri, 2027-01-24 Sun, 2026-11-21 Sat — every
  weekday claim in the edition matches its date.
- Level badges checked against the answer appendix levels on every
  exercise (P1 Q1–6 A2×5/B1, P2 Q11–28, P3 Q29–46, P4 Q47–64, P5 Q65–82,
  P6 Q83–100 B2, P7 Q101–112 A2/B1/B2, P8 Q113–150): all match.
- Cross-references: P1 "NESTA EDIÇÃO" page/level list matches P2–P8;
  P7 "FRASES DA SEMANA" 8 quotes verbatim from the body with correct page
  numbers (P1–P7); P7 "A PRÓXIMA SEMANA (VOL.9)" dates/weekdays consistent;
  P2 "E VOCÊ?" promise vs P7 "CARTAS DOS LEITORES" (editorial example +
  VOL.9 carry-over note) consistent.
- Model essay (Q150): 100 words by the build's count (101 whitespace
  tokens minus the standalone em-dash); content dates all match the week's
  events (Sun 6 final, Mon 7 Unesp, Wed 16 Vingadores, Thu 17 Duna,
  Fri 18 13º, Sun 20 4th candle).
- ABSTRACT.txt: single line, Japanese, no ASCII double quotes, facts
  correct (Dec 14–20, Vingadores + Duna, 13º 2nd parcela, Mega > R$1
  bilhão, Sandy & Junior, Fuvest phase 2, covid resurgence, 150 questions,
  A2–B2, answers p8).
- Visual check of all 8 cards: no overflow, overlap, truncation, tofu,
  footer intrusion, or line struck through text anywhere. P8 answers 1–150
  all present with a clean gap above the footer. Images with correct
  captions/credits on P1 (Washoe Theater), P3 (Budapest concert), P5
  (library), P7 (Thomas Nast 1881), P8 (Copacabana 1927–1933).
- Core layer: freeze diff (§2) proves the Portuguese core text is intact
  vs the rebuilt core; no core string was altered by the font fix.

## 4. The 2 strict-notes — adjudication (the only issues in this round)

Both were seen by this proofer on the rendered cards (zoomed crops in
scratch: `kinsoku-p3.png`, `kinsoku-p6.png`) and confirmed as mid-word
wraps in the Japanese explanation layer.

### Issue 1 — P3, photo caption: line starts with 長音符号 ー

- Location: P3 caption, visual line y=692.95: `ーが公演する。` — continuation
  of the previous line (y=667.3) ending `…ライオネル・リッチ`, i.e. the word
  リッチー is split as リッチ + ー across the line break.
- Source string (`.text.md` / `content34.py`): `2021年ブダペストでのコンサ
  ート：舞台の光とサングラスの歌手——今週、サンパウロではスレイヤー、ロベ
  ルト・カルロス、ライオネル・リッチーが公演する。`

### Issue 2 — P6, section-A instruction: line starts with small kana ょ

- Location: P6, visual line y=2087.22: `ょう。` — continuation of the
  previous line (y=2057.5) ending `…選びまし`, i.e. the word ましょう is
  split as まし + ょう across the line break.
- Source string (`content56.py`): `上の二つの表を見て、正しい答えを選びま
  しょう。`

### Ruling: both are real issues

- JIS X 4051 (per W3C JLReq, the Japanese layout requirements grounded in
  JIS X 4051): the default rule is that 長音記号 (cl-10, ー) and 小書きの
  仮名 (cl-11, including ょ) **must not be placed at line head**
  （行頭に配置してはならない）. Both cases violate that rule, and both are
  the aggravated form — a dependent character stranded at line head by a
  mid-word split, visible to any Japanese reader.
- The standard does note an implementation-defined exemption (a typesetting
  system may opt out of treating ー / small kana as line-start-prohibited,
  and many books do). That exemption does **not** settle this case: this
  programme has never defined such an exemption, its own sweep tool flags
  these as strict-notes precisely because the default rule prohibits them,
  and the programme's own precedent points the other way — the fr-ja
  round-2 proofreader treated a small-kana line-start (ゥ) as a real issue
  requiring a fix. Consistency within the programme requires the same
  treatment here; the P6 ょ case is directly analogous, and the P3 ー case
  is the same character class (a dependent sound mark at line head).
- "Pre-existing" and "outside the font-fix scope" are true but not a
  defence: the notes are byte-identical pre/post fix, yet this round was
  expressly tasked to adjudicate them fresh, and round 5's FINAL did not
  decide them (round 5's sweep used the narrower violation class that
  excludes these). A fresh adjudication on the evidence must rule on the
  typography, not on the fix's scope.
- Suggested fix (fix agent's call on exact wording): reword the two
  Japanese source strings so the wrap point moves — e.g. P3 caption, adjust
  the tail so リッチー does not straddle the break; P6 instruction, e.g.
  `上の二つの表を見て、正しい答えを選んでください。` (keeps the meaning,
  removes the ましょう split). Per SOP §8.4, the fix means re-render +
  a fresh full proofread round.

## 5. Inherited items (recorded, not issues in this round)

- P3 `[TO-FILL: vencedores do Prêmio Multishow 2026, 9 de dezembro]` —
  exactly 1× in the rendered SVGs; the Multishow winners were unknown at
  the Dec 7 close. Present in round-5 FINAL and accepted there; the fix
  agent's verify gate expects exactly 1×. Not re-litigated here.
- Q98 keydiff [98] (edition plural `internações` vs core singular
  `internação`) — deliberate and grammatically correct (§2).
- P8 short tails (Q134 `所` / Q136 `的語` / Q98 `＋目的語` / Q140 `の動詞`)
  — same as core, inherited.
- The 2 non-rendered Simplified code-text chars (§2) — comments/check
  strings only, 0 rendered occurrences.

## 6. What was NOT changed

Only `proofread-round6.md` (this file) was written in the edition dir, plus
scratch files under `hidden_files/w51/scratch-proof-pt-ja-r6-dec09/`. No
other edition file, no core-pt file, no index.json, no commit/push.
