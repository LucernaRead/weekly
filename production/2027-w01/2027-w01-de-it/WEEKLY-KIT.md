# WEEKLY-KIT — 2027-w01 de-it (VOL.11)

## Spec
- Target de, explanation layer Italian (native-written). Issue week
  2027-01-04 to 2027-01-10, VOL.11. 8 pages, A2–B2, 150 exercises
  (A2 69 / B1 68 / B2 13; by page 10/18/18/18/18/18/12/38).
- Fan-out of FINAL core-de (independent proofread round 3, FINAL;
  TO-FILL by design, not blocking). Core layer frozen; only
  explanation layer/furniture in Italian: glosses (Nota —), vocab
  boxes, bridges, type/instruction labels, captions, bylines, band
  subtitles, footer SETTIMANALE TEDESCO / TESTI IN TEDESCO /
  SPIEGAZIONI IN ITALIANO, Pagina {n} di 8, answer notes.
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
darts.jpg Nick2024a CC0. Captions Italian, credits unchanged.

## TO-FILL (12 items, 18 literal markers, as core, none filled)
1 Berlin Yeah 27 attendance; 2 Dinner for One ratings; 3 Sternsinger
Münster count; 4 NEINhorn audience; 5 Vierschanze results; 6 Tour de
Ski results; 7 Biathlon Ruhpolding; 8 Bundesliga MD15; 9 darts final;
10 Silvesterlauf; 11 fireworks/PM; 12 real reader letters (VOL.12).
Count: 18 in text.md, 18 in print PDF text, 18 in web PDF text.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-de-it
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # reg.json + text.md
/home/hatch/workspace/weekly-git/tools/venv/bin/python verify.py     # rc=0
# render under render.lock.d + memory gate (available >= 500 MB):
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <scratch>/raw-web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf Die-Lucerna-VOL11-de-it.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <scratch>/raw-web.pdf Die-Lucerna-VOL11-de-it.web.pdf
```
- Scratch (map_entries.py 111 entries / 313 replacements + 121 note
  replacements, apply_map.py two-phase count check, gate/render logs):
  /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-de-it/
- Render lock claimed/released by this builder (owner
  de-it-w01-56440-1798471353, avail 1,319,496 KB at claim
  2026-12-28T15:52:22Z, released 15:53:39Z).

## Measurements
- run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE
  TOO WIDE; verify.py rc=0 (style audit, verbatim 8/8, MUSTER 100,
  headline 36/56, TO-FILL 18, min font P8 9.75 pt).
- freeze.py baseline: 8/8 SVGs byte-identical, core unchanged.
- freeze.py diff core->edition: added CJK 4, all U+3000 separators;
  added Latin strings 373 (Italian explanation layer, expected).
- p8.py compare: core 150 noted, edition 150 noted, CLEAN,
  missing=[] extra=0, keydiff=[150] (writing label, Italian).
- occlusion_audit.py: selftest OK, svg 0 flags. boxtitle_check.py:
  28 titles, 228 body lines, 0 DEFECT/OBSERVE/marginal.
  spill_sweep.py: 32 boxes, 82 candidates, 0 SPILL, 82 OBSERVE.
- pdftotext print = web byte-identical, 45,821 B; flate_to_jpeg q80
  raw vs final text-identical on both. Print 640,418 B (<1 MB),
  web 353,697 B, 8 pages each.
- pdffonts: all embedded/subset/unicode (Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC for U+3000 only).
- P8 last answer baseline y=2553.86 (footer 2624); answer min 9.75 pt.

## Proofread record
- proofread-round1.md — builder self-check only, not FINAL.
  Awaiting independent proofread.

## Files & SHA256
- 2027-w01-de-it.text.md — 44,736 B — ffee2a7d67664a6964c378f2e185d610b29c7f43d776779f91333cd78275e75e
- Die-Lucerna-VOL11-de-it.pdf — 640,418 B — 3737fb285f3dfe2a28b254367947c4c296389f86e03379d05fca1e5675a77cb2
- Die-Lucerna-VOL11-de-it.web.pdf — 353,697 B — 73dc452c1120afe4bc13c1ae9bd6c73f97a312a7e9d18e8307360a5e8c505b71
- ABSTRACT.txt — 511 B — b9f08da694cac6938b762041ea8732b48e861523a5e93ff173ba3bdde21d48e1

## Core reference (verified, untouched)
- 2027-w01-de.text.md — 44,951 B — 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90
- Die-Lucerna-VOL11-de.pdf — 638,947 B — f4eb55d859211334d94acd662ed7ba4c1d2ea422296da7b0930b61beb44e42a8
- Die-Lucerna-VOL11-de-web.pdf — 352,228 B — 6a8c17f5b3b367e3b67c6457ef79594c3e0e71b2e02cce97a5ae8c1ca7458ad9
- ABSTRACT.txt — 374 B — 71c1aab40b8de41a877f3b1d557e3ca8460a0dad325c37d6757380332c9306e4

## Adjudication
- No insert, no commit, no push, index.json untouched.
