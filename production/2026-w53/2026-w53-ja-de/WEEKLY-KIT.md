# WEEKLY-KIT — W53 ja-de (VOL.10)

## Spec

- Target: Japanese (`ja`); reader native: German (`de`). Issue week
  2026-12-28–2027-01-03, VOL.10. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Ausfüllen 50, Auswahl 51, Zuordnen 12, Satz bilden 8,
  Richtig/Falsch 11, Lückentext 13, Übersetzen 4, Schreiben 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ja/`
  FINAL (proofread-round4-independent.md). Core four SHA re-verified
  before building: text `17b32f17…0701` 37,106 B; print
  `bbc51212…ef8` 916,662 B; web `9ca82918…719` 1,764,869 B;
  ABSTRACT `64f5c5a1…295` 302 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in German via
  map.json/apply_map.py (231 entries, 478 replacements, two-phase
  count-verified; scratch-fanout-ja-de). Masthead pairing badge
  日本語版 VOL.10 retained; footer
  `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.10　Japanischer Text　Deutsche Erklärungen`;
  page line `Seite {n} von 8`; gloss prefix `Anm. — `.
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; German layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (no Simplified-Chinese glyph forms). pdffonts: JP faces +
  Newsreader + UnifrakturMaguntia only, no SC (print and web).
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W52 ja-de precedent (Japanese section names).

## TO-FILL (printed bridges, 6, byte-identical to core)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-ja-de`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-ja-de`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt verified own, MemAvailable 1,825 MB ≥ 500):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix);
   the render process was SIGTERM-killed after the 8 cards under CPU
   contention, leaving its own stale lock (pid dead, >30 min), which
   the builder removed after verifying ownership; print PDF then
   built from the same SVGs (render.py second half verbatim,
   cairosvg svg2pdf + pypdf) and `tools/webpdf.py svg
   <scratch>/web-raw.pdf` under a fresh atomic lock
   (MemAvailable 1,325 MB), released own lock.
3. Print: `tools/jpeg_passthrough.py <raw> <edition>
   <scratch>/print-jpeg.pdf` then `tools/font_dedup.py
   <scratch>/print-jpeg.pdf Lucerna-VOL10-ja-de.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL10-ja-de.web.pdf --quality 80`.
5. Text: `textmd.py . 2026-w53-ja-de 2026-w53-ja-de.text.md <title>`
   exported from source literals.

## Measurements / gates

- Print PDF 735,851 B (<1 MB); web PDF 1,369,199 B; text.md
  37,385 B; ABSTRACT.txt 383 B (German single line, no ASCII
  double quotes).
- pdftotext print vs web byte-identical, 50,267 B each (>0);
  compression chains text-identical to raw PDFs.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000049,
  max page 0.000124 (≤0.0005). Print passthrough+font-dedup diff
  mean 0.003319 (font-dedup hinting change, same class as core;
  text identical, cards visually verified clean).
- freeze.py baseline 8/8 byte-identical, core untouched; freeze
  diff --strict-cjk: added CJK = 7 × U+3000 ideographic space
  (German furniture separators) + 予/測 ×1 (Japanese term 予測
  cited in the P8 match note 143, where the core note's right side
  was simplified 预测), zero other added kanji/kana; Latin added
  405 strings (per page 22/37/30/23/33/29/48/183; re-measured
  round 3, correcting the round-1 KIT figures 6 / 407).
- p8.py compare --total 150: CLEAN, 150/150 noted both sides,
  keydiff [137, 138, 139, 140] (P8 E-section translation keys,
  expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 472 body lines, 0 DEFECT.
- spill_sweep: 0 SPILL (112 OBSERVE) after shortening two P2
  word-box German glosses that spilled below their fixed-height
  boxes in the first run (2 SPILL → fixed → re-run clean).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=6,
  VOL.10=10, VOL.9=0.
- P8 answer max baseline y=2528.85 (SVG, footer excluded),
  answer min font 13.3 px.
- Dates/weekdays verified `date -d` Asia/Tokyo: Dec 28 Mon,
  29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon,
  7 Thu, 10 Sun, 11 Mon.
- All 8 cards visually inspected: no overflow/overlap/footer
  intrusion; German layer clean on every page.

## SHA-256

- `2026-w53-ja-de.text.md` 37,385 B
  `538f850b8b541bda8fbde5f2ed18134b5cd514339fca34346ba6be8406ad1b9d`
- `Lucerna-VOL10-ja-de.pdf` 735,851 B
  `a69fe7dcf90ea464160c3abaf6424f0040c915bd7467446e5a0ce74f69c19646`
- `Lucerna-VOL10-ja-de.web.pdf` 1,369,199 B
  `20f3abb7d4ee5510ce65388a1b33164f49c31ad74733e8cb029d0aac8ee6d3f8`
- `ABSTRACT.txt` 383 B
  `7e321129c79589db54d09242f1e8d29fe52346eb6f18711be737724bb45e8af8`

## Proofread record

Builder self-proofread round 1 complete (full German layer + all
150 keys/notes + dates + 8 cards), zero remaining issues; see
`proofread-round1.md`. Independent round 2 NOT FINAL, 3 findings
(P8 „keine einzige Lösung“ wording, KIT freeze counts 6/407 vs
measured 7/405, P7 space before full stop); see
`proofread-round2-independent.md`. Round 3 fix applied all three
(P8 → „keine einzige richtige Lösung“, P7 → „….“, KIT counts
corrected to the re-measured 7 × U+3000 + 予/測 ×1 and Latin 405),
full re-render and all gates re-run clean; see `FIX-LOG-round3.md`
and `proofread-round3.md`. Not self-certified FINAL — a fresh full
independent round is required before FINAL (SOP §8), after the
TO-FILL fill.
