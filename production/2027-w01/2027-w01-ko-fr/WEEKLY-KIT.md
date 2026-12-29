# WEEKLY KIT — 2027-w01-ko-fr (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; independent proofread round 2
found 2 problems (`proofread-round2-independent.md`), both fixed and fully
rebuilt/re-gated (see `FIX-LOG.md`); **not final** — a fresh full independent
proofreading round (round 3) follows. No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (FINAL; core four SHA recomputed and matched dispatch,
text `18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`).
Only the explanation layer was translated to French; all Korean target
content (articles, headlines, stems, keys, facts, captions, model text,
TO-FILL markers) is byte-identical to the core except the three sanctioned
translation keys Q137–139 and the Q140 stem direction change (FR→KO).
Trend research: core's `hidden_files/w01/trend-ko.md`.

## Spec

- SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`, olive
  `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Newsreader (Latin/French explanation layer); no SC face, 0 Han ideographs.
- Masthead `Lucerna`; top line `Chaque semaine`; foot line (pairing badge)
  `Lucerna　HEBDOMADAIRE CORÉEN VOL.11　TEXTE EN CORÉEN　EXPLICATIONS EN FRANÇAIS`;
  page line `Page {n} sur 8`.
- 8 pages: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); A2 50 / B1 73 / B2 27;
  numbering 1–150 continuous, P8 answers from registry; model 154 chars.
- Images: same 6 printed PD/CC0 files as core (`assets/CREDITS.md`).
- Print PDF CairoSVG, slimmed (flate_to_jpeg q80 + font_dedup); web PDF
  `tools/webpdf.py`, slimmed q80, text layer byte-identical to print.

## Contents (same as core-ko; French is explanation layer only)

P1 ice festivals Hongcheon/Pyeongchang Fri Jan 8, Hwacheon Sat Jan 9;
P2 Sohan Jan 5 23:10, light festivals to Jan 10, Seollal Feb 7, weather
40/40/20; P3 41st Golden Disc Hanoi Jan 9–10, 22 acts; P4 KBL all week,
V-League women Jan 7–10; P5 jeongsi Jan 4–7, Samsung Jan 5 noon, LG Jan 6
01:00, CES Jan 6–9; P6 car-tax prepay 4.58/3.77/2.50/1.25%, settlement
Jan 15; P7 -에 / -부터 -까지 / -회·-팀, clinic, -기 전에, disclosed
editor's-example letter, 8 verbatim quotes with French translations,
VOL.12 preview; P8 assessment + all 150 answers with French notes.

## Translation scope

French: glosses (`Note – `), instructions/type names, box/band glosses,
furniture, foot/page lines, P7 quote translations, clinic/pattern notes,
letter disclosures, Et-vous prompts, answer notes, ABSTRACT.txt.
Korean byte-identical: articles, headlines, stems, keys (except Q137–139),
facts, captions/credits, P7 teaching text, letter, model, TO-FILL.
Map: 249 entries, count-verified two-phase (`scratch-fanout-ko-fr/map.json`
+ `apply_map.py` + `translations.py`).

## Build / repro commands

Work dir `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-fr`;
scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-fr`;
python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
render lock `tools/render.lock.d` (atomic mkdir + owner.txt, ≥500MB gate).

```
python run.py                       # TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-fr 2027-w01-ko-fr.text.md \
  "Lucerna Hebdomadaire coréen VOL.11 — festivals de glace · Sohan · Golden Disc"
sh <scratch>/render_driver.sh       # render.py + webpdf.py, lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
python tools/freeze.py baseline --build ../production/2027-w01/core-ko \
  --core-svg ../production/2027-w01/core-ko/svg --out <scratch>/freeze-base
python tools/freeze.py diff --core-svg ../production/2027-w01/core-ko/svg \
  --edition-svg ../production/2027-w01/2027-w01-ko-fr/svg --json <scratch>/freeze-diff.json
python tools/p8.py extract/compare … --total 150
python tools/occlusion_audit.py <edition>/svg/ --core <core>/svg
python tools/boxtitle_check.py <edition> --json-dir <scratch>
python tools/spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py
```

## Measurements (2026-12-28, final build)

- Core: text 39,915 B `18286ecc…00362b`; print 788,312 B `71892fa6…5a78`;
  web 1,502,737 B `296d4a5d…6efec0`; ABSTRACT 350 B `2ecbed05…eceb8`
  (full hashes in core KIT; recomputed, match).
- Edition text.md 40,436 B, 562 items,
  sha256 `6146455dc829650d305e21a3d9348a412e11516abf6db639b8b2887ddc0ea77d`.
- Print PDF 664,390 B (<1MB),
  sha256 `243473cd54da77be9f345629d3d8089d41f27b3e960b4f5b0a3dc481d9403efe`.
- Web PDF 1,210,687 B (<7MB),
  sha256 `6e370066695285d57a25af7e55dc2427896ccca859acce051d537185a82e7241`.
- ABSTRACT.txt 560 B, French single line, no ASCII double quotes,
  sha256 `622ab6b9038d0366f990718426b224000cc77960707d17fec42905d7c905a377`.
- pdftotext print = web byte-identical 98,213 B (-layout); raw = slimmed identical.
  Raster mean-abs diff 100dpi: print 0.000081, web 0.000303 (≤0.0005).
- P8 last answer baseline 1886.19 pt (footer 1968.0 pt); answer min font
  9.975 pt (floor 9.75 pt). Fonts: Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only.
- Flow ends: P8 keys 2428/2540; zero FLOW OVERFLOW / HEAD TOO WIDE.

## Gate results (final build)

- run.py rc0, TOTAL 150, zero warnings.
- freeze baseline 8/8 byte-identical, core SVGs unchanged; diff added
  CJK = 2 (날/팀 quoted in French P7 clinic notes — adjudicated legitimate),
  added Latin strings 475 (map values/re-wraps).
- p8 extract 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[137,138,139] (translation keys).
- occlusion 0 flags, NEW vs core 0. boxtitle 97 titles, 0 DEFECT/OBSERVE/
  marginal. spill 53 boxes, 0 SPILL (399 OBSERVE adjudicated non-spill).
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss fails 0. Dates verified `date -d` Asia/Seoul
  (Jan 3 Sun, 4 Mon, 5 Tue, 8 Fri, 9 Sat, 10 Sun, 15 Fri, Feb 7 Sun).
- Leakage 0 (译注/VOL.10/TODO/SOP/core-ko…), Han 0, TO-FILL exactly 11.
- Visual: 8/8 cards viewed, no overflow/overlap/truncation/footer intrusion.

## TO-FILL (carried from core, 11 markers / 10 items, unchanged)

P2 Inje festival [2027-01-04]; P5 Samsung [01-05]; P5 LG [01-06];
P2 weekend forecast [01-08]; P3 Golden Disc channel + stage order [01-09];
P2+P6 Seollal train dates, P3 winners, P4 KBL, P4 V-League [01-10].

## Items needing a coordinator decision

Q140 is FR→KO (« Du vendredi au dimanche, le festival. » → Korean key);
Q137–139 KO→FR with French keys. Deliberate, parallel to ko-en; flagged.

## Files

text.md, print/web PDF, ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md,
proofread-round1.md, svg/ (8), cards/ (8), content*.py, bslib4.py,
svglib.py, run.py, render.py, dump_reg.py, textmd.py, check_core.py,
check_gloss.py, assets/. Scratch: map/translations/logs/raw renders.
