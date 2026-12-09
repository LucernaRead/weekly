# WEEKLY-KIT — 2026-w51-ko-it

## Spec
- **Edition:** `2026-w51-ko-it` — target Korean (ko), reader language Italian (it).
- **Issue week:** 2026-12-14 – 2026-12-20. **VOL.8.** 8 pages, 150 exercises
  (by page 10/18/18/18/18/18/12/38; A2 50 / B1 73 / B2 27).
- **Core:** `core-ko`, round-3 independent proofread **Verdict: FINAL — 0 issues**
  (2026-12-07). Core layer byte-identical in this edition; only the
  explanation layer is Italian.
- **Names:** print PDF `Lucerna-VOL8.pdf`, web PDF `Lucerna-VOL8.web.pdf`
  (brief's naming; the publish agent renames on insert).

## Contents
- P1 표지 (LG cyber attack; flu 48.2; Second Signal eps 4–5; two films Dec 16;
  FC Seoul title; ice rink Dec 18) + quiz 7–10.
- P2 생활: flu + year-end tax preview (A2).
- P3 문화: Seoul Winter Festival, two films, Jeon Do-yeon Oscar race,
  dongzhi preview (A2→B1).
- P4 스포츠: FC Seoul first title in 10 years, MVP Lee Dong-gyeong,
  KBO stove league, relegation playoff (B1).
- P5 청년: new songs (Jungkook, Afterglow, DAY6), SBS Gayo Daejeon preview,
  Hanyang cheating case (B1).
- P6 깊이 읽기: battery/supply chain, 825 trillion-won budget,
  drone appeal 23 years (B2).
- P7 말 공부: -(으)면 / -기 전에·-은 후에 / -는 바람에; error clinic;
  frame ~아야/어야 해요; readers' letters (editor's example + disclosure);
  8 golden sentences; VOL.9 teaser.
- P8 시험과 답: weekly test (113–150) + all 150 answers with Italian notes;
  model text 151 chars (same as core).

## TO-FILL
- **#1 — Relegation playoff result (Dec 9/12).** Inherited from core: P4
  prints the placeholder line "승강 플레이오프 결과는 인쇄 시점에 채워요"
  ("result filled at print time"). Result not known at build time.
  Coordinator decision needed on fill timing.
- No other open items.

## Translation scope
- Translated ONLY the explanation layer (Chinese → Italian): 238 map entries
  covering gloss lines, box titles, band subtitles, et-vous lines, P7
  clinic/frame/letters/disclosure/golden sentences, P8 answers header and
  notes, Q137–139 translation keys, Q140 body, Q150 label, type/instr
  names, footer (`Lucerna　Settimanale coreano VOL.8　LUCERNA KOREAN WEEKLY
  Testi in coreano　Spiegazioni in italiano`, `Pagina {n} di {n}`).
- Core layer (all Korean text, numbers, dates, photos, captions) untouched.
- Verified: 0 Han characters in the print-PDF text; added Han = 0 on all
  pages (freeze diff); the only added CJK is Hangul — target-language Korean
  words now quoted in Italian notes (e.g. «중», 이기다, 김태군) plus
  re-wrap fragments. The moth SVG's internal `<title>Lucerna 三色蛾</title>`
  is invisible metadata identical to the core — not a defect.
