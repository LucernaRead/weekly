# WEEKLY KIT — The Lucerna Italian Weekly VOL.8 (2026-W51) · Reader Japanese (ja)

Edition: `2026-w51-it-ja` (target Italian, reader Japanese). Week 14–20 December
2026. VOL.8 (from `production/volumes.json`). 8 pages, 150 exercises, levels
A2–B2. Core `production/2026-w51/core-it/` build 4, round-3 independent
proofread FINAL, 0 issues (print SHA
`a5f1560a6b6486067905c15860789840b0574a013431303209eda5140942132f`).

Italian body text, numbers, facts and answer keys are frozen from the core —
only the explanation layer was written in Japanese (glosses, notes, furniture,
answer notes, section instructions). TO-FILL items are kept verbatim.

## Deliverables

- Print PDF: `La-Lucerna-VOL8-it-ja.pdf`, 576,328 B, 8 pages, sha256
`d7cd3ed5905bef039fd4cb2bbee1507ff4aa70e239fa7fc7cb2f56d6ec36fafc`.
(FIX3 re-press 2026-12-10: kinsoku pull-down + one gloss 19 → 18.5 pt;
JPEG passthrough + A4×150 q80 + font dedup; fat render was
18,430,210 B → 7,784,175 B after passthrough → 576,328 B after font
dedup; pdftotext plain + layout byte-identical to the fat render at
each step. Pre-FIX3 (FIX2): 576,324 B,
`dc5668f7d005468996734f9e36db0cac48d4fbfcf4c7db755a75ae9c0f7bf110`.)
- Web PDF: `La-Lucerna-VOL8-it-ja.web.pdf`, 747,221 B, 8 pages, sha256
`c90d93f64c74e6400aa68a6ce07eca5208a15d58fbb4803938f0fa3a2a997282`
(via `tools/webpdf.py` + `tools/flate_to_jpeg.py --quality 80`;
print=50,129 B web=50,129 B text identical=True. Pre-FIX3 (FIX2,
flate-slimmed): 747,216 B,
`a6ec5708ef2a194679bb85fc3813306a4903413a9f7847f86060f0d6acc4493e`.)
- FIX2 font record: the published edition's Japanese layer was typeset
  in Simplified Chinese fonts (692 wrong glyphs / 150 distinct chars,
  pixel-proved). Fixed 2026-12-10 by switching this edition's own
  `svglib.py` copy from `_sc_index` (TTC 2, SC) to `_jp_index` (TTC 0,
  JP) + `Noto Serif/Sans CJK JP` families; full re-render, all gates
  re-run green — see `FIX2-LOG.md` and `SLIM-LOG.md`. All 8 SVGs are JP
  only (319 Serif JP + 350 Sans JP runs, 0 SC); print PDF embeds 4
  merged CJKjp subsets, web PDF 21 CJKJP subsets, 0 SC either way.
- FIX3 kinsoku record (2026-12-10, see `FIX3-LOG.md`): the 3
  pre-existing true kinsoku violations + 1 strict-note from FIX2 are
  FIXED — nl-ja FIX4's `_NO_START` pull-down ported into this
  edition's `wrap()` (extended with ：/；/〕/…/‥, plus a new `_NO_END`
  line-end pull-down for （/〔/「/『, end-pull AFTER start-pull per the
  es-ja FIX3 lesson, plus a Latin-word pull so quoted Latin words such
  as 「se」 can move down whole). One knock-on: the P1 Dunesday gloss
  reflowed 2 → 3 lines at 19 pt and its 3rd line crossed the fixed
  row-B rule at y=1864 (occlusion LINEX, visually confirmed) — absorbed
  by setting that one gloss para 19 → 18.5 pt (text unchanged, 2 lines
  again, 420.1 ≤ 422.5). Whole-edition kinsoku re-scan: 1,361 visual
  lines, **0 violations, 0 strict-notes**, each spot visually confirmed
  eliminated on zoomed card crops. All gates re-run green; `.text.md`
  byte-identical, all 150 answer keys identical. All 8 SVGs JP only
  (319 Serif JP + 351 Sans JP runs, 0 SC).
