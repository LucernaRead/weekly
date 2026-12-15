# WEEKLY-KIT — W52 ja-de (VOL.9)

## Spec

- Target: Japanese (`ja`); reader native: German (`de`). Issue week
  2026-12-21–2026-12-27, VOL.9. 8 pages, A2–B2, 150 exercises
  (A2 48 / B1 75 / B2 27; pages 10/18/18/18/18/18/12/38; types
  Ausfüllen 50, Auswahl 51, Zuordnen 12, Satz bilden 8,
  Richtig/Falsch 11, Lückentext 13, Übersetzen 4, Schreiben 1).
- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`
  FINAL round 4. Core four SHA re-verified 2026-12-14 before resuming:
  text `2350bdcd…aa81c` 38,325 B; print `26867896…8bf2` 916,947 B;
  web `74f12d2b…736d` 1,732,763 B; ABSTRACT `6552c768…3b87` 357 B.
- Japanese core text frozen byte-identical; explanation layer
  (Simplified Chinese in core) rewritten natively in German.
  Masthead pairing badge 日本語版 VOL.9 retained; footer
  `Lucerna　JAPANISCHE WOCHENZEITUNG VOL.9　Japanischer Text　Deutsche Erklärungen`;
  page line `Seite {n} von 8`; gloss prefix `Anm. — `.
- Fonts: Japanese core → Noto Serif/Sans CJK JP face; German layer →
  Newsreader (Latin). SC face disabled in `svglib.py` reader-layer
  routing (no Simplified-Chinese glyph forms). pdffonts: JP faces +
  Newsreader + UnifrakturMaguntia only, no SC.
- Band titles スポーツ　体育 / 若者・エンタメ　青年 retained as in
  core and W51 ja-de precedent (Japanese section names).

## Resume note (2026-12-14)

First builder was interrupted by a runtime restart after translation,
SVG build and gates, before rendering. Resumed builder verified the
existing state instead of rebuilding: core four SHA re-computed and
matching; edition sources re-run (`run.py` TOTAL 150, zero warnings)
reproduced all 8 SVGs byte-identical; all gates re-run fresh;
translation layer proofread in full (see proofread-round1.md);
rendering and PDF chain completed under the render lock.

## TO-FILL (printed bridges, 5, byte-identical to core)

1. P1 M-1 champion name/result — after Dec 20 final.
2. P3 紅白 song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26/27.
4. P4 高校駅伝 champion schools — after Dec 20.
5. P4 天皇杯 quarter-final results — after Dec 23.

## Build reproduction

Explicit absolute paths; python
`/home/hatch/workspace/weekly-git/tools/venv/bin/python`.
Edition dir `/home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-ja-de`.
Scratch `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-de`.

1. `run.py` → 8 SVG, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
   BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT WRAPS.
2. Render under atomic lock
   `/home/hatch/workspace/weekly-git/tools/render.lock.d`
   (mkdir claim, owner.txt, 2 s tight poll, MemAvailable 1,146 MB ≥ 500):
   `render.py` → `cards/*.png` 1950×2700 (4× supersample, D2 fix) +
   raw print PDF; `tools/webpdf.py svg <scratch>/web-raw.pdf`.
3. Print: `tools/jpeg_passthrough.py <raw> <edition> <scratch>/print-jpeg.pdf`
   then `tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL9-ja-de.pdf`.
4. Web: `tools/flate_to_jpeg.py <scratch>/web-raw.pdf
   Lucerna-VOL9-ja-de.web.pdf --quality 80`.
5. Text: `2026-w52-ja-de.text.md` exported from source literals.

## Measurements / gates (re-run 2026-12-14 on resume)

- Print PDF 708,946 B (<1 MB); web PDF 1,354,114 B; text.md 38,672 B;
  ABSTRACT.txt 471 B (German single line, no ASCII double quotes).
- pdftotext print vs web byte-identical, 51,692 B each (>0);
  compression chains text-identical to raw PDFs.
- Web flate q80 render diff (72 dpi mean abs): mean 0.000069,
  max page 0.000187 (≤0.0005, no q85 needed). Print
  passthrough+font-dedup diff mean 0.003483 (font-dedup hinting
  change, same class as core 0.00274; text identical, cards
  visually verified clean).
- freeze.py baseline 8/8 (first builder); freeze diff --strict-cjk:
  added CJK = 5 × U+3000 ideographic space only (German furniture
  separators), zero added kanji/kana; Latin added 415 strings.
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (P8 E-section translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 444 body lines, 0 DEFECT.
- spill_sweep: 0 SPILL (116 OBSERVE).
- ja-core-checks: kinsoku 0, golden PHRASE=1 each (8), TO-FILL=5,
  VOL.9=10, VOL.8=0.
- P8 answer max baseline y=2514.92 (SVG), answer min font 13.3 px.
- All 8 cards visually inspected: no overflow/overlap/footer
  intrusion; German layer clean on every page.

## SHA-256

- `2026-w52-ja-de.text.md` 38,672 B
  `a057f0b6a50aec7e6447a804de70f6eeca7e9dd7fae43e5ddd7c00c17ecf0402`
- `Lucerna-VOL9-ja-de.pdf` 708,946 B
  `61508e6fcc738804b55ec107ffbddef23182f8dd5f41043964310cf56fc9d7ee`
- `Lucerna-VOL9-ja-de.web.pdf` 1,354,114 B
  `22655571f743d53acb992c7ff0464533de359129109fefc661c13ef25532742c`
- `ABSTRACT.txt` 471 B
  `bd68518e8c8acbb0aee4be278e4edde44a1cfbff657d2b2a76e946fbe6075d35`

## Proofread record

Builder self-proofread round 1 complete (resumed builder, full
German layer + all 150 keys + dates + 8 cards), zero remaining
issues; see `proofread-round1.md`. Not self-certified FINAL — a
fresh full independent round is required before FINAL (SOP §8).