- W50 promises (ko family, 5): all honoured in core-ko and inherited —
  ice rink opens Fri Dec 18; two films open Tue Dec 16; SBS Gayo Daejeon
  Dec 24–25 preview only (VOL.9-week dates); Christmas; reader letters /
  best P8 writing (F-MAIL rule: no reader letter arrived, so core prints
  the editor's example + disclosure, promise carried to VOL.9).

## Build / repro commands
Build dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-ko-it/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-ko-it-dec08/`
Tools venv: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
```
# build (run.py regenerates svg/; TOTAL must be 150, no warnings)
python run.py
# text export (also dumps registry.json to scratch)
python <scratch>/export_text_fanout.py
# render (driver claims tools/render.lock.d, renders cards + print PDF + web PDF)
sh <scratch>/render_driver.sh
# gates
python tools/freeze.py baseline --build <core-ko> --core-svg <core-ko>/svg --out <scratch>/freeze-baseline
python tools/freeze.py diff --core-svg <core-ko>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff4.json
python tools/p8.py extract --p8 <edition>/svg/p8-siheom.svg --total 150 --json <scratch>/p8-extract4.json
python tools/p8.py compare --core-p8 <core-ko>/svg/p8-siheom.svg --edition-p8 <edition>/svg/p8-siheom.svg --total 150 --json <scratch>/p8-compare4.json
python tools/occlusion_audit.py <edition> --json <scratch>/occlusion4.json
python tools/boxtitle_check.py <edition> --json-dir <scratch>
python tools/spill_sweep.py <edition> --json-dir <scratch>
python <scratch>/three_way_check.py        # (a) registry vs core, (c) key-in-article
python <scratch>/three_way_b_fix.py        # (b) registry vs printed keys (reads p8-extract3.json; build-4 re-check done inline, same result)
pdftotext -layout Lucerna-VOL8.pdf print.txt; pdftotext -layout Lucerna-VOL8.web.pdf web.txt; cmp print.txt web.txt
```

## Measurements
### Core build (for reference)
- Print PDF: 55,071,970 B, sha256 `2ad68b31ffb3bfb6a144a0d2c4a3c00de798e6b8a6bcef8054d4879ae33b8108`
- Web PDF: 2,587,465 B, sha256 `d9a8c8c41c9b936cccdf3d4fe3d02044f3ff240b31c6ddf6296c2bdcdf350e12`
- Text export: 39,859 B, sha256 `25270e7aaa0ee6e0747683708e95055cb245985fb2b5427f06470f95fb4f32bc`
- ABSTRACT.txt (Chinese): 348 B, sha256 `d49197cf824d75839722d3456cd048278e5e1ab13c7897375dd176658159b633`
- Core gates: freeze baseline 8/8, p8 extract 150/150, occlusion 0 flags,
  print vs web pdftotext byte-identical (51,185 B raw), P8 answer min font
  9.975pt, P8-keys flow end 2351/2540.

### This edition — build 4 (final)
- Print PDF `Lucerna-VOL8.pdf`: **53,620,829 B**,
  sha256 `8164b8af6190263966105f2fcd9234b01dbdebb5254c216c8f63dd8dfa20333a`
- Web PDF `Lucerna-VOL8.web.pdf`: **2,263,370 B** (52,104 text bytes,
  613 distinct chars; Newsreader, Noto Sans/Serif CJK KR, UnifrakturMaguntia),
  sha256 `60504ddee70e27e96be90e3cbbad14ec344b33d3bcefbfca22de8d193d91ff86`
- Text export `2026-w51-ko-it.text.md`: **55,163 B**, 150 exercises,
  sha256 `d1ec4760e95714661812b16f786286881dc0914011fbf8b31a0a287d5504756e`
- ABSTRACT.txt (Italian): **373 B**,
  sha256 `e95c8093aaf95cec319b85a7fc17d15b8e4e08a5cf027cd8e49e6160b9628928`
- Build: run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE. Flow ends: P2-feature 1000, P4-feature 957,
  P5-feature 1174, P6-feature 978, P7-a2 1086, P7 col3 1805.32,
  P7 teaser 2547.32 (32.7px above footer hline 2580), P8-keys 2502/2540.
- **P8 true last-line baseline: 2518.176 SVG units** (Q113's line; measured
  from SVG text nodes and confirmed from print-PDF span origins 1888.6pt ÷
  0.75). **Footer hline 2580.0; gap 61.8 SVG units (46.4pt).**
- **P8 answer min font: 9.975pt** (PyMuPDF on print PDF, page 8; same as core).

### Gates (all green, build 4 unless noted)
- `freeze.py baseline` (core self-reproduction): **8/8 SVGs byte-identical**;
  core integrity: shipped core SVGs unchanged by the run.
- `freeze.py diff` core vs edition: added Han **0** on all pages;
  added CJK 25 (all Hangul + U+3000 re-wrap fragments, adjudicated);
  added Latin strings 438 (expected Italian translation strings).
- `p8.py extract`: noted set **150/150**.
- `p8.py compare`: **CLEAN**, missing=[] extra_count=0 uncertain=[],
  keydiff=[137, 138, 139] (translated keys only; informational).
- `occlusion_audit.py`: selftest OK, **0 flags**.
- `boxtitle_check.py`: 109 titles, 1049→1048 body lines, **0 DEFECT**,
  0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 56 boxes, 410 candidates, **0 SPILL**, 410 OBSERVE
  (observes are informational near-miss listings, not spills).
- `three_way_check.py`: (a) registry vs core 146/150, diff only
  [137, 138, 139, 150] (translated keys + Q150 label); (b) registry vs
  printed keys 149/150 — only Q150, printed key "✓" vs registry label
  (same printed form as core); (c) key-in-article 150 checked, missing=[].
- `pdftotext` print vs web: **byte-identical**, 111,992 B raw.
- D2 re-check (build-4 print text): 0 eaten-space hits in all patterns
  (comma/period × Hangul/Latin); known spots verified with correct spacing
  (`서울광장, DDP, 보신각,`, `'Afterglow', 김지웅의`, `DAY6 스페셜`,
  `DAY6 콘서트는`); 0 Han chars in print text. D2 fix present in
  `svglib.py:399` (inherited from core, 2026-12-07).
- Cards: all 8 viewed (P1/P2/P5/P6/P8 build-2 = unchanged in build 4;
  P3/P4/P7 re-viewed on build-4 cards) — no overflow, overlap, truncation,
  orphan, wrong image, or footer intrusion.

## Proofread record
- Core round-3 independent proofread: FINAL, 0 issues (2026-12-07).
- Self-proofread round 1 (builder, full read of the .text.md + all 8 cards):
  see `proofread-round1-self.md`. Found 3 defects, all fixed (see FIX-LOG.md):
  5 box titles shortened (build 2), P7 frame title shortened (build 3),
  2 wrong Italian glosses fixed (build 4: `합류 new entry` → `unirsi`,
  `배출하다 esprimere` → `schierare`). Verdict after fixes: CLEAN.
- **This report does NOT certify FINAL.** Independent proofread is the
  coordinator's call.
- Fixes log: `FIX-LOG.md`.

## Files
- `Lucerna-VOL8.pdf` (print, 53,620,829 B) — observation only, never committed.
- `Lucerna-VOL8.web.pdf` (2,263,370 B)
- `2026-w51-ko-it.text.md` (55,163 B)
- `ABSTRACT.txt` (373 B, Italian)
- `WEEKLY-KIT.md` (this file)
- `FIX-LOG.md`, `proofread-round1-self.md`
- `svg/` (8 SVGs), `cards/` (8 PNGs)
- Build sources: `content12.py`, `content34.py`, `content56.py`,
  `content7.py`, `content8.py`, `bslib4.py`, `svglib.py` (with D2 fix),
  `run.py`, `render.py`, `textmd.py`, `assets/`
