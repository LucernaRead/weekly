# WEEKLY-KIT — 2027-w01 de-ru (VOL.11)

## Spec
- Target de, explanation layer Russian (native-written). Issue week
  2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises
  (A2 69 / B1 68 / B2 13; by page 10/18/18/18/18/18/12/38).
- Fan-out of FINAL core-de (independent proofread round 3, FINAL;
  TO-FILL by design, not blocking). Core layer frozen; only
  explanation layer/furniture in Russian: glosses (Прим. —), vocab
  boxes, bridges, type/instruction labels, captions, bylines, band
  subtitles, footer НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК / Немецкий текст /
  Пояснения на русском, Страница {n} из 8, answer notes.
- Russian sans routing: svglib `_D5_READER = "ru"` (Latin+Cyrillic
  explanation layer in Noto Sans Medium/Bold); D2 seam fix ported
  from W53 de-ru (serif Cyrillic run advance unkerned); the four
  «А вы?» boxes set in sans (serif Cyrillic collapsed inter-word
  spaces at run seams, seen on cards, fixed and re-rendered).
- Contents as core-de KIT (P1 Dreikönig lead, P2 Leben, P3 Kultur,
  P4 Sport, P5 Jugend, P6 Föderalismus, P7 Sprache, P8 test+answers).

## Trend & fact sources
- Trend file: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/trend-de.md
  (core builder, 2026-12-28); full source list in core-de KIT §3.
- Weekdays re-verified TZ='Europe/Berlin' date -d: 2026-12-27 Sun,
  12-29 Tue, 12-31 Thu; 2027-01-01 Fri, 01-03 Sun, 01-04 Mon …
  01-10 Sun, 01-11 Mon, 01-13 Wed — all as printed.

## Image licences
As core-de KIT §4: sternsinger.jpg KF public domain;
berlin-feuerwerk.jpg Leonhard Lenz CC0; schanze1907.jpg Anders Beer
Wilse public domain; lesesaal.jpg Carol M. Highsmith public domain;
darts.jpg Nick2024a CC0. Captions Russian, credits unchanged.

## TO-FILL (12 items, 18 literal markers, as core, none filled)
1 Berlin Yeah 27 attendance; 2 Dinner for One ratings; 3 Sternsinger
Münster count; 4 NEINhorn audience; 5 Vierschanze results; 6 Tour de
Ski results; 7 Biathlon Ruhpolding; 8 Bundesliga MD15; 9 darts final;
10 Silvesterlauf; 11 fireworks/PM; 12 real reader letters (VOL.12).
Count: 18 in text.md, 18 in print PDF text, 18 in web PDF text.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-de-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python verify.py     # rc=0
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/raw-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf Die-Lucerna-VOL11-de-ru.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/raw-web.pdf Die-Lucerna-VOL11-de-ru.web.pdf
```
- Scratch (map_entries.py 112 entries / 314 replacements + 121 note
  replacements, apply_map.py two-phase count check, fix1–fix4,
  gate/render logs):
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-ru/
- Render lock claimed/released by this builder (owner
  de-ru-w01-77223-1798481420, avail 1,545,452 KB at claim
  2026-12-28T18:10:41Z, released 18:11:11Z; two earlier renders
  superseded by the seam/etvous fixes).

## Measurements
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; verify.py rc=0 (style audit, verbatim 8/8, MUSTER 100,
  headline 36/56, TO-FILL 18, min font P8 9.75 pt, edition line
  width 1178.0 < 1774, top band no overlap).
- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff core->edition: added CJK 3, all U+3000 separators;
  added Latin strings 182 (German terms inside Russian explanation
  runs, expected).
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra=0, keydiff=[150] (writing label, Russian).
- Registry vs core: n/page/level identical; keys identical except
  #150 label; notes changed 122/150 (rest proper names/numbers).
- occlusion_audit.py: selftest OK, svg 0 flags (one LINEX on P7
  word-of-week gloss found and fixed by shortening, re-audited 0).
  boxtitle_check.py: 28 titles, 296 body lines, 0
  DEFECT/OBSERVE/marginal. spill_sweep.py: 32 boxes, 89 candidates,
  0 SPILL, 89 OBSERVE.
- pdftotext print = web byte-identical, 51,386 B; flate_to_jpeg q80
  raw vs final text-identical on both; render diff (36 dpi mean)
  print max 0.000057, web max 0.000307 (both ≤ 0.0005).
  Print 1,033,470 B, web 591,326 B, 8 pages each, 1462.5×2025 pt.
  Print >1 MB is the Russian-native Noto Sans per-page subset cost
  (W53 de-ru print was 1,017,274 B the same way).
- pdffonts: all embedded/subset/unicode (Newsreader, Noto Sans,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC for U+3000 and serif
  Cyrillic captions/vocab).
- P8 last answer baseline y=2553.86 (footer 2624); answer min 9.75 pt.
- 8 cards viewed; etvous space collapse found, fixed (sans), and
  P3/P4 re-viewed clean; no overflow/overlap/footer intrusion.

## Proofread record
- proofread-round1.md — builder self-check only, not FINAL.
  Awaiting independent proofread.

## Files & SHA256
- 2027-w01-de-ru.text.md — 50,324 B — 5046fdda8fafd6812db6b1224ae92baab33cfa1d99e0cf08e8b20edf20bea99d
- Die-Lucerna-VOL11-de-ru.pdf — 1,033,470 B — d774710e4bee24f439eca5bbab4631396e4dc4666c18cf472f3d66e1b3a7e0b3
- Die-Lucerna-VOL11-de-ru.web.pdf — 591,326 B — 3980061b16e163d26e1b3bad5f93a7d3f5ef359bb0d44d02c3200a1156f57b62
- ABSTRACT.txt — 815 B — 2105c26f9a0570a9052e93e837058a30dad119cf40eec5e6cd9a0603007b6635

## Core reference (verified, untouched)
- 2027-w01-de.text.md — 44,951 B — 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
- Die-Lucerna-VOL11-de.pdf — 638,947 B — f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8
- Die-Lucerna-VOL11-de-web.pdf — 352,228 B — 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9
- ABSTRACT.txt — 374 B — 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4

## Adjudication
- No insert, no commit, no push, index.json untouched.
