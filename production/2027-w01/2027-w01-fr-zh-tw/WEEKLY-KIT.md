# WEEKLY-KIT — Le Lucerna · 法語週報 VOL.11 · 繁體中文講解 (fr-zh-tw)

- Target fr, reader native zh-tw, slug fr-zh-tw, week 2027-01-04–2027-01-10,
  VOL.11, 8 pages, A2–B2, 150 exercises. Fan-out of core-fr (FINAL).
  Build only; not published, no git.
- Core four SHA recomputed at start, all match core KIT/dispatch: text
  6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (48,680 B);
  print 5bec136b64c9dce1351b05314d74de9782f3bed73c7cfd5dbaf8f24f7d011097
  (642,056 B); web d7a7541ae9730b755bdd2e22803f231223a51cf5687484eb5f5191f50dfba78a
  (364,929 B); ABSTRACT ac3da384158ef8a936cb29698e84cb953857d8813ef9e8a7d31a1131c8327f79
  (435 B). Core not modified.
- Reference: 2026-w53-fr-zh-tw (furniture 法語週報/譯註｜/法語正文　繁體中文講解 —
  給繁體中文讀者的版本/footer 正文法語　講解繁體中文/第{n}版／共{total}版, TC
  svglib verbatim) + 2027-w01-fr-ja build/gates pattern.
- Explanation layer authored natively in Traditional Chinese (Taiwan usage)
  directly from the French core — never referred to or converted from the
  zh-cn edition: furniture, band subtitles, box titles, bridges, glosses
  （譯註｜, every headword with a Traditional gloss), vocab boxes, exercise
  instructions, answer notes (French key terms kept), footer/badge.
  French core frozen: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py
  byte-identical to core (cmp); only expl.py (309 keys), svglib.py (TC face
  index 3 + kern-off/kinsoku/Latin→CJK junction pad + D2 trailing-space),
  render.py (output name) differ. Captions remain French (core layer).
  Translation map: scratch-fanout-fr-zh-tw/map.json (297 literal rows, 319
  occurrences, two-phase apply_map.py count-verified; 13 values unchanged by
  design: note_wrap, 5 frozen reformulation stems, nous/tu/vous arrows,
  jamais + ne ×2, Concarneau – PSG, Endoume – Lyon). One head shortened
  after HEAD TOO WIDE: GALETTE ET CINÉMA 國王餅與電影 → GALETTE 國王餅與電影.
- Exercises 150 (10/15/18/18/17/18/12/42; A2 50 B1 76 B2 24). Registry vs
  core: only note fields (143) and #150 writing key differ; numbering/page/
  level/type/keys identical otherwise.
- Images as core, licences as core KIT: Galeries Lafayette ceiling CC0
  (Joe deSousa), Serre Chevalier public domain, galette CC0 (Syced),
  Concarneau port public domain (Paul Géniaux).
- TO-FILL: 9 literal markers preserved verbatim (core KIT list): P2 Dry
  January bilan 2027-02-01; P3 cinema first-weekend entries 2027-01-11;
  P4 Coupe Clermont/Red Star place 2027-01-08, weekend results 2027-01-10,
  Ligue 1/Top 14 results 2027-01-03 (P8 cloze repeats it); P5 Clermont/
  Red Star place 2027-01-08; P6 budget decision/promulgation 2027-01-21 ×2.
  Grep: text.md 9, pdftotext print 9, web 9. None filled, no answer depends
  on them.

## Build reproduction
Build ran in scratch copy (scratch-fanout-fr-zh-tw/build), not in the
edition dir; outputs copied back.
```
cd /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fanout-fr-zh-tw/build
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL11-fr-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 90 <web-raw> La-Lucerna-VOL11-fr-zh-tw.web.pdf  # web q90 adjudicated (core)
```
text.md exported from SVG text runs in document order (exporter verified
byte-exact against core text.md); header Traditional Chinese.
ABSTRACT.txt single line, Traditional Chinese, no ASCII double quotes.

## Measurements / gates
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity unchanged.
  freeze.py diff core→edition rc=0: added CJK 2,705 chars = Traditional
  Chinese explanation layer; added Latin strings 287 adjudicated run
  fragments (French headwords in glosses, furniture, P8 key rewrap) — no new
  French core text (content sources byte-identical).
- p8.py compare --total 150: CLEAN, noted 121/150 both (PRINT_NOTES design,
  adjudicated), missing=[] extra_count=0 uncertain=[], keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt; last content
  bbox bottom y=1896.06 pt / 2025 pt (footer baseline 1968 pt, clear).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check:
  49 titles, 397 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
  spill_sweep: 33 boxes, 0 SPILL / 120 OBSERVE.
- pdftotext print vs web byte-identical (48,502 B), unchanged by JPEG
  passthrough (print q80 + font_dedup, web q90; 4 images swapped each).
  Render mean-abs-diff (72 dpi grey) worst page: print 0.000358,
  web 0.000307, both ≤0.0005. Print PDF 944,649 B (<1 MB), web 840,795 B.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK TC only (no SC) + DejaVu Sans subsets embedded; no tofu on cards.
  Dates/weekdays verified TZ='Europe/Paris' date -d (4 Jan Mon, 6 Jan Wed,
  10 Jan Sun, 9 Feb Tue, 11 Apr + 25 Apr 2027 Sun).
- 8 cards viewed in full: no overflow/overlap/footer intrusion; badge
  pairing visible P1 （法語正文　繁體中文講解）, footer pairing every page.
- Render lock: claimed after queue (1 s tight poll, avail 2,112 MB at
  claim), own lock released after owner verification; no other lock touched.

## Files & SHA256
- 2027-w01-fr-zh-tw.text.md — 48,356 B — d559109b63a2b1205b45badcd65e256afadf8219069328b7aa75a5ed801a92db
- La-Lucerna-VOL11-fr-zh-tw.pdf — 944,649 B — 41e344ab0fdd89134d128f4f97ea3ed141b53e0a73381d8665825698549c6f7a
- La-Lucerna-VOL11-fr-zh-tw.web.pdf — 840,795 B — 4a4969e0df4aab74817b56a7cadf89f34455b0a851f10c6528e27faafde2763f
- ABSTRACT.txt — 387 B — d1b326fe09ee5feba6433fcac51736a8887f02a5e4c288effcac5b2a47673bf4

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