- Text: `2026-w51-it-ja.text.md`, 53,088 B, sha256
`57b739d4f96f81a234248dcb24df200644ff10fb8cebfd4d8164d2e3cb12f43c`
(150 exercises, Answers appendix 1–150, exported from build sources).
- Cards: `cards/` P1–P8 PNG 1950×2700, 7,722,092 B total (8 files).
- ABSTRACT.txt: Japanese, single line, no ASCII double quotes, 361 B, sha256
`ac00789117662719a0d45a00410fd9ceec618a8d63e5dcbb1086048fcd05abbb`.
- Core fingerprint (verified untouched this round): print
`La-Lucerna-VOL8.pdf` 10,973,810 B sha256
`a5f1560a6b6486067905c15860789840b0574a013431303209eda5140942132f`; web
`La-Lucerna-VOL8-web.pdf` 955,186 B sha256
`f7389316fee6e4d7749f9614b22316178b7d2b1c1c3d21f4eb7686d7e2c12777`;
core text `2026-w51-it.text.md` 45,580 B sha256
`22e9312ea9b6a860ad9616190b16277dcde0783c004d23a7dff05a4f1e38f771`.

## Contents (frozen from core; see core WEEKLY-KIT.md for sources)

- P1 Front (A2) "Mercoledì 16 dicembre: due film, un solo giorno!":
  Dunesday — Dune – Parte Tre + Avengers: Doomsday open the same day,
  Italy Wed 16 Dec, US Fri 18 Dec; LA SETTIMANA IN CIFRE; IN QUESTO
  NUMERO; LA PAROLA «il Dunesday»; dune.jpg; IN BREVE (Sanremo, manovra,
  Serie A); QUIZ LAMPO. Ex. 1–10.
- P2 Vita (A2) "Caro Natale: la spesa sale a 17,8 miliardi": Christmas
  spending 17.8 miliardi (+8,4% vs 2025); 216 euro/persona for gifts;
  cenoni 74 euro; tredicesima; saldo IMU 16 Dec; autotrasporto strike
  18 Dec; tregua 17–18 Dec to 7 Jan; LA TREGUA strip; mercatino.jpg;
  LO SAPEVI?; E TU? Ex. 11–28.
- P3 Cultura (A2→B1) "Sanremo 2027: venerdì 11 dicembre il cast dei
  Big": 23 Big announced Fri 11 Dec; Sanremo Giovani finalists; Moretti
  film «Succederà questa notte»; mina1960.jpg; IL PROGRAMMA; I 23 BIG
  (TO-FILL); E TU? Ex. 29–46.
- P4 Sport (B1) "La 14ª giornata: la Lazio resta prima": Lazio capolista
  36, Roma 33; derby Lazio–Roma Sun 13 Dec 12.30; 15ª giornata programme
  (11–14 Dec); classifica; stadio.jpg; E TU? Ex. 47–64.
- P5 Giovani (B1) "Alex Fontana vince X Factor": final Thu 3 Dec, Unipol
  Forum Assago, 7,500 spettatori; inedito «Vivian»; Warner contract;
  Ballando final Sat 19 Dec (Anna Safroncik semifinal, 100 punti bonus);
  concerto.jpg; IL PIANO DELLA SETTIMANA; I GIOVANI IN NUMERI; E TU?
  Ex. 65–82.
- P6 Approfondimento (B2) "La manovra e il caro bollette: i voti veri":
  manovra (DPB 15 Oct, 26 miliardi, deficit 3,4% PIL 2027, ~6.558
  emendamenti, scaglione art. 9, intervento caro energia 2,5 miliardi);
  votes 16 Dec (TO-FILL); classifica chart; LA STRADA DELLA MANOVRA;
  LEGGERE I NUMERI. Ex. 83–100.
