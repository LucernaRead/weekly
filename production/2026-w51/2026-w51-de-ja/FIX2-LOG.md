# FIX2-LOG — W51 de-ja, Japanese layer SC → JP fonts (published-edition correction), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-de-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-correction-de-ja-dec09/`
Basis: build 4 + F2/D2/K1/K2/S1 fixes (FIX-LOG.md; round 1-independent proofread FINAL).
Core: core-de, **not touched** (all core-de `*.py` mtimes still 2026-12-07;
core SHAs re-verified at the end: print `cc4747e5…`, web `1a850756…`,
ABSTRACT `3becb811…`, identical to the KIT; freeze baseline 8/8
byte-identical, core SVGs unchanged by the run).
No insert, no commit, no push, no index.json change. A fresh full proofread
round follows; the correction publish is a separate agent's job.

## Defect (single, coordinator-verified before this fix)

The published Japanese-reader edition rendered its Japanese explanation
layer in Simplified Chinese fonts. Whole-edition CJK font sweep
(`cjk-font-sweep-report-dec09.md`, pixel-proved): 458 wrong-glyph
occurrences / 111 distinct characters (most frequent: 語 44, 補 42,
本 25). Pre-fix web PDF (`9235da27…`) pdffonts: 19 CJK subsets, all
CJKSC, 0 CJKJP; print PDF (`18c1a515…`): 19 CJKsc, 0 CJKjp. Root cause:
this edition's OWN `svglib.py` copy used `_sc_index` (TTC index 2, SC).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-de-ja.text.md` | 49,802 | `1315ec1dae695b7e1fd9809771f100d07e43552eae96e5450eadbffb44cc93a1` |
| `Die-Lucerna-VOL8-de-ja.pdf` (print, fat) | 9,343,023 | `18c1a515772ad627342e8221d4669b5d7be619aa239cc3ce88fe3b2afe6d83fa` |
| `Die-Lucerna-VOL8-de-ja.web.pdf` (web, slimmed, shipped) | 665,888 | `9235da27242311a433645d5b2cb57108aa1f456843e47aa76c7e92083dd13909` |
| `ABSTRACT.txt` | 374 | `5eadf284a41b0c3adc29d8d4bd846207dd479733c3f0088d38fa4c59a107c0b9` |

Pre-fix backups (text.md, ABSTRACT.txt, all 8 SVGs, pre-fix `svglib.py`,
pre-fix web PDF) in `scratch-correction-de-ja-dec09/backup/`.
Pre-fix pdffonts re-confirmed by this agent before editing: web 19 CJKSC /
0 CJKJP, print 19 CJKsc / 0 CJKjp.

## Fix — font SC → JP, edition copy only

- `svglib.py:11` `def _sc_index` → `def _jp_index`
- `svglib.py:15` `endswith("SC")` → `endswith("JP")`
- `svglib.py:25` `_IDX` built from `_jp_index`
- `svglib.py:52` comment SC → JP (serif family in use)
- `svglib.py:76–77` `_FAMILY`: `Noto Serif CJK JP` / `Noto Sans CJK JP`
- Line 49 (`"Newsreader, Noto Serif CJK SC" renders CJK as tofu`) left as
  is: a generic statement about that face, same as the en-ja FIX2
  precedent (its line 114 `SC/TC` left as is). Lines 113/134 (`Noto Sans
  CJK SC` / `SC/TC` in the fix2-quote comments) likewise left — factual
  comments about those faces, not references to the face in use.
- `_D5_READER` left as `"latin"` (de-ja's own value; latin/cjk share
  routing per the file's own comment — the brief's fix is the index
  function + family names only).
- Nothing under `/home/hatch/workspace/weekly-git/tools/` touched; no
  other edition, no core-de file opened for editing.
- Verified at import: `_IDX` is **0** for all four TTCs (Serif/Sans,
  Regular/Bold); TTC index 0 confirmed JP by face-name listing
  (JP, KR, SC, TC order).

## Re-render

- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 69 / B1 68 / B2 13; per page 10/18/18/18/18/18/12/38; MUSTER
  100 words) — identical flow numbers to build 4. Trial SVGs vs pre-fix
  SVGs: after normalising only the font-family names (SC→JP), the diff
  is **0 lines on all 8 pages** — geometry byte-identical; only the named
  font family changed (Noto CJK faces share metrics across variants).
  (The build-copy needed `assets/` copied in: `svglib.py` loads
  `assets/lucerna-moth.svg` at import.)
