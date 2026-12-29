# WEEKLY-KIT — 2027-w01-en-zh-tw (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, no git, `index.json` untouched.

## Spec
- English target text frozen verbatim from `core-en`; explanation layer
  native Traditional Chinese (Taiwan usage), written independently from
  the English core — the zh-cn edition was not consulted or converted.
  Every gloss entry carries a Traditional Chinese definition.
  Masthead pairing badge visible P1 （英語正文　繁體中文講解） and footer
  every page. Issue 2027-01-04–01-10, 8 pages, 150 exercises
  (P1 10, P2 17, P3 18, P4 18, P5 18, P6 18, P7 12, P8 39;
  A2 60 / B1 68 / B2 22). Model text 92 words (core).
- Headline (core): "The First Monday". Word of the week: term.
- ABSTRACT: Traditional Chinese single line, no ASCII double quotes,
  frame 「150道以本週話題為素材的練習」.

## Core (read-only, Q115 wears fix) four SHA-256
- text 51,796 B `22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e`
- print 733,808 B `6c9148c3f089cff5af8caccdf9efe6b146ef4012e0afef43a56d5776210843a7`
- web 340,613 B `6fc15350ce3cf3c4963ef914c82c0fc777f0b5d0cdaeaf4bdf845790d3368f46`
- ABSTRACT 425 B `55cab0d70f67337aed5df2cf4ca067efeaf0f655782e767246a7d1ae466a482b`
- All four re-hashed 2026-12-28, match core KIT and task. Q115 key
  `wears`, note 「wears＝第三人稱單數」. Trend/facts: core KIT +
  `hidden_files/w01/trend-en.md`; no new facts in fan-out. Weekdays
  re-verified `date -d` Europe/London (Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed,
  7 Thu, 8 Fri, 10 Sun).

## This edition four SHA-256
- text `2027-w01-en-zh-tw.text.md` 58,075 B
  `e877c73cc36d54111c67adc2f6f49a07aea41fbbf9ca968543f9daa0585e40b0`
- print `The-Lucerna-VOL11-en-zh-tw.pdf` 937,014 B
  `7728a39efcfdbc929df4915347f290332de4150f67ecb4251add104f5f8d886c`
- web `The-Lucerna-VOL11-en-zh-tw.web.pdf` 719,680 B
  `5de4762ea23414ba875a973a295781a8495d28ae0b0fcfa24d2d6a16ba1d8a7f`
- ABSTRACT `ABSTRACT.txt` 327 B
  `774aafb8a816aa060349714f2c690b3eeea6b37f268a94291be05bc16bd44d9e`

## Build / reproduce
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Traditional Chinese layer via scratch
`hidden_files/w01/scratch-fanout-en-zh-tw/map.json` (174 count-asserted
literal entries incl. explicit core P8 printed-note set and Paraphrase
type) + `apply_map.py` (two-phase verify-then-write; .py sources never
edited with write/edit tools). `svglib.py` ported verbatim from W53
en-zh-tw (TC faces TTC index 3, kern-off measure, Chinese kinsoku,
D2 trailing-space advance, Latin→CJK junction pad). Built in scratch
copy (`scratch-fanout-en-zh-tw/build`), not in edition dir: `run.py`
(TOTAL 150, MODEL 92, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
warnings), `dump_reg.py` (150), scratch `export_text.py` → text.md.
Render under `tools/render.lock.d` (atomic mkdir, owner
`fanout-en-zh-tw-w01`, 2026-12-28T20:26:33Z, available 2170MB, own
lock released): `render.py` cards+print raw, `tools/webpdf.py`,
`flate_to_jpeg.py --quality 80` both PDFs, `font_dedup.py` on print.
Raws/logs in scratch.

## Measurements & gates
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 1,902 chars = Traditional Chinese explanation
  layer; added Latin strings adjudicated as rewrap fragments / retained
  English terms at CJK boundaries; no core article/stem/key removed
  beyond explanation layer (map-audited).
- p8.py compare vs core: CLEAN, 76=76 noted, missing=[] extra=0
  uncertain=[] keydiff=[150] (writing key translated).
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 310 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 46 boxes, 0 SPILL (209 OBSERVE).
- pdftotext print = web byte-identical, 48,281 B each (>0);
  TO-FILL 6 in text/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **TC only**, no SC/JP/KR, emb=yes.
- Render mean-abs-diff vs raw: print worst 0.000105, web worst
  0.000346, both ≤0.0005. Text layer byte-identical after compression.
- P8 answers last baseline y=2558.78 (SVG units, footer excluded);
  minimum answer font 11.25 pt.
- Golden sentences: each exactly 2× in text export.
- Simplified-character probe: none （雪 in 雪梨 is shared TC form).
- All 8 cards viewed in full: clean, badge visible, no
  overflow/overlap/footer intrusion, CJK↔Latin seams clean, no tofu.

## TO-FILL (6 markers, carried from core by design; no answer depends)
- T1 darts final (P1+P4, due Jan 3), T2 FA Cup results (P4, Jan 11),
  T3 hockey medal results (P5, Jan 5), T4 Honours 2027 (P6),
  T5 Melbourne Test result (P6, Dec 30).

## Not done
- No insert/commit/push/index.json; independent proofread not done
  (by design); TO-FILL not filled; scratch not cleaned.
