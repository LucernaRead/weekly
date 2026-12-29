# WEEKLY-KIT — 2027-w01 de-pt (VOL.11)

## Spec
- Target de, explanation layer Portuguese (PT-PT, native-written). Issue
  week 2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises
  (A2 69 / B1 68 / B2 13; by page 10/18/18/18/18/18/12/38).
- Fan-out of FINAL core-de (independent proofread round 3, FINAL;
  TO-FILL by design, not blocking). Core layer frozen; only
  explanation layer/furniture in Portuguese: glosses (Nota —), vocab
  boxes, bridges, type/instruction labels, captions, bylines, band
  subtitles, footer SEMANÁRIO ALEMÃO / TEXTOS EM ALEMÃO /
  EXPLICAÇÕES EM PORTUGUÊS, Página {n} de 8, answer notes.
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
darts.jpg Nick2024a CC0. Captions Portuguese, credits unchanged.

## TO-FILL (12 items, 18 literal markers, as core, none filled)
1 Berlin Yeah 27 attendance; 2 Dinner for One ratings; 3 Sternsinger
Münster count; 4 NEINhorn audience; 5 Vierschanze results; 6 Tour de
Ski results; 7 Biathlon Ruhpolding; 8 Bundesliga MD15; 9 darts final;
10 Silvesterlauf; 11 fireworks/PM; 12 real reader letters (VOL.12).
Count: 18 in text.md, 18 in print PDF text, 18 in web PDF text.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-de-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python verify.py     # rc=0
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/raw-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf Die-Lucerna-VOL11-de-pt.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/raw-web.pdf Die-Lucerna-VOL11-de-pt.web.pdf
```
- Scratch (map_entries.py 111 entries / 313 replacements + 121 note
  replacements, apply_map.py two-phase count check, gate/render logs):
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-pt/
- Render lock claimed/released by this builder (owner
  de-pt-w01-379929-1798476372, avail 2,432,252 KB at claim
  2026-12-28T16:47:08Z, released 16:47:33Z; 1 s foreground poll after
  5 s poll lost the queue for ~40 min, own waiter only restarted).

## Measurements
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; verify.py rc=0 (style audit, verbatim 8/8, MUSTER 100,
  headline 36/56, TO-FILL 18, min font P8 9.75 pt).
- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff core->edition: added CJK 4, all U+3000 separators;
  added Latin strings 370 (Portuguese explanation layer, expected).
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra=0, keydiff=[150] (writing label, Portuguese).
- occlusion_audit.py: selftest OK, svg 0 flags. boxtitle_check.py:
  28 titles, 224 body lines, 0 DEFECT/OBSERVE/marginal.
  spill_sweep.py: 32 boxes, 82 candidates, 0 SPILL, 82 OBSERVE.
- pdftotext print = web byte-identical, 45,970 B; flate_to_jpeg q80
  raw vs final text-identical on both. Print 646,652 B (<1 MB),
  web 359,894 B, 8 pages each.
- pdffonts: all embedded/subset/unicode (Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC for U+3000 only).
- P8 last answer baseline y=2553.86 (footer 2624); answer min 9.75 pt.
- 8 cards viewed by builder: no overflow/overlap/footer intrusion;
  Portuguese layer clean on all pages.

## Proofread record
- proofread-round1.md — builder self-check only, not FINAL.
  Awaiting independent proofread.

## Files & SHA256
- 2027-w01-de-pt.text.md — 44,906 B — 463ddf25687e44b3afd6449e4c17b709a977dfdda5fb9e3d136d777ecf968af3
- Die-Lucerna-VOL11-de-pt.pdf — 646,652 B — 4f9db970f054e38c7ce64092040c707c778b96c4f539c157e016d8b167a44ad8
- Die-Lucerna-VOL11-de-pt.web.pdf — 359,894 B — 1e3f6265cafdf37c2a90952aa00c75b12211b42aabee0579123c4d44d0b261f9
- ABSTRACT.txt — 511 B — 72c0a53bfec335350f14440f08fc3c40c21d516a0f27272f4236ab4390b3f516

## Core reference (verified, untouched)
- 2027-w01-de.text.md — 44,951 B — 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
- Die-Lucerna-VOL11-de.pdf — 638,947 B — f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8
- Die-Lucerna-VOL11-de-web.pdf — 352,228 B — 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9
- ABSTRACT.txt — 374 B — 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4

## Adjudication
- No insert, no commit, no push, index.json untouched.