- Render lock `tools/render.lock.d/`: the directory existed, empty, no
  `owner.txt`, no render process running. Memory at claim 981 MB
  available (≥ 500 MB gate). Lock claimed 2026-12-10T14:11:03Z as
  `w51-fix-de-ja` (atomic create of `owner.txt` with `noclobber`) and
  released 14:13:02Z by removing only my `owner.txt` (the directory was
  left in place).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers, 0
  FLOW OVERFLOW / NOSPACE / TOO WIDE lines; all 8 SVGs byte-identical
  to the trial build.
- `render.py` rc=0, 8 cards + print PDF merged; `webpdf.py` rc=0, font
  report lists **only** `NotoSansCJKJP` / `NotoSerifCJKJP` (+ Newsreader,
  UnifrakturMaguntia) — 0 SC. Fat print PDF **9,343,411 B** (sha
  `eaab4642…`); fat web PDF **1,510,809 B** (sha `360394e4…`),
  47,723 text bytes (same 47,723 B as build 4).
- PDF completeness check: **both fat PDFs are 8 pages, 1462.5×2025 pts,
  text layers byte-identical plain + layout** (47,723 B each).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (both slimmed, see below). Fat intermediates kept only in
  scratch (`web-fat.pdf`; the 9,343,411 B fat print and the 2,290,018 B
  print passthrough intermediate were deleted after the slim was
  verified; their SHAs/sizes are recorded above and in SLIM-LOG.md).

## Gates re-run (all green, all identical to build 4 unless noted)

