# WEEKLY-KIT — 2026-w52-ja-es (VOL.9)

Fan-out edition: target Japanese, reader Spanish. Issue dates
2026-12-21–2026-12-27. Built 2026-12-14 from core-ja; Japanese target
text frozen, explanation layer rewritten natively in Spanish.
Status: proofread-round2 NOT FINAL (6 issues) fixed 2026-12-14
(see SYNC-LOG fix cycle); ready for fresh independent proofread.
Not self-certified FINAL.

## Core (verified on disk before build)

Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ja/`

| file | bytes | sha256 |
|---|---|---|
| 2026-w52-ja-zh-cn.text.md | 38,325 | 2350bdcd0d3aa54d62913e34a9150b75a0d6d4b07fa8a289d05dedca8e7aa81c |
| Lucerna-VOL9.pdf (print) | 916,947 | 26867896ba1cbe5fbf8a0ebc583ac11838c712b0cf0c7c6c3916e5dca46b8bf2 |
| Lucerna-VOL9-ja-web.pdf | 1,732,763 | 74f12d2b6470b1806214cad2eec2482df1b70fbe3bceaa2da9f18bb1a4c8736d |
| ABSTRACT.txt | 357 | 6552c7689405203926f2ff3e0e9648a0593b07e67f5855da3c39225191a63b87 |

## This edition — four deliverables

| file | bytes | sha256 |
|---|---|---|
| 2026-w52-ja-es.text.md | 38,751 | fc1f2709ea156fa291a682061e51bbcc8e7c147fa2935466e13ac89ce6d5e1ec |
| Lucerna-VOL9-JA-ES.pdf (print) | 708,543 | 96183af2de83be1fa22c71eff0802698541095aaf747152f1deb5aa5812cb18b |
| Lucerna-VOL9-JA-ES-web.pdf | 1,350,846 | 80789d84710d71f3f818254e8c7845b6263d60d979b02cd80095adb37b6b8be2 |
| ABSTRACT.txt | 369 | f7ca2fc4ce389639da072751dc890290de2871a666b9971281c3af3ec66b2827 |

ABSTRACT is one Spanish line, no ASCII double quotes. Print PDF under
1 MB. Both PDFs 8 pages, 1462.5 x 2025 pts.

## Contents

Headline: M-1グランプリ、新王者が決定. 150 exercises
(P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 48 / B1 75 / B2 27;
completa 50, opción múltiple 51, relacionar 12, construye una frase 8,
verdadero o falso 11, cloze 13, Traduce 4, Redacción 1).
MCQ keys A17/B17/C17; two-option cloze A7/B6. P8 writing model
152 chars. P8 answers last baseline y=2530.35, min font 13.3 px
(9.98 pt in print PDF spans).

Spanish furniture follows W51 ja-es: gloss prefix "Nota — ",
"Página {N} de 8", "— Página {N} —", footer
"Lucerna SEMANARIO JAPONÉS VOL.9 Texto en japonés Explicaciones en
español". Numerals kept exactly as printed in core (45,473 / 12,663 /
20.8% / 21.0975) to match keys. Japanese terms quoted in the Spanish
layer use 「…」 (see proofread-round1.md, junction defect).
までに rendered "a más tardar" throughout.

## TO-FILL (5, preserved verbatim from core; fill only from official
sources after the events, never invent)

1. P1 M-1 champion name/result — after the Dec 20 final.
2. P3 Kōhaku song list — when NHK announces.
3. P4 figure-skating champions — after Dec 26 (women) / Dec 27 (men).
4. P4 high-school ekiden men's + women's champion schools — after Dec 20.
5. P4 Emperor Cup quarter-final results — after Dec 23.

## Build reproduction

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-ja-es/`
(map_pairs.json / map.json 254 entries, 495 replacements; apply_map.py
count-verifies every replacement in memory before writing).

1. Copy core sources/assets/cards/svg into the edition dir.
2. `make_pairs.py`, `make_pairs2.py`, `apply_map.py --count`,
   `apply_map.py` (longest-old-first).
3. `tools/venv/bin/python run.py` — TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE / OPTION TOO WIDE / MATCH RIGHT
   WRAPS. P7 teaser ends y=2549.24, P8 keys flow ends y=2413.
4. `textmd.py . 2026-w52-ja-es 2026-w52-ja-es.text.md "<title>"` —
   497 items, pages 1–8.
5. Render under the shared render lock with available memory
   ≥500 MB (claimed 2026-12-14T18:08:09Z, available 758 MB):
   `render.py` (cards 1950x2700 + raw print PDF 11,730,668 B),
   `tools/webpdf.py svg <scratch>/web-raw.pdf` (1,835,575 B),
   `tools/jpeg_passthrough.py` (9,974,188 B),
   `tools/font_dedup.py` → print 707,975 B,
   `tools/flate_to_jpeg.py --quality 80` → web 1,350,273 B.

## Gates (2026-12-14)

- freeze baseline: 8/8 SVGs byte-identical on rebuild.
- freeze diff --strict-cjk vs core: added CJK = 1 ideographic space
  (U+3000, P5 gloss rewrap separator); no target text added.
  Tool exits FAIL on that single separator; adjudicated, see
  proofread-round1.md.
- p8 compare: CLEAN, 150/150 noted, missing/extra none,
  keydiff [137, 138, 139, 140] (Spanish translation keys, expected).
- occlusion_audit (selftest OK): 0 flags, 0 new vs core.
- boxtitle_check: 35 titles, 445 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep: 35 boxes, 0 SPILL (120 OBSERVE).
- head_check on run log: PASS, 0 defects.
- ja-core-checks: golden PHRASE 1 each x8, kinsoku 0, TO-FILL 5,
  VOL.9 present, VOL.8 0.
- style_check: 8 pages, paper present, badges 141, badge mismatches
  none, badge text Latin-only.
- pdftotext print vs web: byte-identical, 53,276 B each (real text
  layer both).
- Render diff 72 dpi mean-abs: web raw vs flate q80 overall 0.000076
  (max page 0.000213) ≤ 0.0005, q80 kept. Print raw vs final overall
  0.000162 (max page 0.000522, P8 photo downscale).
- pdffonts: Japanese faces only (Noto Sans/Serif CJK JP) + Newsreader
  + UnifrakturMaguntia; no Simplified Chinese face in either PDF.
- Cards: 8 x 1950x2700, all viewed; Spanish diacritics
  (á é í ó ú ñ ¡ ¿ ō) render correctly.

## Sources

Inherited from core-ja (trend-ja.md / core WEEKLY-KIT.md); no new
facts introduced in the Spanish layer. Images: assets/CREDITS.md
(all CC0 / public domain, carried from core).
