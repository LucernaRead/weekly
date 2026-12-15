# WEEKLY-KIT — Le Lucerna · French Weekly VOL.9 · Japanese (ja) explanations

- Target fr, reader native ja, slug fr-ja, week 2026-12-21–2026-12-27, VOL.9, 8 pages, A2–B2.
- Fan-out of core-fr (FINAL, proofread-round3-independent.md, whole round zero issues).
  Core four SHA recomputed at start and at end, all match dispatch: text 5a437053…8760
  (48,082 B); print c12a1c46…ad7 (830,538 B); web d9731dd1…099 (393,579 B);
  ABSTRACT f2734450…da3a (338 B). Core not modified.
- Takeover note: predecessor builder was killed by restart drain after translating the
  layer and gating (build3 clean, boxtitle 0 after fixes) but before rendering; cards/PDFs
  in the edition dir were still core copies. This takeover verified the layer key-by-key
  (309/309 keys), fixed one mistranslation (n_photo3 « au départ » 出発時→最初は),
  rebuilt, re-gated, rendered and compressed. Core artifacts moved to
  scratch-fanout-fr-ja/core-artifacts.
- Reference edition: 2026-w51-fr-ja (same pair) — furniture, badge
  フランス語テキスト　日本語の解説 — 日本語読者のための版, gloss prefix 解説 — ,
  footer 本文はフランス語　解説は日本語, note_wrap full, PDF naming
  La-Lucerna-VOL9-fr-ja.pdf / .web.pdf followed from it and W52 fr-en.
- Only expl.py differs in content from core (309 keys, Japanese native-written;
  stem_e1–e5 frozen French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-27]), plus svglib.py JP CJK face (_jp_index, Noto Serif/Sans CJK JP,
  never SC), CJK -kern measurement aligned to CairoSVG, kinsoku wrap (small kana /
  chouonpu / closing punctuation NO_START, opening brackets NO_END), and render.py
  print PDF name. content*.py byte-identical to core (diff -rq). Translation map:
  scratch-fanout-fr-ja/map.json + ja_layer.py + regen_expl.py.
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core: only
  note fields (145 changed) and #150 writing key differ; all answer keys/stems identical.
- TO-FILL: 10 literal markers preserved verbatim (8 items, core KIT table): P2 La Poste
  2026-12-20; P3 cinema box office 2026-12-28; P4 PSG 2026-12-16, Coupe 2026-12-20,
  handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27; P6 budget 2026-12-17,
  chart-note Top 14 2026-12-27; P8 Q111 Top 14 2026-12-27. Grep: text.md 10, SVG 10,
  pdftotext print 10, web 10.
- Images: core PD/CC0 set only (Colmar Tangopaso PD, Strasbourg Orfèvres Valentin R. CC0,
  Serre Chevalier PD, Les Menuires Markfox2 PD archive caption), credits as core.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-fr-ja
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL9-fr-ja.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 85 <web-raw> La-Lucerna-VOL9-fr-ja.web.pdf  # q85, see Measurements
```
text.md exported from SVG text runs in document order (method verified byte-exact against
core text.md body); header Japanese. ABSTRACT.txt single line Japanese, no ASCII double quotes.

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings (build-final.log).
  P1-headline ends y=1825/1812 (same as core, visually clear); P6-ex 2555/2560;
  P1-quiz 2557/2560. Six box headings carry no Japanese gloss (head_dieppe_ex,
  head_chiffres, head_foot, head_sortir, head_comp6, head_3dates) — glossed forms were
  HEAD TOO WIDE / boxtitle DEFECT in predecessor builds 1–2, dropped per W51 precedent.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK 3,864 chars = the Japanese explanation layer
  (expected for a ja reader; --strict-cjk applies to zh/ja target editions, not here);
  added Latin strings 280, adjudicated: run fragments split at CJK boundaries (French
  terms in gloss, numbers) plus reflowed core French lines — no new French core text;
  removed strings are the French explanation layer only.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt print and web; last content
  bbox bottom 1920.6 pt / 2025 pt (PyMuPDF).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 40 titles,
  416 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  0 SPILL / 122 OBSERVE.
- checks.py: registry 150/150, keydiff [150], notes changed 145; CJK→Latin junctions
  508, min advance 1.000 em, 0 below 0.95 em (-kern measurement = renderer).
  Kinsoku visual-line scan: 5 line-start punctuation hits, 4 are core French lines
  identical in core (core scan: 6), 1 is P4 gloss colon wrap (un essai : …) — same
  class as core French colon wraps, recorded as observation, not rebuilt.
  Simplified-only scan: 0 non-euc_jp kanji in expl.py.
- Dates/weekdays verified `TZ='Europe/Paris' date -d`: 21 Mon … 27 Sun Dec 2026,
  12 Dec Sat, 6 Jan 2027 Wed, 18 Apr 2027 Sun — all Japanese date strings match.
- pdftotext print vs web byte-identical (51,015 B, sha256 557880a4…), unchanged by
  JPEG passthrough and font_dedup. Both PDFs 8 pages, 1462.5×2025 pt.
- Print PDF 1,030,879 B: raw 12,188,305 → flate q80 8,092,651 → font_dedup
  (4 CJKjp families merged) 1,030,879; render mean-abs-diff raw vs slim worst page
  0.000137. Slightly over 1 MB (JP subsets + core images); web is the shipped file.
- Web PDF 862,062 B: raw 1,897,658 → q80 847,433 gave worst-page diff 0.000524
  (>0.0005 gate), so web used q85 (worst 0.000141, text layer byte-identical) —
  deviation from brief q80 noted here for adjudication.
- pdffonts print/web: NotoSans/Serif CJK JP (jp) subsets only, 0 SC/TC/KR faces;
  Latin Newsreader, masthead UnifrakturMaguntia. Japanese glyph forms verified on cards.
- 8 cards viewed: no overflow/overlap/footer intrusion; badge P1 and footer pairing
  visible every page; images credited as core.
- Render lock: predecessor script timed out once under contention (900 polls, no lock
  touched); takeover claimed atomically with owner.txt at 0.2 s tight poll after
  2,701 polls, memory available 1,296 MB at render, released own lock only.

## Files & SHA256
- 2026-w52-fr-ja.text.md — 50,985 B — 88965a77242e1e4d38df23e6670762771b358304177672f66d258046e3440b24
- La-Lucerna-VOL9-fr-ja.pdf — 1,030,879 B — e3bc542410b47cf869430ee194ba459c9c0108c26ba748c5eca61bec224eac24
- La-Lucerna-VOL9-fr-ja.web.pdf — 862,062 B — 2ac6c894d63735abc845dab12027aff5e2fe245bd0ab81a747de60154fee041a
- ABSTRACT.txt — 414 B — 18e399024ff4af5117da74cd5fa7d0e837f180e0205dab7ccf39590a103da212

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
