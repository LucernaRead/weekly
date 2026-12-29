# WEEKLY-KIT — 2027-w01-zh-tw-pt (fan-out from core-zh-tw), VOL.11 (2027-01-04–01-10)

Status: built, all gates green, builder self-proofread round 1 complete
(proofread-round1.md); not self-certified FINAL — independent proofread
pending. No insert/commit/push/index.json change.

Fan-out: Traditional Chinese core layer byte-untouched (freeze diff
--strict-cjk added CJK 0; only furniture 英文講解 removed, replaced by
Portuguese label), explanation layer written natively in European
Portuguese, no Simplified/Traditional conversion, zh-cn not consulted.
Translation: scratch-fanout-zh-tw-pt/map.json (255 entries / 355
replacements) + apply_map.py (two-phase count check before write).
Trend research: hidden_files/w01/trend-zh-tw.md (2026-12-28, sources
in core KIT).

Continuation note: the first builder stopped inside webpdf — web PDF
was still the core English copy (83148c52…) and this KIT still the core
copy, proofread/SYNC missing. Continuation audited the tree, rebuilt
the web PDF from this edition's SVG, rewrote this KIT, and wrote
proofread-round1.md / SYNC-LOG.md; no other artifact changed.

Core four SHA (recomputed, match dispatch): text
233cceba56ff2805a7a392db3280131826e235ab9359cf6a8be0bf6f03ef5e34
(48,133 B); print 2c0f2a6501e212bd9449646367db7de01f9308d4b9460b4583a05ad3400538ad
(1,098,890 B); web 83148c5230e79b2a5eb410687d0748073a11a0ba22e4ecdb86b1d26f71f5ed65
(901,515 B); ABSTRACT 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6
(471 B).

## Spec / Contents / Images / TO-FILL
Same as core KIT (core-zh-tw/WEEKLY-KIT.md): 8 pages, 150 exercises
(10/18/18/18/18/18/12/38; A2 44/B1 74/B2 32), headline
「午夜搶票，春節先到行事曆」, word of week 「搶票」, 7 assets CC0/PD
as core, captions state file photos. Badge pairing visible on P1
（繁體中文版 / 台灣　香港 / TAIWAN E HONG KONG + Notas em português).
TO-FILL 31 markers preserved verbatim in source (2026-12-27 x4,
2027-01-01 x6, 2027-01-03 x9, 2027-01-05 x2, 2027-01-10 x10), by design.
CJK layering: core Noto Serif/Sans CJK TC face (TTC index 3),
Portuguese explanations Newsreader; pdffonts shows TC only, no SC face.

## Build reproduction
From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python
1. `run.py` → 8 SVG in svg/; TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE / BOX TITLE TOO WIDE. `checks.py` PASS.
   (Continuation verified in a scratch copy: all 8 SVG reproduced
   byte-identically.)
2. `dump_reg.py` → registry total 150. `export_zhtw_textmd.py svg
   2027-w01-zh-tw-pt.text.md "Lucerna — Semanário de chinês
   tradicional, VOL.11"`.
3. Render under render lock + memory gate (print/cards claimed
   2026-12-28T19:16:24Z, available 2211 MB; web rebuilt in
   continuation, lock claimed 2026-12-28T19:35:21Z after 142 waits,
   available 988 MB; own locks released after): `render.py` →
   cards/*.png + raw print PDF; `tools/webpdf.py svg <web-raw.pdf>`.
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.

## Measurements (2026-12-28)
- freeze.py baseline 8/8 byte-identical, core unchanged; diff
  --strict-cjk added CJK 0 (CJK -4/page furniture label, P1 -9).
- p8.py compare CLEAN 150/150 missing=[] extra=0 keydiff=[].
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 46 titles, 576 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- spill_sweep 46 boxes, 0 SPILL (153 OBSERVE, same class as core).
- checks.py PASS: quotes 2x each, SIMP_ONLY_HITS [], chart exact.
- pdftotext -layout print vs web byte-identical, 106,482 B; raw vs
  final text identical both chains; 8 pages, 1462.5x2025 pts.
- flate q80 render diff 72dpi (MAE): print mean 0.000011 max 0.000076;
  web mean 0.000082 max 0.000244 (≤0.0005).
- P8 answer min font 13.0, last baseline y=2542.16, footer 2624.
- Dates/weekdays verified date -d Asia/Taipei (Jan 4 Mon … Jan 10 Sun).
- Four SHA / bytes:
  - 2027-w01-zh-tw-pt.text.md 49,431 B
    d68684f2504156e410946940d37ae3f3c599fb4eb71593622b37a678edbdbff7
  - Lucerna-VOL11.pdf 897,051 B
    fc65670182d8c50156633c6cd81424498b36668ebfff18b3fee0457c568154e0
  - Lucerna-VOL11-web.pdf 904,530 B
    f72fc4537d4f2f2942d429eddef73fc11b9013872535c2ba3e77df41d72c860f
  - ABSTRACT.txt 534 B (Portuguese single line, no ASCII double quote)
    4ff42e289a27ad4e10b8b6ae56a8322b4cb9a782f9eaef20f4600f813e1fd1ad

## Proofread record
Builder self-proofread round 1 (proofread-round1.md): all 8 cards
viewed, full Portuguese layer/answers/dates rechecked, zero findings
after the continuation fixes (web PDF rebuilt from this edition's
SVG, KIT rewritten, stale source comment corrected). Not
self-certified FINAL; independent proofread pending.

## Core-sync fix (2026-12-28, zh-tw-nl proofread round 2 problem 1)
P6 HSR sentence synced verbatim with fixed core (core text
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d):
「比連假前多兩天、後多一天，共多三天」 (content56.py:130, only
change). Portuguese explanation layer untouched; TO-FILL 31 preserved
in SVG; zh-cn not consulted. Only svg/p6-deep.svg + cards/p6-deep.png
changed. Scratch rebuild (hidden_files/w01/fix-p6-zhtw/pt/, wrapper
run+render jpeg_passthrough A4 150 PPI q80 + font_dedup, so print now
897,051 B; webpdf -> flate q80 -> font_dedup; render lock atomic
mkdir + owner.txt, MemAvailable 730 MB at acquisition, own lock
released). Gates re-run green: TOTAL 150 zero FLOW OVERFLOW / HEAD
TOO WIDE / BOX TITLE TOO WIDE, checks PASS, freeze diff --strict-cjk
vs fixed core added CJK 0, p8 compare CLEAN 150/150 missing=[]
extra=0 keydiff=[], occlusion selftest OK 0 flags NEW vs core 0,
boxtitle 46/576 0/0/0, spill 46 boxes 0 SPILL (153 OBSERVE),
pdftotext print=web 106,482 B, 8 pages 1462.5x2025 pts, pdffonts TC
faces only (print Noto Serif/Sans CJK tc + Newsreader, web
Lucerna*TC + LucernaNewsreader), no SC/JP/KR. P6 card viewed in
full: new sentence wraps cleanly, no overflow/overlap/footer
intrusion. See FIX-LOG.md. Not self-certified FINAL; no
insert/commit/push.
