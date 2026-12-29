# WEEKLY KIT — 2027-w01-ko-nl (fan-out from core-ko, VOL.11), issue week 2027-01-04 – 2027-01-10

**Status:** built, rendered, all gates green; builder self-proofread round 1
complete (`proofread-round1.md`); **not final** — a fresh full independent
proofreading round follows. No insert, no commit, no push, no index.json
change (per brief).

Fan-out of core-ko (core four SHA recomputed before work, matched dispatch:
text 39,915 B `18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`;
print 788,312 B `71892fa62bdf70aaf537192c34611df4fd3d0b68b05e94440dc82500ccb95a78`;
web 1,502,737 B `296d4a5d3e61314f5d37bbe055a78d2640a3fffb541400ca8ff05a881e6efec0`;
ABSTRACT 350 B `2ecbed0540f224ff71c6048f765aa50caf806542ba962b2329b342bb8a0eceb8`).
Only the explanation layer was translated to Dutch (native); all Korean
target content byte-identical to core except sanctioned translation keys
Q137–139 (Dutch keys) and Q140 stem direction (NL→KO), per W53 precedent.
Trend/fact sources: core KIT + `hidden_files/w01/trend-ko.md`; no new facts
in the Dutch layer. Dates/weekdays re-verified `date -d` Asia/Seoul
(Jan 4 Mon – Jan 10 Sun, Jan 15 Fri, Feb 7 Sun).

## Spec
- SOP §1.1 format, 1950×2700, 8 pages, A2–B2, 150 exercises
  (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50 / B1 73 / B2 27).
- Fonts: Noto Serif/Sans CJK KR (face 1) + Newsreader (Dutch layer,
  `_D5_READER = "latin"`) + UnifrakturMaguntia; pdffonts print+web: KR only,
  no SC face, 0 Han ideographs on reader surfaces.
- Masthead `Lucerna`, top line `Elke week`; footer pairing badge
  `Lucerna　KOREAANS WEEKBLAD VOL.11　TEKSTEN IN HET KOREAANS　UITLEG IN HET NEDERLANDS`;
  page line `Pagina {n} van 8`; gloss prefix `Uitleg — `.
- Map: 249 entries / 482 literal replacements, count-verified two-phase
  (scratch map.json + apply_map.py + translations.py); 3 later shortenings
  (P6 glosses, P2/P3 box titles) after overflow/boxtitle flags.
- Images: same 6 printed PD/CC0 files as core (assets/CREDITS.md).

## Contents (same as core-ko; Dutch is explanation layer only)
P1 ice festivals Hongcheon/Pyeongchang Fri Jan 8, Hwacheon Sat Jan 9, word
얼음낚시; P2 Sohan Jan 5 23:10, lights to Jan 10, Seollal Feb 7 trains,
weather 40/40/20, ice safety; P3 41st Golden Disc Hanoi Jan 9–10, 22 acts;
P4 KBL/V-League indoor week, ice safety; P5 jeongsi Jan 4–7, Samsung Jan 5
noon, LG Jan 6 01:00, CES Jan 6–9; P6 car-tax prepay chart (4.58/3.77/2.50/
1.25%), year-end settlement Jan 15, Seollal trains, festival prices; P7 A2
date -에, B1 -부터-까지, B2 -회/-팀, error clinic, pattern -기 전에,
disclosed editor's-example letter, 8 verbatim quotes with Dutch
translations, VOL.12 preview; P8 test + 150 answers with Dutch notes
(Q137–139 Dutch keys, Q140 NL→KO, model 154 chars).

## Build / repro commands
Work dir: `/home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-ko-nl`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-ko-nl`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`
Render lock: `/home/hatch/workspace/weekly-git/tools/render.lock.d`
(atomic mkdir + owner.txt, MemAvailable ≥500MB, own lock only, 5s poll).
run.py runs from a scratch copy with OUT repointed to the edition svg/.
```
python run.py            # (scratch copy) TOTAL 150, zero warnings
python dump_reg.py <scratch>/reg.json
python textmd.py . 2027-w01-ko-nl 2027-w01-ko-nl.text.md "Lucerna Koreaans Weekblad VOL.11 — ijsfestivals · Sohan · Golden Disc"
sh <scratch>/render_driver.sh   # render.py + webpdf.py, lock-gated
python tools/flate_to_jpeg.py --quality 80 <scratch>/print-raw.pdf <scratch>/print-jpeg.pdf
python tools/font_dedup.py <scratch>/print-jpeg.pdf Lucerna-VOL11.pdf
python tools/flate_to_jpeg.py --quality 80 <scratch>/web-raw.pdf Lucerna-VOL11-web.pdf
python tools/freeze.py baseline --build ../production/2027-w01/core-ko --core-svg ../production/2027-w01/core-ko/svg --out <scratch>/freeze-base
python tools/freeze.py diff --core-svg ../production/2027-w01/core-ko/svg --edition-svg ../production/2027-w01/2027-w01-ko-nl/svg --json <scratch>/freeze-diff.json
python tools/p8.py compare --core-p8 <core>/svg/p8-siheom.svg --edition-p8 <edition>/svg/p8-siheom.svg --total 150
python tools/occlusion_audit.py <edition>/svg/ --core <core>/svg
python tools/boxtitle_check.py <edition> --json-dir <scratch>
python tools/spill_sweep.py <edition> --json-dir <scratch>
python check_core.py; python check_gloss.py
```

