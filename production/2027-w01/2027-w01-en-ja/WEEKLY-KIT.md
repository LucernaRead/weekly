# WEEKLY-KIT — 2027-w01-en-ja (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, no git, `index.json` untouched.

## Spec
- English target text frozen verbatim from `core-en`; Japanese explanation
  layer rewritten natively (glosses, instructions, captions, furniture,
  answer notes, Readers' Corner disclosure). Issue 2027-01-04–01-10,
  8 pages, 150 exercises (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18,
  P7 12, P8 39; A2 60 / B1 68 / B2 22). Model text 92 words (core).
- Headline (core): "The First Monday". Word of the week: term.
- Japanese furniture from W53 en-ja, VOL.10 → VOL.11 (see SYNC-LOG.md).
- ABSTRACT: Japanese single line, no ASCII double quotes, frame
  「今週の話題を素材にした150問の練習」.

## Core (read-only, Q115 wears fix synced 2026-12-28; see FIX-LOG.md) four SHA-256
- text 51,796 B `22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e`
- print 733,808 B `6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7`
- web 340,613 B `6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46`
- ABSTRACT 425 B `55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b`
- All four re-hashed 2026-12-28 (post Q115 core fix), match core KIT. Trend/facts: core KIT +
  `hidden_files/w01/trend-en.md`; no new facts added in fan-out.
  Weekdays re-verified `date -d` Europe/London (Jan 3 Sun, 4 Mon, 5 Tue,
  6 Wed, 7 Thu, 8 Fri, 10 Sun).

## This edition four SHA-256
- text `2027-w01-en-ja.text.md` 61,536 B
  `f333e3de0019aa2d8fafb70d7fdd2fbf63bcf379b22703e2f752876ea0741e81`
- print `The-Lucerna-VOL11-en-ja.pdf` 862,097 B
  `ba4071e1c900423b8f8a7a3f6e96044020eb759a8acc218cb4974e1ac89e908a`
- web `The-Lucerna-VOL11-en-ja.web.pdf` 744,433 B
  `b2864f7728756567296c13e2368471ac11ce57805a69e116efc808b5d77d3e4b`
- ABSTRACT `ABSTRACT.txt` 595 B
  `df31beb0f6725a07998f2a24147b3108b110df5f12c024c4230a8cae7e932f0d`

## Build / reproduce
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Japanese layer via scratch
`hidden_files/w01/scratch-fanout-en-ja/map.json` (173 count-asserted
literal entries, 344 replacements) + `apply_map.py` (two-phase
verify-then-write; .py sources never edited with write/edit tools).
`svglib.py` ported verbatim from W53 en-ja (JP faces TTC index 0,
kern-off measure, kinsoku, D2 trailing-space advance, Latin→CJK
junction pad). One layout patch in content8.py: printed-note set made
explicit (core's 76 numbers) because the core `len(note) <= 12` rule is
English-length based and over-printed Japanese notes (P8 keys y=2709 →
2434). Then `run.py` (TOTAL 150, MODEL 92, zero FLOW OVERFLOW /
HEAD TOO WIDE / BOX TITLE warnings), `dump_reg.py` (150),
scratch `export_text_fanout.py` → text.md. Render under
`tools/render.lock.d` (atomic mkdir, owner `fanout-en-ja-w01`,
2026-12-28T16:00:32Z, available 2987MB; own lock released):
`render.py` cards+print raw, `tools/webpdf.py`, `flate_to_jpeg.py
--quality 80` both PDFs, `font_dedup.py` on print (7,250,961 →
861,961 B). Raws/logs in scratch.

## Measurements & gates
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 2,533 chars = Japanese explanation layer;
  added Latin 333 strings adjudicated as rewrap fragments at CJK
  boundaries. Source-level: added string literals with no CJK are only
  furniture fragments (`— `, `n`, ` / `); English core untouched.
- p8.py compare vs core: CLEAN, 76=76 noted, missing=[] extra=0
  uncertain=[] keydiff=[150] (writing key translated).
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 333 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (217 OBSERVE).
- pdftotext print = web byte-identical, 50,281 B each (>0) after Q115 fix;
  TO-FILL 6 in text/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **JP only**, no SC/TC/KR, emb=yes.
- Render mean-abs-diff vs raw: print (flate+dedup) worst 0.000057,
  web (flate) worst 0.000263, both ≤0.0005.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum answer font 15 SVG units = 11.25 pt.
- All 8 cards viewed in full: clean, no overflow/overlap/footer
  intrusion; CJK↔Latin seams clean, no tofu.

## TO-FILL (6 markers, carried from core by design; no answer depends)
- T1 darts final (P1+P4, due Jan 3), T2 FA Cup results (P4, Jan 11),
  T3 hockey medal results (P5, Jan 5), T4 Honours 2027 (P6),
  T5 Melbourne Test result (P6, Dec 30).

## Not done
- No insert/commit/push/index.json; independent proofread not done
  (by design); TO-FILL not filled; scratch not cleaned.
