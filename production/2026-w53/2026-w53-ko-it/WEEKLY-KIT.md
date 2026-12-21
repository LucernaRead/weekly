# WEEKLY KIT — 2026-w53-ko-it (fan-out from core-ko, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows. No insert, no commit, no push, no index.json
change (per brief). Excerpt seed: ko family seed not yet fixed; the
publisher applies the race rule at insert time (first landed edition seeds
from the core P1 headline sentence). This builder does not publish.

Fan-out of core-ko (round-4 independent FINAL, 2026-12-21; core four SHA
recomputed before work and matched the FINAL report exactly). Only the
explanation layer was translated to Italian (native rewrite, concise);
all Korean target content (articles, headlines, stems, keys, facts,
captions, model text, TO-FILL markers) is byte-identical to the core
except the three sanctioned translation keys Q137–139, the Q140 stem
direction change, and the added masthead pairing badge line. Reference
editions: 2026-w53-ko-de (same family, Build/repro + Measurements
followed) and 2026-w53-es-it (Italian furniture wording).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Newsreader (Latin explanation layer, `_D5_READER = "latin"`); no SC face
  remains (0 Han ideographs on reader surfaces).
- Masthead: `Lucerna` (UnifrakturMaguntia), top line carries
  `Ogni settimana`; visible pairing badge under the Korean tagline:
  `TESTI IN COREANO　　　　SPIEGAZIONI IN ITALIANO` (wide full-width gap so
  the moth on the rule below does not strike the text); footer (tables.py
  furniture it/ko): `Lucerna　SETTIMANALE COREANO VOL.10　TESTI IN COREANO　SPIEGAZIONI IN ITALIANO`;
  page line: `Pagina {n} di 8`; gloss prefix `Nota — `.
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

## Contents (same as core-ko; Italian is the explanation layer only)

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
  8 verbatim quotes with Italian translations; VOL.11 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Italian keys; Q140 IT→KO) / matching /
  dialogue / writing (model 161 chars) + all 150 answers with
  Italian notes.

## Translation scope

- Italian: glosses (`Nota — ` prefix), exercise instructions and type
  names (Completare frasi 48, Scelta multipla 52, Abbinare parole 16,
  Cloze (scelta) 13, Formare frasi 8, Trasformare frasi 4, Vero o falso 4,
  Traduci 4, Scrivi 1 — es-it convention), box-title and band glosses,
  furniture, foot/page lines, masthead badge, P7 quote translations,
  error-clinic and pattern notes, reader-letter disclosures, And-you
  prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching
  paragraphs, example letter, model text, TO-FILL markers and
  surrounding wording, section heads, box titles' Korean part,
  exercise instruction glosslines.
- Map: 251 entries / 487 literal replacements, count-verified
  two-phase (`scratch-fanout-ko-it/map.json` + `apply_map.py`), plus
  fix scripts: P5 gloss shortening (띠 gloss dropped the 제시하다 entry
  to pack 2 lines and restore the column cascade, feature 1703→1550;
  입춘 kept as `inizio primavera`), P7 box title
  `Struttura della settimana` → `Struttura settimanale` (boxtitle
  DEFECT +24.0px), masthead badge gap widened twice so the moth does
  not strike the badge text. Whole issue rebuilt/re-rendered after
  each fix; gates re-run in full on the final build.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ko-it`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ko-it`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock
only; 5s foreground poll under high concurrency).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2026-w53-ko-it 2026-w53-ko-it.text.md \
  "Lucerna Settimanale coreano VOL.10 — Campana di San Silvestro · primo sole · tre giorni liberi"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL10.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL10-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2026-w53/core-ko \
  --core-svg ../production/2026-w53/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2026-w53/core-ko/svg \
  --edition-svg ../production/2026-w53/2026-w53-ko-it/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python style_check.py <edition>/Lucerna-VOL10.pdf <edition>/svg
python pdf_edge_scan.py <edition>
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
- Edition print PDF (slimmed): 652,204 B (<1MB),
  sha256 `ad88ea9bdbcd59c99e327123f4f771ed07b4db73e3d073f52affa4b3539b7109`.
  Raw render 9,086,574 B → flate_to_jpeg q80 → font_dedup 652,204 B.
- Edition web PDF (slimmed): 1,227,012 B (<7MB),
  sha256 `400d4a479ff861e8f4f2a0cc1813a2b90d7be41df72e28607eb6cd1efad9a28e`.
  Raw 2,318,967 B → flate_to_jpeg q80 1,227,012 B.
- pdftotext print = web byte-identical, 51,387 B (>0); raw vs slimmed
  print text byte-identical. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000081, web max 0.000289 (both ≤0.0005).
