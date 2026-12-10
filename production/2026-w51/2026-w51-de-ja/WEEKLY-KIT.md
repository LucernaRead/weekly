# WEEKLY-KIT — 2026-W51 · de-ja (German target, Japanese reader)

- Edition: `2026-w51-de-ja` (fan-out of core-de)
- Week: Mon 2026-12-14 – Sun 2026-12-20 · VOL.8 · Press time: Mon 2026-12-07
- Lead story: **Vier Kerzen, ein Finale** (frozen from core)
- Core build: `2026-w51-de` — FINAL, proofread round 5, 0 issues
  (verdict `proofread-round5.md:129`). Core SHAs re-verified before and
  after this build — unchanged:
  - Print `Die-Lucerna-VOL8-de.pdf`: 7,428,649 B,
    SHA-256 `cc4747e5988dfa8b6ecc26e4349ecdf1dba219245d0360e4e3276b90b2839b5d`
  - Web `Die-Lucerna-VOL8-de-web.pdf`: 1,193,560 B,
    SHA-256 `1a85075675f315d10bbee968f27be59456519e09f94b08020b844c8856b88bd0`
  - ABSTRACT.txt (German, core): 269 B,
    SHA-256 `3becb811480a21d25c63363243f0f7c7afdd5735b3fdd75f4a124548549a7306`
  - text.md: none at core stage (core has no `.text.md`).

## §1 Spec

