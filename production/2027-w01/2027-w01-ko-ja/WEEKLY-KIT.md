# WEEKLY KIT — 2027-w01-ko-ja (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows. No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (round-3 independent FINAL, 2026-12-28; core four SHA
recomputed before work and matched the dispatch exactly). Only the
explanation layer was translated to native Japanese; all Korean target
content (articles, headlines, stems, keys, facts, captions, model text,
TO-FILL markers) is byte-identical to the core except the three
sanctioned translation keys Q137–139 and the Q140 stem direction change.
Predecessor agent (restart-interrupted) had copied the core and drafted
translations.py; this run validated/fixed it and completed the build.
Reference edition: 2027-w01-ko-en KIT (Build/repro + Measurements
followed). Trend research: core's `hidden_files/w01/trend-ko.md`
(self-research 2026-12-28, full source URLs there).

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`.
- CJK font layering (dual): Hangul core → Noto Serif/Sans CJK **KR**
  (TTC index 1); Japanese explanation Han/kana (sans and serif) →
  Noto Sans/Serif CJK **JP** (index 0); Latin → Newsreader. No SC/TC
  face remains (pdffonts print+web verified). JP runs measured kern-off
  (es-ja D-1 port); small-kana kinsoku added to wrap NO_START; D2
  trailing-space fix retained.
- Masthead: `Lucerna` (UnifrakturMaguntia), top line carries `毎週1号`;
  foot line (visible pairing badge):
  `Lucerna　韓国語週刊 VOL.11　LUCERNA KOREAN WEEKLY　韓国語本文　日本語解説`;
  page line: `第{n}ページ／全8ページ`.
- 8-page ladder: P1 표지 A2 / P2 생활 A2 / P3 문화 A2→B1 / P4 스포츠 B1 /
  P5 청년 B1 / P6 깊이 읽기 B2 / P7 말 공부 A2·B1·B2 / P8 시험과 답.
- 150 exercises (P1 10, P2–P6 18 each, P7 12, P8 38); levels A2 50 /
  B1 73 / B2 27; numbering continuous 1–150, P8 answers from registry.
  P8 writing key prints as `150. ✓ …` by design.
- Images: same 6 printed PD/CC0 files as core (see `assets/CREDITS.md`).
- Print PDF: CairoSVG render, slimmed (flate_to_jpeg q80 + font_dedup).
  Web PDF: `tools/webpdf.py`, slimmed (flate_to_jpeg q80), text layer
  byte-identical to print.

## Contents (same as core-ko; Japanese is the explanation layer only)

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
  with Japanese translations; VOL.12 preview.
- **P8 시험과 답 (38)** — timeline/general/reading/sentence-building/
  translation (Q137–139 Japanese keys; Q140 JA→KO) / matching / dialogue /
  writing (model 154 chars) + all 150 answers with Japanese notes.

## Translation scope

- Japanese: glosses (`訳注｜` prefix), exercise instructions and type
  names, box-title and band glosses, furniture, foot/page lines,
  P7 quote translations, error-clinic and pattern notes, reader-letter
  disclosures, And-you prompts, answer-key notes, ABSTRACT.txt.
- Korean (byte-identical to core): articles, headlines, stems, keys
  (except Q137–139), facts, captions and credits, P7 teaching
  paragraphs, example letter, model text, TO-FILL markers and
  surrounding wording, section heads, box titles' Korean part.
- Map: 259 translation entries; 520 literal replacements incl.
  structural edits (svglib JP faces/kinsoku/kern, check files),
  count-verified two-phase (`scratch-fanout-ko-ja/map.json` +
  `apply_map.py` + `translations.py` + `make_map.py`). Two predecessor
  values fixed before applying (mojibake 日曜日; redundant writing
  glossline). Boxtitle gate then shortened two P2 titles
  (今週のカレンダー / 旧正月の休み; map/translations synced).

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-ja`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-ja`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB gate, release own lock
only; 1s foreground poll under high concurrency).

```
python run.py                       # content*.py -> svg/, TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-ja 2027-w01-ko-ja.text.md \
  "Lucerna 韓国語週刊 VOL.11 — 氷の祭り・小寒・ゴールデンディスク"
sh <scratch>/render_driver.sh       # render.py (cards + print-raw) + webpdf.py (web-raw), lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
# gates (from weekly-git/tools/)
python freeze.py baseline --build ../production/2027-w01/core-ko \
  --core-svg ../production/2027-w01/core-ko/svg --out <scratch>/freeze-base
python freeze.py diff --core-svg ../production/2027-w01/core-ko/svg \
  --edition-svg ../production/2027-w01/2027-w01-ko-ja/svg --json <scratch>/freeze-diff.json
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
- Edition print PDF (slimmed): 818,061 B (<1MB),
  sha256 `534e5ae54cd4bb2c368771f058bf2240515c52f029a7b5e94de164f455266f20`.
  Raw render 13,647,297 B → flate_to_jpeg q80 → font_dedup 818,061 B.
- Edition web PDF (slimmed): 1,597,756 B (<7MB),
  sha256 `0920f81b2d755be7b619fde85cf85527ea3c88ac560c92bbed075320e2e22dde`.
  Raw 2,597,247 B → flate_to_jpeg q80 1,597,756 B.
