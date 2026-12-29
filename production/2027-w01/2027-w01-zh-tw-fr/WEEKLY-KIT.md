# WEEKLY-KIT — 2027-w01-zh-tw-fr (fan-out from core-zh-tw), VOL.11 (2027-01-04–01-10)

Status: core-sentence sync fix 2026-12-28 (see FIX-LOG.md), all gates
re-run green; prior independent FINAL (proofread-round2.md, text
789b8439…) superseded by this sync — not self-certified FINAL,
independent re-proofread pending. No insert/commit/push/index change.

Fan-out: Traditional Chinese core layer byte-untouched (freeze diff
--strict-cjk added CJK 0; only furniture 英文講解 removed, replaced by
French label), explanation layer written natively in French, no
Simplified/Traditional conversion, zh-cn not consulted. Translation:
scratch-fanout-zh-tw-fr/map.json (251 entries) + apply_map.py
(two-phase count check before write). Trend research:
hidden_files/w01/trend-zh-tw.md (2026-12-28, sources in core KIT).

Core four SHA after core fix round 2 (core-zh-tw/FIX-LOG.md; text
recomputed, matches dispatch): text
4da8b7f99be6fbef477c225143a6709c2e26cd73e7e6cef1d1b1f6ce043cbf9d
(48,154 B); print 3f3566f669bd0fa11e2b82ee3cfed4ab4b8035d8f7993743dab97664c3ec2289
(894,051 B); web fc2d6ede4c4cdfc7e57650eb0ffcf540e641a2bfae700f7eda5baa14935b7d89
(901,529 B); ABSTRACT 983efb6379021e4430135d89773cf8201be14d46a377577265232d68a763fec6
(471 B).

## Spec / Contents / Images / TO-FILL
Same as core KIT (core-zh-tw/WEEKLY-KIT.md): 8 pages, 150 exercises
(10/18/18/18/18/18/12/38; A2 44/B1 74/B2 32), headline
「午夜搶票，春節先到行事曆」, word of week 「搶票」, 7 assets CC0/PD
as core, captions state file photos. TO-FILL 31 markers preserved
verbatim in source (2026-12-27 x4, 2027-01-01 x6, 2027-01-03 x9,
2027-01-05 x2, 2027-01-10 x10), by design, no answer depends on them.
CJK layering: core Noto Serif/Sans CJK TC face (TTC index 3), French
explanations Newsreader; pdffonts shows TC only, no SC/JP/KR face.
Pairing badge visible on masthead （繁體中文正文 / Texte en chinois
traditionnel, notes en français) and every footer (Notes en français).

## Build reproduction
From this directory, Python =
/home/hatch/workspace/weekly-git/tools/venv/bin/python
1. `run.py` (run in scratch copy, OUT repointed there) → 8 SVG in svg/;
   TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.
   `checks.py` PASS.
2. `dump_reg.py` → registry total 150. `export_zhtw_textmd.py svg
   2027-w01-zh-tw-fr.text.md "Lucerna — Hebdomadaire en chinois
   traditionnel, VOL.11"`.
3. Render under render lock + memory gate (claimed 2026-12-28T18:18:33Z,
   available 2698 MB, own lock released after): `render.py` →
   cards/*.png + raw print PDF; `tools/webpdf.py svg <web-raw.pdf>`.
4. `tools/flate_to_jpeg.py --quality 80` then `tools/font_dedup.py`
   on both PDFs → Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf.

## Measurements (2026-12-28)
- freeze.py baseline 8/8 byte-identical, core unchanged; diff
  --strict-cjk added CJK 0 (CJK -4/page furniture label, P1 -9).
- p8.py compare CLEAN 150/150 missing=[] extra=0 keydiff=[].
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 46 titles, 578 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- spill_sweep 46 boxes, 0 SPILL (158 OBSERVE, same class as core).
- checks.py PASS: quotes 2x each, SIMP_ONLY_HITS [], chart exact.
- pdftotext -layout print vs web byte-identical, 107,375 B; raw vs
  final text identical both chains; 8 pages, 1462.5x2025 pts.
- flate q80 render diff 72dpi: print mean 0.000011 max 0.000076;
  web mean 0.000082 max 0.000244 (≤0.0005).
- Print PDF 1,102,221 B, above 1 MB due to CJK font subsets;
  recorded, not trimmed.
- P8 answer min font 13.0, last baseline y=2542.16, footer 2624.
- Dates/weekdays verified date -d Asia/Taipei (Jan 4 Mon … Jan 10 Sun).
- Four SHA / bytes:
  - 2027-w01-zh-tw-fr.text.md 50,403 B
    64527b9aeb1fb39ed30327101901f4619e1987f31d881f7bd08cce8618e64a6f
  - Lucerna-VOL11.pdf 1,102,221 B
    8d04c6e7b9b29d3ea3e4fa63f74299bdaffe27f1ed4a6893fde2e352dd92cebb
  - Lucerna-VOL11-web.pdf 904,851 B
    cbd1dbe4809635599d481eda94272ad7699c41df3020081a104d89d18f11f233
  - ABSTRACT.txt 550 B (French single line, no ASCII double quote)
    d92771a51c8b165df6d258e5c651884584d0c7e16183cf17d2d2a4e4ea24ea3f

## Proofread record
Builder self-proofread round 1 (proofread-round1.md) + independent
round 2 FINAL on the pre-sync build (proofread-round2.md). Core sync
fix 2026-12-28 (FIX-LOG.md) supersedes that FINAL; P6 card visually
re-checked after sync. Not self-certified FINAL; independent
re-proofread pending.
