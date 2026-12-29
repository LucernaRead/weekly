# WEEKLY-KIT — 2027-w01-ja-es

Japanese target × Spanish reader. 2027-w01 = VOL.11, issue week
2027-01-04–01-10. Headline: 仕事始めの月曜、街が動き出す. 8 pages,
A2–B2, 150 exercises (P1 10 / P2–P6 18 each / P7 12 / P8 38;
A2 48 / B1 75 / B2 27).

## Core (round3 zero new findings; NOT FINAL only for 7 TO-FILL)

| file | bytes | sha256 |
|---|---|---|
| 2027-w01-ja-zh-cn.text.md | 38,971 | 1848326c40886be3561bbbfce7aaac926a919a437b09ba22e19cbae69d8cc804 |
| Lucerna-VOL11.pdf | 925,848 | 9f836cfc347a24a26abe0c82609ad0a4d86085a3a55113f88bfd2ec8574752f9 |
| Lucerna-VOL11-ja-web.pdf | 1,777,119 | cc4471b80807503d563a77c7ce00c5a4d5a10f85e5aa5b59f3338155dc229d2d |
| ABSTRACT.txt | 313 | ee445ebe64802e72a503d0bca20caea51dfe8af8aa488d13414975f9e1e13384 |

Four SHA re-verified on disk against dispatch values — exact match.
Core not modified.

## This edition

| file | bytes | sha256 |
|---|---|---|
| 2027-w01-ja-es.text.md | 39,251 | ed395d8e4574aeaca2ed8c142b1eeceb5b176650382377bb40f62e77c19f13b2 |
| Lucerna-VOL11-JA-ES.pdf | 747,530 | 65126af4f790ba44e0075ef99d5efec15d631bc7b77598db56cb3fa5eb034cb0 |
| Lucerna-VOL11-JA-ES-web.pdf | 1,374,430 | 026a6a640a137f1f33f56f065dd507e1f360c417c5b3f9abcb5e383f306984ce |
| ABSTRACT.txt | 346 | ca89aeac3d58c890e770b74c6d24d4ac67b9fefc7ad72636418bc4c37688beba |

## TO-FILL (7, preserved verbatim, not filled)

1. P1 大発会 day share-price movement — after Jan 4 trading.
2. P3 二十歳のつどい ceremony scenes — after Jan 10–11 ceremonies.
3. P3 紅白歌合戦 result — after Dec 31 broadcast.
4. P4 春高バレー men's/women's champions — after Jan 10 finals.
5. P4 花園 champion — after Jan 7 final.
6. P4 大学ラグビー champion — after Jan 10 final.
7. P4 箱根駅伝 overall winner — after Jan 3 return leg.

## Build reproduction

Spanish layer applied to copies of the core sources via a
count-verified map (scratch:
hidden_files/w01/scratch-fanout-ja-es/; make_pairs.py → map.json →
apply_map.py, two-phase verify-then-write, recopies the 8 source
files from core-ja each run). Final map: 223 entries, 475
replacements, 0 zero-count. Sources never hand-edited.

Chain: run.py (TOTAL 150, zero warnings) → dump_reg.py → textmd.py →
render under render.lock.d → tools/webpdf.py →
tools/jpeg_passthrough.py → tools/font_dedup.py (print) →
tools/flate_to_jpeg.py --quality 80 (web).

Render: lock claimed 2026-12-28T14:40:20Z (owner
w01-ja-es-builder, MemAvailable 768 MB; before webpdf 1721 MB),
released 2026-12-28T14:55:51Z, own lock only. Earlier claim loops
timed out under contention (fr-de/ja-de/ko-ja/de-es holders) without
touching others' locks; tight 0.25 s polling finally claimed.

Layout adjustments in map (core text unchanged): P4 gloss shortened
+ gap=0 on gloss and preceding paragraph (FLOW OVERFLOW fix);
P7 frame-box title shortened to "Estructura" (boxtitle DEFECT fix);
P7 A2 gloss second separator ASCII space (strict-CJK U+3000 fix,
W53 footer precedent).

## Gates (final SVG/PDF)

- run.py RC=0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  OPTION TOO WIDE; by level A2 48 / B1 75 / B2 27; by type completa
  50, opción múltiple 51, relacionar 12, construye una frase 8,
  verdadero o falso 11, cloze 13, Traduce 4, Redacción 1.
- freeze.py baseline core-ja: 8/8 SVGs byte-identical, core
  integrity re-hash OK.
- freeze.py diff --strict-cjk RC=0, TOTAL added CJK characters: 0.
- p8.py compare --total 150 RC=0, CLEAN, 150/150 noted,
  missing=[], extra_count=0, keydiff=[137,138,139,140] (Spanish
  translation keys, expected).
- occlusion_audit.py RC=0, selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check.py RC=0, 35 titles, 480 body lines (after round-2 fix),
  0 DEFECT/OBSERVE/marginal.
- spill_sweep.py RC=0, 35 boxes, 0 SPILL, 121 OBSERVE (after round-2 fix).
- ja-core-checks.py: golden PHRASE=1 each ×8, kinsoku hits [],
  TO-FILL 7, VOL.11 count 10, VOL.10 count 0.
- Exercise keys vs core (AST): 150/150, diffs only #137–140
  translation keys + #150 writing key (Spanish, expected).
- pdftotext print vs web byte-identical, 52,706 B each (>0; after round-2 fix).
- pdffonts: Japanese faces only (Noto Sans/Serif CJK JP) +
  Newsreader + UnifrakturMaguntia; no SC face. Both PDFs 8 pages,
  1462.5×2025 pt. Print PDF 747,530 B (<1 MB).
- Render diff at 72 dpi, mean abs: web raw→q80 mean 0.000091
  (max page 0.000364, ≤0.0005 gate).
- P8 answer area: min font 13.3 px (source units); last baseline
  measured from SVG text y = 2514.92, footer excluded.
- Dates/weekdays verified `date -d` Asia/Tokyo: Jan 4 Mon – Jan 11
  Mon, Jan 16 Sat, Jan 17 Sun — matches printed weekdays.
- All 8 cards viewed page by page (see proofread-round1.md).

## Sources

Core-ja edition and its WEEKLY-KIT; trend-ja.md (2026-12-28);
W53 ja-es edition for Spanish furniture conventions. No new facts
introduced; TO-FILL not filled. Not self-certified FINAL —
independent proofread required, and publication blocked on the
post-event TO-FILL fill sweep + full re-proofread (SOP §8).

## Round-2 fix (2026-12-28, proofread-round2-independent.md)

8 Spanish-layer findings fixed via map.json (223 entries, 475
replacements; sources recopied from core-ja, core untouched,
answer keys unchanged, 7 TO-FILL preserved): ABSTRACT vóley/Hanazono
placement; note 59 Higashiyama; 松の内 periodo sense; 小寒 frío
menor; 連覇 títulos seguidos / 挑む aspirar a; P7 tomadas de este
número; までに a más tardar; lengua japonesa / 4.000 / informática.
Re-rendered under render lock (avail 2,891 MB at claim, 2,539 MB
before webpdf, own lock released), both PDFs q80. Gates re-run all
green (see FIX-LOG.md); 8 cards viewed clean. NOT FINAL until
TO-FILL fill + fresh full independent round. Not published, no git.
