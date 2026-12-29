# WEEKLY-KIT — Le Lucerna · French Weekly VOL.11 · Korean (ko) explanations

- Target fr, reader native ko, slug fr-ko, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero findings).
  Core four SHA recomputed at start, all match dispatch: text
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B); print
  5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B); web
  d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B); ABSTRACT
  ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
- Reference editions: 2026-w53-fr-ko (same pair — furniture, badge, gloss prefix 해설,
  note_wrap half, KR svglib.py verbatim with D2d junction guard, PDF naming) and
  2027-w01-fr-ja (same family build/gates).
- Trend: core trend file hidden_files/w01/trend-fr.md (rentrée Mon 4 Jan, soldes Wed 6
  five weeks, Epiphany/galette, Coupe de France + Champions Cup 8–10 Jan); no new
  trend research for the fan-out, explanation layer only.
- Only expl.py differs from core (309 keys, Korean native-written 해요체; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2027-01-21]),
  plus svglib.py = W53 fr-ko KR file verbatim (KR TTC index 1, D2 trailing-space advance,
  D2d Hangul junction guard) and render.py print PDF name. content*.py, bslib4.py,
  run.py, dump_reg.py byte-identical to core (cmp). Translation map:
  scratch-fanout-fr-ko/map.json (288 literal entries, 310 occurrences, two-phase
  apply_map.py, count-verified before writing; 23 values unchanged by design: note_wrap,
  9 French box heads as W53, 5 frozen stems, nous/tu/vous arrows, jamais + ne,
  Concarneau – PSG, Endoume – Lyon, Bonne rentrée !). One wrap fix after boxtitle:
  얇고 노릇한 페이스트리 → 얇은 페이스트리 (count-asserted exec replace, rebuilt).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs core: only
  note fields (142) and #150 writing key differ; all answer keys/stems identical.
  Gloss headwords 36/36 present in core French text (passe Navigo / promulgation
  without article, as core gloss).
- Images as core, licences as core KIT: Galeries Lafayette ceiling CC0 (Joe deSousa),
  Serre Chevalier public domain, galette CC0 (Syced), Concarneau port public domain
  (Paul Géniaux). Captions remain French (core layer, SOP §6), as W53 fr-ko.
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry January bilan
  2027-02-01; P3 cinema first-weekend entries 2027-01-11; P4 Coupe Clermont/Red Star
  place 2027-01-08, weekend results 2027-01-10, Ligue 1/Top 14 results 2027-01-03
  (P8 cloze repeats the 2027-01-03 marker); P5 Clermont/Red Star place 2027-01-08;
  P6 budget decision/promulgation 2027-01-21 ×2 (article + timeline). Grep: text.md 9,
  pdftotext print 9, web 9. None filled; no answer depends on them.

## Build reproduction
Build runs in scratch copy (not in the edition dir):
```
S=/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-ko
cp -r <edition>/. $S/build/ && cd $S/build
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python $S/export_text.py  # core byte-exact check first
sh $S/render_driver.sh   # render.lock.d + memory gate; render.py, webpdf.py,
                         # flate_to_jpeg q80 print + font_dedup, flate q80 web
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header Korean. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 2,820 chars = Korean explanation layer
  (reader ko, adjudicated per SOP; strict-cjk is for zh/ja target editions); added
  Latin strings 276 are run fragments/reflow at Hangul boundaries; source-level
  content*.py byte-identical. Hanja 0.
- p8.py compare: CLEAN, noted 121/150 both (PRINT_NOTES design, adjudicated), missing=[]
  extra=0, keydiff=[150] (translated writing label). P8 answer min font 11.25 pt;
  last non-footer bbox bottom 1920.6 pt / 2025 pt (footer clear below).
- occlusion_audit: 0 flags (selftest 6 classes fired), NEW vs core 0. boxtitle_check:
  52 titles, 637 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal (one initial P3 gloss
  overflow +6.0px shortened, rebuilt). spill_sweep: 33 boxes, 0 SPILL / 144 OBSERVE.
- Seam scan (scratch seam_scan.py, bidirectional, whole book): 545 Hangul↔Latin/digit/
  punctuation junctions, minimum ink gap 1.11 SVG units = 0.83 pt, none below the
  0.5 pt gate; D2d junction guard active in svglib.
- pdftotext print vs web byte-identical (49,853 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF) and print font_dedup. Render mean-abs-diff (72 dpi
  grey) worst page: print 0.000164, web q80 0.000466, both ≤0.0005 (web q90 also built,
  0.000303; q80 kept as it passes). Print PDF 679,477 B (<1 MB), web 653,687 B.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK KR only
  (no SC/TC/JP) + DejaVu Sans subsets embedded, emb/sub/uni yes; no tofu on cards.
  Dates/weekdays verified TZ='Europe/Paris' date -d (2 Jan Sat, 4 Mon … 10 Sun,
  9 Feb Tue, 11 Apr Sun).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; badge pairing visible
  P1 (프랑스어 본문 한국어 해설 — 한국어 독자를 위한 판), footer pairing every page;
  images credited as core.
- Render lock: claimed after 209 tight-poll tries (5 s), MemAvailable 970 MB at claim
  and render (≥500 MB gate), own lock released after owner verification; first driver
  attempt was SIGTERM-killed while polling (no lock held, nothing rendered), restarted.

## Files & SHA256
- 2027-w01-fr-ko.text.md — 49,862 B — dba58d5ef7362f0824299390b1e6b0fedb0e6063b1816c2509a84861b1b1a555
- La-Lucerna-VOL11-fr-ko.pdf — 679,477 B — d462bf7b2d4304f00309e4ef0d927ff52379c93ea3e238ddf4bb64632d12a8e7
- La-Lucerna-VOL11-fr-ko.web.pdf — 653,687 B — 35ea824c412c589f27ad61d986db03fc2000b495d23c89e98886fc530cb25f06
- ABSTRACT.txt — 430 B — 72e8922e19221985102e5c9b01c01c1b7779c9b38fff0b29e224b0b0b0b17e74

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
