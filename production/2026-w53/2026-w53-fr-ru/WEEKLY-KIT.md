# WEEKLY-KIT — Le Lucerna · French Weekly VOL.10 · Russian (ru) explanations

- Target fr, reader native ru, slug fr-ru, week 2026-12-28–2027-01-03, VOL.10, 8 pages, A2–B2.
  Weekdays verified with `TZ='Europe/Paris' date -d`: 28 Mon … 31 Thu, 1 Jan Fri … 3 Sun;
  4 Jan Mon, 6 Jan Wed, 15 Jan Fri, 28 Jan Thu, 18 Apr 2027 Sun.
- Fan-out of core-fr (FINAL). Core four SHA recomputed at start, all match KIT/dispatch:
  text d1243f2e91b09d1c981810554ce904aa7ec36a276fac10fcf2fe9a05970404a6 (48,087 B);
  print 6092964d8e5e6deeb47148f3914c51ff611f54a2ee28fbd3cff1c7c8c5f00531 (567,417 B);
  web f91386495526311f1b1fa70b65477f73e8aab96a9d634bc5e0b656fc94226da3 (314,477 B);
  ABSTRACT a212249aca562a8650af3daa9760bcdc61c0ad46a5c647c0548e015abdabec60 (376 B).
- Reference edition: 2026-w52-fr-ru (same pair) — furniture, badge
  `ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ`,
  footer, page line `Страница {n} из {total}`, gloss prefix `Пояснение — `,
  _D5_READER ru, PDF naming La-Lucerna-VOL10-fr-ru.pdf followed from it (VOL.9→VOL.10).
  `tools/tables.py` has no ru furniture column (known); furniture follows the shipped
  W52 fr-ru edition, consistent with W53 de-ru/en-ru forms.
- Only expl.py differs in content from core (309 keys, Russian native-written;
  stem_e1–e5 frozen French reformulation stems byte-identical; chart_note keeps
  [TO-FILL 2026-12-31]), plus svglib.py _D5_READER cjk→ru and render.py print PDF
  name. content*.py / bslib4.py / run.py / dump_reg.py byte-identical to core (cmp).
  133 keys whose French source is byte-identical to the W52 core reuse the W52 fr-ru
  Russian value; 176 keys are new Russian translations. Translation map:
  scratch-fanout-fr-ru/map.json (316 literal entries, two-phase apply_map.py,
  count-verified on a copy before writing, round-trip parsed back to the exact
  target dict). Russian date/time forms (31 декабря, 20:45, 19:00); answer notes
  carry no «no single correct answer» item in this core (reformulation notes use
  the перефразировать с … form as W52).
- Font routing: _D5_READER="ru" — sans Latin+Cyrillic in Noto Sans (Medium/Bold),
  French serif in Newsreader, serif Cyrillic runs in Noto Serif CJK SC (as W52
  fr-ru). pdffonts web: all embedded, subset, ToUnicode; no tofu on cards.
- Exercises 150 (10/15/18/18/17/18/12/42; A2 51 B1 76 B2 23). Registry vs core:
  only note fields (142) and #150 writing key differ; all answer keys/stems identical.
- Excerpt seed (fr family, fixed, exercises=150): «Cette année, la Saint-Sylvestre
  tombe un jeudi. Le lendemain, vendredi 1er janvier, est un jour férié: le week-end
  dure donc trois jours, jusqu'au dimanche 3 janvier.» Recorded here only; this
  builder does not publish.
- Images as core, licences as core KIT: Arc de Triomphe CC0, galette CC0, Lens–PSG
  archive Sept 2020 CC0, Serre Chevalier public domain. Captions remain French
  (core layer, SOP §6), as W52 fr-ru.