- P7 Lingua (A2/B1/B2): futuro semplice; congiuntivo; periodo ipotetico;
  ERRORI TIPICI (4); LA PAROLA «la tredicesima»; LETTERE DEI LETTORI
  (editor's example + disclosure, promise rolled to VOL.9); FRASI DELLA
  SETTIMANA (8); LA PROSSIMA SETTIMANA (VOL.9); manzoni.jpg. Ex. 101–112.
- P8 Valutazione (all levels): A cloze 8 (113–120), B MCQ 5 (121–125),
  C reading 7 (126–132), D sentences 4 (133–136), E error-find 4
  (137–140), F matching 4 (141–144), G dialogue 5 (145–149), H writing 1
  (150, model text 87 words). Answers 1–150 with short notes. Ex. 113–150.

## Measured quantification

- TOTAL exercises: **150** (registry continuous 1–150; by page
  10/18/18/18/18/18/12/38, same as core; by level A2 46 / B1 71 / B2 33;
  by type 文を完成させなさい 62 / 選択問題 61 / 語彙の組み合わせ 12 /
  文を作りなさい 7 / 正誤問題 3 / 誤りを見つけなさい 4 / 作文 1).
- Flow end positions (`run.py`, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE):
  P1-headline 1785/1828; P1-cinema17 2229/2290; P1-quiz 2521/2540;
  P2-feature 519/1540; P2-ex 2371/2580; P3-main 499/1560; P3-ex 1794/2580;
  P4-main 1006/1080; P4-ex 2309/2580; P5-main 1121/1560; P5-ex 2547/2580;
  P6-main 447/1520; P6-ex 2436/2580; P7-a2 1220/1560; P7-b1 1121/1560;
  P7-b2 1157/1560; P8-ex 849/1332; P8-keys 2484/2552.
- P8 answers: last key (150) baseline y=2468.8, footer hline y=2596,
  footer text y=2624 — clean gap; flow end 2484/2552 (68 px spare inside
  the guide). P8 level chips vs core: identical (keydiff=[150], Q150
  dash-form per the W50 it-ja precedent — see proofread-round1.md).
- Kicker: `イタリア語週刊　VOL.8　CINEMA　SANREMO　NATALE`, spacing 11.5
  (per the W50 it-ja precedent); sub-kicker
  `IL GIORNALE SETTIMANALE PER IMPARARE — L'ITALIA VERA, IN ITALIANO,
  DALL'ITALIA`; top line `OGNI SETTIMANA IN ITALIANO　毎週　イタリア語で読むイタリア語`.
- P8 minimum font size: **9.75 pt** (PyMuPDF on print PDF p.8 — same
  floor as W50 it-ja).
- D2 spaced junctions: 73 measured + 9 verified by hand; minimum ink
  gap **0.604 pt** (> 0; same range as the W50 it-ja baseline 0.32–1.43).

## Production history (this round)

- Fan-out build (2026-12-07): explanation layer translated from the core
  string inventory (W50 it-ja patterns). Map built programmatically
  (225 entries, 449 replacements): whole-literal replacements,
  count-verified in map order, aborts before writing on mismatch.
  Two map defects caught by the review tooling before applying: the
  type-label `"Completa",` would have swallowed the 56 instr positions
  (fixed: instr entries first, counts computed sequentially), and one P8
  note (`Gli emendamenti alla manovra sono circa 6.558`) was missing
  (found by the inventory-vs-map coverage check, added). Furniture:
  footer `La Lucerna　イタリア語週刊 VOL.8　本文はイタリア語　解説は日本語`;
  gloss prefix `解説 — `; page `{n} ページ（全8 ページ）`; P8 heading
  `RISPOSTE　解答 — ページ別に整理：番号で探しなさい`; P8 separator
  `— {n} ページ —`; `Testo modello: ` → `モデル文： `. Type names in
  Japanese (see proofread-round1.md). E TU? boxes: Japanese para
  appended (P2 4 lines, P3 3, P4 1 line with tight 7/7 gaps, P5 2).
- P8-keys overflow fix: first build ended 2580 vs bottom 2552 (4 FLOW
  OVERFLOWs — Japanese notes wrap longer than the Italian originals).
  Shortened 10 note strings (11 key occurrences, meaning preserved;
  e.g. "フォンタナは12月3日木曜日、Xファクターで優勝した。"); second
  build ends 2484/2552, 0 overflows. No layout or type change.
- Render driver: lock claimed 21:35:23Z after waiting through holders
  it-de (20:59Z), ja-it, ja-es, it-es, it-fr, ja-fr; memory at driver
  start 1884 MB; render + webpdf OK 21:37:36Z, lock released 21:37:37Z
  (next holder it-ko claimed immediately after).
- Print slimming via the wired `run_build.py` path (jpeg_passthrough +
  font_dedup, run manually because the render driver calls render.py
  directly): 18,433,962 B → 7,787,927 B → 576,653 B (< 1 MB target).
  pdftotext plain + layout byte-identical to the fat render at each step.
- D2 method note: the first d2 script measured ALL cross-script pairs
  including unspaced ones (e.g. Japanese "は12月") and falsely failed
  (min −2.32 pt). Rewrote it to spaced junctions only, with the SVG as
  ground truth and PDF char alignment; the unspaced pairs are not
  defects (no space is intended there).
- FIX2 font correction (2026-12-10, see `FIX2-LOG.md`): only this
  edition's `svglib.py` changed (`_sc_index` → `_jp_index`, TTC 0,
  `Noto Serif/Sans CJK JP`); trial build-copy first (0 geometry lines
  differ after family normalisation), then full re-render under the
  render lock (claimed 09:36Z, released 09:38:53Z; note: the lock
  directory itself was missing at claim time — see FIX2-LOG.md),
  web re-press (`flate_to_jpeg.py --quality 80`, 7/7 DCTDecode, render
  diff worst 0.000153), print re-slim (18,430,208 → 7,784,173 →
  576,324 B), all gates re-run green (verify-it-ja.py rc=0, freeze
  8/8 + diff CJK 3639 / Latin 256 identical to build 7, p8 CLEAN
  keydiff=[150], occlusion 0, boxtitle 0/0, spill 0/112, style rc=0,
  edge 0/0, D2 PASS min 0.604 pt, three-way 150/150 × 3, text.md
  byte-identical, all 150 answer keys identical). Kinsoku re-sweep
  found 3 pre-existing true violations + 1 strict-note (build-7
  geometry, verified on pre-fix SVGs and card crops — NOT fixed here).
