# WEEKLY KIT — 2027-w01-ko-de (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** round-2 independent proofread NOT FINAL (7 German-layer defects)
fixed 2026-12-28 (`FIX-LOG.md`), rebuilt, all gates green; **not final** —
a fresh full independent proofreading round follows (SOP §8). No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (round-3 independent FINAL, zero findings, 2026-12-28;
core four SHA recomputed before work and matched the dispatch exactly).
Only the explanation layer was translated to German (native rewrite,
concise); all Korean target content (articles, headlines, stems, keys,
facts, captions, model text, TO-FILL markers) is byte-identical to the
core except the three sanctioned translation keys Q137–139 and the Q140
stem direction change. Reference edition: 2026-w53-ko-de (same pairing,
Build/repro + Measurements followed, German furniture/type names kept).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean
  core, KR face), Newsreader (Latin explanation layer,
  `_D5_READER = "latin"`); no SC face remains (0 Han ideographs on reader
  surfaces).
- Masthead: `Lucerna` (UnifrakturMaguntia), top line carries `Jede Woche`;
  foot line (visible pairing badge):
  `Lucerna　KOREANISCHE WOCHENZEITUNG VOL.11　Koreanischer Text　Deutsche Erklärungen`;
  page line: `Seite {n} von 8`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 printed PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; German is the explanation layer only)

- **P1 표지 (A2)** — ice festivals Hongcheon/Pyeongchang Fri Jan 8,
  Hwacheon Sat Jan 9; word 얼음낚시; calendar, contents, briefs, quiz 7–10.
- **P2 생활 (A2)** — Sohan Jan 5 23:10, light festivals ending Jan 10,
  Seollal train tickets, weather 40/40/20, ice safety, DDP photo.
- **P3 문화 (A2→B1)** — 41st Golden Disc Awards Jan 9–10 Hanoi, 22 acts,
  promise follow-up, weekend culture calendar.
- **P4 스포츠 (B1)** — KBL all week, women's V-League Jan 7–10, ice
  sports, winter safety.
- **P5 청년 (B1)** — jeongsi applications Jan 4–7, Samsung Jan 5 12:00 KST,
  LG Jan 6 01:00 KST, CES Jan 6–9 local, new-year plans week two.
- **P6 깊이 읽기 (B2)** — car-tax prepayment chart (Jan 4.58% / Mar 3.77% /
  Jun 2.50% / Sep 1.25%), year-end tax settlement Jan 15, Seollal tickets,
  festival prices.
- **P7 말 공부** — A2 date -에, B1 -부터-까지, B2 -회/-팀; error clinic;
  pattern -기 전에; disclosed editor's-example letter; 8 verbatim quotes
  with German translations; VOL.12 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 German keys; Q140 DE→KO) / matching / dialogue /
  writing (model 154 chars) + all 150 answers with German notes.

## Trend & fact sources

Core trend research: `hidden_files/w01/trend-ko.md` (self-research
2026-12-28, full source URLs there). Weekdays re-verified by builder
`TZ='Asia/Seoul' date -d`: Jan 3 Sun, Jan 4 Mon – Jan 10 Sun, Jan 15 Fri,
Jan 16 Sat, Jan 19 Tue, Jan 20 Wed, Jan 24 Sun, Jan 31 Sun, Feb 1 Mon,
Feb 5 Fri, Feb 6 Sat, Feb 7 Sun, Feb 9 Tue — all as printed. No new facts
introduced in the German layer.

## Translation scope

- German: glosses (`Anm. — ` prefix), exercise instructions and type
  names, box-title and band glosses, furniture, foot/page lines, P7 quote
  translations, error-clinic and pattern notes, reader-letter disclosures,
  And-you prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching paragraphs,
  example letter, model text, TO-FILL markers and surrounding wording,
  section heads, box titles' Korean part, exercise instruction glosslines.
- Map: 255 entries / 488 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-de/map.json` + `apply_map.py` + `translations.py`;
  core + map reproduces the edition `.py` files byte-identical, verified).
  Self-proofread fixes folded into the map: P2 date-card
  `Hongcheon/Pyeongchang: 8. Jan.` → `Hongcheon + Pyeongchang: 8. Jan.`
  (slash form was dropped by textmd.py path guard; items 561 → 562),
  소한 gloss `Sohan` → `kleine Kälte` (P1/P2), 대상 gloss `Ziel` →
  `betroffen` (P6). Whole issue rebuilt and re-rendered after the fixes,
  all gates re-run.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-de`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-de`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock
only; 1s foreground poll under high concurrency; stale rule owner
>30 min + pid dead).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-de 2027-w01-ko-de.text.md \
  "Lucerna Koreanische Wochenzeitung VOL.11 — Eisfeste · Sohan · Golden Disc"
sh <scratch>/render_driver2.sh      # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2027-w01/core-ko \
  --core-svg ../production/2027-w01/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2027-w01/core-ko/svg \
  --edition-svg ../production/2027-w01/2027-w01-ko-de/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-28, final build)

- Core (recomputed, matches FINAL report): text 39,915 B
  `18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
  print 788,312 B
  `71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78`;
  web 1,502,737 B
  `296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0`;
  ABSTRACT 350 B
  `2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8`.
- Edition text.md: 40,482 B, 562 items, pages 1–8,
  sha256 `c6063ef428396032970b85b01bfeeeba5d120859b9ed267feb7606b9e3214c97`.
  0 Han ideographs, 0 U+FFFD, 11 TO-FILL markers.
