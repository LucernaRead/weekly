# WEEKLY-KIT — 2026-w53 it-ja (Italian target × Japanese explanation)

La Lucerna イタリア語週刊 VOL.10, week of Monday 2026-12-28 to Sunday
2027-01-03. Eight pages, 150 exercises, A2–B2. Italian core layer frozen
byte-for-byte from core-it; explanation layer in native Japanese throughout.
Builder self-check complete; **not FINAL** — awaiting independent proofread.
Not published: no insert, commit, push, or index.json change by the builder.

## Insert seed (for the publisher, verbatim)

- excerpt: `Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni.`
- exercises: 150

## Core (read-only source)

`/home/hatch/workspace/weekly-git/production/2026-w53/core-it/` — FINAL per
independent proofread round 6 (2026-12-21, zero findings). Core four
deliverables, recomputed by the builder and unchanged after the build:

- `2026-w53-it.text.md` — 50,453 B — `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a`
- `La-Lucerna-VOL10.pdf` — 449,679 B — `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc`
- `La-Lucerna-VOL10-web.pdf` — 371,943 B — `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7`
- `ABSTRACT.txt` — 314 B — `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f`

## Furniture and translation decisions

- Japanese furniture inherited from W52 it-ja same slots, VOL.9 → VOL.10:
  footer `La Lucerna　イタリア語週刊 VOL.10　本文はイタリア語　解説は日本語`,
  page line `{n} ページ（全8 ページ）`, gloss prefix `解説 — `, kicker
  `イタリア語週刊　VOL.10　CAPODANNO　CENONE　SERIE A`, band and box
  appendages (ニュース / 今度はあなた / 要点 / クイズ / あなたは？ /
  よくある間違い / 今週のことば / 来週 (VOL.11) …), exercise types
  文を完成させなさい 62 / 選択問題 61 / 語彙の組み合わせ 12 /
  文を作りなさい 7 / 正誤問題 3 / 誤りを見つけなさい 4 / 作文 1.
- Writing task follows the W52 it-ja form: bridge
  `作文のテーマ（正しい答えは1つではない）。モデル文（88語）は下にある。`,
  key `(自由なテーマ、モデル文は下)`, note `Hの枠のモデル文（88語）`.
- `svglib.py` is the W53 en-ja Japanese layer verbatim (JP face layering,
  kern-off measurement, kinsoku sets, Latin→CJK junction pad). One layout
  tweak: P7 B1 head set at 23.5 pt (kern-off width 423.2 vs column 422.5).
- Translation applied via map.json two-phase count verification
  (271 entries, 503 replacements + 5 ESERCIZI headings), then four
  count-asserted fix scripts (gloss shortening P2/P6, P1 word-of-week title
  revert after occlusion EDGE, P1 top-line shortening, match instruction
  shortening, P1 bridge rewording). Map and fix scripts live in scratch
  `scratch-fanout-it-ja/`.
- Facts tables, schedules, programme rows and contents kept Italian as in
  W52 it-ja / W53 it-de; captions, credits, bridges, glosses, instructions,
  match definitions, answer notes, chart axis/footnote in Japanese.
- P4 two TO-FILL lines kept verbatim Italian (as it-de) to preserve
  TO-FILL equivalence and order.