- FIX3 kinsoku pull-down (2026-12-10, see `FIX3-LOG.md`): only this
  edition's `svglib.py` changed (nl-ja FIX4 `_NO_START` port +
  `_NO_END`, end-pull after start-pull per the es-ja FIX3 lesson, plus
  a Latin-word pull so quoted Latin words such as 「se」 can move down
  whole) and `content12.py:112` (the P1 Dunesday gloss para 19 →
  18.5 pt — the pull-down reflow needed 3 lines at 19 pt and the 3rd
  crossed the fixed row-B rule at y=1864, occlusion LINEX, visually
  confirmed; at 18.5 pt it is 2 lines again, text unchanged);
  simulation-first (141 old wrap flags → 0 real new flags, 0 text
  mismatches), trial build-copy first (kinsoku 0/0, occlusion 0), then
  full re-render under the render lock (claimed 10:04:49Z, released
  10:19Z by removing only `owner.txt`; note: the lock directory itself
  was missing at claim time, same as FIX2), web re-press
  (`flate_to_jpeg.py --quality 80`, 7/7 DCTDecode, render diff worst
  0.000153), print re-slim (18,430,210 → 7,784,175 → 576,328 B), all
  gates re-run green (verify-it-ja.py rc=0, freeze 8/8 + diff CJK 3639
  / Latin 256 identical to build 7, p8 CLEAN keydiff=[150], occlusion
  0, boxtitle 0/0, spill 0/111, style rc=0, edge 0/0, D2 PASS min
  0.604 pt, three-way 150/150 × 3, text.md byte-identical, all 150
  answer keys identical). Kinsoku re-scan: 1,361 visual lines,
  **0 violations, 0 strict-notes** (each of the 3 + 1 spots visually
  confirmed eliminated on zoomed card crops).

