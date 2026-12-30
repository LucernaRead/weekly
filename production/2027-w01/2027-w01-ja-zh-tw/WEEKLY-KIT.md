# WEEKLY-KIT — 2027-w01-ja-zh-tw (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader decides.
Not inserted, not published, no git, `index.json` untouched.

## Spec
- Japanese target text frozen verbatim from `core-ja`; explanation layer
  native Traditional Chinese (Taiwan usage: 開工日、證交所、地方政府、
  資訊科目、主詞/受詞、星期一), written independently from the Japanese
  core — the zh-cn edition was not consulted or converted. Every gloss
  entry carries a Traditional Chinese definition. Masthead pairing badge
  visible P1 （日語正文　繁體中文講解）, footer 日語週報 every page.
  Issue 2027-01-04–01-10, 8 pages, 150 exercises (P1 10, P2–P6 18 each,
  P7 12, P8 38; A2 48 / B1 75 / B2 27). Writing model 154 chars (core).
- Headline (core): `仕事始めの月曜、街が動き出す`.
- ABSTRACT: Traditional Chinese single line, no ASCII double quotes,
  frame 「150道以本週話題為素材的練習」.

## Core (read-only) four SHA-256
- text 38,971 B `1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804`
- print 925,848 B `9f836cfc347a24a26abe0c82609ad0a4d86085a3a55113f88bfd2ec8574752f9`
- web 1,777,119 B `cc4471b80807503d563a77c7ce00c5a4d5a10f85e5aa5b59f3338155dc229d2d`
- ABSTRACT 313 B `ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384`
- All four re-hashed 2026-12-28, match core KIT and task. Trend/facts:
  core KIT + `hidden_files/w01/trend-ja.md`; no new facts in fan-out.
  Weekdays re-verified `date -d` Asia/Tokyo (Jan 4 Mon … 11 Mon,
  16 Sat, 17 Sun, 23 Sat, 24 Sun).

## This edition four SHA-256
- text `2027-w01-ja-zh-tw.text.md` 39,155 B
  `6b96b1ee3170c55a6102e6fbc3b6854cd10b55895e7b6de7bc97fa6a4e1db581`
- print `Lucerna-VOL11-ja-zh-tw.pdf` 1,031,222 B
  `35a45e49424b0f6217523b9c4b9ddf6d7e5c056a39852ec86ecaa3bf348dcbc8`
- web `Lucerna-VOL11-ja-zh-tw.web.pdf` 1,949,444 B
  `c383252863efc73e1ae8e617a6c316f399257e6ca73c21789da46c29de6ab28c`
- ABSTRACT `ABSTRACT.txt` 333 B
  `3112d224e41619a2b6b92176e433fb8d462fbdcd3f46a404caac62ee91fb9074`

## Build / reproduce
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Core copied to edition dir; Traditional Chinese layer via scratch
`hidden_files/w01/scratch-fanout-ja-zh-tw/map.json` (211 count-asserted
literal entries) + `apply_map.py` (two-phase verify-then-write; .py
sources never edited with write/edit tools). Reader Han routed to Noto
CJK **TC** face (TTC index 3, `_D5_READER="cjk"`), core Han stays JP;
D2 trailing-space fix inherited from core and re-checked at CJK↔Latin
seams on all 8 cards. Built in scratch copy
(`scratch-fanout-ja-zh-tw/build`), not in edition dir: `run.py`
(TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE / OPTION
warnings), `dump_reg.py` (150), `textmd.py` → text.md.
Render under `tools/render.lock.d` (atomic mkdir, owner
`fanout-ja-zh-tw-w01`, 2026-12-28T21:07:25Z, available 1290 MB, own
lock released): `render.py` cards+print raw, `tools/webpdf.py`,
`jpeg_passthrough.py` + `font_dedup.py` (print), `flate_to_jpeg.py
--quality 80` (web). Raws/logs in scratch.

## Measurements & gates
- freeze baseline: 8/8 core SVGs byte-identical, core integrity OK.
- freeze diff: added CJK 1,033 chars = Traditional Chinese explanation
  layer (incl. rewrap fragments of Japanese terms inside notes);
  added Latin strings 0; no core article/stem/key removed beyond the
  explanation layer (map-audited).
- p8.py compare vs core: CLEAN, 150=150 noted, missing=[] extra=0
  uncertain=[] keydiff=[137,138,139,140] (translation keys in
  Traditional Chinese).
- occlusion_audit: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 35 titles, 552 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 35 boxes, 0 SPILL (149 OBSERVE).
- ja-core-checks: golden PHRASE=1 each (8), kinsoku hits 0, TO-FILL=7,
  VOL.11=10 / VOL.10=0.
- pdftotext print = web byte-identical, 52,205 B each (>0);
  TO-FILL 7 in text/print/web; both PDFs 8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **JP + TC only**, no SC/KR, emb=yes.
- Render mean-abs-diff vs pre-compression: print worst 0.000166,
  web worst 0.000287, both ≤0.0005. Text layer byte-identical.
- P8 answers last baseline y=2514.92 (SVG units, footer excluded);
  minimum answer font 13.3 px.
- Simplified-character probe on reader strings/text/ABSTRACT: none
  （限/降/附 are shared Traditional forms).
- All 8 cards viewed in full: clean, badge visible P1, no
  overflow/overlap/footer intrusion, CJK↔Latin seams clean, no tofu.

## TO-FILL (7 markers, carried from core by design; no answer depends)
- P1 大発会 share movement (after Jan 4), P3 二十歳のつどい scenes
  (after Jan 10–11), P3 紅白 result (after Dec 31), P4 春高バレー
  champions (after Jan 10), P4 花園 champion (after Jan 7),
  P4 大学ラグビー champion (after Jan 10), P4 箱根駅伝 winner
  (after Jan 3). Printed verbatim from core, not filled.

## Not done
- No insert/commit/push/index.json; independent proofread not done
  (by design); TO-FILL not filled; scratch not cleaned.