- Edition print PDF (slimmed): 531,136 B (<1MB),
  sha256 `7abec8aa758862ec8b73555e32e02a905e401c4acb761eda19a6e1e60f250c39`.
  Raw render 8,464,218 B → flate_to_jpeg q80 → font_dedup 664,164 B.
- Edition web PDF (slimmed): 1,210,901 B (<7MB),
  sha256 `2225b6aee275aeecafc7af6123a080fd6967cd0e32edbbc39d38fdd72d829f28`.
  Raw 2,210,294 B → flate_to_jpeg q80 1,210,803 B.
- ABSTRACT.txt: 547 B, German single line, no ASCII double quotes,
  sha256 `2268d9dc55e5ca9c5f23feaebd96af6cbee880d2c533c14a84901e504fedd129`.
- pdftotext print = web byte-identical, 51,278 B (>0); raw vs slimmed
  print and web text byte-identical. Raster mean-abs diff raw vs slimmed
  at 100dpi: print max 0.000081, web max 0.000303 (both ≤0.0005).
  Both PDFs 8 pages, 1462.5×2025 pt.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Sätze vervollständigen 48, Multiple Choice 52, Wörter
  zuordnen 16, Lückentext (Auswahl) 13, Sätze bilden 8, Sätze
  umformen 4, Richtig oder falsch 4, Übersetzen 4, Schreiben 1;
  model 154 chars.
- Flow ends (final build): P1 headline 1706/1828, weekend 2212/2290,
  quiz 2491/2540; P2 feature 1226/1540, ex 2309/2580; P3 feature
  826/1560, ex 2146/2580; P4 feature 1008/1180, ex 2053/2580;
  P5 feature 1239/1560, ex 2255/2580; P6 feature 1130/1180,
  ex 2165/2580; P7 a2 1023, b1 1053, b2 1056 (bottom 1560),
  col3 1770.84, teaser 2512.84; P8 ex 403/1252, keys 2442/2540.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1887.41 pt (page height 2025 pt, footer
  baseline 1968 pt). P8 answer min font 9.975pt (floor 9.75pt);
  whole-doc min 9.975pt (P8); p1–p4/p7 11.625, p5–p6 12.75
  (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print + web): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face, no tofu. D2 boundaries checked
  in cards + pdftotext (`(DDP)의`, `KBL 경기`, `V리그`, `CES 2027`,
  `25,000원` — spaces intact, no abutment).
- Render lock: two claims, both own lock released (MemAvailable
  1606 / 501 MB at claim); one 20-min wait timed out behind a stale
  lock (owner pid dead, >30 min) which was then cleared per stale rule
  before the second claim; no live holder's lock touched.

## Gate results (final build; re-run in full after gloss fixes, same values)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 5 chars, all on P7, Korean words quoted
  inside German clinic/pattern notes (날/에/기/팀/전) — adjudicated
  legitimate; removed CJK is the Chinese explanation layer; added
  added Latin strings 481, all map values / re-wraps / composed answer lines.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 97 titles, 1076 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (400 OBSERVE, adjudicated
  non-spill).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0. `check_gloss.py`: gloss fails **0**.
- Dates verified `TZ='Asia/Seoul' date -d` (see Trend & fact sources).
- Leakage scan: 0 hits for 译注 / VOL.10 / 2026-w53 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko in text.md + ABSTRACT;
  Han ideographs 0; TO-FILL exactly 11.
- Visual: all 8 cards viewed (changed pages P1/P2/P6 re-viewed after
  gloss fixes) — no overflow, overlap, truncation, wrong image, or
  footer intrusion; TO-FILL markers sit cleanly in flow.

## TO-FILL (carried from core, 11 printed markers = 10 items, wording unchanged)

1. P2 Inje ice-festival decision [TO-FILL 2027-01-04]
2. P5 Samsung announcement contents [TO-FILL 2027-01-05]
3. P5 LG announcement contents [TO-FILL 2027-01-06]
4. P2 weekend short-term forecast [TO-FILL 2027-01-08]
5. P3 Golden Disc Korean broadcast channel [TO-FILL 2027-01-09]
6. P3 Golden Disc stage order / category days [TO-FILL 2027-01-09]
7. P2+P6 Seollal train-ticket booking date [TO-FILL 2027-01-10]
8. P3 Golden Disc winners [TO-FILL 2027-01-10]
9. P4 KBL times/results [TO-FILL 2027-01-10]
10. P4 V-League final schedule [TO-FILL 2027-01-10]

## Items needing a coordinator decision

1. **Q140 is now a DE→KO exercise** ('Von Freitag bis Sonntag dauert
   das Fest. → ___', key Korean). Q137–139 are KO→DE with German keys.
   Parallel to W53 ko-de; deliberate, flagged.
2. Render-lock stale incident (fr-de owner pid dead from 13:01 UTC,
   cleared after the 30-min stale line at 13:32 UTC) — no edition
   content affected; flagged for the coordinator's lock hygiene.

## Files

- `2027-w01-ko-de.text.md` (40,482 B, 562 items)
- `Lucerna-VOL11.pdf` (slimmed print, 531,136 B)
- `Lucerna-VOL11-web.pdf` (slimmed web, 1,210,901 B)
- `ABSTRACT.txt` (German, 547 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `textmd.py`,
  `check_core.py`, `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-de/` — map.json (255 entries),
  translations.py, apply_map.py, render drivers, run/render/gate logs,
  freeze/p8/occlusion/boxtitle/spill outputs, raw renders,
  core-copies/ (core KIT, proofreads, FIX-LOG, core text.md moved out
  of the edition dir).
