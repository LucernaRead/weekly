# WEEKLY-KIT — Le Lucerna · French Weekly VOL.11 · Japanese (ja) explanations

- Target fr, reader native ja, slug fr-ja, week 2027-01-04–2027-01-10, VOL.11, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero findings).
  Core four SHA recomputed at start, all match KIT/dispatch: text
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B); print
  5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097 (642,056 B); web
  d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a (364,929 B); ABSTRACT
  ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79 (435 B).
- Reference editions: 2026-w53-fr-ja (same pair — furniture, badge, gloss prefix 解説,
  note_wrap full, JP svglib.py verbatim, PDF naming) and 2027-w01-fr-en (same family
  build/gates) and 2027-w01-es-ja (JP font_dedup print route).
- Trend: core trend file hidden_files/w01/trend-fr.md (rentrée Mon 4 Jan, soldes Wed 6
  five weeks, Epiphany/galette, Coupe de France + Champions Cup 8–10 Jan); no new
  trend research for the fan-out, explanation layer only.
- Only expl.py differs from core (309 keys, Japanese native-written; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps [TO-FILL 2027-01-21]),
  plus svglib.py = W53 fr-ja JP file verbatim (JP TTC index 0, kern-off measure,
  kinsoku, D2 trailing-space advance, Latin→CJK junction pad) and render.py print PDF
  name. content*.py, bslib4.py, run.py, dump_reg.py byte-identical to core (cmp).
  Translation map: scratch-fanout-fr-ja/map.json (289 literal entries, 311 occurrences,
  two-phase apply_map.py, count-verified before writing; 22 values unchanged by design:
  9 French box heads as W53, 5 frozen stems, nous/tu/vous arrows, jamais + ne,
  Concarneau – PSG, Endoume – Lyon, Bonne rentrée !).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs core: only
  note fields (141) and #150 writing key+note differ; all answer keys/stems identical.
  Gloss headwords 36/36 present in core French text.
- Images as core, licences as core KIT: Galeries Lafayette ceiling CC0 (Joe deSousa),
  Serre Chevalier public domain, galette CC0 (Syced), Concarneau port public domain
  (Paul Géniaux). Captions remain French (core layer, SOP §6), as W53 fr-ja.
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry January bilan
  2027-02-01; P3 cinema first-weekend entries 2027-01-11; P4 Coupe Clermont/Red Star
  place 2027-01-08, weekend results 2027-01-10, Ligue 1/Top 14 results 2027-01-03
  (P8 cloze repeats the 2027-01-03 marker); P5 Clermont/Red Star place 2027-01-08;
  P6 budget decision/promulgation 2027-01-21 ×2 (article + timeline). Grep: text.md 9,
  pdftotext print 9, web 9. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2027-w01/2027-w01-fr-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL11-fr-ja.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> <print-final>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified byte-exact
against core text.md); header Japanese. ABSTRACT.txt single line, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 3,702 chars = Japanese explanation layer
  (reader ja; strict-cjk is for zh/ja target editions); added Latin strings 411 are
  run fragments/reflow at CJK boundaries; source-level content*.py byte-identical.
- p8.py compare: CLEAN, noted 121/150 both (PRINT_NOTES design, adjudicated), missing=[]
  extra=0, keydiff=[150] (translated writing label). P8 answer min font 11.25 pt;
  last content baseline y=1916.8 pt / 2025 pt (footer baseline 1968 pt, clear below).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 46 titles,
  399 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal (one initial P3 gloss overflow
  +3px shortened 薄く焼き色のパイ生地→薄いパイ生地, rebuilt). spill_sweep: 33 boxes,
  0 SPILL / 117 OBSERVE.
- pdftotext print vs web byte-identical (51,391 B), unchanged by JPEG passthrough q80
  (4 images swapped in each PDF) and print font_dedup. Render mean-abs-diff (72 dpi
  grey) worst page: print 0.000164, web 0.000466, both ≤0.0005. Print PDF 848,351 B
  (<1 MB), web 782,992 B.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif CJK JP only
  (no SC/TC/KR) + DejaVu Sans subsets embedded; no tofu on cards. Dates/weekdays
  verified TZ='Europe/Paris' date -d (4 Jan Mon … 10 Jan Sun, 9 Feb Tue, 11 Apr Sun).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; badge pairing visible
  P1, footer pairing every page; images credited as core.
- Render lock: first queue attempt timed out after ~63 min behind other builders
  (no lock touched); second attempt claimed after 191 tight-poll tries (avail
  1,582 MB at claim, 1,581 MB at render), own lock released after owner verification.

## Files & SHA256
- 2027-w01-fr-ja.text.md — 51,237 B — 334b0e0dfb364780544a78e700dd3f6b8e9ed3106f023413b407b80a99947af6
- La-Lucerna-VOL11-fr-ja.pdf — 848,351 B — 8aabcdb0284f0a1fbe3bfdad60fddb94b297db13c0031ec4791d2451ffa7066f
- La-Lucerna-VOL11-fr-ja.web.pdf — 782,992 B — 5ca01cc9662cfc5a5acee20c6e1b438a988c0df923df54c9411fec89c088d059
- ABSTRACT.txt — 429 B — 1a28bc20c431c4db03982978f324c48bb3e5f23169c244a50602806b05efeb9d

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