- TO-FILL: 14 literal markers preserved verbatim, same order as core (11 items,
  core KIT table): P1 president's wishes 2026-12-31, Île-de-France free transport
  2026-12-30; P2 CSA sample 2026-12-27, Bison Futé times 2026-12-30, snow
  2026-12-28; P3 cinema box office 2027-01-04; P4 Ligue 1 results 2027-01-03,
  Top 14 results 2027-01-03 (P8 cloze repeats the weekend-results marker);
  P5 Coupe de France Clermont/Red Star place 2027-01-08; P6 budget promulgation
  2026-12-31 ×2 (article + chart note), presidential dates decision 2027-01-03,
  Harris sample 2026-12-27. Grep: text.md 14, pdftotext print 14. None filled.

## Build reproduction
```
cd /home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-fr-ru
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # TOTAL 150, zero warnings
/home/hatch/workspace/weekly-git/tools/venv/bin/python render.py  # under render.lock.d + memory gate
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/webpdf.py svg La-Lucerna-VOL10-fr-ru.web.pdf
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <print> <out>
/home/hatch/workspace/weekly-git/tools/venv/bin/python /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 <web> <out>
```
text.md exported from SVG text runs in document order (exporter verified
byte-exact against core text.md); header Russian. ABSTRACT.txt single line,
Russian, no ASCII double quotes (986 B).

## Measurements
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings.
  P1-headline ends y=1794/1812; P1-quiz 2527/2560; P6-ex 2555/2560;
  P8-keys 2448/2560. Fixes during build (expl.py only): P5 mots line shortened
  (occlusion EDGE ×1 → 0), P5 jeu vidéo gloss shortened (boxtitle DEFECT ×1 → 0),
  P3 pâte feuilletée gloss shortened (boxtitle marginal ×1 → 0, ink touched box
  edge on card). No content*.py change.
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 28 chars, all U+3000 fullwidth furniture
  separators, no Han/Kana/Hangul; removed strings are the French explanation layer
  and P8 answer-note fragments only; added Latin strings are French terms inside
  Russian glosses/notes (adjudicated). No article text removed.
- p8.py compare: CLEAN, noted 121/150 both, missing=[] extra=0, keydiff=[150]
  (translated writing label). P8 answer min font 11.25 pt; last content bbox
  bottom 1918.6 pt / 2025 pt (PyMuPDF, footer excluded).
- occlusion_audit: 0 flags (selftest 6 classes fired). boxtitle_check: 38 titles,
  392 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal. spill_sweep: 33 boxes,
  0 SPILL / 112 OBSERVE.
- pdftotext print vs web byte-identical (56,296 B), unchanged by JPEG passthrough
  q80 (4 images swapped in each PDF). Render mean-abs-diff (72 dpi grey) worst
  page: print 9.2e-05, web 2.39e-04, both ≤0.0005. Print PDF 856,962 B (<1 MB),
  web 578,925 B.
- Gloss terms checked against body text: 62 terms, all present (comédie/barème
  with a different article in body). No internal-structure semantics on the
  reader face.
- 8 cards viewed (P3 re-viewed after fix): no overflow/overlap/footer
  intrusion/tofu; badge pairing visible P1, footer pairing every page; images
  credited as core.
- Render lock claimed/released twice by this builder only (atomic mkdir,
  owner.txt read back before rendering, own lock released); memory available
  1,072 MB and 901 MB at claim.

## Files & SHA256
- 2026-w53-fr-ru.text.md — 55,836 B — 9f143e186dceb6b3d590dafcb7c8ec6c580c1d48454c490e8c73c3225cf6bc23
- La-Lucerna-VOL10-fr-ru.pdf — 856,962 B — 167b623d9682cb0683d71279554c2c8c55d048a8413a3fa734de773cc52501f4
- La-Lucerna-VOL10-fr-ru.web.pdf — 578,925 B — 05894c0209f1fab1c8636df8bd6fd767183036d9bcafcf91bdf0f48275c989d7
- ABSTRACT.txt — 986 B — 0ae4d6203c81748e6eebd3de417c1b7bf2b0e8a89e3b92f625cec07cb4b6ce4a

## Proofread
proofread-round1.md: builder self-check (not FINAL). Awaiting independent proofread.
Not published: no insert/commit/push, index.json and weekly-direct untouched.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-fr-ru/