- 8 pages, 1462.5 × 2025 pts, 150 exercises (A2 69 / B1 68 / B2 13),
  MUSTER 100 words. Style §1.1 (paper #fbfaf6, Newsreader/Noto Serif).
- Explanation layer in Japanese; German articles, exercise stems, options,
  matching words, keys, type labels, MUSTER text, captions, heads, box
  titles/items, chart labels, table rows, P7 lessons, clinic sentences,
  `label`/`invite`/reader letter, teaser, P8 writing prompt and
  `— SEITE n —` separators byte-identical to core. P8 key NOTES are
  translated into Japanese (W50 de-ja precedent; 80 of 150 notes differ
  from core — see §5).
- Furniture (Japanese): footer
  `Die Lucerna　ドイツ語週刊 VOL.8　ドイツ語テキスト　日本語解説`;
  page line `{n} / {total} ページ`; gloss prefix `注 — `; top strip
  `WÖCHENTLICH AUF DEUTSCH　毎週`; subtitle
  `ドイツ語週刊　VOL.8　待降節第4主日とハンドボール決勝`; tagline
  `ドイツ語テキスト・日本語解説 — 日本語話者向けエディション`.
- Fullwidth punctuation U+FF00–U+FFEF is 0 in text.md + all 8 SVGs
  (U+FF1A specifically 0); U+3000 only as legitimate furniture separators
  (core-frozen bylines + 3 added: top strip, P8 band, footer — see §8).

## §2 Contents (frozen from core)

- P1 Front: Vierter Advent (20 Dec), Handball-EM final, Bundesrat 18 Dec,
  Weihnachtsferien ab 21 Dec, Baumpreise, Spotify Wrapped teaser.
- P2 Leben: Weihnachtsbäume (16 Mio.), Weihnachtsmärkte, Glühwein 4,60 €,
  Advent 26 Tage, RECHNEN (Tannenbaum-Preise).
- P3 Kultur: Weihnachtsmärkte, Adventskranz, Glühwein, Wintersonnenwende,
  Pfand, Avengers: Doomsday 16 Dec.
- P4 Sport: Bundesliga MD12, DFB-Pokal R16 (all eight), Handball-EM der
  Frauen, Champions League MD6, Biathlon Hochfilzen.
- P5 Jugend: Bitcoin-Absturz (−31 %), Spotify Wrapped 2026, Dschungelcamp
  S20 (18 Folgen), Darts-WM (9 Deutsche, Schindler seed 12).
- P6 Vertiefung: Pflegereform (131→393 €), Sachsen-Anhalt (AfD 39/83),
  Rente mit 63 (Übergang bis 2047).
- P7 Sprache: Wortfeld Advent (A2), Komposita (B1), Passiv (B2),
  Werkzeugkasten, Leserbriefe (editor example + disclosure), Sätze der
  Woche (8), Fehlerklinik (4).
- P8 Übungen & Antworten: Schlusstest A–H (113–150), MUSTER 100 words,
  ANTWORTEN 1–150.

## §3 TO-FILL (carried verbatim from core §8/§9)

1. Handball-EM final result (Sun 20 Dec).
2. Bundesliga MD14 results.
3. Darts-WM first-round results.
4. Bundesrat Pflege decision result (Fri 18 Dec).
5. Sachsen-Anhalt vote result (Tue 8 Dec).
6. Real reader letters / best P8 writing.

## §4 W50 promises — all 10 covered

(`w50-promises.md` §1, German (de) — 10 promises; verified against this
edition 2026-12-09.)

1. Fourth Advent Sun 20 Dec — P1 lead. ✓
2. Handball-EM final Sun 20 Dec — P1 + P4 (scheduled; result is TO-FILL → VOL.9). ✓
3. Bundesliga MD12 results — P4, filled. ✓
4. DFB-Pokal R16 results — P4, all eight. ✓
5. Bundesrat decision on the Haushaltsbegleitgesetz 2027 (plenary Fri 18 Dec) —
   P1 teaser line + P6 Bundesrat vote 18 Dec (result is TO-FILL → VOL.9). ✓
6. Handball-EM main round + knockouts — P4. ✓
7. Spotify Wrapped date/result (conditional, confirmed) — P5. ✓
8. Darts-WM first round running — P5. ✓
9. Christmas holidays begin Mon 21 Dec — P1. ✓
10. Real reader letters / best P8 writing — P7 example + disclosure; none
    arrived by press time; carried to VOL.9. ✓

## §5 Translation scope

- Map: `gen_map.py` + `apply_map.py` (map-base 99 rules, note-map 71
  notes, combined map 172 rules, 234 replacements + 2 post-map kinsoku
  fixes + 1 proofread note fix, all applied with exact pre-count
  assertions, zero mismatches) — Japanese forms follow W50 de-ja
  wherever they exist (verified by grepping W50 de-ja sources).
- Type labels stay German (W50 de-ja precedent): Lückentext,
  Multiple Choice, Wortpaare, Richtig oder falsch, Satzbau, Umschreiben,
  Dialog, Schreiben. (De-it translated them into Italian; do NOT copy that.)
- P8 key notes translated into Japanese (W50 de-ja precedent): 80 of 150
  notes differ from core; the `p8.py compare` gate still passes because
  it compares only the printed KEY. Note rule (established from the W50
  core→de-ja diff, 87 differing / 63 identical): translate German
  explanatory words; keep bare data (dates, scores, arithmetic, decimal
  amounts, bare fixtures, compound splits, verb forms, notes identical
  to the key). Counts with German unit words ARE translated
  (`7 Tage`→`7日間`, `24 Punkte`→`24点`, `42 Stimmen`→`42票`).
  Examples: `zündet … an 3. Person`→`zündet … an、3人称`;
  `Subjekt-Verb-Objekt`→`主語-動詞-目的語`; `Passiv`→`受動態`;
  `sollen + Infinitiv`→`sollen + 不定詞`; `frei bewerten`→`自由に評価`.
- Instructions: Ergänzen→`補う`, Rechnen→`計算する`,
  Entscheiden→`判断する`, Ordnen→`並べ替える`, Ordnen Sie zu→`組み合わせる`,
  Umschreiben→`書き換える`.
- etvous: `あなたは? … ドイツ語で二文書いてみましょう!` (W50 form);
  `3ページ参照` / `3ページと7ページ参照。`; `答えは8ページ`;
  `今週のデータ`; P8 band
  `ÜBUNGEN & ANTWORTEN　練習と答え` /
  `SCHLUSSTEST　最終テスト　Alle Antworten unten auf dieser Seite　答えはこのページの下部`;
  MUSTER `MUSTER　模範文 (100語)`; ANTWORTEN
  `ANTWORTEN　全ての答えと解説 (1–8ページ)`; P7 intro = W50 de-ja
  sentence verbatim; defer
  `締め切りまでに読者からの本物の手紙や文章は届きませんでした——VOL.9に掲載します。`;
  `Auswahl:`→`選択:`.
- Gloss style: `term: gloss` with ASCII colon + space (W50 de-ja style).
  Furniture keeps the German term and translates the gloss (e.g.
  `der Adventskranz: 4本のろうそくのリース`). P6 numbers-box and debate-box
  descriptions are frozen chart labels (kept German, de-it precedent).
- Fullwidth: ASCII `:` in `選択:` and in translated notes (NOT W50's
  fullwidth `：`); ASCII parens in MUSTER/ANTWORTEN (NOT W50's fullwidth
  `（）`); `！`→`!`, `？`→`?`, `～`→`〜` (U+301C). `第` is legitimate
  Japanese (ordinal). U+3001 `、` / U+3002 `。` allowed.
- Post-map grep for leftover German explanation strings (HINWEIS,
  Und Sie?, Wählen Sie, Lesen Sie, Ergänzen Sie, Die Daten der Woche,
  Mehr dazu, Entscheiden Sie, Ordnen Sie, ERKLÄRUNGEN AUF DEUTSCH,
  Auswahl:, MUSTERTEXT, ALLE ANTWORTEN, Antworten auf Seite 8) across
  content*.py + bslib4.py: zero hits. Darts: no `Marquês` anywhere
  (Schindler, Vandenbogaerde, Pietreczko vs Klose, Littler verified
  against the PDC 2027 World Championship field/draw).

## §6 Build / repro commands

All in the scratch dir
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-ja-dec08/`
(`build/` = scratch build copy; `run.py`/`verify.py` run ONLY there, never
in the edition dir). Tools venv:
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Map: `python gen_map.py` + `python apply_map.py` (core → edition
   sources; two-phase verify-then-write).
2. Build: `cd build && python run.py` → `run4.log` (after the F2 fix,
   the two kinsoku fixes and the S1 note fix).
3. Registry: `python dump_reg.py` (in `build/`) /
   `python dump_core_reg.py` (core registry dumped from `core-build/`,
   never by running inside core-de).
4. Verify: `python verify.py` → `verify4.log`.
5. Freeze: `python tools/freeze.py baseline …` / `diff …` (see logs;
   diff3 is the final build).
6. P8: `python tools/p8.py extract …` / `compare --total 150`.
7. Occlusion: `python tools/occlusion_audit.py …` (real run, selftest OK).
8. Boxtitle / spill: `python tools/boxtitle_check.py …` /
   `python tools/spill_sweep.py …`.
9. Kinsoku: `python kinsoku_sweep.py` (own sweep, corrected set;
   simulation `kinsoku_sim.py` uses the renderer's own `wrap()`).
10. Render (lock `tools/render.lock.d/`, owner.txt protocol; claim via
    atomic `mkdir`, or O_EXCL `owner.txt` create into a pre-existing
    empty dir — never remove the directory; release by deleting ONLY
    `owner.txt`): `sh render_driver.sh` (foreground 5s poll; held
    2026-12-09 03:11:26Z–03:12:31Z and 03:23:30Z–03:24:22Z).
11. Web slim: `python tools/flate_to_jpeg.py --quality 80` → `slim2.log`.
12. Text export: `python export_text_fanout_de_ja.py` → `export-text2.log`.
13. Own checks: `python own_checks.py` (span-overlap, P8 baseline,
    eaten-space, 150-key token-aware) → `own_checks2.log` (post-fix).

## §7 Measurements

- Edition SHAs (final, computed after ABSTRACT.txt overwrite):
  - Print `Die-Lucerna-VOL8-de-ja.pdf`: 9,343,023 B,
    SHA-256 `18c1a515772ad627342e8221d4669b5d7be619aa239cc3ce88fe3b2afe6d83fa`
  - Web `Die-Lucerna-VOL8-de-ja.web.pdf` (slimmed): 665,888 B,
    SHA-256 `9235da27242311a433645d5b2cb57108aa1f456843e47aa76c7e92083dd13909`
  - text.md `2026-w51-de-ja.text.md`: 49,802 B,
    SHA-256 `1315ec1dae695b7e1fd9809771f100d07e43552eae96e5450eadbffb44cc93a1`
  - ABSTRACT.txt (Japanese): 374 B,
    SHA-256 `5eadf284a41b0c3adc29d8d4bd846207dd479733c3f0088d38fa4c59a107c0b9`
- Edition SHAs (FIX2, 2026-12-10 — font correction SC → JP, see FIX2-LOG.md;
  text.md and ABSTRACT.txt unchanged, byte-identical):
  - Print `Die-Lucerna-VOL8-de-ja.pdf` (slimmed): 539,689 B,
    SHA-256 `93008140b18bc6acb4f5232d9626bb21da137bc7f7b0cbc5b6c3cbe50783e2a5`
    (fat 9,343,411 B, SHA-256
    `eaab464269e62aa28ef042e8d83a312f57e5d69bbac26b9da87681af6335437d`;
    passthrough 2,290,018 B, SHA-256
    `9af81f5d934dc5136e46d992a6af9878e37836812abf157295fdb89724a1aec9`)
  - Web `Die-Lucerna-VOL8-de-ja.web.pdf` (flate-slimmed): 664,528 B,
    SHA-256 `9d20b1356033b331459baca172dc3c4be9d83629dc76c51c7ecfebcdb997deb7`
    (fat 1,510,809 B, SHA-256
    `360394e4a409c7899b0266884a3cd6f92d8357a40cb2a3cb7b8b725c0d25d62a`)
  - text.md `2026-w51-de-ja.text.md`: 49,802 B,
    SHA-256 `1315ec1dae695b7e1fd9809771f100d07e43552eae96e5450eadbffb44cc93a1`
    (unchanged)
  - ABSTRACT.txt (Japanese): 374 B,
    SHA-256 `5eadf284a41b0c3adc29d8d4bd846207dd479733c3f0088d38fa4c59a107c0b9`
    (unchanged)
- SVG hashes (first 8 hex, edition `svg/`):
  P1 `d1460b0e`, P2 `2c57c73f`, P3 `68e42733`, P4 `702bab22`,
  P5 `cdd4a241`, P6 `5d97572d`, P7 `c4ce9d39`, P8 `6b8fb138`.
- SVG hashes (FIX2, full — changed only in font-family names):
  P1 `1c78e34f3152f144b5527d5cdbba27fcef5496a0241c4ecf993a001cfdde2c3d`,
  P2 `f0aba61b5092a62bce678492379b93c526a47a81438390b007415376f9a480bb`,
  P3 `1f7d43db48b782af0cb89c797d47a71b7cca1a43e375bc282dea4d5bcc7caf12`,
  P4 `cb5e57a0208047071944d7a0a9e0b506e83528b854d2dcea8edb3e9880209357`,
  P5 `f567962274f9c76502041fbd4b85a543b161884d5296fe13ac16b5e0162a15f4`,
  P6 `8a0f02dab03c16c9b16f1bc71f827ac25682dc246fbd8c2a94c5010305abe04b`,
  P7 `24bc7d701fc30f557dee53ecefb34796d49acbf0f7a751607b4992675413da18`,
  P8 `6246c9b7a93139a5f67193c8ec9fa57b7b742b506c33bc741276d05acc3e4a9b`.
- Cards (bytes): p1 1,334,885; p2 860,463; p3 1,041,874; p4 1,262,550;
  p5 895,458; p6 863,748; p7 981,388; p8 1,328,152.
- Cards (bytes, FIX2): p1 1,334,479; p2 859,882; p3 1,041,010;
  p4 1,262,164; p5 894,925; p6 863,221; p7 980,633; p8 1,327,627.
- Flow ends (run4.log): TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE.
  P1-headline 1836, P1-advent 2261, P1-quiz 2486, P2-feature 1358,
  P2-ex 2270, P3-main 1285, P3 image ends 1628.305, P3-ex 1954,
  P4-main 1062, P4 col3 1157.55, P4-ex 2283, P5-main 1003, P5-ex 2220,
  P6-main 936, P6-ex 2315, P7-A2 1181 / B1 1217 / B2 1381,
  P7 col3 1454.5, P8-battery 1274, P8 image 1497.89, P8-keys 2312
  (core 2327 — shorter from Japanese notes).
- P8 true last keys baseline: 2551.96 SVG units (1913.97pt in PDF;
  same as de-it); footer rule at 2596, footer text 2624. (The raw max
  span origin 1968.00pt / SVG 2624.00 is the footer line itself and must
  NOT be reported as the last baseline.)
- Registry: 150 entries; page/level/key identical to core 150/150,
  keydiff `[]`; notes translated 80. By page {1:10, 2:18, 3:18, 4:18,
  5:18, 6:18, 7:12, 8:38}; levels A2 69 / B1 68 / B2 13; types
  Lückentext 55, Multiple Choice 52, Wortpaare 12, Richtig oder falsch 8,
  Satzbau 13, Umschreiben 4, Dialog 5, Schreiben 1.

## §8 Gate results (all green; logs in the scratch dir)

- `run.py` (run4.log): TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE.
- `verify.py` (verify4.log): rc=0 — TOTAL 150, numbering continuous,
  SVGs byte-identical after verify run, SOP §1.1 style audit True,
  old-style hexes [], P7 verbatim 2× each OK, all forbidden terms empty
  (incl. VOL.7/6/5, Nikolaus, TO-FILL, TODO, HINWEIS,
  ERKLÄRUNGEN AUF DEUTSCH, Antworten auf Seite 8), CJK on all 8 pages,
  footer True + pageline True on all 8 pages, masthead/subtitle/week
  header True, top band no same-baseline overlap (intervals 88..322,
  815..1135, 1508..1862), edition line width 862.1875 < 1774,
  P5 bars 706.8/489.6/582, P6 bars 288.2/864.6, MUSTER label
  `MUSTER　模範文 (100語)`, 100 words (whitespace + strict), P8 min SVG
  font 13.0 → 9.75pt (floor ≥9.75 True), P1–P7 min 11.625–12.75pt,
  chart checks (2×25=50, 2×33=66, 2×17=34, 2×22=44, 393−131=262,
  131×3=393, 58.9→40.8=−30.7%) and date checks all True, registry
  freeze page/level/key OK 150/150, notes translated 80.
- Freeze baseline (freeze-baseline.log): 8/8 SVGs byte-identical; core
  integrity confirmed.
- Freeze diff (freeze-diff3.log/json + freeze-diff-adjudication.txt):
  rc=0; added CJK 2289 total, added Latin strings 199. Adjudicated
  string-by-string (899 lines + post-fix addenda): every added string is
  Japanese explanation/furniture or a wrap fragment thereof; every
  removed string is German furniture/explanation, a translated note, or
  a wrap fragment thereof. No article text, key, or kept note removed.
  P8 churn (+329/−89) is the expected reflow of the single wrapped keys
  paragraph from note-length changes. Post-fix re-diffs (diff2: the two
  kinsoku rewordings; diff3: the `42票` note fix) touch only pages 2/5
  and 8 respectively, each decomposed to exactly the intended strings.
- `p8.py` extract (p8-extract3.log/json): 150/150 noted; compare
  (p8-compare3.log/json): CLEAN, missing=[] extra_count=0 uncertain=[]
  keydiff=[].
- Occlusion (occlusion3.log/json): real run 0 flags (selftest OK: all 6
  planted classes fired, clean controls silent); 0 new vs core.
- Boxtitle (boxtitle3.log): 0 DEFECT, 31 titles, 338 body lines,
  0 OBSERVE, 0 marginal.
- Spill (spill3.log): 1 SPILL, 86 OBSERVE — the 1 SPILL is the inherited
  core cosmetic N2 (P1 KURZ & GUT last line +10.40px below box, identical
  coordinates in core-de; core's own scan: 1 SPILL / 74 OBSERVE). NOT
  repaired (core layout).
- Kinsoku sweep (kinsoku3.log, own sweep, corrected set): 1529 visual
  lines, 0 violations. (First sweep found 2 real violations, K1/K2 —
  fixed in-map, see FIX-LOG.md.)
- pdftotext print vs web (slimmed): byte-identical, 47,723 bytes
  default, 103,600 bytes layout — verified BEFORE slimming and again
  AFTER slimming. 8 pages, 1462.5 × 2025 pts, both PDFs.
- style_check (style_check2.log): rc=0 — P8 min font 9.75pt
  (P1–P7 min 11.62–12.75pt), paper #fbfaf6 present, CJK chars in visible
  text: 338, badges 141 total (A2 66 / B1 62 / B2 13), badge mismatches
  none, badge non-ASCII none.
- pdf_edge_scan (edge_scan2.log): 8 pages, 0 TOUCH, 0 NEAR; min ink
  distance to edges ~54–66pt per page. (First run was BLOCKED by the
  core leftover print PDF — deleted; see FIX-LOG.md R1.)
- Own checks (own_checks.py, own_checks2.log):
  whole-document PDF span-overlap scan (same baseline ±1.0pt, overlap
  >0.5pt): 62 overlapping pairs on print AND web (slimmed) PDFs —
  adjudicated in FIX-LOG.md (all sub-2.5pt PyMuPDF span-bbox overshoots
  at Latin↔CJK run boundaries, visually verified clean; same class as
  the core's own 2 pairs; occlusion 0 flags).
  Generalized D2 eaten-space scan (5,350 intended spaces): EATEN=0 on
  print and web, align ratio 1.0000. Full 150-key token-aware check:
  150/150. P8 true last keys baseline 2551.96 SVG / 1913.97pt.
- Web slim (slim2.log): 5 images swapped, 0 skipped;
  1,512,169 → 665,888 B (44.0%). DCTDecode filters counted: 5.
  Text layers re-verified identical after slimming (see §7).

## §8b Gate results — FIX2 re-run (2026-12-10, font correction only; all
identical to build 4 unless noted; logs in
`scratch-correction-de-ja-dec09/`)

- `run.py` (run-real.log): TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE;
  flow ends identical to build 4.
- `verify.py` (verify.log): rc=0 — all values identical to §8
  (TOTAL 150, freeze 150/150, notes translated 80).
- `verify-fix2-deja.py` (supplement, JP font checks): rc=0, 14 PASS —
  `_IDX` all 0, four TTC faces JP, SVG refs Serif JP 92 / Sans JP 412 /
  SC 0, TO-FILL literal 0, fullwidth 0, P8 min 9.75pt, CJK 8 pages.
- Freeze baseline: 8/8 byte-identical; core integrity confirmed.
- Freeze diff core vs edition: added CJK 2289, added Latin 199
  (identical to build 4). Freeze diff pre-fix vs post-fix: +0/−0 on all
  8 pages — zero strings changed.
- `p8.py` extract: 150/150 noted; compare: CLEAN, missing=[]
  extra_count=0 keydiff=[].
- Occlusion: real run 0 flags (selftest OK); 0 new vs core.
- Boxtitle: 0 DEFECT, 31 titles, 338 body lines, 0 OBSERVE, 0 marginal.
- Spill: 1 SPILL (inherited core N2, +10.40px), 86 OBSERVE.
- Kinsoku sweep (`kinsoku_deja.py`, 1430 visual lines): 38 raw flags,
  **0 real violations** (all bucket-grouping artifacts or German closing
  quotes; identical flags reproduce on pre-fix SVGs).
- Simplified residue (`scan_simplified_deja.py`, full-range 2,276-char
  suspect set): rendered text 0 chars / 0 occurrences; build sources
  2 chars in `svglib.py` code comments only (never rendered).
- pdftotext print vs web (slimmed): byte-identical, 47,723 bytes
  default; 8 pages, 1462.5 × 2025 pts, both PDFs.
- style_check: rc=0 — P8 min font 9.75pt (P1–P7 min 11.62–12.75pt),
  paper #fbfaf6 present, CJK chars in visible text: 338, badges 141
  total, badge mismatches none.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- Registry post-fix vs pre-fix: 0 differing entries; all 150 answer
  keys and all 150 notes identical.
- JP font verification: print fat 19 CJKjp / 0 CJKsc, print slim 4 merged
  CJKjp / 0 SC; web fat + slim 19 CJKJP / 0 CJKSC; shipped cards
  pixel-identical (0.000000) to the JP re-render, differ from the SC
  re-render by the JP-vs-SC amount (P1 0.000145, P7 0.000304).
- Web slim (FIX2): 1,510,809 → 664,528 B (44.0%), 5/5 DCTDecode,
  0 Flate, render diff worst 0.000261 ≤ 0.0005.
- Print slim (FIX2): 9,343,411 → 2,290,018 → 539,689 B; text layer
  byte-identical at each step.
- `.text.md` re-export: byte-identical to pre-fix (49,802 B, same SHA);
  item 150 intact; Answers 150 lines, numbering continuous.

## §9 Fixes applied (see FIX-LOG.md for detail)

- F2 (blocking): P2 RECHNEN rule cut through `Jahr.` — fixed with
  `dy = max(sy3 + sh + 26, 1545)` in `content12.py`; rebuilt, all gates
  re-run, verified visually at 2×.
- F1: not applicable (Japanese P4 gloss fits in 6 lines).
- D2: trailing-space run advance ported verbatim from core-ko `svglib.py`
  into this edition's `svglib.py` (only `svglib.py` diff vs core-de);
  re-verified via eaten-space scan 0 EATEN.
- K1 + K2: kinsoku ー-start lines in the P2 gloss and P5 etvous — fixed
  in-map after simulation with the renderer's own `wrap()`; sweep now 0.
- S1: P8 key note #4 `42 Stimmen` → `42票` (self-proofread find).
- R1: core leftovers (core PDFs, core proofread reports, `gates/`,
  `__pycache__/`) removed from the edition dir before the final gates.
  (`__pycache__/` regenerates when tools run in the edition dir; removed
  again at the very end.)
- Q150: verified per edition — printed P8 key and text.md Answers line
  150 agree; the de-family print path prints no ✓ for the writing
  exercise (correct form).
- FIX2 (2026-12-10): Japanese reader layer SC → JP fonts (see FIX2-LOG.md
  for full detail). Only the edition's own `svglib.py` changed
  (`_sc_index` → `_jp_index`, TTC 0, JP families); whole edition
  re-rendered (8 pages, TOTAL 150, geometry byte-identical apart from
  font names); all gates re-run green; web re-slimmed (664,528 B, 5/5
  DCTDecode); print slimmed (539,689 B, 4 merged CJKjp); text.md and
  ABSTRACT.txt byte-identical; kinsoku re-sweep 0 real violations;
  Simplified residue 0 in rendered text. No commit/push — correction
  publish is a separate agent's job.

## §10 Proofread record

- Self-proofread: `proofread-round1-self.md` — full text.md read
  (lines 1–1501) + all 8 cards viewed + 2× crops; verdict CLEAN, 0 new
  issues; 3 fixes made during the round (K1, K2, S1); inherited
  cosmetics N1 (P3 word-bank split), N2 (P1 KURZ & GUT +10.4px spill),
  N3 (P2 section headers at column bottoms).
- Self-proofread is NOT FINAL. An independent round follows.

## §11 Files

Edition dir `production/2026-w51/2026-w51-de-ja/`:
`Die-Lucerna-VOL8-de-ja.pdf`, `Die-Lucerna-VOL8-de-ja.web.pdf` (slimmed),
`2026-w51-de-ja.text.md`, `ABSTRACT.txt`, `FIX-LOG.md`, `FIX2-LOG.md`,
`SLIM-LOG.md`, `WEEKLY-KIT.md`,
`proofread-round1-self.md`, `assets/`, `bslib4.py`, `cards/` (8 PNGs),
`content12.py`, `content34.py`, `content56.py`, `content7.py`,
`content8.py`, `render.py`, `render_serial.py`, `run.py`, `svg/` (8 SVGs),
`svglib.py` (with D2 port), `verify.py` (Japanese-adapted).
No core leftovers: no `Die-Lucerna-VOL8-de*.pdf`, no
`proofread-round*.md` from core, no `gates/`, no `__pycache__/`.
Scratch (scripts, maps, logs, crops):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-de-ja-dec08/`.
