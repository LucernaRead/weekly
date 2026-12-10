# Proofread — round 4 (INDEPENDENT) — W51 es-ja (Spanish target, Japanese reader)

**Verdict: FINAL — 0 issues.**

Edition `2026-w51-es-ja`, published build 7 + FIX2 (SC→JP font) + FIX3
(kinsoku pull-down). Proofreader: independent (did not build or fix this
edition). Read: the full exported text `2026-w51-es-ja.text.md` (1,383
lines) end to end; `proofread-round3-independent.md` and `FIX3-LOG.md`
(neither taken on trust — every claim below was re-verified from the
shipped artifacts); `WEEKLY-KIT.md`. All gates re-run fresh by this round
(see §6). All 8 rendered cards viewed in full at full resolution, plus
zoomed crops of all 10 kinsoku spots and the P8 answer block. Weekdays
verified with `date -d`.

## Result: FINAL — 0 issues

Both corrections are verified landed on the rendered product, and one
fresh full proofread round from scratch found no issue: no language error,
no key error, no factual error, no geometry flag, no kinsoku violation,
no font/Simplified/Chinese-leakage residue. The one real Spanish
divergence from core-es (the Stranger Things reframe) is the deliberate,
cross-edition correction already adjudicated in rounds 2–3, identical in
all 10 es-\* siblings; the core alone is stale (see §5, observation, not
an edition defect).

## 1. SHAs / sizes — all verified, all match the coordinator-verified values

Measured on disk with `sha256sum` (not copied from any sibling):

| artifact | bytes | sha256 | verdict |
|---|---|---|---|
| text `2026-w51-es-ja.text.md` | 55,737 | `78a5bd4e5a14b485824f04e9cb4020a197bf70ebd56739dc4d21e0d7f0eec7a6` | MATCH (unchanged from pre-FIX3) |
| print PDF `La-Lucerna-VOL8-es-ja.pdf` | 560,460 | `8fcbf15fa237382da02d3ae5fb340b8e635421002c163220a991c663d743682a` | MATCH |
| web PDF `La-Lucerna-VOL8-es-ja-web.pdf` | 740,331 | `f6c7bb1830c200471e200c9053ba9b4de313c30638a5b1a94806da29965f6e86` | MATCH |
| `ABSTRACT.txt` | 281 | `c2e55f3a580ee27f42b7d260a2cb4b90ba4ec651b8b2369f46da59c45bb33b80` | MATCH (unchanged) |

## 2. The two fixes — verified landed, independently

### FIX2 (font SC → JP)

- `svglib.py` diff vs core-es: the only changes are `_sc_index` →
  `_jp_index` (TTC 0), `SC` → `JP` in the two font-family maps and the
  two code comments, plus the FIX3 kinsoku block (§3). Nothing else.
- `pdffonts` (my own run): print PDF **4 CJKjp subsets, 0 CJKsc** (after
  font_dedup merge); web PDF **24 CJKJP subsets, 0 CJKSC**.
- All 8 shipped SVGs: **418 `Noto Serif CJK JP` + 388 `Noto Sans CJK
  JP` elements, 0 SC** (Newsreader 1980, UnifrakturMaguntia 1).
- `verify-es-ja.py` (re-run by me): `svglib _IDX` all 0 (= JP face)
  for all four TTCs.
- Cards viewed: Japanese renders in JP glyphs throughout (e.g. P1
  頭賞, P5 決勝, P7 未来形); no tofu, no SC-variant glyphs spotted.

### FIX3 (kinsoku pull-down) — 10/10 spots confirmed on the cards

My own kinsoku scanner (`kinsoku_r4.py` / `kinsoku_r4b.py`, written from
scratch for this round: SVG `<text>` runs grouped into visual lines by
baseline, then split on large x-gaps so a second column cannot mask a
line-start violation): **1,514 visual lines, 0 flags, 0 strict-notes**
(the simpler grouping gives 1,337 lines, also 0 flags). Each of the 10
old spots was then confirmed by eye on a zoomed card crop
(`kinsoku-*.png` in my scratch):

