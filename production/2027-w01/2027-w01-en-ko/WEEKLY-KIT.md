# WEEKLY-KIT — 2027-w01-en-ko (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, no git, `index.json` untouched.

## Spec
- English target text frozen verbatim from `core-en`; Korean explanation
  layer rewritten natively in 해요체 (glosses, instructions, captions,
  furniture, answer notes, Readers' Corner disclosure; 합니다/입니다
  count 0 in build sources). Issue 2027-01-04–01-10, 8 pages, 150
  exercises (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Model text 92 words (core).
- Headline (core): "The First Monday". Word of the week: term.
- Masthead badge visible: "본문은 영어　해설은 한국어 — 한국인 독자를
  위한 판"; kicker "영어 주간지　VOL.11　THE FIRST MONDAY"; footer
  "The Lucerna　영어 주간지 VOL.11　본문은 영어　해설은 한국어",
  page line "제 {n} 면 / 총 {total} 면", gloss prefix "해설 — "
  (W53 en-ko furniture, VOL.10 → VOL.11; see SYNC-LOG.md).
- ABSTRACT: Korean single line, no ASCII double quotes, frame
  "이번 주 화제를 소재로 한 150문제의 연습".

## Core (read-only, Q115 wears fix) four SHA-256
- text 51,796 B `22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e`
- print 733,808 B `6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7`
- web 340,613 B `6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46`
- ABSTRACT 425 B `55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b`
- All four re-hashed 2026-12-28, match core KIT and dispatch SHA.
  Q115 key is `wears` (note "wears = 3인칭"). Trend/facts: core KIT +
  `hidden_files/w01/trend-en.md`; no new facts added in fan-out.
  Weekdays re-verified `date -d` Europe/London (Jan 3 Sun, 4 Mon,
  5 Tue, 6 Wed, 7 Thu, 8 Fri, 10 Sun, 25 Mon).

## This edition four SHA-256
- text `2027-w01-en-ko.text.md` 62,773 B
  `9258bfc20ae7eae26aa2d32764937449ca9b5529f07235d3f87f0a41e97b6eee`
- print `The-Lucerna-VOL11-en-ko.pdf` 734,743 B
  `26ee56ff5adb6881f749a6dbb1259d07b4ce26024f07945933ad1ff4f59e5bc7`
- web `The-Lucerna-VOL11-en-ko.web.pdf` 632,588 B
  `dc73bf2dc61cce266a82a87e05ea7a87062d9915a08eaec4c6264e1118787e97`
- ABSTRACT `ABSTRACT.txt` 557 B
  `7aad61ad5b638681fc479d878d652886d46b43b571a0a7100a4a8d76391e14e2`

## Build / reproduce
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Korean layer via scratch
`hidden_files/w01/scratch-fanout-en-ko/map.json` (173 count-asserted
literal entries, 344 replacements; entry set from en-de map plus
"Paraphrase" → "바꿔 말하기", Q115 old string updated to the fixed
core) + `apply_map.py` (two-phase verify-then-write; .py sources never
edited with write/edit tools). `svglib.py` ported verbatim from W53
en-ko (KR face via `_kr_index`, TTC index 1, kern-off measure, D2
trailing-space advance). One layout patch in content8.py: printed-note
set made explicit (core's 76 numbers), as in en-ja, because the core
`len(note) <= 12` rule is English-length based. Build run from a
scratch copy (`scratch-fanout-en-ko/build/`, OUT repointed to the
edition `svg/`), not in the edition dir: `run.py` TOTAL 150, MODEL 92,
zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE warnings;
`dump_reg.py` 150; scratch `export_text_fanout.py` → text.md.
Render under `tools/render.lock.d` (atomic mkdir, owner
`fanout-en-ko-w01`, 2026-12-28T18:50Z, available 3303MB; own lock
released): `render.py` cards+print raw (7,040,694 B),
`tools/webpdf.py` (web raw 1,247,882 B), `flate_to_jpeg.py
--quality 80` both PDFs, `font_dedup.py` on print
(3,967,895 → 734,743 B). Two earlier render attempts died on global
disk quota (EDQUOT) mid-write; retried until clean, truncated
intermediates overwritten. Logs in scratch; raw PDFs deleted after
measurement (storage rule).

## Measurements & gates
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 2,306 chars = Korean explanation layer
  (adjudicated per SOP for ko reader); added Latin 129 strings are
  rewrap fragments at Hangul boundaries (English headwords in glosses,
  quoted examples, VOL.11). English core untouched.
- p8.py compare vs core: CLEAN, 76=76 noted, missing=[] extra=0
  uncertain=[] keydiff=[150] (writing key translated to Korean).
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 453 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (255 OBSERVE).
- pdftotext print = web byte-identical, 50,382 B each (>0);
  TO-FILL 6 in text/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **KR only** (kr/KR), no SC/TC/JP, emb=yes.
- Render mean-abs-diff vs raw (72dpi, worst page): print
  (flate+dedup) 0.000105, web (flate) 0.000346, both ≤0.0005.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum answer font 15 SVG units = 11.25 pt.
- Golden sentences: each exactly 2× in text export. Registry keys
  identical to en-ja (same frozen core) except Q150 translated key;
  Q115 = wears.
- All 8 cards viewed in full: clean, no overflow/overlap/footer
  intrusion; badge pairing visible on masthead and every footer;
  Hangul↔Latin seams clean, no tofu.

## TO-FILL (6 markers, carried from core by design; no answer depends)
- T1 darts final (P1+P4, due Jan 3), T2 FA Cup results (P4, Jan 11),
  T3 hockey medal results (P5, Jan 5), T4 Honours 2027 (P6),
  T5 Melbourne Test result (P6, Dec 30).

## Not done
- No insert/commit/push/index.json; independent proofread not done
  (by design); TO-FILL not filled.
