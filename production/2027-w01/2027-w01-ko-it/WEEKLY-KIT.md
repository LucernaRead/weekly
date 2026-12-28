# WEEKLY KIT — 2027-w01-ko-it (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows. No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (independent proofread round 3 FINAL, 2026-12-28; core
four SHA recomputed before work and matched the dispatch exactly). Only the
explanation layer was translated to Italian (native rewrite, concise);
all Korean target content (articles, headlines, stems, keys, facts,
captions, model text, TO-FILL markers) is byte-identical to the core
except the three sanctioned translation keys Q137–139, the Q140 stem
direction change, and the added masthead pairing badge line. Reference
edition: 2026-w53-ko-it (Build/repro + Measurements followed).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Newsreader (Latin explanation layer, `_D5_READER = "latin"`); no SC face
  remains (0 Han ideographs on reader surfaces).
- Masthead: `Lucerna` (UnifrakturMaguntia), top line carries
  `Ogni settimana`; visible pairing badge under the Korean tagline:
  `TESTI IN COREANO　　　　SPIEGAZIONI IN ITALIANO` (wide full-width gap);
  footer: `Lucerna　SETTIMANALE COREANO VOL.11　TESTI IN COREANO　SPIEGAZIONI IN ITALIANO`;
  page line: `Pagina {n} di 8`; gloss prefix `Nota — `.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 printed PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; Italian is the explanation layer only)

- **P1 표지 (A2)** — ice festivals Hongcheon·Pyeongchang Fri Jan 8,
  Hwacheon Sat Jan 9; week calendar, contents, word 얼음낚시, briefs, quiz 7–10.
- **P2 생활 (A2)** — Sohan Jan 5 23:10, light festivals to Jan 10,
  Seollal trains, weather outlook 40/40/20, ice safety, DDP photo.
- **P3 문화 (A2→B1)** — 41st Golden Disc Hanoi Jan 9–10, 22 groups,
  promise follow-up, light festivals.
- **P4 스포츠 (B1)** — KBL all week, V-League women Jan 7–10, ice sports,
  winter safety.
- **P5 청년 (B1)** — university applications Jan 4–7, Samsung Jan 5 12:00,
  LG Jan 6 01:00, CES 2027, new-year plans.
- **P6 깊이 읽기 (B2)** — car-tax prepay chart (Jan 4.58%), year-end
  settlement Jan 15, Seollal trains, festival prices.
- **P7 말 공부** — A2 date -에, B1 -부터-까지, B2 -회/-팀; error clinic;
  pattern -기 전에; disclosed editor's-example letter; 8 verbatim quotes
  with Italian translations; VOL.12 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Italian keys; Q140 IT→KO) / matching /
  dialogue / writing (model 154 chars) + all 150 answers with
  Italian notes.

## Translation scope

- Italian: glosses (`Nota — ` prefix), exercise instructions and type
  names (Completare frasi 48, Scelta multipla 52, Abbinare parole 16,
  Cloze (scelta) 13, Formare frasi 8, Trasformare frasi 4, Vero o falso 4,
  Traduci 4, Scrivi 1 — W53 ko-it convention), box-title and band glosses,
  furniture, foot/page lines, masthead badge, P7 quote translations,
  error-clinic and pattern notes, reader-letter disclosures, And-you
  prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching
  paragraphs, example letter, model text, TO-FILL markers and
  surrounding wording, section heads, box titles' Korean part,
  exercise instruction glosslines.
- Map: 244 entries / 469 literal replacements, count-verified
  two-phase (`scratch-fanout-ko-it/map.json` + `apply_map.py`), plus
  fix scripts: OUT/BASE/ED paths, `_D5_READER = "latin"`, masthead
  badge, P6 gloss shortening (feature overflow 1464→1130, bottom 1180),
  P1–P3 box-title shortening (boxtitle DEFECT ×4) and P2 date-card
  shortening (occlusion TEXTX ×2 / spill ×1). Whole issue rebuilt and
  re-rendered after fixes; gates re-run in full on the final build.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-it`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-it`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock
only; 2–5s foreground poll under high concurrency).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-it 2027-w01-ko-it.text.md \
  "Lucerna Settimanale coreano VOL.11 — Festival sul ghiaccio · Sohan · Golden Disc"
# render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2027-w01/core-ko \
  --core-svg ../production/2027-w01/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2027-w01/core-ko/svg \
  --edition-svg ../production/2027-w01/2027-w01-ko-it/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python style_check.py <edition>/Lucerna-VOL11.pdf <edition>/svg
python pdf_edge_scan.py <edition>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-28, final build)