- `verify.py` (edition's own script): **rc=0** — TOTAL 150, numbering
  continuous, SVGs byte-identical after verify run, SOP §1.1 style audit
  True, old-style hexes [], P7 verbatim 2× each OK, all forbidden terms
  empty (incl. VOL.7/6/5, Nikolaus, TO-FILL, TODO, HINWEIS,
  ERKLÄRUNGEN AUF DEUTSCH, Antworten auf Seite 8), CJK on all 8 pages,
  fullwidth punctuation U+FF00–U+FFEF {}, P1 headline 20/56 chars,
  footer + pageline True on all 8 pages, masthead/subtitle/week header
  True, top band no same-baseline overlap (intervals 88..322,
  815..1135, 1508..1862), edition line width 862.1875 < 1774,
  P5 bars 706.8/489.6/582, P6 bars 288.2/864.6, MUSTER label
  `MUSTER　模範文 (100語)`, 100 words (whitespace + strict), P8 min SVG
  font 13.0 → 9.75pt (floor ≥9.75 True), P1–P7 min 11.625–12.75pt,
  chart + date checks all True, registry freeze page/level/key OK
  150/150, notes translated 80.
  - NOTE: `verify.py` reads its core registry from
    `scratch-fanout-de-ja-dec08/registry-core.json`, which the Dec-09
    cleanup had deleted. The file was restored from a fresh dump (core
    registry re-derived by running a scratch copy of core-de, never
    inside core-de itself; freeze 150/150, notes translated 80 —
    identical to the KIT). `verify.py` itself was not modified.
- `verify-fix2-deja.py` (new, in scratch; supplement adapted from
  en-ja's `verify-en-ja.py` — the en-ja scratch copy was cleaned, so
  this was written fresh for de-ja and its adaptations are documented
  in its header: de-ja's TO-FILL is KIT-level, not a literal tag —
  verify.py already requires the literal `TO-FILL` to be ABSENT from
  the SVGs, so the supplement checks literal == 0 instead of en-ja's
  == 6; JP font checks, P8 floor, fullwidth informational):
  **rc=0, 14 PASS** — `_IDX` all 0, all four TTC faces JP by name,
  Serif/Sans families JP, SVG refs Serif JP 92 / Sans JP 412 / SC 0,
  TO-FILL literal 0, fullwidth punctuation 0, P8 min font 9.75pt,
  CJK on all 8 pages, P8 max text y 2624.00 (footer rule 2596; that
  max is the footer line itself).
- `freeze.py baseline` (core-de rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff` (core vs edition): rc=0; TOTAL added CJK **2,289**
  (per-page 189/214/294/219/285/156/467/465), added Latin **199** —
  identical to build 4 (KIT §8: fragments of translated explanation
  strings).
- `freeze.py diff` (pre-fix backup SVGs vs post-fix SVGs): **+0/−0
  strings on all 8 pages**, added CJK 0, added Latin 0 — the font switch
  changed zero strings.
- `p8.py extract`: noted set **150/150** (same as build 4).
  `p8.py compare` vs core: **CLEAN**, missing=[] extra_count=0
  uncertain=[] keydiff=[] — identical to build 4.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); real audit **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **31 titles, 338 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal** (identical to build 4).
- `spill_sweep.py`: **32 boxes, 87 candidates, 1 SPILL, 86 OBSERVE**
  (identical to build 4 — the 1 SPILL is the inherited core cosmetic N2,
  P1 KURZ & GUT last line +10.40px below box, same coordinates as core).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; min fonts
  11.62/12.75/11.62/11.62/12.75/12.75/11.62/9.75 pt; badges 141 total,
  0 mismatches, Latin-only; paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**; min ink
  distance to edges ~54–66pt per page.
- `.text.md` re-export (`export_text_fanout_de_ja.py`, in scratch;
  adapted from the preserved de-fr exporter
  `preserved-cleanup-2026-12-08/scratch-fanout-de-fr-dec07/export_text_fanout_de_fr.py`
  — same stub-bslib4 recording approach, ED_DIR/SLUG/reader strings
  changed to de-ja, core cross-check changed to page/level/key only
  because de-ja notes are translated (80 differ), output written to
  scratch first and diffed before shipping): **byte-identical to the
  pre-fix file** (49,802 B, same SHA); 150 exercises; Answers appendix
  150 lines, numbering continuous 1–150; item 150 intact
  (`150. [B1] Schreiben — offene Aufgabe (自由に評価)`); registry
  keydiff vs core []. The adapted exporter was first validated pre-fix:
  run against the pre-fix build it reproduced the shipped text.md
  byte-identically, so the post-fix byte-identical re-export is a real
  check, not a tautology.
  (The de-family print path prints no ✓ for the writing exercise —
  the `150. ✓ {note}` branch belongs to the ko/nl `append_answers.py`
  exporter; this edition's exporter appends
  `n. [level] type — key (note)`, so the fullwidth-`（` trap does not
  apply here. No Answers backup was needed; the pre-fix text.md in
  `backup/` is the byte-identical reference.)
- `dump_reg.py` post-fix registry vs the pre-fix registry:
  **0 differing entries**; all 150 answer keys and all 150 notes
  identical — the font switch changed no text and no answer key.
- Three-way check: (a) registry keys vs core 150/150, keydiff=[];
  (b) `p8.py compare` keydiff=[]; (c) key-in-article covered by the
  registry freeze (150/150).
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  1,510,809 → **664,528 B (44.0%)**; 5 images re-encoded, 0 skipped;
  5/5 DCTDecode (pdfimages + pikepdf), 0 Flate; `pdftotext` slim vs
  fat byte-identical (plain + layout); print slim vs web slim
  byte-identical; render diff web-vs-slim worst **0.000261 ≤ 0.0005**
  (P1 0.000261, P2 0.000000, P3 0.000098, P4 0.000154, P5 0.000000,
  P6 0.000000, P7 0.000057, P8 0.000063); 8 pages. See `SLIM-LOG.md` (new).
- Print PDF slim (`jpeg_passthrough.py` + `font_dedup.py`, build-4
  precedent): 9,343,411 → 2,290,018 → **539,689 B**; text layer
  byte-identical at each step (plain + layout); print slim vs web slim
  byte-identical.

## JP font verification

- Print PDF `pdffonts` (fat): **19 CJKjp subsets, 0 CJKsc**. After
  font_dedup (slim, shipped): **4 merged CJKjp subsets**
  (NotoSansCJKjp Regular/Bold, NotoSerifCJKjp Regular/Bold), **0 SC**.
  (Before: 19 CJKsc, 0 JP.)
- Web PDF `pdffonts` (fat and slim, shipped): **19 CJKJP subsets,
  0 CJKSC**. (Before: 19 CJKSC, 0 JP.)
- All 8 shipped SVGs: 92 `font-family="Noto Serif CJK JP"` + 412
  `font-family="Noto Sans CJK JP"` elements, **0 SC** (Newsreader +
  UnifrakturMaguntia for the Latin/masthead runs).
- SC-vs-JP reference renders (same chars, PIL, 200pt serif/sans,
  white background): all nine spot-check chars differ clearly in both
  families — serif: 語 0.08387, 補 0.08349, 本 0.04148, 週 0.04617,
  今 0.06078, 直 0.16113, 骨 0.06433, 令 0.07679, 海 0.06514; sans:
  語 0.04677, 補 0.10119, 本 0.04099, 週 0.02842, 今 0.07636,
  直 0.11840, 骨 0.03582, 令 0.11740, 海 0.05258 (mean abs diff / 255).
- Whole-page render proof (stronger than single-glyph crops): the same
  SVG re-rendered with CairoSVG in JP vs SC gives measurably different
  pages — P7 0.000304, P1 0.000145 mean abs diff — while the shipped
  cards are **pixel-identical (0.000000)** to the JP re-render and differ
  from the SC re-render by exactly the JP-vs-SC amount. The cards ARE
  the JP render.
- Spot-check on the rendered cards (zoomed crops in
  `scratch-correction-de-ja-dec09/jp-spotcheck-2x.png`): 語 (P1 edition
  line, serif bold 27), 補 (P7 word-field, `補う`), 本 (P1 tagline,
  `日本語解説`) all show the JP shapes.
- 8-card visual check (`cards-contact.png`): P1–P8 all viewed. Clean:
  no overflow, overlap, truncation, orphaned 。, wrong image, tofu, or
  footer intrusion anywhere. P8 keys bottom confirmed with a clean gap
  above the footer rule.

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_deja.py`, ko-ja visual-line method: baseline-y
  clustering + column-start-zone grouping, 4 px tolerance; CLOSING set
  extended with 》/〉 per de-ja FIX-LOG K1/K2 corrected set):
  **total visual lines 1,430; raw flags 38; real violations 0;
  strict-notes 0.** The identical 38 flags + 0 strict-notes reproduce
  on the PRE-FIX backup SVGs (same 1,430 lines) — they are build-4
  geometry, not introduced by this font fix (geometry is byte-identical
  apart from font names).
  Adjudication of all 38, verified against the SVG runs and against
  zoomed crops of the rendered cards (`kinsoku-flags-board.png`):
  - 16 END-OPENING “ flags: ALL German closing quotes, not opening
    brackets — the sweep's OPENING set contains “ (U+201C, a Japanese
    opening quote), but in these German lines it is the CLOSING quote
    of a „… “ pair (P1 quiz items 1–5, P5 `„Audio Twin“`, P7 quoted
    sentences, P8 `„Eine kalte Woche.“`). Kinsoku governs Japanese
    text; a German closing quote opens nothing. Not violations.
  - 12 START-CLOSING ?/! flags (P2/P3/P4/P5 etvous col-3): ALL
    4-column-bucket splits cutting one visual line mid-run. The runs
    prove it, e.g. P2 y=995.36: `あなたは` (x=1461.5) + `? `
    (x=1547.5) + `電車でクリスマス休暇に出` (x=1563.5) on one baseline
    — the `?` sits mid-line, closing `あなたは? `, and the `!` at
    y=1086.95 ends `…で二文書いてみましょう!` on the same baseline.
    The bucket boundary at x=1462.5 split the line. Confirmed on the
    card crops: no line starts with ? or !. Not violations.
  - 1 START-CLOSING : (P7 y=1729.6): bucket split — the true line is
    `グリューワイン: 平均4.60ユーロ。`, the `:` sits mid-line after
    グリューワイン (runs `グリューワイン` x=1439.5, `: ` x=1572.5).
    Confirmed on the card crop. Not a violation.
  - 1 START-CLOSING 」 (P7 y=2327.16): bucket split — the true col-3
    line is `「weil」の従属文では動詞は文末に置く — 2番目ではない。`,
    the 」 closes `「weil」` mid-line (runs `「` x=1439.5, `weil`
    x=1458.5, `」の従属文…` x=1494.3). Confirmed on the card crop.
    Not a violation.
  - 1 START-CLOSING : (P8 y=1026.76): bucket split — the true line is
    the col-3 label `選択:`, the `:` ENDS the line (runs `選択`
    x=1439.5, `:` x=1480.5). Confirmed on the card crop. Not a
    violation.
  - 2 START-CLOSING 、 (P8 y=2257.98, y=2273.84): bucket splits in the
    keys flow — the true lines are `145. A (zünde、1人称) · 146. B
    (machst、2人称) · 147. A (warte、1人称)` and `· 148. A (trinke、
    1人称) · 149. A (schaue、1人称) · 150. offene Aufgabe`, the 、
    sits mid-line inside `(zünde、1人称)` / `(trinke、1人称)`.
    Confirmed on the card crop. Not violations.
  - (Note: this sweep counts 1,430 visual lines vs the build-4 sweep's
    1,529 — different grouping of the same geometry (start-zone vs
    column-span bucketing). The 38 flags reproduce identically on the
    pre-fix SVGs, and every flag was adjudicated against the raw runs,
    so the count difference does not hide a violation: no Japanese
    visual line starts with a Japanese closing character and no line
    ends with a Japanese opening bracket.)
