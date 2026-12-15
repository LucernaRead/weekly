# WEEKLY-KIT — W52 Japanese (ja) fan-out, Dutch reader edition (ja-nl), VOL.9

- Target Japanese, reader Dutch. Week 2026-12-21–2026-12-27, VOL.9,
  8 pages, A2–B2, 150 exercises (A2 48 / B1 75 / B2 27; per page
  10/18/18/18/18/18/12/38). Japanese core text byte-identical to core;
  explanation layer rewritten natively in Dutch (jij/jouw throughout).
- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`
  (independent proofread round 4 FINAL). Core four SHA recomputed at
  takeover, all match core KIT: text
  `2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c`
  38,325 B; print
  `26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2`
  916,947 B; web
  `74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d`
  1,732,763 B; ABSTRACT
  `6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87`
  357 B.
- Furniture: footer `Lucerna　JAPANS WEEKBLAD VOL.9　Japanse tekst
  Uitleg in het Nederlands`, page line `Pagina {n} van 8`, gloss
  prefix `Uitleg — `, P8 separator `— Pagina {N} —`, PDFs
  `Lucerna-VOL9-JA-NL.pdf` / `Lucerna-VOL9-JA-NL-web.pdf`.
  P8 band subtitle stays Japanese (ja-en precedent).

## Contents (same as core)

P1 M-1 lead + kanji 「嵐」 + quiz; P2 weekday Christmas, winter
solstice, New Year cards; P3 kanji of the year + Kōhaku preview
（紅組21組＋白組21組 = 42, plus 2 specials); P4 figure skating,
ekiden, Emperor's Cup; P5 Bondoro, Chiikawa, buzzwords; P6 December
price rises (167 items) chart; P7 three-level language focus, error
clinic, pattern 〜までに〜てください, editor's example letter +
disclosure (both carried to VOL.10), 8 golden phrases, VOL.10
preview; P8 test + 150 answers with Dutch notes. Headline
`M-1グランプリ、新王者が決定`. Q31 key A = 42 (21+21, specials apart).

## TO-FILL (5, carried verbatim, Japanese bridges unchanged)

1. P1 M-1 champion name/result — after 20 Dec final.
2. P3 Kōhaku song list — when NHK announces.
3. P4 figure-skating champions — after 26/27 Dec.
4. P4 high-school ekiden men's + women's champion schools — after 20 Dec.
5. P4 Emperor's Cup quarter-final results — after 23 Dec.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-nl/`
(map.json + apply_map.py two-phase count-verified; takeover/ holds
fix1.py, gate logs, render_finish.py). Python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.

1. Copy core sources/assets to edition dir; apply_map.py replaces only
   the Chinese explanation layer with Dutch. Layer markers off:
   Japanese Han → Noto JP face, Dutch → Newsreader. D2 trailing-space
   fix kept from core svglib.
2. `run.py` → 8 SVG, TOTAL 150, zero warnings.
3. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d` (owner.txt,
   available memory checked ≥500 MB: fix-round claim 1,379 MB):
   `render.py` → cards 1950×2700 (4× supersampled) + raw print PDF;
   `tools/webpdf.py svg <scratch>/web-raw2.pdf`.
4. Print: `tools/jpeg_passthrough.py` + `tools/font_dedup.py`.
   Web: `tools/flate_to_jpeg.py --quality 80` (q80 diff within gate,
   no q85 needed).
5. Text: `textmd.py` exported from source literals (fix round:
   seg_title/mark_reader wrappers unwrapped, instr= labels, e.bridge
   instructions, Uitleg gloss prefix, all 150 P8 key+note lines;
   Dutch stub + `## Pagina N` headings).

## Measurements / gates (this edition, measured 2026-12-15)

- run.py TOTAL 150, zero FLOW/HEAD/BOX/OPTION/MATCH warnings.
- freeze diff vs core: added CJK 13, adjudicated (ja-en precedent 14):
  Japanese core vocabulary quoted inside Dutch notes （敗者復活， ゆず湯，
  言語化， 満月， 家計， 値上げ） + 1 ideographic space. No new
  target-language content; Japanese body unchanged. Added Latin
  strings 412 (the Dutch explanation layer).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (Dutch translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 0 DEFECT / 0 OBSERVE (35 titles, 449 body lines).
- spill_sweep: 0 SPILL (119 OBSERVE).
- ja-core-checks: golden PHRASE=1 each, kinsoku [], TO-FILL=5,
  VOL.9=10, VOL.8=0.
- pdftotext print = web byte-identical, 52,677 B each (>0); 8 pages both.
- Web flate q80 render diff (72 dpi mean abs) 0.0000759 ≤ 0.0005
  (q80 kept, no q85 needed).
  Text layers unchanged by compression.
- pdffonts: print Noto Sans/Serif CJK JP + Newsreader only (no SC);
  web Lucerna-prefixed JP + Newsreader likewise.
- P8 answer max baseline y=2516.68 (true SVG text y), min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo (14 Mon … 27 Sun,
  31 Thu, Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun).
- All 8 cards viewed full-size after final render: badges, footers,
  right edges clean, no frame-edge contact; fixes in
  proofread-round1.md.

## Deliverables SHA-256

- `2026-w52-ja-nl.text.md` 49,440 B
  `6e0948bb8109e7124aa6c98e45e65eecff592a546e3b3f47f1cabf99f793a7aa`
- `Lucerna-VOL9-JA-NL.pdf` 701,108 B
  `84fcde45161a3d0b8493dd49bc841e55011dde3bb14efb83dce1cda79213518b`
- `Lucerna-VOL9-JA-NL-web.pdf` 1,344,054 B
  `fe4d71a76377fc004a0b4317776da1d7c32a6cb48562c8882b0458f84be72424`
- `ABSTRACT.txt` 314 B (Dutch single line, no ASCII double quotes)
  `6d4caa927256841567ebb4ad873d6ce73b23bd136a1a313467d316b2f3f5f2aa`

## Proofread record

Builder self-proofread round 1 complete (11 Dutch-layer fixes, then
rebuild + re-gate + re-render); see `proofread-round1.md`.
Independent round 2 NOT FINAL (4 issues); fix round done 2026-12-15:
text.md exporter completed + Dutch stub/headings, jij/jouw unified
(gebruik jij / zoek jouw nummer; zero bare `je` in Dutch layer),
note 96 grammar, note 93 denominator; re-rendered + re-gated, see
`FIX-LOG.md`. Not FINAL — independent re-proofread required (SOP §8).
Independent round 3 NOT FINAL (1 issue); fix round done 2026-12-15:
P7 Foutenkliniek first Dutch line shortened to "Voor een deadline
gebruik jij までに: uiterlijk die dag." so the colon stays on the
までに line (jij kept, inclusive-deadline sense kept); same-class
visual-line scan (1,469 lines) 0 line-initial punctuation/closing
symbols and 0 line-final option labels; re-rendered + re-gated,
see `FIX-LOG.md`. Not FINAL — independent re-proofread required
(SOP §8).
No insert, commit, push, or index.json change.