## Gates (all run 2026-12-07 on the final artifacts)

- `freeze.py baseline` (core self-reproduction): **8/8 SVGs byte-identical**,
  core integrity intact.
- `freeze.py diff` core vs this edition: rc=0; added CJK 3639 chars;
  added Latin 256 — verified as fragments of translated explanation
  strings (bridge gloss headwords, VOL.8/9, word strips, P8 "N. key — "
  prefixes) and re-split furniture; removed strings all
  explanation-layer (quiz note, FRASI glosses, P8 Italian notes).
  Adjudicate **PASS**.
- `p8.py extract`: noted set **150/150** (core 150/150).
  `p8.py compare` vs core: **CLEAN**, missing=[], extra_count=0,
  keydiff=[150] (Q150, informational — W50 it-ja precedent).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `spill_sweep.py`: 29 boxes, 112 candidates, **0 SPILL**, 112 OBSERVE.
- `checks.py` (scratch): **PASS** — CJK on all 8 pages; footer + page
  lines 8/8; instr counts 56/7/3/4/3/1; no leftover Italian labels;
  no internal labels; TOTAL 150; P8-keys end 2484; last-key baseline
  2468.8; TO-FILL nodes 8.
- pdftotext print vs web: **byte-identical, 50,129 B** each (plain and
  layout); also byte-identical to the fat print render.
- Three-way check: (a) registry keys vs core **150/150**; (b) printed
  keys in the rendered print PDF P8 answers region **150/150**;
  (c) key-in-article **150 checked, 0 missing**.
- D2: **PASS**, min spaced-junction ink gap 0.604 pt, 0 zero-width.
- 8-card visual check (cards P1–P8, `qc/` in scratch): **8/8 pass** —
  masthead/kicker clean, no overflow, overlap, or footer intrusion on
  any page; P8 keys bottom confirmed visually (full-scale crop) with a
  clean gap above the footer rule.

## Gates re-run (FIX2, 2026-12-10 — font correction only, see FIX2-LOG.md)

All green, all identical to build 7 unless noted: `verify-it-ja.py`
rc=0 (TOTAL 150, `_IDX` all 0, JP families only, P7 verbatim 8/8,
registry freeze vs core []); `freeze.py baseline` 8/8 byte-identical;
`freeze.py diff` added CJK 3639 / Latin 256 (identical); `p8.py
extract` 150/150, `compare` CLEAN keydiff=[150]; `occlusion_audit.py`
selftest OK, 0 flags, core 0, NEW 0; `boxtitle_check.py` 0 DEFECT,
0 OBSERVE; `spill_sweep.py` 0 SPILL, 112 OBSERVE; `style_check.py`
rc=0, badges 141, 0 mismatches; `pdf_edge_scan.py` 8 pages, 0 TOUCH,
0 NEAR; D2 PASS (73 junctions, min 0.604 pt); P8 last baseline
1851.63 pt (SVG 2468.84 units); three-way 150/150 × 3; `.text.md`
byte-identical to pre-fix; all 150 answer keys identical. Kinsoku
re-sweep: 1,361 visual lines, **3 true violations + 1 strict-note**
(P1 。 line-start, P7 」 line-start, P7 lone 。, P7 っ line-start —
build-7 geometry, verified on pre-fix SVGs and card crops, NOT fixed
here; separate kinsoku round needed). Simplified residue: 0 rendered
(1 code-comment hit only, `帯` in `svglib.py:96`).

## Gates re-run (FIX3, 2026-12-10 — kinsoku pull-down, see FIX3-LOG.md)