- Simplified residue (`scan_simplified_deja.py`, OpenCC s2t-changing
  AND not-encodable-in-euc_jp set over the FULL CJK range — 2,276
  suspect chars, the JA-correct refinement from the nl-ja FIX7 scan):
  rendered text (8 SVGs + `.text.md` + ABSTRACT.txt) **0 chars,
  0 occurrences**. Build sources: 2 chars / 2 occurrences — `帯`
  U+5E26 in `svglib.py:96`'s comment (`不用思源宋体自带的拉丁字形排西文`)
  and `笼` U+7B3C in `svglib.py:434`'s comment (`"灯笼 a"` probe
  string), both code comments, never rendered (0 occurrences in all 8
  SVGs + text.md), pre-existing template text (same disclosure as
  nl-ja FIX7 / es-ja FIX2 / it-ja FIX2 / ru-ja FIX2). Not a defect.
  (An earlier corpus-derived suspect set returned 0/0 everywhere
  because it could only contain chars present in the rendered text —
  a Simplified-only char sitting only in the sources would have been
  missed. The full-range set closes that gap; the two source hits it
  found are the comments above.)

## New SHAs (FIX2)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-de-ja.text.md` | 49,802 | `1315ec1dae695b7e1fd9809771f100d07e43552eae96e5450eadbffb44cc93a1` (unchanged) |
| `Die-Lucerna-VOL8-de-ja.pdf` (print, slimmed, shipped) | 539,689 | `93008140b18bc6acb4f5232d9626bb21da137bc7f7b0cbc5b6c3cbe50783e2a5` |
| `Die-Lucerna-VOL8-de-ja.web.pdf` (web, flate-slimmed, shipped) | 664,528 | `9d20b1356033b331459baca172dc3c4be9d83629dc76c51c7ecfebcdb997deb7` |
| `ABSTRACT.txt` | 374 | `5eadf284a41b0c3adc29d8d4bd846207dd479733c3f0088d38fa4c59a107c0b9` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
1,510,809 B, sha256 `360394e4a409c7899b0266884a3cd6f92d8357a40cb2a3cb7b8b725c0d25d62a`,
kept only as `scratch-correction-de-ja-dec09/web-fat.pdf`.
Print PDF intermediates (not shipped): fat 9,343,411 B
(sha `eaab464269e62aa28ef042e8d83a312f57e5d69bbac26b9da87681af6335437d`),
passthrough 2,290,018 B (sha `9af81f5d934dc5136e46d992a6af9878e37836812abf157295fdb89724a1aec9`,
both deleted after verification).

