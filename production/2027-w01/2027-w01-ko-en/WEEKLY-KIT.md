# WEEKLY KIT — 2027-w01-ko-en (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows. No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (round-3 independent FINAL, 2026-12-28; core four SHA
recomputed before work and matched the dispatch exactly). Only the
explanation layer was translated to English; all Korean target content
(articles, headlines, stems, keys, facts, captions, model text, TO-FILL
markers) is byte-identical to the core except the three sanctioned
translation keys Q137–139 and the Q140 stem direction change. Reference
edition: 2026-w53-ko-en KIT (Build/repro + Measurements followed).
Trend research: core's `hidden_files/w01/trend-ko.md` (self-research
2026-12-28, full source URLs there).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green `#37402f`,
  olive `#46581f`, goose-yellow `#f6e08e`; Noto Serif/Sans CJK KR (Korean),
  Newsreader (Latin explanation layer, `_D5_READER = "latin"`); no SC face
  remains (0 Han ideographs on reader surfaces).
- Masthead: `Lucerna` (UnifrakturMaguntia), top line carries `Every week`;
  foot line (visible pairing badge):
  `Lucerna　KOREAN WEEKLY VOL.11　Korean text　English explanations`;
  page line: `Page {n} of 8`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from the registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 printed PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; English is the explanation layer only)

- **P1 표지 (A2)** — Hongcheon/Pyeongchang ice festivals Fri Jan 8,
  Hwacheon Sat Jan 9; word 얼음낚시; calendar, contents, briefs, quiz 7–10.
- **P2 생활 (A2)** — Sohan Jan 5 23:10, light festivals ending Jan 10,
  Seollal Feb 7 and train tickets, weather outlook 40/40/20, ice safety.
- **P3 문화 (A2→B1)** — 41st Golden Disc Hanoi Jan 9–10, 22 acts, hosts,
  popularity vote closed Jan 3, promise follow-up, weekend culture.
- **P4 스포츠 (B1)** — KBL all week, weekend three games a day, V-League
  women Jan 7–10, ice sport and safety.
- **P5 청년 (B1)** — jeongsi applications Jan 4–7 (three choices),
  Samsung Jan 5 noon, LG Jan 6 01:00, CES Jan 6–9, New Year plans.
- **P6 깊이 읽기 (B2)** — car-tax prepay chart (Jan 4.58%, Mar 3.77%,
  Jun 2.50%, Sep 1.25%), year-end tax settlement Jan 15, Seollal trains,
  festival prices.
- **P7 말 공부** — A2 date -에, B1 -부터 -까지, B2 -회/-팀; error clinic;
  pattern -기 전에; disclosed editor's-example letter; 8 verbatim quotes
  with English translations; VOL.12 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 English keys; Q140 EN→KO) / matching / dialogue /
  writing (model 154 chars) + all 150 answers with English notes.

## Translation scope

- English: glosses (`Note — ` prefix), exercise instructions and type
  names, box-title and band glosses, furniture, foot/page lines,
  P7 quote translations, error-clinic and pattern notes, reader-letter
  disclosures, And-you prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching
  paragraphs, example letter, model text, TO-FILL markers and
  surrounding wording, section heads, box titles' Korean part,
  exercise instruction glosslines.
- Map: 253 entries / 487 literal replacements, count-verified two-phase
  (`scratch-fanout-ko-en/map.json` + `apply_map.py` + `translations.py`).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-en`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-en`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock
only; 2s foreground poll under high concurrency).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-en 2027-w01-ko-en.text.md \
  "Lucerna Korean Weekly VOL.11 — ice festivals · Sohan · Golden Disc"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2027-w01/core-ko \
  --core-svg ../production/2027-w01/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2027-w01/core-ko/svg \
  --edition-svg ../production/2027-w01/2027-w01-ko-en/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150
python p8.py compare --core-p8 <core>/svg/p8-siheom.svg \
  --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python occlusion_audit.py <edition>/svg/ --core <core>/svg
python boxtitle_check.py <edition> --json-dir <scratch>
python spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py   # in edition dir
```

## Measurements (2026-12-28, final build)

- Core (recomputed, matches dispatch/FINAL): text 39,915 B
  `18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
  print 788,312 B
  `71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78`;
  web 1,502,737 B
  `296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0`;
  ABSTRACT 350 B
  `2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8`.
- Edition print PDF (slimmed): 658,642 B (<1MB),
  sha256 `12ad655cba541a1d07bdb4079902a457cd29640635c30d30f65ddf09b959b56c`.
  Raw render 8,458,701 B → flate_to_jpeg q80 → font_dedup 658,642 B.
- Edition web PDF (slimmed): 1,204,745 B (<7MB),
  sha256 `2f357b632b2ccbd321db965b11c18b3eb25c81fda9f2590f277d299f15a2715a`.
  Raw 2,204,236 B → flate_to_jpeg q80 1,204,745 B.
