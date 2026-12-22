# Proofread round 3 — independent re-proof, 2026-w53-ko-ru (VOL.10)

**Verdict: FINAL** — one full independent round, zero problems.
No files changed by this round except this report; no git/insert,
no index.json change.

Method: SOP read in full; WEEKLY-KIT.md, proofread-round2.md and
FIX-LOG.md read but not trusted (fixer's claims re-verified from the
rendered artefacts). All 8 cards viewed; Russian layer read page by
page (485 Cyrillic SVG text nodes extracted in reading order + cards);
enlarged crops of P2 glosses, P7 clinic/pattern/quotes, P8 notes
(scratch `scratch-reproof-ko-ru/qc/`, no f-prefix names); mechanical
gates re-run by me; dates re-checked with `date -d` (Asia/Seoul).

## Six round-2 fixes — each verified in situ on the rendered cards

1. Q138 key + P7 quote: «Настоящее место ттоккука — лунный Новый
   год.» in both places; old «Дом ттоккука» absent everywhere.
   Q138 wraps cleanly over two lines in the P8 answer column.
2. Q126 note + P7 quote: «Способ ведения записей у каждого свой»
   (note single line on P8; quote with final period on P7);
   old «Записи у каждого свои» absent.
3. P7 pattern note: «Конструкция -기 전에: «перед тем как»; первым
   выполняется действие.» — grammatical, teaches the order, two
   lines inside its box.
4. P2 gloss: «평년 обычный год»; old «средний год» absent.
5. Minor P7 quote: «Результаты главного приза объявят в прямом эфире
   в тот вечер.» — 결과 restored, single line in the quote column.
6. Minor P2 gloss: «떡국 суп ттоккук».

Layout fit after fixes: both P2 glosses sit inside their 19px boxes
(3 lines each, no overflow, enlarged crop checked); P7 quote column
all eight translations single-line; P8 answers clear of the footer,
Q150 note «единственно верного ответа нет» intact.

## Four SHA — recomputed, all match the dispatch values

- text.md 42,689 B
  `db77f709f4526762bffc52c0b553c63114b39fa2ced43d871a6f48853b877dce`
- print PDF 826,851 B
  `1316f5612fb5a7b2947a1353a240dea1e82ecfc99aece3739856d87c913f414e`
- web PDF 1,402,361 B
  `93d2880c5130ca2f128251398cd4606ec1bf059f2f86414886166406a36a9a65`
- ABSTRACT.txt 856 B
  `0c8b3ccd30d598054fee8286579b3ee69a9c4ed5e80d31988d3e5a364e754020`

## Mechanical gates — re-run by me, all green

- `occlusion_audit.py svg`: selftest fired, **0 flags**.
- `boxtitle_check.py`: 77 titles, 1009 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 53 boxes, **0 SPILL** (392 OBSERVE, adjudicated
  non-spill; the two pattern-note lines flagged ABOVE are the box's
  own title zone, verified on the crop).
- `p8.py compare` vs core-ko: **CLEAN**, 150/150 noted both sides,
  missing=[], extra=0, keydiff=[137, 138, 139] exactly (sanctioned
  translation keys). Note-set equal 150/150.
- `freeze.py diff` vs core-ko: added CJK = **5** total, all on P7
  (날/에/기/번/전 inside Russian clinic/pattern notes); every other
  page added CJK 0. Korean core text byte-frozen; removed CJK is
  the Chinese explanation layer.
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0.
- `style_check.py`: 8 pages; min font P1–P4/P7 11.62pt, P5–P6
  12.75pt, P8 9.98pt (≥9.75 floor); badges 138 (A2 44/B1 70/B2 24),
  no mismatches; fills outside §1.1 palette are the core's
  moth/chart colours.
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
- pdftotext print = web byte-identical, 57,071 B (>0); both 8 pages.
- pdffonts (print + web): Noto Sans (Cyrillic/Latin), Noto Serif/Sans
  CJK **KR only**, Newsreader, UnifrakturMaguntia — **no SC face**;
  Han ideographs in text.md = 0, U+FFFD = 0 in text.md and all SVGs.

## Content checks that passed

- **Russian layer, page by page**: case/aspect/prepositions clean;
  Russian date/time/number style consistent (31 декабря, 20:50,
  10 700 / 28 000 / 210 000 with NBSP in notes, decimal comma
  48,6 / 20,1); inclusive deadlines «по 31 декабря включительно»
  (Q92), «по 3 января включительно» (Q107), «24 декабря — 3 января
  включительно» (Q108) all correct. No Chinese residue (Han = 0).
- **Furniture vs 2026-w52-ko-ru**: foot line, page line, gloss
  prefix «Пояснение — », «Один номер в неделю» carried verbatim;
  only VOL.9→VOL.10 changed (VOL.10 on 8/8 foot lines, VOL.9 absent).
- **Cyrillic seams**: full-book node scan (no double spaces, no
  space-before-punctuation, no swallowed parenthesis/dash) plus
  enlarged crops — P7 clinic Cyrillic↔Hangul seams (은/번/가/날),
  pattern dash «-기 전에», P8 notes incl. «-에», «-회», «-부터 -까지»:
  no abutment, no extra space, no eaten punctuation.
- **Answers 1–150**: every key + Russian note re-checked against
  stems/articles/chart (chart arithmetic 210k−115k=95k,
  210+115+105=430k; wage +380; weather 40/40/20). Q137–139 Russian
  keys checked word by word; Q140 RU→KO stem «С пятницы по
  воскресенье — три дня выходных.» with Korean key
  금요일부터 일요일까지 사흘 연휴예요 — correct direction and key.
  Numbering continuous 1–150, no gaps.
- **TO-FILL**: exactly 14, identical strings in identical order to
  core-ko, none pre-filled, no answer depends on any of them.
- **ABSTRACT**: Russian, single line, no ASCII double quotes,
  practice framing «150 упражнений по темам этой недели», facts
  match the issue (33 strikes, 7:31, 37 groups, 10 700, 10%).
- **Excerpt seed**: 「12월 31일 목요일 밤, 보신각 종이 울려요. 자정에
  서른세 번 울려요. 1월 1일 금요일 아침에는 첫 해가 떠요.」 present
  verbatim in text.md; exercises = 150.
- **Dates/weekdays** (`TZ=Asia/Seoul date -d`): 2026-12-24 Thu,
  25 Fri, 26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri,
  02 Sat, 03 Sun, 09 Sat, 10 Sun, 15 Fri; 2027-02-04 Thu, 02-07 Sun
  — all as printed.
- **Reader surfaces**: no internal semantics (0 hits for 译注 /
  VOL.9 / 2026-w52 / ko-zh-cn / TODO / FIXME / SOP / proofread /
  occlusion / core-ko); pairing badge visible in every foot line
  (КОРЕЙСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.10 · Корейский текст · Пояснения на
  русском · Страница N из 8).
- **8 cards viewed**: no overflow, overlap, truncation, wrong
  image/caption, or footer intrusion on any page; 6 printed images
  match their captions/credits.

## Conclusion

FINAL. The six round-2 items are fixed exactly as specified and fit
their layout; the full round found no further problem in the Russian
layer, the frozen Korean core, the 150 answers, or any mechanical
gate.
