# WEEKLY-KIT — Le Lucerna · 法語週報 VOL.10 · 繁體中文講解 (fr-zh-tw)

- Target fr, reader native zh-tw, slug 2026-w53-fr-zh-tw, week
  2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2, 150 exercises.
  Fan-out of core-fr (FINAL). Build only; not published.
- Core four SHA recomputed at start, all match core KIT: text
  d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6
  (48,087 B); print
  6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531
  (567,417 B); web
  f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3
  (314,477 B); ABSTRACT
  a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60
  (376 B). Core not modified.
- Reference: W53 fr-zh-cn slot inventory (309 expl keys) + W52
  fr-zh-tw furniture (法語週報, 譯註｜, 法語正文　繁體中文講解 —
  給繁體中文讀者的版本, footer 正文法語　講解繁體中文,
  第{n}版／共{total}版, TC faces) + donor fr-en excerpt.
- Excerpt for insert (verbatim from donor fr-en frontmatter, space
  before colon kept): "Cette année, la Saint-Sylvestre tombe un
  jeudi. Le lendemain, vendredi 1er janvier, est un jour férié : le
  week-end dure donc trois jours, jusqu'au dimanche 3 janvier."
  exercises=150.
- Explanation layer authored natively in Traditional Chinese (Taiwan
  usage) directly from the French core — never converted from
  Simplified: furniture, band subtitles, box titles, bridges,
  glosses （譯註｜), vocab boxes, exercise instructions, answer notes
  (French key terms kept), footer/kicker. French core frozen:
  content12/34/56/7/8.py, bslib4.py, dump_reg.py, run.py
  byte-identical to core (cmp); only expl.py, svglib.py (TC face +
  kern-off/kinsoku/junction-pad), render.py (output name) differ.
  Qualifiers kept in shortened glosses （考慮參加≠已經做到，
  已排定尚未實現，日期是發行商公布的、隨時可能改，
  排定的日程可能變動、不要當成結果，劃線價過去三十天最低價）.
  Captions remain French (core layer, as fr-zh-cn slot).
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23).
  Registry vs core: only note fields (143) and #150 writing key
  differ; numbering/page/level/type/key identical otherwise
  (150/150 answers rechecked against core registry).
- Images as core, licences as core KIT (Arc CC0, galette CC0,
  Lens–PSG archive Sept 2020 CC0, Serre Chevalier public domain).
- Weekday/date pairs verified TZ='Europe/Paris' date -d: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 6 Wed,
  9 Sat, 10 Sun, 15 Fri, 28 Thu, 1 Feb Mon, 18 Apr 2027 Sun,
  2 May 2027 Sun.
- TO-FILL: 14 literal markers preserved verbatim (11 items, core KIT
  table). Grep: text.md 14, pdftotext print 14, web 14. None filled.
- Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-fr-zh-tw/
  (map.json 301 literal rows + apply_map.py two-phase count-verified,
  clean first run; stale core artifacts moved there, not deleted;
  QC in qc/, no f-prefixed frames).

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-zh-tw
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py        # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py     # cards + print PDF, under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print-raw> <print-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <print-q80> La-Lucerna-VOL10-fr-zh-tw.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-raw.pdf>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web-raw> <web-q80>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/font_dedup.py <web-q80> La-Lucerna-VOL10-fr-zh-tw.web.pdf
```
text.md exported from SVG text runs in document order (re-run of
run.py byte-identical SVGs); header Traditional Chinese.
ABSTRACT.txt single line, Traditional Chinese, no ASCII double quotes.

## Measurements / gates
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX
  warnings; P8-keys flow ends y=1999 (bottom 2560).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged. freeze.py diff core→edition rc=0: added CJK
  2,705 chars = Traditional Chinese explanation layer; removed
  strings are the French explanation layer; added Latin strings 270
  adjudicated run fragments (French headwords in glosses, numbers,
  furniture, P8 key rewrap) — no new French core text (content
  sources byte-identical).
- p8.py compare --total 150: CLEAN, noted 121/150 both (PRINT_NOTES
  design, as core), missing=[] extra_count=0 uncertain=[],
  keydiff=[150] (translated writing label). P8 answer min font
  11.25 pt; max content bbox bottom y=1971.67 pt (page
  1462.5×2025 pt, footer included), both PDFs.
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
  boxtitle_check: 49 titles, 394 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 33 boxes, 0 SPILL / 119 OBSERVE.
- Kinsoku visual-line scan (baseline groups, column-segmented):
  1,435 lines, 0 violations. Simplified-only probe {} in SVG text
  (TC-valid shared forms 迎/配/黑/近 adjudicated, excluded); distinct
  CJK 473, all in TC cmap (non-TC 0). SVG families: Newsreader +
  Noto Sans/Serif CJK TC + DejaVu Sans + UnifrakturMaguntia.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK TC (+ DejaVu Sans symbols) embedded subsets only —
  no SC/JP/KR face. Both PDFs 8 pages, 1462.5×2025 pt.
- pdftotext print vs web byte-identical (47,984 B), unchanged by
  JPEG passthrough q80 (4 images swapped in each PDF) and font_dedup
  (4 TC families merged in each). Render mean-abs-diff (72 dpi
  grey) worst page: print 9.22e-05, web 2.39e-04, both ≤0.0005.
  Print PDF 883,353 B (<1 MB), web 666,075 B.
- .text.md complete (8 pages, TO-FILL 14, Q150 present);
  internal-semantics grep (serif/sans standalone lines, hex colours,
  font names, saved,/exercises so far/TOTAL/flow[, SOP/proofread/
  lint/scratch): 0 hits.
- 8 cards viewed in full: no overflow/overlap/footer intrusion/tofu;
  TC glyph forms correct; badge pairing visible P1, footer pairing
  + 第N版／共8版 every page; images credited as core.
- Render lock claimed atomically twice by this builder only (render:
  MemAvailable 1,285,212 kB; webpdf after tight poll:
  1,309,044 kB; both ≥500 MB), own lock released each time after
  verifying owner.txt.

## Files & SHA256
- 2026-w53-fr-zh-tw.text.md — 47,862 B — c7665374bc94b77e8ac1a756f762d3da36e4c213ef1ced2d6c471e79cf5703e0
- La-Lucerna-VOL10-fr-zh-tw.pdf — 883,353 B — 3e82ea911244bf38470177d880a7ca44c5fc27a474b5f3843b849bbdc2ebab2a
- La-Lucerna-VOL10-fr-zh-tw.web.pdf — 666,075 B — ae5ee168deaac4f194d3174be469565eee41e7916a1f3873a75d43f6293c13a2
- ABSTRACT.txt — 322 B — 2201ccc00936f02e3c633184197a40c5ea9f0748854a0818892835fcf45e8ed1

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting
independent proofread. Not inserted/committed/pushed; index.json
untouched.