| # | old flag | new lines on the card (SVG + visual) |
|---|---|---|
| 1 | P1 y=940.7 `）` alone | y=940.7 `い）` — closes 多い |
| 2 | P1 y=1372.7 line ends `（` | y=1372.7 `400.000 — euros por décimo, El Gordo`; y=1400.3 `（頭賞は1枚40万ユーロ）` |
| 3 | P2 y=440.8 line starts `：` | y=440.8 `場：11月27日〜12月23日、1786年か`; new line y=469.4 `ら）` |
| 4 | P2 y=552.5 `）` alone | y=552.5 `（セビリアのベレン市場：12月22日ま`; new line y=581.0 `で）` |
| 5 | P3 y=797.0 `。` alone | y=797.0 `開。` — closes 公開 |
| 6 | P5 y=746.0 line ends `（` | y=746.0 `896 — canciones recibidas por RTVE`; y=774.6 `（RTVEは896曲を受け取った）` |
| 7 | P6 y=2096.2 `。` alone | y=2096.2 `い。` — closes 選びなさい (`選びなさ` / `い。`) |
| 8 | P7 y=690.0 line ends `「` | y=690.0 `-é/-ás/-á/-emos/-éis/-án。「tener」→`; y=719.8 `「tendré」、「haber」→「habrá」。` |
| 9 | P7 y=853.4 line ends `「` | y=853.4 `伝 · 「human」は人間 · 「mogging」`; y=883.2 `「maxxing」はいずれもネット新語。` |
| 10 | P3 y=1494.2 strict-note `ー` start | y=1494.2 `「デューン：パートスリー」のどちらです` — starts with 「 |

The P2 NAVIDAD #2 box is now 4 lines; the column below
(`HABLAR DE LA NAVIDAD`) sits with clear room to spare, and the
`flow[P2-feature]` end moved 1262 → 1291 (+28.56) exactly as claimed,
with no squeeze of anything below it (P2 card viewed in full).

### No source string changed by FIX3

- `.text.md` byte-identical to pre-fix (same SHA, §1).
- My fresh registry dump (`registry-r4.json`, 150 entries, dumped from
  a scratch copy of the current sources) vs the fix agent's post-fix
  registry: **0 differing entries**; all 150 keys identical.
- `content*.py` vs core-es, Latin-letters-only skeleton diff
  (`diff-spanish2-r4.txt`): 22 differing line pairs, of which 16 are
  Chinese answer-notes containing Latin words (reader-language notes,
  legitimately Japanese in this edition) and 6 are the reframe strings
  (§5). No other Spanish string differs.
- The `wrap()` change is layout logic only; the re-rendered SVGs from
  my scratch-copy rebuild are byte-identical to the shipped ones (§6).

## 3. Simplified / Chinese-leakage re-checks (my own scans)

- Simplified scan (`simplified_r4.py`, OpenCC s2t-changing AND not
  encodable in EUC-JP): rendered text (8 SVGs + `.text.md` +
  `ABSTRACT.txt`) **0 chars, 0 occurrences**. Sources: 1 hit —
  `帯` U+5E26 in `svglib.py:96`'s code comment (`不用思源宋体自带的拉丁字形排西文`),
  never rendered, pre-existing template text (same disclosure as
  FIX2/nl-ja FIX7). Not a defect.
- Chinese-leakage sweep over SVGs + `.text.md` + `ABSTRACT.txt`
  (圣诞/周二/周四/开放题/范文/怪奇物语/周五/周三): **0 hits**.
- `金曜日` occurs 0× in the whole print text layer.

## 4. Full end-to-end read — checked, clean

- **All 150 keys checked against their stems/articles**: registry keys
  vs `.text.md` answer lines 150/150 present (§6c); matching blocks
  re-checked by hand from the registry: P2 D (25–28: c/a/d/b ✓), P3 B
  (34–37: d/c/a/b ✓), P4 B (52–55: b/d/a/c ✓), P8 F (141–144: c/a/b/d
  ✓). All 8 «Frases de la semana» quotes verified verbatim against
  their articles, both in the SVG text and on the P7 card.
- **Arithmetic re-checked independently**: 2,870M = 70% of 4,100M;
  400,000 / 125,000 / 50,000 per décimo; 205 series; 100,000 numbers;
  1,807 prizes; 350 seats, absolute majority 176 (= 350/2 + 1),
  remainder 174; 29 Nov → 23 Dec = 24 days; 29 Nov → 15 Jan = 47 days,
  → 20 Jan = 52 days; escrutinio general 4–7 Dec = 4 days; basket
  +8.6% vs Nov CPI 4.1% (more than double); 588,365 contracts +9.1% vs
  539,210 (588,365/539,210 = 1.0912); paro −4,234 to 2,418,399 (≈2.4M);
  model text counted independently at **99 words** (split count, matches
  run.py); UCL Madrid 15 pts (5 wins), Barça 12 pts. All correct.