- pdftotext print = web byte-identical, 53,647 B (>0); raw vs slimmed
  print text byte-identical. Raster mean-abs diff raw vs slimmed at
  100dpi: print max 0.000080, web max 0.000305 (both ≤0.0005).
- text.md: 41,203 B, 562 items, pages 1–8,
  sha256 `f9dadfdfb928296ffda2c106a7e67341ae067241eadb538b0b52d06d38d6f23a`.
  0 U+FFFD, 11 TO-FILL markers, no Chinese furniture residue.
- ABSTRACT.txt: 479 B, Japanese single line, no ASCII double quotes,
  sha256 `2b4850e4dfdfd8ff28a673d05f5f1223fe36f1eff354bcfa15064bb4c47e9d9f`.
- Registry: TOTAL 150; A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38;
  by type 穴埋め 48, 選択問題 52, 組み合わせ 16, 空所補充 13, 文を作る 8,
  文型変換 4, 正誤 4, 翻訳 4, 作文 1; model 154 chars.
- Zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE (run2.log).
- P8 last answer baseline: 1886.19 pt (page height 2025 pt, footer
  baseline 1968 pt). P8 answer min font 9.975pt (floor 9.75pt);
  whole-doc min 9.975pt (P8); p1–p4/p7 11.625, p5–p6 12.750
  (PyMuPDF, slimmed print PDF).
- Fonts (pdffonts, print + web): Newsreader, Noto Serif/Sans CJK KR,
  Noto Serif/Sans CJK JP, UnifrakturMaguntia only — no SC/TC face,
  no tofu. SVG family census: Newsreader, Serif KR, Sans JP, Sans KR,
  Serif JP, UnifrakturMaguntia. D2 boundaries checked in cards +
  pdftotext (`(DDP)の`, `KBLは`, `CESは`, `25,000ウォン` — spaces
  intact, no abutment).

## Gate results (final build)

- `run.py`: rc 0, zero warnings, TOTAL 150.
- `freeze.py baseline`: **8/8** byte-identical; shipped core SVGs unchanged.
- `freeze.py diff`: added CJK = 3,197 chars, all Japanese explanation
  layer (kana/kanji) plus quoted Korean in clinic/pattern notes —
  adjudicated legitimate (reader=ja, so --strict-cjk does not apply;
  that gate is for zh/ja-target editions). Added Latin strings 3
  (`31. B — 2`, `52. 4 — KBL`, `H`) are answer-line re-wrap fragments.
  Removed strings are the Chinese explanation layer, translated Korean
  glossline instructions, and run-split/re-wrap fragments.
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, keydiff=[137, 138, 139] — translation keys).
- `occlusion_audit.py`: **0 flags** (selftest fired); NEW vs core 0.
- `boxtitle_check.py`: 98 titles, 1173 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal** (after shortening 2 P2 titles that first
  measured +12.7px / +35.7px over).
- `spill_sweep.py`: 53 boxes, **0 SPILL** (417 OBSERVE, adjudicated
  non-spill).
- `check_core.py`: gloss fails **0**; P7 quotes **8/8 verbatim**;
  orphan 0; dates verified (Jan 3 Sun … Jan 10 Sun, Jan 15 Fri,
  Jan 16 Sat, Jan 20 Wed, Jan 31 Sun, Feb 1 Mon, Feb 5 Fri, Feb 7 Sun,
  Feb 9 Tue; `date -d` Asia/Seoul).
- `check_gloss.py`: gloss fails **0**.
- Leakage scan: 0 hits for 译注 / VOL.10 / 2026-w53 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko / 简体中文 in text.md;
  TO-FILL exactly 11.
- Visual: all 8 cards viewed — no overflow, overlap, truncation, wrong
  image, or footer intrusion; Japanese glyphs JP face, Hangul KR face;
  TO-FILL markers sit cleanly in flow.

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

1. **Q140 is now a JA→KO exercise** ('祭りは金曜日から日曜日までです。→ ___',
   key Korean). Q137–139 are KO→JA with Japanese keys. Parallel to
   W53 ko-ja slots; deliberate, flagged.

## Files

- `2027-w01-ko-ja.text.md` (41,203 B, 562 items)
- `Lucerna-VOL11.pdf` (slimmed print, 818,061 B)
- `Lucerna-VOL11-web.pdf` (slimmed web, 1,597,756 B)
- `ABSTRACT.txt` (Japanese, 479 B)
- `WEEKLY-KIT.md` (this file), `SYNC-LOG.md`, `proofread-round1.md`
- `svg/` (8), `cards/` (8 PNGs), `content*.py`, `bslib4.py`,
  `svglib.py`, `run.py`, `render.py`, `dump_reg.py`, `textmd.py`,
  `check_core.py`, `check_gloss.py`, `assets/`
- Scratch: `scratch-fanout-ko-ja/` — map.json, translations.py,
  make_map.py, apply_map.py, extract.py, inventory.*, apply/build/
  render/gate logs, freeze/p8/occlusion/boxtitle/spill outputs, raw
  renders, core-copies/ (core KIT, proofreads, FIX-LOG, core
  text.md/PDFs/ABSTRACT).