- text.md: 40,599 B, 563 items, pages 1–8,
  sha256 `0cb4ff39eba69917b3f261d19e27df1c82a297235ed8cab5f1205ce17ace22ae`.
  0 Han ideographs, 0 U+FFFD, 14 TO-FILL markers.
- ABSTRACT.txt: 477 B, Italian single line, no ASCII double quotes,
  sha256 `4eefbcf65a3e42f3b98e242b83f9b75b5edafeeb7b51e9e16aa12ae8909ccac6`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  model 161 chars.
- Flow ends (final build): P1 headline 1765/1828, weekend 2212/2290,
  quiz 2491/2540; P2 feature 1535/1540, ex 2309/2580; P3 feature
  1485/1560, ex 2113/2580; P4 feature 1084/1180, ex 2053/2580;
  P5 feature 1550/1560, ex 2255/2580; P6 feature 1168/1180,
  ex 2194/2580; P7 a2 1023, b1 1116, b2 1056 (bottom 1560),
  teaser 2457.32; P8 ex 531/1252, keys 2413/2540.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1897.76 pt (page height 2025 pt, footer
  baseline 1968 pt). P8 answer min font 9.98pt (floor 9.75pt);
  whole-doc min 9.98pt (P8); p1 11.25 (masthead badge), p2–p4/p7
  11.62, p5–p6 12.75 (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print + web, all embedded/subset): Newsreader,
  Noto Serif/Sans CJK KR, UnifrakturMaguntia only — no SC face, no
  tofu. D2 boundaries checked in cards + pdftotext (`(DDP)의`, `CGV와`,
  `BTS 월드`, `ROI 같은` — spaces intact, no abutment).
- Render lock: four claims, all own lock released (MemAvailable
  1639 / 1462 / 2014 / 1241 MB at claim); no other holder's lock touched.

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 12 chars — 5 on P7, Korean words quoted
  inside Italian clinic/pattern notes (날/에/기/번/전), plus 7 U+3000
  full-width spaces in the masthead badge gap — adjudicated
  legitimate; removed CJK is the Chinese explanation layer; added
  Latin strings 468, all map values / re-wraps / composed answer lines.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra_count=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 77 titles, 1000 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (388 OBSERVE, adjudicated
  non-spill).
- `style_check.py`: rc 0, 8 pages, badge mismatches none.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0. `check_gloss.py`: gloss fails **0** (article-level gloss
  occurrence; the 번/회 gloss is written without leading hyphens so
  the checker parses the Korean headwords).
- Dates verified `TZ='Asia/Seoul' date -d`: Dec 24 Thu, 25 Fri, 26 Sat,
  28 Mon, 29 Tue, 30 Wed, 31 Thu; Jan 1 Fri, 2 Sat, 3 Sun, 9 Sat,
  10 Sun, 15 Fri; Feb 4 Thu, 7 Sun.
- Arithmetic rechecked: chart 21−11.5=9.5, 21+11.5+10.5=43; wage
  10,700−10,320=380, 380/10,320≈3.7%, 10,700×209=2,236,300.
- Leakage scan: 0 hits for 译注 / VOL.9 / 2026-w52 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko in print text; Han
  ideographs 0; TO-FILL exactly 14.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; captions match images (P1 Donghae
  sunrise CC0, P2 DDP CC0, P3 concert crowd CC0, P4 Siena arena PD
  and caption says so, P7 1893 Montreal rink PD, P8 Yongpyong ski
  CC0); TO-FILL markers sit cleanly in flow; masthead badge clear of
  the moth (crop checked).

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

1. **Q140 is now an IT→KO exercise** ('Da venerdì a domenica sono tre
   giorni liberi. → ___', key Korean). Q137–139 are KO→IT with
   Italian keys. Parallel to ko-de/ko-en; deliberate, flagged.
2. `assets/flu.jpg` remains unprinted in the edition dir, as in the
   core; deletion not authorised, coordinator to decide.
3. P5 띠 gloss dropped the 제시하다 entry (3 entries instead of core's
   4) to pack 2 lines; 입춘 kept exact as `inizio primavera`.
4. Masthead pairing badge line added under the Korean tagline (ko-de
   carries the pairing only in the footer); freeze diff adjudicated
   above.

## Files

- `2026-w53-ko-it.text.md` (40,599 B, 563 items)
- `Lucerna-VOL10.pdf` (slimmed print, 652,204 B)
- `Lucerna-VOL10-web.pdf` (slimmed web, 1,227,012 B)
- `ABSTRACT.txt` (Italian, 477 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `textmd.py`,
  `check_core.py`, `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-it/` — map.json (251 entries),
  translations.py, fix1–fix5 scripts, apply/build/render/gate logs,
  freeze/p8/occlusion/boxtitle/spill/style/edge outputs, raw renders,
  qc/ masthead crops, core-copies/ (core KIT, proofreads, core
  text.md moved out of the edition dir).