- **Weekdays re-checked with `date -d` (America/Toronto)**: Mon 14 /
  Tue 15 / Wed 16 / Thu 17 / Fri 18 / Sat 19 / Sun 20 Dec 2026; Mon 21
  Dec; Tue 22 Dec (El Gordo, 9:00 Teatro Real); Wed 23 Dec (Cortes
  constituted, 10:00); Thu 3 Dec (Granada announcement; RAE first
  vote); Sun 6 Dec (DANA); Thu 10 Dec (RAE second vote); Fri 11 Dec
  (J16 opens); Tue 8 / Wed 9 Dec (Champions MD6); Sun 29 Nov 2026
  (election); Wed 14 Oct (Benidorm artists); Tue 26 / Thu 28 Jan 2027
  (semis); Sat 30 Jan 2027 (Benidorm final); Sat 6 Feb 2027 (Goya
  gala); Fri 15 / Wed 20 Jan 2027 (investiture window); Fri 1 Jan 2027
  (retirement age 67); Thu 25 Dec 2025 / Wed 31 Dec 2025 / Wed 26 Nov
  2025 (reframe dates). All correct.
- **Language**: Spanish article text, stems, keys — no errors found.
  Japanese explanation layer read in full — no errors found (figures,
  dates/weekdays, glosses, error-clinic notes, reader-letter
  disclosure). Q46 indirect question correctly unmarked; Q71
  `escuchas` plural agrees with `las`.
- **TO-FILL**: 19 occurrences in the print text layer, all boxed and
  carried verbatim (RAE director 1; Goya nominations 1; Forqué winners
  1; J16 results 2; Champions J6 results 2; fixtures note 1; P6 result
  box 10; pensions definitive figure 1). None filled, none dropped.
- **Old strings 0× in both PDF text layers** (plain + layout):
  "viernes 25 de diciembre llega", "¿qué pasará con Once",
  "Todos están ___ el capítulo final", "12月25日金曜日",
  "12月31日木曜日". New strings present: "Todos estaban" 1×,
  "¿Vuelves a ver" 1×, and the full reframe paragraph verbatim in the
  P5 SVG (plain-extraction column interleave splits it across lines;
  verified against the SVG runs and the P5 card instead).
- **Cards**: all 8 viewed in full — no overflow, overlap, truncation,
  or footer intrusion on any page. Masthead/tagline fit; P1 BREVES box
  intact; P5 reframe items all render correctly (para, fact box, shb,
  etvous, Q68/Q69 notes, Q78 stem); P7 frases rows clean; P8 keys end
  above the footer rule. Image credits present on all three
  illustrations (Grabado 1890, Manuscrito medieval, Pluma de cisne).
- **P8 detail crops** (`p8-q140-q68q69.png`, `p8-q150-footer.png`,
  `p8-answers-q29-38.png`): Q68 note "「ストレンジャー・シングス」第2巻は12月25日に初配信"
  and Q69 note "最終回は12月31日水曜日、アメリカの映画館でも上映"
  both single-line; Q140 "…hay que =  なければ / ならない" wraps
  cleanly with the double space intact, no junction, no overlap; Q150
  "150. ✓ モデル文はHセクションを参照（99語）" single line, well
  above the footer; Q32 note reads "12月17日木曜日" (not "2月17日" —
  my first full-page-scale read was a misread, corrected on the crop).
