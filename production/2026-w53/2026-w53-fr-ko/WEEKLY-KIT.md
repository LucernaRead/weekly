# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · Korean (ko) explanations

- Target fr, reader native ko, slug 2026-w53-fr-ko, week 2026-12-28–2027-01-03,
  VOL.10, 8 pages, A2–B2, 150 exercises (10/15/18/18/17/18/12/42;
  A2 51 / B1 76 / B2 23).
- Fan-out of core-fr (FINAL, proofread-round4-independent.md, whole round
  zero issues). Core four SHA recomputed at start, all match core KIT:
  text d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6
  (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531
  (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3
  (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60
  (376 B). Core not modified.
- Insert seed (frontmatter, not done by builder): exercises=150; excerpt
  verbatim from the published fr donor, including the space before the
  colon in «férié : le»: «Cette année, la Saint-Sylvestre tombe un jeudi.
  Le lendemain, vendredi 1er janvier, est un jour férié : le week-end dure
  donc trois jours, jusqu'au dimanche 3 janvier.»
- French core frozen byte-identical: content12/34/56/7/8.py, bslib4.py,
  run.py, dump_reg.py cmp-identical to core. Only expl.py differs in
  content (309 keys, Korean native-written 해요체; stem_e1–e5 frozen
  French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-31]; 15 values unchanged by design: note_wrap,
  head_zoom, stem_e1–e5, n_futur2–4, n_neg1–2, n_fill5d–e, n_cl2),
  plus svglib.py (KR face only, D2b/D2c/D2d junction guard ported from
  W52 fr-ko, _D5_READER="cjk") and render.py print PDF name.
  Translation map: scratch map.json (332 key-anchored literal entries,
  two-phase count-verified apply_map.py); later wrap fixes by exec
  Python replace with count assertions (5 edits).
- Korean furniture from W52 fr-ko same slots, VOL.9→VOL.10, aligned to
  the W53 de-ko Korean-column precedent: 프랑스어 주간지, footer
  본문은 프랑스어　해설은 한국어, gloss prefix 해설 — , page line
  제 {n} 면 / 총 {total} 면, badge 프랑스어 본문　한국어 해설 —
  한국어 독자를 위한 판, answers pointer 정답은 8면에 있어요,
  type labels 빈칸 채우기/객관식/읽기/문장/바꿔 말하기/단어/대화/작문.
- Registry vs core: n/page/level/type identical 150/150; key diff only
  #150 (translated writing label); note diffs 142 (Korean notes).
  P8 note 104 reads 반과거: était (était is imparfait, not conditional);
  note 113 현재형 propose, 상영해요.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette
  CC0, Lens–PSG archive Sept 2020 CC0, Serre Chevalier public domain.
  Captions remain French (core layer), as W52 fr-ko.
- TO-FILL: 14 literal markers preserved verbatim, same order and dates
  as core (11 items): P1 president's wishes 2026-12-31, Île-de-France
  free transport 2026-12-30; P2 CSA sample 2026-12-27, Bison Futé
  times 2026-12-30, snow 2026-12-28; P3 cinema box office 2027-01-04;
  P4 Ligue 1 results 2027-01-03, Top 14 results 2027-01-03 (P8 cloze
  repeats the weekend-results marker); P5 Coupe de France
  Clermont/Red Star place 2027-01-08; P6 budget promulgation
  2026-12-31 ×2 (article + calendar), presidential dates decision
  2027-01-03, Harris sample 2026-12-27. Counted: text.md 14,
  pdftotext print 14, web 14. None filled; nothing pre-written.

## Build reproduction

```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-ko
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py   # registry dump
# text export: scratch export_text.py (SVG text runs in document order,
# exporter verified byte-exact against core text.md)
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print raw, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL10-fr-ko.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> La-Lucerna-VOL10-fr-ko.web.pdf
```

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fr-ko/`
(ko.json, map.json, apply_map.py, export_text.py, checks.py, qc/,
raw/q80 PDFs, gate logs).

## Measurements / gates (final build)

- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  Flow ends include P6-ex and P1-quiz at core margins; P8-battery
  y1470/1485, P8-keys y1980/2560.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff rc=0: added CJK 2,844 chars
  (Hangul explanation layer + U+3000 furniture separators, 0 Hanja;
  expected for ko reader, adjudicated per SOP); added Latin 278
  strings, adjudicated run fragments split at Hangul boundaries
  (French headwords in glosses, VOL.10, quoted phrases) — no new
  French core text; removed strings are the French explanation layer
  only (content sources cmp-identical to core).
- p8.py compare: CLEAN, noted 121/150 both, missing=[], extra_count=0,
  uncertain=[], keydiff=[150] (translated writing label). P8 answer
  min font 11.25 pt print and web; last non-footer bbox bottom
  1920.6 pt / 2025 pt.
- occlusion_audit: 0 flags (selftest 6 classes fired), NEW vs core 0.
  boxtitle_check: 57 titles, 630 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 33 boxes, 139 candidates, 0 SPILL /
  139 OBSERVE.
- checks.py PASS: 8 golden sentences verbatim with core-identical
  counts [4,2,2,3,3,3,4,4], badge ×1, footer pairing ×8, page lines
  제 n 면 / 총 8 면 ×8, TO-FILL 14, gloss headwords 36/36 present in
  body, Hanja 0, .text.md internal-semantics grep 0 hits (week codes,
  cover, TODO, SOP, proofread, geometry, freeze, scratch, occlusion,
  lint, font names, colour codes, registry).
- Seam scan (checks.py, bidirectional, whole book): 523 Hangul↔Latin/
  digit/punctuation junctions measured from SVG run coordinates with
  true-ink bearings; minimum ink gap 0.72 SVG units = 0.54 pt
  (P5 gloss 시장, comma), none below the 0.5 pt gate; D2d junction
  guard active in svglib. P8 all printed notes and P5 gloss
  zoom-checked in qc/ crops (qc-p8-notes.png, qc-p5-gloss.png,
  qc-p7-phrases.png), no overstrike.
- Fonts: print pdffonts NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only
  among CJK faces (plus Newsreader/UnifrakturMaguntia/DejaVu Sans);
  web LucernaNotoSansCJKKR/LucernaNotoSerifCJKKR subsets only. Every
  font embedded/subset/ToUnicode = yes/yes/yes on both PDFs; no
  SC/TC/JP face anywhere.
- Dates/weekdays verified `TZ='Europe/Paris' date -d`: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 6 Wed,
  9 Sat, 10 Sun, 15 Fri, 28 Thu, 1 Feb Mon, 18 Apr Sun, 2 May Sun —
  all match print.
- Render lock claimed atomically (mkdir + owner.txt
  `w53-fr-ko-builder pid=43286 2026-12-22T06:06:49Z`),
  MemAvailable 980,912 kB at claim (≥500 MB gate), own lock released
  only; foreign locks never touched. Inside lock: render.py (8 cards
  + print raw 5,824,374 B) and webpdf.py (web raw 1,297,704 B, 447
  distinct chars, KR families only).
- pdftotext print vs web byte-identical, 49,213 B each, TO-FILL 14
  each. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 609,971 B: raw 5,824,374 → flate q80 3,363,342 →
  font_dedup (4 KR families merged, 8/8 pages remapped) 609,971;
  render mean-abs-diff raw vs final worst page 0.000023, mean
  0.000007 (≤0.0005).
- Web PDF 639,873 B: webpdf raw 1,297,704 → flate q80 639,873;
  render diff worst page 0.000240, mean 0.000061 (≤0.0005). Text
  layer byte-identical to print.
- All 8 cards viewed in full: no overflow/overlap/footer intrusion;
  KR glyph forms correct; badge visible P1, footer pairing + page
  line every page; images credited as core.
- ABSTRACT.txt: Korean single line, no ASCII double quotes, 373 B;
  exercise-frame phrasing (소재로 한 연습 150문제), facts checked
  against this issue.

## Files & SHA256

- 2026-w53-fr-ko.text.md — 49,170 B — ccf7430417146abe1000d6303f8a681a28724c360265229d1afa4c38074d46f0
- La-Lucerna-VOL10-fr-ko.pdf — 609,971 B — 6e95d149c2bfa78146944197808b868369415ce1e04d391cae702a12202dc387
- La-Lucerna-VOL10-fr-ko.web.pdf — 639,873 B — a99bd665216c51c84e95f8b2ac5a71bd83978daf7e50986d5096b044e35ebd62
- ABSTRACT.txt — 373 B — 078151ad04f941371e8e20f4cb7b6c2bd5ae58625f4f9bd00cff27376599424b

Sources (run.py, content12/34/56/7/8.py, bslib4.py, svglib.py, expl.py,
dump_reg.py, render.py), assets/ (4 JPG + lucerna-moth.svg), svg/ 8
files, cards/ 8 PNG, SYNC-LOG.md, proofread-round1.md.

## Proofread

proofread-round1.md: builder self-check (not FINAL). Awaiting fresh
independent proofread round. No insert/commit/push; index.json and
weekly-direct untouched.
