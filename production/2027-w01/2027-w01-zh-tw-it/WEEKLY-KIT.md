# WEEKLY-KIT — 2027-w01-zh-tw-it (fan-out from core-zh-tw), VOL.11 (2027-01-04–01-10)

Status: built, all gates green, builder self-proofread round 1 complete
(proofread-round1.md); not self-certified FINAL — independent proofread
pending. No insert/commit/push/index.json change.

Fan-out: Traditional Chinese core layer byte-untouched (freeze diff
--strict-cjk added CJK 0; only furniture 英文講解 removed, replaced by
Italian label), explanation layer written natively in Italian, no
Simplified/Traditional conversion, zh-cn not consulted. Translation:
scratch-fanout-zh-tw-it/map.json (253 entries) + apply_map.py
(two-phase count check before write). Trend research:
hidden_files/w01/trend-zh-tw.md (2026-12-28, sources in core KIT).

Core FINAL four SHA (recomputed, match dispatch): text
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d
(48,154 B, after core P6 sentence fix synced 2026-12-28); print 2c0f2a6501e212bd9449646367db7de01f9308d4b9460b4583a05ad3400538ad
(1,098,890 B); web 83148c5230e79b2a5eb410687d0748073a11a0ba22e4ecdb86b1d26f71f5ed65
(901,515 B); ABSTRACT 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6
(471 B).

## Spec / Contents / Images / TO-FILL
Same as core KIT (core-zh-tw/WEEKLY-KIT.md): 8 pages, 150 exercises
(10/18/18/18/18/18/12/38; A2 44/B1 74/B2 32), headline
「午夜搶票，春節先到行事曆」, word of week 「搶票」, 7 assets CC0/PD
as core, captions state file photos. TO-FILL 31 markers preserved
verbatim in source and print text (2026-12-27 x4, 2027-01-01 x6,
2027-01-03 x9, 2027-01-05 x2, 2027-01-10 x10), by design, no answer
depends on them.
CJK layering: core Noto Serif/Sans CJK TC face (TTC index 3), Italian
explanations Newsreader; pdffonts print+web shows TC only, no SC/JP/KR
face. Pairing badge visible on masthead （繁體中文正文 / Testi in cinese
tradizionale, spiegazioni in italiano) and every footer (Spiegazioni
in italiano). Answer-key notes in Italian; P8 separators — Pagina N —.

## Build reproduction
From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python
1. `run.py` (run in scratch copy, OUT there) → 8 SVG in svg/;
   TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
   `checks.py` PASS (quotes 2x, SIMP_ONLY_HITS [], chart exact).
2. `dump_reg.py` → registry total 150. `export_zhtw_textmd.py svg
   2027-w01-zh-tw-it.text.md "Lucerna — Settimanale di cinese
   tradizionale, VOL.11"`.
3. Render under render lock + memory gate (final claim
   2026-12-28T18:45:33Z, available 3068 MB, own lock released after):
   `render.py` → cards/*.png + raw print PDF;
   `tools/webpdf.py svg <web-raw.pdf>`.
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.

## Measurements (2026-12-28)
- freeze.py baseline 8/8 byte-identical, core unchanged; diff
  --strict-cjk added CJK 0 (CJK -4/page furniture label, P1 -9).
- p8.py compare CLEAN 150/150 missing=[] extra=0 keydiff=[].
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 46 titles, 577 body lines, 0 DEFECT/0 OBSERVE/0 marginal
  (after shortening P5 box title to Fine settimana).
- spill_sweep 46 boxes, 0 SPILL (153 OBSERVE, same class as core).
- pdftotext -layout print vs web byte-identical, 106,843 B (post-sync); raw vs
  final text identical both chains (verified pre-Pagina-fix render;
  final print/web re-verified identical); 8 pages, 1462.5x2025 pts.
- Print PDF 1,093,899 B, above 1 MB due to CJK font subsets (core
  precedent 1,098,890 B accepted); recorded, not trimmed.
- P8 answer min font 13.0, last baseline y=2542.16, footer 2624.
- Dates/weekdays verified date -d Asia/Taipei (Jan 4 Mon, Jan 5 Tue,
  Jan 9 Sat, Jan 10 Sun, Feb 4 Thu).
- Four SHA / bytes:
  - 2027-w01-zh-tw-it.text.md 49,858 B
    54713e520b9933933c9dc5be30184aaa8e30f1da0eecc3564781bd1e6155e757
  - Lucerna-VOL11.pdf 1,093,899 B
    68c5f41cc156d7abbe186573f9413fb685b1c26a8eb6877bb71affb335bae524
  - Lucerna-VOL11-web.pdf 896,548 B
    576d91145c98a30839e3bdb6e69c0623597baff2179eae622ffa9e80b26c8c64
  - ABSTRACT.txt 557 B (Italian single line, no ASCII double quote)
    d3ede53494a3ede7efbbdd895f5d19094e2160a72b02e6ef71e5d6782a8528b5

## Proofread record
Builder self-proofread round 1 (proofread-round1.md): all 8 cards
viewed, full text/answers/dates rechecked, zero findings after fixes
(P5 box-title shortening; P8 Page→Pagina separators). Not
self-certified FINAL; independent proofread pending.

Core-sync fix 2026-12-28 (zh-tw-nl proofread-round2 issue 1): content56.py
P6 sentence synced to fixed core (core text 4da8b7f9...); only that
sentence changed, Italian layer untouched, TO-FILL 31 preserved, zh-cn
not consulted. Rebuilt in scratch under render lock (avail 1044 MB);
gates rerun: TOTAL 150, checks PASS, freeze baseline 8/8 + diff
--strict-cjk added CJK 0, p8 CLEAN 150/150, occlusion 0 flags NEW 0,
boxtitle 46/577 0/0/0, spill 46 boxes 0 SPILL, pdftotext print=web
106,843 B, pdffonts TC face only (no SC/JP/KR), P6 card visually
checked clean. Not self-certified FINAL; independent proofread pending.