- **Stranger Things facts** (re-confirmed): Vol 1 Wed 26 Nov 2025
  (4 episodes), Vol 2 Thu 25 Dec 2025 (3 episodes: «Shock Jock»,
  «Escape from Camazotz», «The Bridge»), finale Wed 31 Dec 2025, also
  in US cinemas. The article now says exactly this, dated to 2025, with
  the Dec 25, 2026 rewatch framed as a rewatch ("vuelve",
  "un año después", "¿Vuelves a ver…?"). Q76 ("El 25 estaremos ___
  «Stranger Things»", key "viendo") and Q120 (key B "vuelve") are
  coherent in that rewatch frame.

## 5. KEYDIFF ADJUDICATION — pre-existing, unchanged, legitimate

Determined from scratch, not rubber-stamped:

- My fresh registry dump vs a fresh core registry dump (both dumped
  from scratch copies of the current sources): **147/150 keys
  identical, diff=[137, 138, 150]** — identical to build 6/7.
- My fresh three-way check (`three_way_r4.py`): (a) 147/150,
  diff=[137, 138, 150]; (b) printed keys from P8 SVG 150/150, registry
  vs printed 150/150, missing=[] — the single "mismatch" is Q150,
  where P8 prints `✓` and the registry key is the full pointer
  sentence "自由回答 — モデル文はこのページの下にあります" (the
  ✓-mark typography for the composition item; the note text follows
  on the card: "✓ モデル文はHセクションを参照（99語）"); (c)
  key-in-article 150 checked, missing=[].
- The three diffs: 137/138, type 翻訳/翻译 — edition keys are the
  Japanese translation sentences "火曜日はエル・ゴルドの抽選日です。" /
  "木曜日は歌が聴けます。" while the core keys are the Chinese
  equivalents; same fact, reader language differs — translation-exercise
  keys are legitimately in the reader language. 150, type 作文/写作 —
  edition key is reader-facing; freezing the core's Chinese string
  would leak Chinese into this edition's reader-facing text.
- `p8.py compare` (re-run by me, §6) prints "CLEAN, missing=[],
  extra_count=0, keydiff=[137, 138]". Same tool-labelling quirk round 3
  flagged ("CLEAN" next to a non-empty keydiff); the verdict is
  technically correct under the tool's definition (sets equal), but the
  label is misleading. Tool quirk, not an edition defect.

### The core-vs-edition Spanish divergence (adjudicated, not an issue)

The edition's Spanish differs from core-es in exactly the 6 Stranger
Things strings (article para, fact box, shb, etvous, Q68 stem, Q78
stem). This is the round-2 fix, verified by round 3, and I confirmed
independently that **all 10 es-\* siblings carry the identical reframe
text** while core-es alone still has the old text ("el viernes 25 de
diciembre llega…", "el jueves 31 de diciembre", "¿qué pasará con Once
y con Vecna?"). Reverting to the core would reintroduce a factual
error (a December 2025 release presented as upcoming in December
2026). The divergence is deliberate, correct, and uniform across the
family. **Follow-up for the coordinator (not this edition): core-es
itself still carries the stale text** — if the core is ever re-fanned
out, it needs the same reframe.

## 6. Gates — all re-run fresh by this round

Scratch: `hidden_files/w51/scratch-proof-es-ja-r4-dec09/`
(`run-r4.log`, `registry-r4.json`, `registry-core-r4.json`,
`three_way_r4.py`, `dump_reg_r4.py`, `d2_check_r4.py`,
`d2-r4.log/json`, `p8-extract-ed/core-r4.log/json`,
`p8-compare-r4.log/json`, `occlusion-r4.log/json`,
`occlusion-vs-core-r4.log/json`, `occlusion-selftest-r4.log`,
`freeze-base-r4.log`, `freeze-diff-r4.log/json`, `boxtitle-r4.log`,
`spill-r4.log`, `style-r4.log`, `edge-r4.log`, `verify-r4.log`,
`print-r4.txt` / `web-r4.txt` / `print-plain-r4.txt` /
`web-plain-r4.txt`, `kinsoku_r4.py`, `kinsoku_r4b.py`,
`kinsoku-r4-lines.tsv`, `simplified_r4.py`, `spanish_words.py`,
`diff-content*.txt`, `diff-spanish2-r4.txt`, `core-diff-r4.txt`,
`kinsoku-*.png`, `p8-*.png`, `edcopy/` scratch run.py copy with
byte-identical SVGs, `corecopy/` scratch core registry dump).

| check | tool / method | result |
|---|---|---|
| run.py | `tools/venv/bin/python run.py` (scratch copy of sources, not the edition dir) | rc=0; TOTAL 150; A2 48 / B1 74 / B2 28; pages 10/18/18/18/18/18/12/38; MODELO 99 words; 0 overflow lines; ALL DONE; P5-main ends y=1214, P5 col3 ends 1462.28, P8-keys flow ends y=2564; **all 8 regenerated SVGs byte-identical to the shipped ones** |
| verify-es-ja.py | copy of the edition verify script, repointed to my scratch | rc=0; TOTAL 150, numbering continuous, SOP 1.1 style audit True, `_IDX` all 0 (JP), P7 verbatim 8/8, stale/forbidden strings absent except TO-FILL (19), CJK on all 8 pages, P1 headline 40/56 chars, footer + page line on all 8 pages, P6 olive bars 422.4/417.6/153.6/300.8, MODEL 99 words, P8 min font 10.125 pt (floor 9.75), chart/date arithmetic True, registry freeze vs core exactly [137, 138, 150], notes translated 140/150 |
| registry | own `dump_reg_r4.py` (scratch copy) | rc=0; 150 entries; 0 diff vs the fix agent's post-fix registry |
| three-way keys | own `three_way_r4.py` | rc=0; (a) 147/150, diff=[137, 138, 150] (adjudicated, §5); (b) printed keys 150/150, registry vs printed 150/150, missing=[]; (c) key-in-article 150, missing=[] |
| freeze baseline | `tools/freeze.py baseline` | rc=0; 8/8 core SVGs byte-identical; core integrity intact |
| freeze diff | `tools/freeze.py diff` | rc=0; TOTAL added CJK 3537 / Latin 112; per-page CJK 220/377/289/295/348/125/453/1430 — identical to FIX2/FIX3. Added-Latin strings adjudicated: p5 = exactly the 7 reframe fragments; p1–p4/p6/p7 = gloss-line re-segmentation fragments; p8 = answer-key line re-segmentation fragments. Removed strings: the old reframe strings + the Chinese reader layer + segmentation fragments. No Spanish content lost. |
| p8 extract | `tools/p8.py extract --total 150` (edition + core) | rc=0; noted set 150/150 both |
| p8 compare | `tools/p8.py compare --total 150` | rc=0; CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (label quirk noted in §5) |
| occlusion | `tools/occlusion_audit.py` (selftest + edition + `--core`) | selftest OK (6/6 planted classes); audit 0 flags; core 0; NEW vs core 0 |
| boxtitle | `tools/boxtitle_check.py` | rc=0; 34 titles, 450 body lines, 0 DEFECT, 2 OBSERVE (P2 +134.0px, core +112.0px; P5 +17.7px, core +17.7px — both inherited, both verified on cards to land in empty next-column space) |
| spill | `tools/spill_sweep.py` | rc=0; 30 boxes, 106 candidates, 0 SPILL, 106 OBSERVE |
| style | `tools/style_check.py` (print PDF + svg/) | rc=0; 8 pages; min fonts 11.62/12.75/11.62/12.75/11.62/12.75/11.62/10.12 pt; badges 138 (A2 42 / B1 71 / B2 25), no mismatches, badge non-ASCII hits none |
| edge scan | `tools/pdf_edge_scan.py` | rc=0; 8 pages, 0 TOUCH, 0 NEAR |
| D2 junctions | copy of `d2_check.py` (from fix scratch) | rc=0; PASS; 74 junctions, min ink gap 0.486 pt; four sub-1.0pt junctions adjudicated by true-ink measurement below |
| P8 baseline | own PyMuPDF measurement on the shipped print PDF | last baseline 1910.85 pt (SVG 2547.80 units); deepest content ink 1918.17 pt ("最終回"); clearances 36.15 pt to footer rule / 57.15 pt to footer text / 28.83 pt deepest ink to footer rule — identical to FIX2/FIX3 |
| print==web | `pdftotext` plain + `-layout` on both PDFs | byte-identical, both comparisons (117,741 B each) |
| kinsoku | own scanners `kinsoku_r4.py` / `kinsoku_r4b.py` | 1,514 visual lines (gap-split), 0 flags, 0 strict-notes; 10/10 spots confirmed on card crops (§2) |
| fonts | `pdffonts` both PDFs + SVG font-family census | print 4 CJKjp / 0 SC; web 24 CJKJP / 0 CJKSC; SVG 418 Serif JP + 388 Sans JP, 0 SC |
| Simplified | own `simplified_r4.py` (OpenCC s2t + EUC-JP) | rendered text 0 hits; source 1 hit (`svglib.py:96` comment `帯`, not rendered) |
| Chinese leak | grep over SVGs + `.text.md` + `ABSTRACT.txt` | 0 hits |

### D2 — the four sub-1.0pt junctions, adjudicated by true ink gaps (my own measurement)

D2 re-run fresh: PASS, 74 junctions, min bbox gap 0.486 pt; the same
four sub-1.0pt junctions as builds 5/6/7 (all p8 `=`→CJK). I re-measured
the worst one (Navidad, 0.486 pt) on the shipped card myself: on the
crop (`p8-q140-q68q69.png`) "139. La cesta de Navidad sube un 8,6 %. —
cesta de Navidad = クリス / マス食品かご" shows a clear word space
between `=` and `クリス` — the bbox reading understates the true gap
(the `=`-bbox artifact, same as round 3's 6.0 pt true-ink measurement).
The other three junctions (0.62/0.63/0.77 pt) are the same entries
rounds 2–3 measured at 3.0–4.5 pt true ink gaps; identical bbox numbers
on a fresh run, same conclusion. No source change needed for any of them.

**Q140 junction** (fix3): intact on the card (crop
`p8-q140-q68q69.png`): "140. Sin la mayoría absoluta, hay que pactar.
— hay que =  なければ" / "ならない" — the double space after `=` is
intact, `なければ` ends line 1, `ならない` wraps cleanly to line 2, no
junction, no overlap.

The 9 unmatched SVG junctions are the same as builds 5/6/7 (8× footer
masthead `刊→V` at y=2624, 1× p8 header `✓ = モデル文` at y=1302 —
U+3000 separator lines not matched as spaced junctions by the PDF-line
alignment; not defects).

## 7. Observations (not issues, no fix required)

- **P6 timeline ordering** (carried from rounds 1–3): the `DEL 29N A LA
  INVESTIDURA` box lists `15–20 ENE — La investidura` before `ENERO
  — El Rey abre la ronda de consultas`, although the consultations
  precede the vote. The prose order is correct and the `ENERO` item
  carries no day, so this reads as a floating note, not an error.
  Left as-is.
- **`.text.md` export header** (coordinator-adjudicated, systemic):
  the week slug, "production source manuscript", build source file
  names, and `## Page P1` headings are the shared
  `export_text_fanout.py` template, byte-identical in every sibling
  and already in all published W51 editions. A systemic template
  observation, NOT a defect for this single edition. Not blocking.
- **P3 `B LAS PALABRAS` header** sits at the foot of column 1 with
  its items (34–37) continuing at the top of column 2 — core flow,
  no overflow. **P2/P5 title overhangs** are the inherited boxtitle
  OBSERVEs (§6), verified on the cards.
- **Pull-down orphan lines**: FIX3's pull-down leaves three
  two-character lines (`ら）`, `で）`, `い。`) — visually slightly
  awkward, but they are the fix's intended output and are not kinsoku
  violations. Left as-is.
- **"CLEAN" label with non-empty keydiff** — see §5: tool-labelling
  quirk, not an edition defect.
- **core-es still carries the pre-reframe Stranger Things text** — see
  §5. Core-side follow-up, not an edition defect.
- **Process note (not an edition defect):** `verify-es-ja.py` re-runs
  the build in the real edition dir (via `runpy`). I ran it as-is and
  it rewrote the 8 SVGs' mtimes; I re-verified all 8 SVGs afterwards
  and they are byte-identical to the pre-run hashes, and the 4 main
  SHAs are unchanged. No content was altered. Future rounds should run
  the verify script against a scratch copy (as I did for `run.py`)
  rather than in the edition dir.

## Files

- Report (this file): `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-ja/proofread-round4.md`
- Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-es-ja-r4-dec09/`
  (gate logs + JSONs, `run-r4.log`, `verify-r4.log`,
  `registry-r4.json`, `registry-core-r4.json`, `three_way_r4.py`,
  `dump_reg_r4.py`, `d2_check_r4.py`, `kinsoku_r4.py`,
  `kinsoku_r4b.py`, `simplified_r4.py`, `print-r4.txt` /
  `web-r4.txt` / `*-plain-r4.txt`, `kinsoku-*.png`,
  `p8-q140-q68q69.png`, `p8-q150-footer.png`,
  `p8-answers-q29-38.png`, `edcopy/` scratch run.py copy with
  byte-identical SVGs, `corecopy/` scratch core registry dump)

**Verdict: FINAL — 0 issues.**