## Build (reproduce)

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-it-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # 8 SVG, TOTAL 150
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry + .text.md
# render under tools/render.lock.d (atomic mkdir + owner.txt, memory gate):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print raw
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/web-raw.pdf
# outside lock:
tools/flate_to_jpeg.py --quality 80 print-raw.pdf print-q80.pdf
tools/font_dedup.py print-q80.pdf La-Lucerna-VOL10-it-ja.pdf
tools/flate_to_jpeg.py --quality 80 web-raw.pdf La-Lucerna-VOL10-it-ja.web.pdf
```

## Gates (measured on the final build)

- run.py: TOTAL 150; by page 10/18/18/18/18/18/12/38; A2 46, B1 71, B2 33;
  model 88 words; zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE warnings.
  P8 keys flow ends y=2484 (bottom 2552); P3 main ends y=1592 vs guide
  bottom 1560, last baseline 1546, exercises head 1648 — no overlap.
- Registry vs core: n/page/level identical 150/150; keys identical except
  ex. 150 open-task label (translated); all 150 notes translated.
- freeze baseline: core SVGs reproduced 8/8, core integrity unchanged.
  freeze diff rc0; added CJK 3,805 chars = the Japanese explanation layer
  (strict-CJK applies to zh/ja target editions, not a ja reader edition);
  added Latin 429 run fragments from kern-off rewrapping of frozen text.
- p8 compare: core 150 noted, edition 150 noted, CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: 0 flags (selftest planted classes fired, controls silent).
- boxtitle_check: 25 titles, 305 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 29 boxes, 0 SPILL, 118 OBSERVE (box-internal lines).
- Seam scan CJK↔Latin/digit both directions: 724 joins, 0 tight/overlap
  flags; enlarged crops in scratch `qc/` (P1 top, P1 bridge, P4 match,
  P8 all printed notes) inspected.
- SVG font census: Newsreader, Noto Sans CJK JP, Noto Serif CJK JP,
  UnifrakturMaguntia only; pdffonts print/web: embedded, subset, ToUnicode,
  CJK JP only, no SC/TC/KR.
- pdfinfo both: 8 pages, 1462.5 × 2025 pt. pdftotext -layout print == web
  byte-identical (114,996 B), each identical to its raw pre-compression
  text layer. Render diff at 100 dpi, raw vs final, worst page:
  print 0.000032, web 0.000264 (≤ 0.0005).
- Minimum font by page 11.62 pt (P6 12.75 pt); P8 answers minimum 9.75 pt,
  last answer baseline 1902.3 pt, clear of the footer.
- `.text.md`: pure SVG text lines, 0 standalone serif/sans lines, no
  internal semantics (no W53/TODO/SOP/proofread/geometry/freeze/scratch).
- Dates/weekdays verified with `date -d` (Europe/Rome): 2026-12-28 Mon …
  12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-05 Tue, 01-06 Wed,
  02-16 Tue, 02-20 Sat, 10-04 Mon.
- All 8 cards inspected visually; fixes above applied and re-rendered.

## TO-FILL — 11 printed occurrences, 8 groups, same order as core, unfilled

1. Rai cast/scaletta, piazza crowds, TV ratings — P1 (2 markers).
2. Cinema weekend box-office ranking — P3 and P5 (2 markers).
3. Bormio downhill + super-G results incl. Italian placings — P4.
4. Volleyball Coppa Italia semifinalists + 2–3 Jan SuperLega scores — P4.
5. Serie A MD17 ten scores + standings — P4 article/fixtures/programme
   (3 markers).
6. Tuffo nel Tevere confirmation/jumpers/time — P4, printed “atteso”.
7. Manovra Camera/Senate vote outcomes + Gazzetta Ufficiale date — P6.
8. President's year-end message time/words — P6.

Reader-letters promise: no real letter was supplied; P7 prints the disclosed
editor example and rolls the promise to VOL.11. No letters invented.

## Deliverables (this directory)

- `2026-w53-it-ja.text.md` — 52,643 B — `3314643b43ce22fda0e217b5293d76bc95f21b4aea695853ac33923bf219b00f`
- `La-Lucerna-VOL10-it-ja.pdf` — 717,131 B — `794e8f4cb945bdb4edff6a99a8f02e571ad5e198d58f1bc9b0282cac5533d41a`
- `La-Lucerna-VOL10-it-ja.web.pdf` — 856,773 B — `4fb9277f0b9c65565ed43932054a474a2ba0f16e1a58cf11b7a8d484fceb0bec`
- `ABSTRACT.txt` — 529 B — `31941be2c6f5ab43996143494f5bdec0e48688f85189a380175ae5be4d42c181`
- Sources `bslib4.py svglib.py content12.py content34.py content56.py
  content7.py content8.py run.py render.py dump_reg.py`, `assets/`,
  8 SVG in `svg/`, 8 cards in `cards/`, `WEEKLY-KIT.md`, `SYNC-LOG.md`,
  `proofread-round1.md`.

## Status

Builder self-check complete (proofread-round1.md). **Not FINAL** until an
independent proofread returns zero findings. Not published.
