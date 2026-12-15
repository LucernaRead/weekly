# Proofread round 2 (independent) — 2026-w52-fr-ru

Verdict: **FINAL** — one full independent round, zero problems.

Target fr, reader ru, VOL.9, issue week 2026-12-21–27. Read SOP
(`/home/hatch/workspace/weekly-direct/SOP.md`) and the W52 proofreader brief
in full first; checked on the rendered cards/PDF, not only source. No file
changed except this report; no insert/commit/push; weekly-direct untouched.

## SHA re-verification (independent recompute)

Core-fr (unchanged, all match dispatch):
- text `5a43705333a8aa4332a1b8a04b9629e6cc3ec08cf7e58ca8a044a896d7cb8760` 48,082 B
- print `c12a1c4652985b057e76843af38f3aa6ec2a8919edcfe0244a137ac844ec4ad7` 830,538 B
- web `d9731dd18103f7d9c96506e151340375e9d3aa520343e44bbadb411425b30099` 393,579 B
- ABSTRACT `f2734450f7a031c0bb89d7d78ec2454c370c47b363d1e642c87f8606d18bda3a` 338 B

This edition (all match builder report):
- text `79dcac9d7cc956de20d02dc4e1713630eb0b8ff562486a425a2c4c670acc6616` 55,797 B
- print `c6f94e169c8c14d98b52fe44ae3c3c6925e481ae11e31f1b6434a4c74405c172` 1,121,538 B
- web `e2a52d95387251d3118c1661f248887d13a45a58facaa9145a901c486a031176` 674,171 B
- ABSTRACT `e1248c18b41af4caa8eedbb29c4061c16ab21196f760846d82434dba1a4bea4c` 600 B

Core freeze verified directly: `content12/34/56/7/8.py`, `bslib4.py`,
`run.py`, `dump_reg.py` and all 5 assets byte-identical to core-fr;
`svglib.py` differs only in `_D5_READER cjk→ru`, `render.py` only in the
print PDF filename. Answer keys/stems therefore identical to core; only
note fields and the #150 writing label are translated.

## Mechanical gates (re-run independently)

- occlusion_audit: selftest fired all 6 classes; edition **0 flags**.
- boxtitle_check: 38 titles, 391 body lines, **0 DEFECT / 0 OBSERVE**.
- spill_sweep: 33 boxes, **0 SPILL** / 113 OBSERVE.
- p8.py compare vs core: **CLEAN**, noted **121/150 both**, missing=[],
  extra=0, keydiff=[150] (translated writing label only).
- freeze.py diff core→edition: added CJK = 23 chars, all U+3000 fullwidth
  furniture separators; no Han/Kana/Hangul added; removed long strings are
  the French explanation layer only, no article text removed.
- pdftotext print vs web: **byte-identical**, 56,213 B each; 8 pages both.
- TO-FILL: 10 markers in text.md, SVG and print PDF text, same dates and
  same 3 line-wrapped shapes as core (2026-12-20 ×3 incl. wrapped,
  2026-12-16, 2026-12-17, 2026-12-21, 2026-12-27 ×3, 2026-12-28) —
  verbatim preserved.
- ABSTRACT.txt: single line, Russian, no ASCII double quote (uses « »),
  carries masthead, A2–B2, 150 exercises, real topics, 21–27 Dec 2026.
- Dates/weekdays re-checked with `TZ='Europe/Paris' date -d`: 21 Mon,
  25 Fri, 27 Sun, 12 Dec Sat, 23 Wed, 26 Sat, 2027-01-06 Wed,
  2027-01-04 Mon, 2027-04-18 Sun, 2027-05-02 Sun, 12-31 Thu — all match
  print (masthead, agenda, P2 date table, P6 calendar, answers).
- Answer numbering 1–150 all present in the P8 key block; badge
  `ТЕКСТЫ НА ФРАНЦУЗСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ — ВЫПУСК ДЛЯ
  РУССКОЯЗЫЧНЫХ ЧИТАТЕЛЕЙ` and footer/page line `Страница {n} из 8`
  pair correctly on all 8 pages; VOL.9 consistent.

## Full read

All 8 cards viewed full-page (overflow/overlap/footer intrusion/image
credit: none; Colmar/Strasbourg/Serre Chevalier/Les Menuires captions and
licences match core). All 309 expl.py keys read against the French core
values; all 121 printed answer notes read against their keys (numbers
581/340/132 €, 62 %, 18:00, 21:05/14:00, 1 884, 31, 19 all correct).

Defect classes specifically hunted, none found:
- Explanation mistranslating target examples: pont = длинные выходные,
  réveillon = ужин 24-го вечером, bûche = рождественский торт,
  essai = пять очков / попытка, dauphine = вторая / первая вице-мисс,
  médiane/moyenne kept distinct (значение посередине vs сумма, делённая
  на число). No contradiction with corrections.
- Deadline semantics: no не позднее/до deadline phrasing introduced;
  parcel/market dates rendered as plain dates as in core.
- First vs order: première dauphine = первая вице-мисс (May Haoues),
  premier/second tour = первое/финальное голосование, Первый тур 18 апр.
- Same-string mapping: identical French strings map consistently;
  keys unchanged (p8 keydiff=[150] only), fact boxes match article facts.
- Modality/scope: chart_sub and bridge_prevu keep the
  planned-vs-known distinction (может измениться; запланировано, ещё не
  сделано); acheter_note keeps the 30-day lowest-price rule.
- Cyrillic↔Latin junctions: no ink overlap (see adjudication below).

## Adjudication of builder observations

1. **Serif Cyrillic inter-word spaces — not a defect.** Measured on the
   print PDF (PyMuPDF char advances): NotoSerifCJKsc-Regular space
   advance min 0.193 em / typical 0.227 em at 16.1 pt, vs Newsreader
   Latin 0.243 em and Noto Sans 0.260 em. Narrower, but always positive;
   enlarged crops of P3 mots («рождественский торт»,
   «рождественская ёлка»), P4 chiffres («Расписание воскресенья 27
   декабря») and P4 phrases show a visible gap at 3×, words separable,
   no collapsed or negative gap. A whole-PDF scan found only two
   advance overlaps, both punctuation (ь+comma P4, ю+period P5,
   −0.65/−0.63 pt advance) with ink clearly separated in the crop.
   Same mechanism as shipped W51 fr-ru / W52 it-ru; retained.
2. **Print PDF 1,121,538 B (>1 MB) — not a defect.** Print PDF is not
   committed to the repo; web PDF is 674,171 B with byte-identical text
   layer. Web q85 (q80 render diff 0.000524 over the 0.0005 gate, q85
   0.000141) is recorded in the KIT; text layer unaffected.

Retained stylistic notes (not errors, no change): bûche glossed
«рождественский торт» in word lists and «рождественское полено» in the
P3 subtitle/bridge (both standard Russian for bûche de Noël);
«большие фильмы от 16 декабря» (cine_note) is elliptical but
unambiguous in context.

## Conclusion

FINAL. Zero problems in a complete round; edition may proceed to insert
by the coordinator. TO-FILL 10 markers remain for their dated fills.