- Core (recomputed, matches FINAL dispatch): text 39,915 B
  `18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
  print 788,312 B
  `71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78`;
  web 1,502,737 B
  `296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0`;
  ABSTRACT 350 B
  `2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8`.
- Edition print PDF (slimmed): 658,696 B (<1MB),
  sha256 `bb1c4c659a048228347bd90c9005c379ff98d623f81dfd26d85e24164ae1b0bb`.
  Raw render 8,458,505 B → flate_to_jpeg q80 → font_dedup 658,696 B.
- Edition web PDF (slimmed): 1,204,604 B (<7MB),
  sha256 `cf7d1f6830d6c6678c1eeefb0ff29d7d71d4417c6bf29a594e258e7e13e39ae5`.
  Raw 2,204,095 B → flate_to_jpeg q80 1,204,604 B.
- pdftotext print = web byte-identical, 51,605 B (>0); raw vs slimmed
  print text byte-identical. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000081, web max 0.000303 (both ≤0.0005).
- text.md: 40,607 B, 563 items, pages 1–8,
  sha256 `0337893af7674c742cba17409f520825aa1ba9c213f1abcc775c7d7492650303`.
  0 Han ideographs, 0 U+FFFD, 11 TO-FILL markers.
- ABSTRACT.txt: 456 B, Italian single line, no ASCII double quotes,
  sha256 `bb4db736c4ea1e1b4ecad2c9512f4840770debe367628c402a2cece3bea94806`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  model 154 chars.
- Flow ends (final build): P1 headline 1706/1828, weekend 2212/2290,
  quiz 2491/2540; P2 feature 1226/1540, ex 2309/2580; P3 feature
  826/1560, ex 2146/2580; P4 feature 1008/1180, ex 2053/2580;
  P5 feature 1239/1560, ex 2255/2580; P6 feature 1130/1180,
  ex 2165/2580; P7 a2 1023, b1 1053, b2 1056 (bottom 1560),
  teaser 2457.32; P8 ex 403/1252, keys 2428/2540.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1886.19 pt (page height 2025 pt, footer
  baseline 1968 pt). P8 answer min font 9.975pt (floor 9.75pt);
  whole-doc min 9.975pt (P8); p1 11.25 (masthead badge), p2–p4/p7
  11.625, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print + web, all embedded/subset): Newsreader,
  Noto Serif/Sans CJK KR, UnifrakturMaguntia only — no SC face, no tofu.
- Render lock: two claims (avail 1518MB, then 514MB after the fr-de
  stale lock passed the >30min + dead-pid rule and was removed);
  own locks released / superseded, no other live holder touched.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 9 chars — 7 U+3000 full-width spaces in
  the masthead badge gap (P1), plus 날/팀 quoted inside Italian clinic
  notes (P7) — adjudicated legitimate; removed CJK is the Chinese
  explanation layer; added Latin strings 483, all map values / re-wraps /
  composed answer lines.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra_count=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 97 titles, 1077 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (403 OBSERVE, adjudicated
  non-spill).
- `style_check.py`: rc 0, 8 pages, badge mismatches none.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0. `check_gloss.py`: gloss fails **0**.
- Dates verified `TZ='Asia/Seoul' date -d`: Jan 4 Mon – Jan 10 Sun,
  Jan 15 Fri, 16 Sat, 20 Wed, 31 Sun; Feb 1 Mon, 5 Fri, 7 Sun, 9 Tue.
- Arithmetic rechecked: car-tax Jan 5%×334/365=4.58%, Mar 3.77%,
  Jun 2.50%, Sep 1.25%; Jan−Mar=0.81 points; 519,740→495,950,
  saving ≈23,790; weather 40+40+20=100; 22=11+11.
- Leakage scan: 0 hits for 译注 / VOL.10 / 2026-w53 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko in print text; Han
  ideographs 0; TO-FILL exactly 11.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; captions match images (P1 MODIS satellite
  2017, P2 DDP, P3 concert crowd 2015, P4 Siena arena 2004, P7 1893
  Montreal rink, P8 Yongpyong ski 2013); TO-FILL markers sit cleanly
  in flow.

## TO-FILL (carried from core, 11 printed markers = 10 items, wording unchanged)

1. P2 Inje ice-fish festival decision [TO-FILL 2027-01-04]
2. P5 Samsung announcement content [TO-FILL 2027-01-05]
3. P5 LG announcement content [TO-FILL 2027-01-06]
4. P2 weekend short-term forecast [TO-FILL 2027-01-08]
5. P3 Golden Disc Korean broadcast channel [TO-FILL 2027-01-09]
6. P3 Golden Disc stage order / category days [TO-FILL 2027-01-09]
7. P2+P6 Seollal train ticket dates [TO-FILL 2027-01-10] (two places)
8. P3 Golden Disc results [TO-FILL 2027-01-10]
9. P4 KBL times/results [TO-FILL 2027-01-10]
10. P4 V-League final schedule [TO-FILL 2027-01-10]

## Items needing a coordinator decision

1. **Q140 is now an IT→KO exercise** ('Il festival va da venerdì a
   domenica. → ___', key Korean). Q137–139 are KO→IT with Italian
   keys. Parallel to W53 ko-it; deliberate, flagged.
2. P6 glosses shortened to fit (연납 anticipato / 연세액 tassa /
   급여 paga); all four headwords kept in each gloss.
3. Masthead pairing badge line added under the Korean tagline;
   freeze diff adjudicated above.

## Files

- `2027-w01-ko-it.text.md` (40,607 B, 563 items)
- `Lucerna-VOL11.pdf` (slimmed print, 658,696 B)
- `Lucerna-VOL11-web.pdf` (slimmed web, 1,204,604 B)
- `ABSTRACT.txt` (Italian, 456 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `textmd.py`,
  `check_core.py`, `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-it/` — map.json (244 entries),
  apply_map.py, fix1–fix4 scripts, run/render/gate logs, freeze/p8/
  occlusion/boxtitle/spill/style/edge outputs, raw renders,
  core-copies/ (core KIT, proofreads, core text.md moved out of the
  edition dir).
