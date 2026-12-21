# WEEKLY-KIT — 2026-w53-ja-es

Japanese target × Spanish reader. W53 = VOL.10, issue week 2026-12-28–2027-01-03.
Headline: たすきをつなぐ正月、箱根駅伝. 8 pages, A2–B2, 150 exercises
(P1 10 / P2–P6 18 each / P7 12 / P8 38; A2 48 / B1 75 / B2 27).

## Core (FINAL, proofread-round4-independent)

| file | bytes | sha256 |
|---|---|---|
| 2026-w53-ja-zh-cn.text.md | 37,106 | 17b32f17aab3fdff7792466963a08eab3c0025c7eef63e0936b54eb2a3140701 |
| Lucerna-VOL10.pdf | 916,662 | bbc51212cd92290ca406e315e809fdd52aea350394525c78904099c343df4ef8 |
| Lucerna-VOL10-ja-web.pdf | 1,764,869 | 9ca82918d7c2fa790ce0a1f1c3e5dce612ab1307377d2cac7413dd8410ab4719 |
| ABSTRACT.txt | 302 | 64f5c5a1a2726015afcf57cacb1c1bc36a182a7e37857ea254573dab33051295 |

## This edition

| file | bytes | sha256 |
|---|---|---|
| 2026-w53-ja-es.text.md | 37,301 | 4f52d1c06ac5302b939ed8640dba3dac8d9d427b657b2466cd0c934448c5ddeb |
| Lucerna-VOL10-JA-ES.pdf | 734,287 | 7ce446a758b1457ae448b9aeb9d557d9c27b5a7972110dda80b5c39d139c7240 |
| Lucerna-VOL10-JA-ES-web.pdf | 1,393,544 | 8cd15021b6001a70633bd82795dc3ee8c7f3c7eb974a4ae8656a1385ce277268 |
| ABSTRACT.txt | 352 | 9d417c330064b80447e1ad206b94f2ed90be8e46a34e1406fc36cf8f9103e39c |

## TO-FILL (6, preserved verbatim, not filled)

1. P1 Hakone outbound/return/overall winners — after Jan 2–3.
2. P3 Kohaku running order + result — after NHK announcement / Dec 31.
3. P3 Record Taisho winning work — after Dec 30 broadcast.
4. P4 Hakone overall winner + seed rights — after Jan 3 return leg.
5. P4 New Year Ekiden winner — after Jan 1 race.
6. P4 University rugby semi-final results — after Jan 2 matches.

## Build reproduction

Spanish layer applied to copies of the core sources via a count-verified map
(scratch: hidden_files/w53/scratch-fanout-ja-es/; make_pairs.py → map.json →
apply_map.py, two-phase count verification). Final map: 231 entries,
472 replacements, 0 zero-count. Sources never hand-edited; every fix cycle
recopied the 8 source files from core-ja and re-applied the map.

Chain: run.py (TOTAL 150, zero warnings) → dump_reg.py → textmd.py →
render under render.lock.d → tools/webpdf.py → tools/jpeg_passthrough.py →
tools/font_dedup.py (print) → tools/flate_to_jpeg.py --quality 80 (web).

Final render: lock claimed 2026-12-21T14:43:16Z (owner w53-ja-es-builder,
MemAvailable 1547 MB; before webpdf 1728 MB), released 2026-12-21T14:52:43Z.
An earlier render (claimed 13:45:27Z, released 13:49:10Z) was superseded by
the P2/P5 gloss fixes and re-rendered.

## Gates (final SVG/PDF)

- run.py RC=0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; by level
  A2 48 / B1 75 / B2 27; by type completa 50, opción múltiple 51,
  relacionar 12, construye una frase 8, verdadero o falso 11, cloze 13,
  Traduce 4, Redacción 1.
- head_check.py: PASS, 0 defects.
- ja-core-checks.py: golden PHRASE=1 each ×8, kinsoku hits [], TO-FILL 6,
  VOL.10 count 10, VOL.9 count 0.
- freeze.py baseline core-ja: 8/8 SVGs byte-identical.
- freeze.py diff --strict-cjk RC=0, TOTAL added CJK characters: 0.
- p8.py compare RC=0, CLEAN, 150/150 noted, missing=[], extra_count=0,
  keydiff=[137,138,139,140] (Spanish translation keys, expected).
- occlusion_audit.py RC=0, 0 flags, NEW vs core 0.
- boxtitle_check.py RC=0, 35 titles, 477 body lines, 0 DEFECT/OBSERVE/marginal.
- spill_sweep.py RC=0, 35 boxes, 0 SPILL, 113 OBSERVE.
- pdftotext print vs web byte-identical, 50,628 B each.
- pdffonts: Japanese faces only (Noto Sans/Serif CJK JP) + Newsreader +
  UnifrakturMaguntia; no SC face. Both PDFs 8 pages, 1462.5×2025 pt.
  Print PDF 734,287 B (<1 MB).
- Render diff at 72 dpi, mean abs: web raw→q80 0.000076 (max page 0.000213),
  print raw→final 0.000162.
- style_check.py RC=0; badges 141 (A2 45 / B1 72 / B2 24), mismatches none;
  P8 min font 7.40 pt.
- P8 answer area: min font 13.3 px (source units); last baseline measured
  from SVG text y = 2528.85 (col 2, item 77), footer excluded.
- All 8 cards viewed; P2/P5 re-viewed after gloss fixes.

## Sources

Core-ja FINAL edition and its WEEKLY-KIT; trend-ja.md; W52 ja-es edition for
Spanish furniture conventions. No new facts introduced; TO-FILL not filled.
