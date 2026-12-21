# WEEKLY KIT — 2026-w53-ko-de (fan-out from core-ko, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); independent round 2 NOT FINAL (1 problem:
P5 입춘 gloss `Frühling`); fix round 3 applied (`fix-round3.md`,
self-check `proofread-round3-self.md`); **not final** — a fresh full
independent proofreading round follows. No insert, no commit, no push, no
index.json change (per brief).

Fan-out of core-ko (round-4 independent FINAL, 2026-12-21; core four SHA
recomputed before work and matched the FINAL report exactly). Only the
explanation layer was translated to German (native rewrite, concise);
all Korean target content (articles, headlines, stems, keys, facts,
captions, model text, TO-FILL markers) is byte-identical to the core
except the three sanctioned translation keys Q137–139 and the Q140 stem
direction change. Reference editions: 2026-w53-ko-en (same family,
Build/repro + Measurements followed) and 2026-w53-es-de (German
furniture wording).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Newsreader (Latin explanation layer, `_D5_READER = "latin"`); no SC face
  remains (0 Han ideographs on reader surfaces).
- Masthead: `Lucerna` (UnifrakturMaguntia), top line carries `Jede Woche`;
  foot line (visible pairing badge):
  `Lucerna　KOREANISCHE WOCHENZEITUNG VOL.10　Koreanischer Text　Deutsche Erklärungen`;
  page line: `Seite {n} von 8`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 printed PD/CC0 files as core (see `assets/CREDITS.md`);
  `assets/flu.jpg` copied but not printed, as in the core.
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; German is the explanation layer only)

- **P1 표지 (A2)** — Bosingak bell 33 strikes Thu night, first sun Fri
  7:31 at Ganjeolgot, three-day break; Lotte fireworks 28,000, Gayo
  Daejejeon 37 acts; calendar, contents, word 제야, briefs, quiz 7–10.
- **P2 생활 (A2)** — sunrise times, Seoul midnight map, Sinjeong vs
  Seollal/tteokguk, weather outlook 40/40/20, crowd safety, DDP photo.
- **P3 문화 (A2→B1)** — six year-end broadcasts Dec 29–31, MBC Gayo
  Daejejeon, SBS Gayo Daejeon two-night promise, concerts.
- **P4 스포츠 (B1)** — 농구영신 Anyang KGC vs Seoul Samsung Dec 31 21:30,
  CGV Yongsan viewing party 20:30, New Year V-League, winter safety.
- **P5 청년 (B1)** — Stray Kids Gocheok Jan 1–2, BTS live viewing
  Dec 29, diary/Mandalart, red sheep year + Trend Korea 2027 outlook,
  Golden Disc voting deadline Jan 3.
- **P6 깊이 읽기 (B2)** — numbers changing Jan 1 (minimum wage 10,700,
  pension 10%), year-end tax settlement, crowd management 17 places,
  KDCA flu week 50, official-estimate bar chart.
- **P7 말 공부** — A2 weekday/date -에, B1 -부터 -까지, B2 -번/-회;
  error clinic; pattern -기 전에; disclosed editor's-example letter;
  8 verbatim quotes with German translations; VOL.11 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 German keys; Q140 DE→KO) / matching /
  dialogue / writing (model 161 chars) + all 150 answers with
  German notes.

## Translation scope

- German: glosses (`Anm. — ` prefix), exercise instructions and type
  names, box-title and band glosses, furniture, foot/page lines,
  P7 quote translations, error-clinic and pattern notes, reader-letter
  disclosures, And-you prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching
  paragraphs, example letter, model text, TO-FILL markers and
  surrounding wording, section heads, box titles' Korean part,
  exercise instruction glosslines.