## Measurements (2026-12-28, final build)
- Print PDF slimmed 658,721 B (<1MB) sha256
  `20a936a9e31a13430d1ba33ad67a590bb97b12a47ccc14b7d4372c7a00a74bda`
  (raw 8,458,784 B → flate_to_jpeg q80 → font_dedup).
- Web PDF slimmed 1,204,840 B (<7MB) sha256
  `5f0a8337b2fba43304b08844826ee28f60e7df39102dcd69cfddca317eac2a7f`
  (raw 2,204,331 B → flate_to_jpeg q80).
- pdftotext print = web byte-identical, 50,832 B (>0). Raster mean-abs
  diff raw vs slimmed at 100dpi: print max 0.000081, web max 0.000303
  (both ≤0.0005).
- text.md 40,485 B, 562 items, pages 1–8, sha256
  `d2f62c05db34f4cc5dc5f9a4e850af2846fa46c003c2a3d7c35bfe5ff279d18a`;
  0 Han, 0 U+FFFD, 11 TO-FILL markers.
- ABSTRACT.txt 526 B, Dutch single line, no ASCII double quotes, sha256
  `3b085b0ccdb05e9292492238bb78118a4e48d3cec6247aa9aeed2567fc65f872`.
- P8 last answer baseline 1886.19 pt (page 2025 pt, footer 1968 pt);
  P8/doc answer min font 9.975 pt (floor 9.75 pt). Flow ends: P6 feature
  1130/1180, P7 col3 1799.8, teaser 2541.8, P8 keys 2413/2540; zero
  FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE.

## Gate results (final build)
- run.py rc 0, TOTAL 150, zero warnings.
- freeze baseline 8/8 byte-identical, core SVGs unchanged; diff added
  CJK = 5 (날/에/기/팀/전, Korean quoted inside Dutch clinic/pattern
  notes — adjudicated legitimate), added Latin strings 481 (map values /
  re-wraps / composed answer lines).
- p8 extract noted 150/150; compare CLEAN (missing=[], extra=0,
  keydiff=[137,138,139] translation keys).
- occlusion_audit 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check 97 titles, 1085 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep 53 boxes, 0 SPILL (402 OBSERVE adjudicated non-spill).
- check_core gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  check_gloss gloss fails 0.
- Leakage scan print text: 0 Han, 0 hits 译注/VOL.10/ko-zh-cn/TODO/SOP/
  proofread/core-ko/Note —; TO-FILL exactly 11.
- Visual: all 8 cards viewed, no overflow/overlap/truncation/footer
  intrusion (P2/P3 box titles re-checked after shortening).
- Incident: one render pass hit Disk quota exceeded mid-write (truncated
  7-page print raw); detected via pdftotext mismatch, own scratch raws
  cleaned, full re-render + re-slim + gates re-run green above.

## TO-FILL (carried from core, 11 markers / 10 items, wording unchanged)
1. P2 Inje ice-fish festival go/no-go [TO-FILL 2027-01-04]
2. P5 Samsung announcement contents [TO-FILL 2027-01-05]
3. P5 LG announcement contents [TO-FILL 2027-01-06]
4. P2 weekend short-term forecast [TO-FILL 2027-01-08]
5. P3 Golden Disc Korean broadcast channel [TO-FILL 2027-01-09]
6. P3 Golden Disc stage order / category dates [TO-FILL 2027-01-09]
7. P2+P6 Seollal train booking dates [TO-FILL 2027-01-10] (2 markers)
8. P3 Golden Disc winners [TO-FILL 2027-01-10]
9. P4 KBL times/results [TO-FILL 2027-01-10]
10. P4 V-League final schedule [TO-FILL 2027-01-10]

## Items needing a coordinator decision
1. Q140 is NL→KO ('Het festival loopt van vrijdag tot zondag. → ___',
   Korean key); Q137–139 KO→NL with Dutch keys. W53 precedent, deliberate.

## Files
2027-w01-ko-nl.text.md, Lucerna-VOL11.pdf, Lucerna-VOL11-web.pdf,
ABSTRACT.txt, WEEKLY-KIT.md, SYNC-LOG.md, proofread-round1.md, svg/ (8),
cards/ (8), content*.py, bslib4.py, svglib.py, run.py, render.py,
dump_reg.py, textmd.py, check_core.py, check_gloss.py, assets/.
Scratch: map.json, translations.py, apply_map.py, logs, freeze/p8/
occlusion/boxtitle/spill outputs, core-copies/.
