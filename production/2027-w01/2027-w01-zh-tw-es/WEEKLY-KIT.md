# WEEKLY-KIT — 2027-w01-zh-tw-es (fan-out from core-zh-tw), VOL.11 (2027-01-04–01-10)

Status: core-sentence sync fix rebuilt 2026-12-28 (see FIX-LOG.md),
all gates green; not self-certified FINAL — independent re-proofread
pending. No insert/commit/push/index.json change.

Fan-out: Traditional Chinese core layer byte-untouched (freeze diff
--strict-cjk added CJK 0; only furniture 英文講解 removed, replaced by
Spanish label), explanation layer written natively in Spanish, no
Simplified/Traditional conversion, zh-cn not consulted. Translation:
scratch-fanout-zh-tw-es/map.json (255 entries) + apply_map.py
(two-phase count check before write). Trend research:
hidden_files/w01/trend-zh-tw.md (2026-12-28, sources in core KIT).

Core FINAL four SHA (recomputed, match dispatch): text
233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34
(48,133 B); print 2c0f2a6501e212bd9449646367db7de01f9308d4b9460b4583a05ad3400538ad
(1,098,890 B); web 83148c5230e79b2a5eb410687d0748073a11a0ba22e4ecdb86b1d26f71f5ed65
(901,515 B); ABSTRACT 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6
(471 B).

## Spec / Contents / Images / TO-FILL
Same as core KIT (core-zh-tw/WEEKLY-KIT.md): 8 pages, 150 exercises
(10/18/18/18/18/18/12/38; A2 44/B1 74/B2 32), headline
「午夜搶票，春節先到行事曆」, word of week 「搶票」, 7 assets CC0/PD
as core, captions state file photos. TO-FILL 31 markers preserved
verbatim in source (2026-12-27 x4, 2027-01-01 x6, 2027-01-03 x9,
2027-01-05 x2, 2027-01-10 x10), by design.
CJK layering: core Noto Serif/Sans CJK TC face (TTC index 3), Spanish
explanations Newsreader; pdffonts shows TC only, no SC/JP/KR face.

## Build reproduction
From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python
1. `run.py` → 8 SVG in svg/; TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE. `checks.py` PASS.
2. `dump_reg.py` → registry total 150. `export_zhtw_textmd.py svg
   2027-w01-zh-tw-es.text.md "Lucerna — Semanario de chino
   tradicional, VOL.11"`.
3. Render under render lock + memory gate (claimed 2026-12-28T18:00:13Z,
   available 1997 MB, own lock released after): `render.py` →
   cards/*.png + raw print PDF; `tools/webpdf.py svg <web-raw.pdf>`.
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.

## Measurements (2026-12-28)
- freeze.py diff --strict-cjk vs core-zh-tw (pre-sync core SVG):
  added CJK 0 on 7 pages; P6 +8 = exactly the synced sentence
  (兩/天x2/，/、/三/共/多) until core SVG is rebuilt with the fix.
- p8.py compare CLEAN 150/150 missing=[] extra=0 keydiff=[].
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 46 titles, 577 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- spill_sweep 46 boxes, 0 SPILL (159 OBSERVE, same class as core).
- checks.py PASS: quotes 2x each, SIMP_ONLY_HITS [], chart exact.
- pdftotext -layout print vs web byte-identical, 106,409 B; raw vs
  final text identical both chains; 8 pages, 1462.5x2025 pts.
- flate q80 render diff 72dpi: print mean 0.000011 max 0.000076;
  web mean 0.000082 max 0.000244 (≤0.0005).
- P8 answer min font 13.0, last baseline y=2542.16, footer 2624.
- Dates/weekdays verified date -d Asia/Taipei (Jan 4 Mon … Jan 10 Sun).
- Four SHA / bytes:
  - 2027-w01-zh-tw-es.text.md 50,005 B
    6e1fcc7267278c20594e7c65aec9162e27866149bdf7b70832d7873853d5002a
  - Lucerna-VOL11.pdf 1,099,954 B
    010791ef91ee4d366244137cc642ef88b384ca66dc3b3a3fc73081d40a5534a1
  - Lucerna-VOL11-web.pdf 902,594 B
    ccb19a91f09fc13faa9a4d74b2650ecfe945e04c408e3a1acb3d1fcfb2729719
  - ABSTRACT.txt 534 B (Spanish single line, no ASCII double quote)
    a07e5aae54ea0eb05ac9847ff28188fc2e893b0f653c6f78bc9acaddffb15075

## Proofread record
Builder self-proofread round 1 (proofread-round1.md): all 8 cards
viewed, full text/answers/dates rechecked, zero findings after fixes
(P4/P6 gloss shortening for overflow, P7 head shortening, P5 box
title shortening, furniture label). Not self-certified FINAL;
independent proofread pending.