- pdftotext print = web byte-identical, 50,386 B (>0); raw vs slimmed
  print text byte-identical. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000081, web max 0.000303 (both ≤0.0005).
- text.md: 40,241 B, 562 items, pages 1–8,
  sha256 `f18404d6b835faa551e4cc49b5fecfccad9784b449a2ce680f4b384c18a355b7`.
  0 Han ideographs, 0 U+FFFD, 11 TO-FILL markers.
- ABSTRACT.txt: 438 B, English single line, no ASCII double quotes,
  sha256 `b5b9121b59b73e2ebd89f8eef68e48232ae99c1bc9c8421cdf671b8d6b1e7309`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type Sentence completion 48, Multiple choice 52, Vocabulary
  matching 16, Cloze choice 13, Sentence building 8, Sentence
  transformation 4, True or false 4, Translation 4, Writing 1;
  model 154 chars.
- Flow ends (final build): P1 headline 1706/1828, weekend 2212/2290,
  quiz 2491/2540; P2 feature 1226/1540, ex 2309/2580; P3 feature
  826/1560, ex 2146/2580; P4 feature 1008/1180, ex 2053/2580;
  P5 feature 1239/1560, ex 2255/2580; P6 feature 1130/1180,
  ex 2165/2580; P7 a2 1023, b1 1053, b2 1056 (bottom 1560),
  col3 1715.3, teaser 2457.3; P8 ex 403/1252, keys 2366/2540.
  Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
- P8 last answer baseline: 1886.19 pt (page height 2025 pt, footer
  baseline 1968 pt; Q150 itself at 1762.86 pt). P8 answer min font
  9.975pt (floor 9.75pt); whole-doc min 9.975pt (P8); p1–p4/p7 11.625,
  p5–p6 12.75 (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print + web): Newsreader, Noto Serif/Sans CJK KR,
  UnifrakturMaguntia only — no SC face, no tofu. D2 boundaries checked
  in cards + pdftotext (`(DDP)의`, `KBL`, `CES는`, `25,000원` —
  spaces intact, no abutment).

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 5 chars, all on P7, Korean words quoted
  inside English clinic/pattern notes (날/에/기/팀/전) — adjudicated
  legitimate; removed CJK is the Chinese explanation layer (Hangul-only
  removed strings are gloss-prefix fragments/re-wraps only); added
  Latin strings 478, all map values / re-wraps / composed answer lines.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 97 titles (core 98; one English title not
  classified by the tool), 1079 body lines, **0 DEFECT / 0 OBSERVE /
  0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (403 OBSERVE, adjudicated
  non-spill).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0; dates verified (Jan 3 Sun … Jan 10 Sun, Jan 15 Fri,
  Jan 16 Sat, Jan 20 Wed, Jan 31 Sun, Feb 1 Mon, Feb 5 Fri, Feb 7 Sun,
  Feb 9 Tue; `date -d` Asia/Seoul).
- `check_gloss.py`: gloss fails **0**.
- Leakage scan: 0 hits for 译注 / VOL.10 / 2026-w53 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko in print text;
  Han ideographs 0; TO-FILL exactly 11.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; TO-FILL markers sit cleanly in flow.

## TO-FILL (carried from core, 11 markers / 10 items, wording unchanged)

1. P2 Inje ice-fish festival go/no-go [TO-FILL 2027-01-04]
2. P5 Samsung announcement contents [TO-FILL 2027-01-05]
3. P5 LG announcement contents [TO-FILL 2027-01-06]
4. P2 weekend short-term forecast [TO-FILL 2027-01-08]
5. P3 Golden Disc Korean broadcast channel [TO-FILL 2027-01-09]
6. P3 Golden Disc stage order / category dates [TO-FILL 2027-01-09]
7. P2+P6 Seollal train booking dates [TO-FILL 2027-01-10] (2 markers)
8. P3 Golden Disc winners [TO-FILL 2027-01-10]
9. P4 KBL times/results [TO-FILL 2027-01-10]
10. P4 V-League final schedule [TO-FILL 2027-01-10]

## Items needing a coordinator decision

1. **Q140 is now an EN→KO exercise** ('The festival runs from Friday to
   Sunday. → ___', key Korean). Q137–139 are KO→EN with English keys.
   Parallel to W53 ko-en; deliberate, flagged.

## Files

- `2027-w01-ko-en.text.md` (40,241 B, 562 items)
- `Lucerna-VOL11.pdf` (slimmed print, 658,642 B)
- `Lucerna-VOL11-web.pdf` (slimmed web, 1,204,745 B)
- `ABSTRACT.txt` (English, 438 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `textmd.py`,
  `check_core.py`, `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-en/` — map.json (253 entries),
  translations.py, apply/build/render/gate logs, freeze/p8/occlusion/
  boxtitle/spill outputs, raw renders, core-copies/ (core KIT,
  proofreads, FIX-LOG, core text.md/PDFs/ABSTRACT moved out of the
  edition dir).