- Map: 250 entries / 486 literal replacements, count-verified
  two-phase (`scratch-fanout-ko-de/map.json` + `apply_map.py`), plus
  gloss-shortening fixes (P5 띠 gloss 3→2 lines restored the column
  cascade; P5 feature 1703→1550) and 4 German wording fixes in
  self-proofread (see `proofread-round1.md`). Fix round 3: P5 입춘
  gloss `Frühling` → `Frühlingsbeginn`, the gloss's four entries
  reordered to pack 2 lines (wording unchanged; see `fix-round3.md`).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-de`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ko-de`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock
only; 1s foreground poll under high concurrency).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w53-ko-de 2026-w53-ko-de.text.md \
  "Lucerna Koreanische Wochenzeitung VOL.10 — Silvesterglocke · erste Sonne · drei freie Tage"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL10-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2026-w53/core-ko \
  --core-svg ../production/2026-w53/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2026-w53/core-ko/svg \
  --edition-svg ../production/2026-w53/2026-w53-ko-de/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-21, final build)

- Core (recomputed, matches FINAL report): text 40,171 B
  `6ee08fe7d62c35ad77ddd6a69b4185527940c48c894ae0b77aa03a5eee18ff54`;
  print 790,098 B
  `6f74232f6a40a259f2ed7e39e80bcb2229153a43d6da9ed774e4cddc6c2bfade`;
  web 1,538,824 B
  `a16e7957f5c6e0576fabd6e87054134ed94ec2f77a062d3d96c350361e5b5596`;
  ABSTRACT 348 B
  `c8322f52cd1fca4cc66a6b6c632c7efc97225c8ebd1298ac1d65b9cf13c9f846`.
- Edition print PDF (slimmed): 658,593 B (<1MB),
  sha256 `0bbff7ffb74d562056334e1382b2fa89c9e3a2684e6983c44196b89ec2c2c608`.
  Raw render 9,093,124 B → flate_to_jpeg q80 → font_dedup 658,593 B.
- Edition web PDF (slimmed): 1,233,593 B (<7MB),
  sha256 `1f09ac7f5c75891b833d1f2de3220e0f25405efdacfa8fe501bc42b89dd24480`.
  Raw 2,325,548 B → flate_to_jpeg q80 1,233,593 B.
- pdftotext print = web byte-identical, 51,546 B (>0); raw vs slimmed
  print text byte-identical. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000081, web max 0.000289 (both ≤0.0005).
- text.md: 40,568 B, 1,143 lines, 562 items, pages 1–8,
  sha256 `65c9d44e2d0eab1f6f13b2bb1b497812b5592eb8bae27263d1023116441f1ae7`.
  0 Han ideographs, 0 U+FFFD, 14 TO-FILL markers.
- ABSTRACT.txt: 551 B, German single line, no ASCII double quotes,
  sha256 `27808ff452cf6eb3f81a5cab199380f68e2f2abf4e10a7173a53458d51f2ed84`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Sätze vervollständigen 48, Multiple Choice 52, Wörter
  zuordnen 16, Lückentext (Auswahl) 13, Sätze bilden 8, Sätze
  umformen 4, Richtig oder falsch 4, Übersetzen 4, Schreiben 1;
  model 161 chars.
- Flow ends (final build): P1 headline 1765/1828, weekend 2212/2290,
  quiz 2491/2540; P2 feature 1535/1540, ex 2309/2580; P3 feature
  1485/1560, ex 2113/2580; P4 feature 1084/1180, ex 2053/2580;
  P5 feature 1550/1560, ex 2255/2580; P6 feature 1168/1180,
  ex 2194/2580; P7 a2 1023, b1 1116, b2 1056 (bottom 1560),
  teaser 2512.84; P8 ex 531/1252, keys 2471/2540.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1896.64 pt (page height 2025 pt, footer
  baseline 1968 pt). P8 answer min font 9.98pt (floor 9.75pt);
  whole-doc min 9.98pt (P8); p1–p4/p7 11.62, p5–p6 12.75
  (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print + web): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face, no tofu. D2 boundaries checked
  in cards + pdftotext (`(DDP)의`, `CGV와`, `BTS 월드`, `ROI 같은` —
  spaces intact, no abutment).