All green, all identical to FIX2 unless noted: `verify-it-ja.py`
rc=0 (TOTAL 150, `_IDX` all 0, JP families only, P7 verbatim 8/8,
registry freeze vs core []); `freeze.py baseline` 8/8 byte-identical;
`freeze.py diff` added CJK 3639 / Latin 256 (identical); `p8.py
extract` 150/150, `compare` CLEAN keydiff=[150]; `occlusion_audit.py`
selftest OK, 0 flags, core 0, NEW 0; `boxtitle_check.py` 0 DEFECT,
0 OBSERVE; `spill_sweep.py` 0 SPILL, 111 OBSERVE (was 112);
`style_check.py` rc=0, badges 141, 0 mismatches; `pdf_edge_scan.py`
8 pages, 0 TOUCH, 0 NEAR; D2 PASS (73 junctions, min 0.604 pt);
P8 last baseline 1851.63 pt (SVG 2468.84 units); three-way 150/150 × 3;
`.text.md` byte-identical to pre-fix; all 150 answer keys identical.
Kinsoku re-scan: 1,361 visual lines, **0 violations, 0 strict-notes**
(all 3 + 1 spots fixed and visually confirmed on zoomed card crops).
Simplified residue: 0 rendered (1 code-comment hit only, `帯` in
`svglib.py:96`).

## TO-FILL 8 nodes (core, kept verbatim — fill before printing, never invent)

- P3 (3): "I 23 BIG (TO-FILL)" box title; "I 23 Big di Sanremo 2027
  saranno inseriti prima della stampa (TO-FILL)."; "…il vincitore di
  Sanremo Giovani. TO-FILL."
- P4 (4): "I risultati saranno inseriti (TO-FILL)." (Venezia–Sassuolo,
  Fiorentina–Cagliari); "I risultati della 15ª giornata saranno
  inseriti prima della stampa (TO-FILL)."; "I risultati della 6ª
  giornata di Champions saranno inseriti (TO-FILL)."; chart note
  "…si giocano lunedì 7 dicembre (TO-FILL)."
- P6 (1): "I risultati dei voti del 16 dicembre saranno inseriti prima
  della stampa (TO-FILL)."
- Total 8 text nodes (verified in the edition SVGs).

## Images (frozen from core; all public domain, Wikimedia Commons)

- P1 `dune.jpg` — dunes at sunset (NEW — CC0, Joe Mania).
- P2 `mercatino.jpg` — Christmas market, Vienna (Carl Wenzel Zajicek,
  «Mercatino di Natale ad Am Hof, Vienna», 1908).
- P3 `mina1960.jpg` — Mina at the Sanremo Festival, 1960.
- P4 `stadio.jpg` — Stadio Olimpico, Rome.
- P5 `concerto.jpg` — singer on stage (NEW — CC0, Austin Neill).
- P7 `manzoni.jpg` — Alessandro Manzoni (Francesco Hayez).
- P8 `lettera.jpg` — Johannes Vermeer, woman writing a letter.
- Masthead `lucerna-moth.svg` — vector moth brand mark (reused).
- See `assets/CREDITS.md` in the core for full credits.

## Reproduce

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-it-ja
# under the render lock (see tools/render.lock.d/owner.txt),
# memory available >= 500 MB:
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/webpdf.py svg/ La-Lucerna-VOL8-it-ja.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/jpeg_passthrough.py \
La-Lucerna-VOL8-it-ja.pdf . La-Lucerna-VOL8-it-ja.slim.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/font_dedup.py \
La-Lucerna-VOL8-it-ja.slim.pdf La-Lucerna-VOL8-it-ja.pdf
# text export + gates (no lock needed):
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-it-ja-dec07/export_text_fanout.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-it-ja-dec07/three_way_check.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python \
/home/hatch/workspace/weekly-git/tools/freeze.py diff \
--core-svg /home/hatch/workspace/weekly-git/production/2026-w51/core-it/svg \
--edition-svg svg
```

Logs: `hidden_files/w51/scratch-fanout-it-ja-dec07/` — `map.json`,
`map-review.txt`, `registry-ed.json`, `render.log`, `qc/` (half-scale cards +
P1-top / P8-bottom full-scale crops), gate outputs.

## Status

- Self-proofread round 1 (builder, 2026-12-07): **FINAL, 0 issues** —
  see `proofread-round1.md` (dates verified with `date -d`, all 150 keys,
  8/8 cards viewed).
- Independent proofread still required before insertion (repo AGENTS.md:
  one full independent proofreading round with zero findings + geometry
  audit with zero flags). No insert, no commit, no push in this round.
