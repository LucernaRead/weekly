# WEEKLY-KIT — 2027-w01-de-ko (VOL.11)

Builder self-check complete; **not FINAL** — independent proofreader
decides. Not inserted, not published, `index.json` untouched.

## Spec
- German target text frozen verbatim from `core-de`; Korean explanation
  layer rewritten natively (해요체). Issue 2027-01-04–01-10, 8 pages,
  150 exercises (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12,
  P8 38; A2 69 / B1 68 / B2 13; types 빈칸 채우기 55, 객관식 52,
  문장 만들기 13, 단어 짝짓기 12, 옳고 그름 판단 8, 대화 완성 5,
  문장 바꾸기 4, 쓰기 1). P8 model text 100 words. P8 answers minimum
  font 9.75 pt; lowest answer baseline SVG y=2541.68, footer rule
  y=2596.
- Masthead pairing badge `본문은 독일어　해설은 한국어 — 한국어 독자를
  위한 판`; footer pairing + `제 n 면 / 총 8 면` on all 8 pages.
- Insert seed (publisher, not inserted): `exercises=150`; excerpt
  verbatim: „Am Mittwoch ist in drei Ländern Feiertag."
- ABSTRACT: Korean single line, no ASCII double quotes, 478 B.
- Images: same licensed files as core (assets/CREDITS.md); no new images.
- Trend pool: `hidden_files/w01/trend-de.md` (core builder's).

## Core (read-only) four SHA-256
- text `2027-w01-de.text.md` 44,951 B
  `1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90`
- print `Die-Lucerna-VOL11-de.pdf` 638,947 B
  `f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8`
- web `Die-Lucerna-VOL11-de-web.pdf` 352,228 B
  `6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9`
- ABSTRACT 374 B
  `71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4`

## This edition four SHA-256
- text `2027-w01-de-ko.text.md` 46,053 B
  `17847b67b068e7d2bc6a74f32385e873deb378337ef57e972773bc4a5c911ad2`
- print `Die-Lucerna-VOL11-de-ko.pdf` 666,010 B
  `8fa832d712b379c6b705ffbede9fb78711a76f5c3d90619875a02dafbffe8b6c`
- web `Die-Lucerna-VOL11-de-ko-web.pdf` 622,414 B
  `92245ac4cabef54ef04706ede235578fa98fdee404c3315c12e827b1f0b5a24b`
- ABSTRACT 478 B
  `a545b6890a74c772c61760299d5dfb62efc7b5a71b58c042a2937bda5a5368df`

## Build / reproduce
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-ko/`
(map.json 165 entries, apply_map.py two-phase count-verified,
patch_svglib.py, patch_aux.py, seam_scan.py, render_driver.sh, gate
logs, raw PDFs). Build ran in scratch copy (OUT repointed), artifacts
copied back; render under shared lock (avail 4,801 MB at claim) +
memory gate, own lock released.
```
<venv> run.py            # TOTAL 150, zero FLOW/HEAD/BOX warnings
<venv> dump_reg.py       # reg.json + 2027-w01-de-ko.text.md
<venv> verify.py         # rc=0
<venv> tools/freeze.py baseline --build core-de --core-svg core-de/svg
<venv> tools/freeze.py diff --core-svg core-de/svg --edition-svg svg
<venv> tools/p8.py compare --core-p8 core-de/svg/p8-uebungen.svg --edition-p8 svg/p8-uebungen.svg --total 150
<venv> tools/occlusion_audit.py svg --core core-de/svg
<venv> tools/boxtitle_check.py . ; tools/spill_sweep.py .
<venv> render.py         # cards + print raw (under render lock)
<venv> tools/flate_to_jpeg.py --quality 80 print-raw print-q80
<venv> tools/font_dedup.py print-q80 Die-Lucerna-VOL11-de-ko.pdf
<venv> tools/webpdf.py svg raw-web.pdf
<venv> tools/flate_to_jpeg.py --quality 80 raw-web Die-Lucerna-VOL11-de-ko-web.pdf
```

## Measurements / gates (final build)
- run.py TOTAL 150, zero warnings; verify.py rc=0 (verbatim 8/8 ×2,
  MUSTER 100, TO-FILL 18, footer/pageline 8/8, min fonts P8 9.75 pt,
  others 11.625–12.75 pt).
- freeze baseline 8/8 SVG byte-identical, core integrity intact.
  freeze diff rc=0: added CJK 2,184 = Korean layer; added Latin 216
  adjudicated as run fragments split at Hangul boundaries (headwords,
  keys, digits) — no new German core text. Source diff vs core touches
  only explanation lines (same as de-en/de-ja + notes 87/127).
- Registry vs core: keys identical except 150 (열린 문제); notes
  changed 99/150. p8 noted set 150/150; compare CLEAN missing=[],
  extra=0, keydiff=[150].
- occlusion_audit 0 flags, NEW vs core 0 (selftest OK). boxtitle
  32 titles, 473 body lines, 0 DEFECT. spill 32 boxes, 0 SPILL.
- style_check rc=0, badges 141 mismatch 0; pdf_edge_scan 0 TOUCH/NEAR.
- Seam scan: 401 Hangul↔Latin junctions, min ink gap 1.12 px =
  0.84 pt, none below 0.5 pt gate, none negative.
- pdftotext print = web byte-identical, 46,748 B; raw→final text
  identical both; TO-FILL 18 in text.md/print/web; 8 pages
  1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **KR only**, emb/sub/uni yes; no SC/TC/JP face.
- Print 666,010 B (raw 6,187,466 → flate q80 3,312,274 → font_dedup);
  render diff raw vs final worst 0.000126, mean 0.000039 (≤0.0005).
  Web 622,414 B (raw 1,548,280 → flate q80); worst 0.000367,
  mean 0.000119 (≤0.0005).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; KR
  glyph forms correct; badge/footer pairing visible.
- Dates verified `date -d`: 2027-01-04 Mon … 2027-01-10 Sun.

## TO-FILL (12 items, 18 markers, verbatim from core)
1 Berlin Yeah 27 attendance (P1) · 2 Dinner for One ratings (P1,P3) ·
3 Sternsinger Münster count (P1,P3) · 4 NEINhorn audience (P1,P3) ·
5–8 Vierschanze/Tour de Ski/Biathlon/Bundesliga results (P4) ·
9 Darts final (P4,P5) · 10 Silvesterlauf (P4) · 11 fireworks
sales/PM (P4,P6) · 12 reader letters (P7). Nothing pre-written.

## Proofread
proofread-round1.md: builder self-check, 4 findings fixed + rebuilt +
gates re-run (not FINAL). Fresh independent round required (SOP §8.4).
No insert/commit/push; weekly-direct untouched.