- Render lock: four claims, all own lock released (MemAvailable
  818 / 504 / 1823 / 1227 MB at claim); no other holder's lock touched.

## Gate results (final build; re-run in full after fix round 3, same values)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 5 chars, all on P7, Korean words quoted
  inside German clinic/pattern notes (날/에/기/번/전) — adjudicated
  legitimate; removed CJK is the Chinese explanation layer; added
  Latin strings 473, all map values / re-wraps / composed answer lines.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 77 titles, 1005 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (387 OBSERVE, adjudicated
  non-spill).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0. `check_gloss.py`: gloss fails **0** (article-level gloss
  occurrence; the -번/-회 gloss is written without leading hyphens so
  the checker parses the Korean headwords).
- Dates verified `TZ='Asia/Seoul' date -d`: Dec 28 Mon … Jan 3 Sun,
  Jan 9 Sat, Jan 10 Sun, Jan 15 Fri, Feb 4 Thu, Feb 7 Sun.
- Leakage scan: 0 hits for 译注 / VOL.9 / 2026-w52 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko / English explanations
  in print text; Han ideographs 0; TO-FILL exactly 14.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; TO-FILL markers sit cleanly in flow.

## TO-FILL (carried from core, 14 markers, wording unchanged)

1. P2 sunrise final table [TO-FILL 2026-12-31]
2. P2 DDP countdown start time [TO-FILL 2026-12-31]
3. P2 sunrise short-term forecast [TO-FILL 2026-12-29]
4. P3 award winners/results [TO-FILL 2026-12-31]
5. P3 SBS entertainment-award start time [TO-FILL 2026-12-30]
6. P3 SBS drama-award start time [TO-FILL 2026-12-31]
7. P3 MBC Gayo Daejejeon stage order [TO-FILL 2026-12-31]
8. P3 SBS Gayo Daejejeon two-night stage results [TO-FILL 2026-12-25]
9. P3 KBS entertainment-award MC confirmation [TO-FILL 2026-12-26]
10. P4 basketball result [TO-FILL 2026-12-31]
11. P4 V-League official matchups/times [TO-FILL 2027-01-01]
12. P5 BTS live-viewing remaining seats [TO-FILL 2026-12-29]
13. P6 monthly-rent tax credit / tax-law promulgation [TO-FILL 2026-12-31]
14. P6 KDCA flu week 51 numbers [TO-FILL 2026-12-24]

## Items needing a coordinator decision

1. **Q140 is now a DE→KO exercise** ('Von Freitag bis Sonntag sind
   drei Tage frei. → ___', key Korean). Q137–139 are KO→DE with
   German keys. Parallel to ko-en; deliberate, flagged.
2. `assets/flu.jpg` remains unprinted in the edition dir, as in the
   core; deletion not authorised, coordinator to decide.
3. 입춘 gloss: independent round 2 ruled `Frühling` misleading;
   fix round 3 restored `Frühlingsbeginn` and reordered the gloss's
   four entries to keep 2 lines (wording unchanged). Resolved,
   pending the fresh independent round.

## Files

- `2026-w53-ko-de.text.md` (40,568 B, 562 items)
- `Lucerna-VOL10.pdf` (slimmed print, 658,593 B)
- `Lucerna-VOL10-web.pdf` (slimmed web, 1,233,593 B)
- `ABSTRACT.txt` (German, 551 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`,
  `proofread-round2-independent.md`, `fix-round3.md`,
  `proofread-round3-self.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `textmd.py`,
  `check_core.py`, `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-de/` — map.json (250 entries),
  translations.py, fix scripts, apply/build/render/gate logs,
  freeze/p8/occlusion/boxtitle/spill outputs, raw renders,
  core-copies/ (core KIT, proofreads, core text.md moved out of the
  edition dir).