## New SVG hashes (FIX2 — changed only in font-family names)

- p1-front `1c78e34f3152f144b5527d5cdbba27fcef5496a0241c4ecf993a001cfdde2c3d`
- p2-leben `f0aba61b5092a62bce678492379b93c526a47a81438390b007415376f9a480bb`
- p3-kultur `1f7d43db48b782af0cb89c797d47a71b7cca1a43e375bc282dea4d5bcc7caf12`
- p4-sport `cb5e57a0208047071944d7a0a9e0b506e83528b854d2dcea8edb3e9880209357`
- p5-jugend `f567962274f9c76502041fbd4b85a543b161884d5296fe13ac16b5e0162a15f4`
- p6-vertiefung `8a0f02dab03c16c9b16f1bc71f827ac25682dc246fbd8c2a94c5010305abe04b`
- p7-sprache `24bc7d701fc30f557dee53ecefb34796d49acbf0f7a751607b4992675413da18`
- p8-uebungen `6246c9b7a93139a5f67193c8ec9fa57b7b742b506c33bc741276d05acc3e4a9b`

## Left as-is (inherited from the core / build 4, NOT fixed — same as build 4)

6 TO-FILL nodes (carried verbatim, KIT §3); P8 noted-set CLEAN (no
extras); spill OBSERVE 86 + the 1 inherited core SPILL N2 (false
positives / core cosmetic); P8 min font 9.75 pt (at the floor, as in
build 4); Q150 key kept in German by design (registry freeze diff []);
the `svglib.py:49` / `:113` / `:134` SC mentions (factual comments
about those faces / pre-existing probe strings); the 2 Simplified
chars in `svglib.py` code comments (never rendered, see above).

## Core untouched

Only one source change, in the edition dir only: `svglib.py` (index
function + family names + comments). No core-de file was opened for
editing; core-de `*.py` mtimes are 2026-12-07, core SHAs re-verified
unchanged (print `cc4747e5…`, web `1a850756…`, ABSTRACT `3becb811…`),
and freeze baseline reproduced core SVGs 8/8 byte-identical.

## Unresolved items

**None.** Kinsoku re-sweep: 0 real violations (38 raw flags, all
adjudicated as bucket-grouping artifacts or German closing quotes —
see above). Simplified residue: 0 in rendered text. Nothing is left
open for the coordinator beyond the already-planned fresh proofread
round and correction publish.
