# WEEKLY-KIT — 2026-w53-ru-en

Edition: Russian target × English reader, VOL.10, week 28 December 2026 –
3 January 2027 (Monday 28 December – Sunday 3 January; weekdays verified
with `date -d`, Europe/Moscow). Slug `2026-w53-ru-en`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w53/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start, all match core KIT:
  text `9247978c0c68d25428da34af2b84ae7e1ce24beaa8c0e7c91e1b96da5296eaa8`
  (74,218 B); print `27be76c6e078778c0d7684f8e9e24b8c411d83faaf50d491a6fafb7b05c2b04c`
  (524,991 B); web `39fe1c4fb30581a121facf6b2aaf6e40aa38cb520f03ea34c65b5aa78914b79b`
  (566,176 B); ABSTRACT `49f7d5dda06a5423124f6a3bdc44353f5ba2094ce68059d7b0417e08759a92a3`
  (658 B).
- Reference: W52 ru-en fan-out (`2026-w52/2026-w52-ru-en/WEEKLY-KIT.md`) —
  gloss prefix `Note — `, footer forms, bilingual band/box titles,
  NOTE_RIGHT port copied from it.
- SOP: `/home/hatch/workspace/weekly-direct/SOP.md` read in full;
  fan-out brief and trend file `hidden_files/w53/trend-ru.md` read;
  core KIT read in full.
- Scratch: `hidden_files/w53/scratch-fanout-ru-en/` (gen_map.py, map.json,
  apply_map.py, build/gate logs, registry.txt, freeze-diff/baseline logs,
  render_chain.sh, raw PDFs, pdftotext outputs).
- Russian core layer unchanged: source diff only explanation-layer lines
  (content12 140, content34 144, content56 170, content7 90, content8 110,
  bslib4 9, svglib 2 [_D5_READER cjk→latin], render 4 diff lines;
  run.py/dump_reg.py/ru_textmd.py/check_core.py identical). Registry keys
  vs core identical except #150 writing label. TO-FILL markers: 10,
  preserved verbatim. Not published: no insert/commit/push, index.json
  untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w53/2026-w53-ru-en
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py                 # registry
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w53-ru-en.text.md "VOL.10 · Russian text · English explanations"

Translation applied via scratch `map.json` (281 entries, 470 replacements)
+ `apply_map.py` (two-phase: verify every [file, old, new, count]
sequentially on in-memory copies, abort writing nothing on any mismatch,
then write).

Render under the shared render lock (`tools/render.lock.d` atomic mkdir +
owner.txt read back before rendering, only own lock released; final claim
2026-12-21T15:11:23Z, MemAvailable 1,847 MB at claim):
render.py (8 cards + raw print PDF 3,235,029 B) →
tools/jpeg_passthrough.py (A4 150 PPI cap, 617,103 B) →
tools/font_dedup.py (print final 570,760 B) → tools/webpdf.py
(web raw 1,377,787 B) → tools/flate_to_jpeg.py --quality 80
(web final 596,394 B). Print route follows core-ru/SOP print rule.

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Sentence completion 54, Multiple choice 55, Matching 20,
  Sentence building 12, Rewrite 4, Paraphrase 4, writing 1.
- Model text (P8 H): 89 words.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends:
  P1-headline col 2/2 y=1819/1838; P1-late y=2229/2300; P1-quiz
  y=2521/2560; P2-feature y=1468/1540; P2-ex y=2341/2580;
  P3-feature y=1464/1540; P3 col3 ends 1538.5; P3-ex y=2044;
  P4-main y=857/960; P4 tables end 1468.2; P4-ex col 2/3 y=2126;
  P5-feature y=1428/1540; P5 col3 ends 1569.0; P5-ex y=1916;
  P6-main y=1062/1180; P6 chart ends 1794; P6-ex y=2378;
  P7-a2 y=1157, b1 y=1092, b2 y=1312 (bottom 1560); P7 col3 ends 1812.9;
  P8-ex y=824/1252; P8-keys col 3/3 y=2203.1/2560; P8 Morozko caption
  ends 2544.7 (footer rule 2596).

## Files — sizes and SHA-256

- Text `2026-w53-ru-en.text.md`: 70,057 B
  `8cf0455b122cf82a430f6a3a92b30166a8a410773fba2b081bfc4811946ba35e`
  (exported from build sources via ru_textmd.py, 150 exercises, 310 blocks)
- Print PDF `Lucerna-VOL10-ru-en.pdf`: 570,760 B, 8 pages
  `0d007bcc95a6e7c04be47b765f6003f77cafe7885e0aa765ea098d0ebc01865d`
- Web PDF `Lucerna-VOL10-ru-en.web.pdf`: 596,394 B, 8 pages
  `77f81b75c41a6411ad8c75967e8bf37c419e08a3470b24fb6db75676a6a6abac`
  (raw webpdf 1,377,787 B → flate q80 596,394 B, 4 images swapped)
- ABSTRACT.txt: 513 B, English, one line, no ASCII double quotes
  `ee4d5c0374ab3175c51276f1aa1870cccb5693126e9c166c8ca957cbf6816d07`
- Cards (1950×2700 PNG): p1 1,420,177 B, p2 1,338,262 B, p3 1,233,266 B,
  p4 973,302 B, p5 1,202,993 B, p6 915,515 B, p7 1,301,650 B,
  p8 1,291,660 B. All 8 viewed: no overflow, overlap or footer collision
  (defects found in round 1 and fixed, see proofread-round1.md).

## Gates (2026-12-21, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], one same-baseline collision
  p1 y=1712 'полночь' vs '»' (as core; card viewed clean).
- occlusion_audit.py svg: selftest OK (6 planted classes fired), **0 flags**.
- boxtitle_check.py: 81 titles, 846 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 37 boxes, 187 candidates, **0 SPILL**, 187 OBSERVE.
- p8.py compare vs core: **CLEAN, missing=[] extra_count=0 uncertain=[]
  keydiff=[]** (noted set 150 of 150 both; printed keys identical to core,
  incl. #150 writing label form).
- freeze.py baseline (edition self-reproduction): **8/8 byte-identical**,
  core SVGs unchanged.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK is only
  U+3000 separators (47 chars total); added Latin 450 strings are the
  English explanation layer; removed strings are the Russian explanation
  layer and re-wrapped core lines (source diff proves no article,
  headline, stem, key, match left/right or TO-FILL line changed).
- pdftotext: print = web byte-identical (64,154 B each, cmp clean),
  unchanged by JPEG compression.
- Render diff (72 dpi grey, mean abs): web raw vs flate q80 max page
  p1 0.000363 (≤ 0.0005), mean 0.000125. Print raw vs final
  (jpeg_passthrough A4-150PPI downscale + font_dedup, core route) max
  page p1 0.001359, other image pages 0.000485/0.001126/0.000818,
  text pages 0; text layer byte-identical.
- pdffonts: print 53 subsets, web 58 subsets (Newsreader / Noto Sans /
  Noto Serif / UnifrakturMaguntia / NotoSansCJKsc / NotoSerifCJKsc;
  Cyrillic in Noto Serif/Sans, Latin in Newsreader/Noto Sans, CJK SC
  only for U+3000 separators — no font-subset explosion, print ~0.57 MB).
- P8 answer minimum font size: 9.75 pt. Last printed answer baseline
  (150.) y=1640.92 pt; footer rule 1947 pt; page height 2025 pt.
- Footer `Page N of 8` ×8, `RUSSIAN WEEKLY VOL.10` ×8, TO-FILL ×10 in
  extracted print text; no `Пояснение` in reader text. P1 badge
  `TEXT IN RUSSIAN　ENGLISH EXPLANATIONS` visible on masthead strip.

## Translation decisions

Translated into English (W52 pair precedent): gloss prefix
`Пояснение｜` → `Note — `; exercise type names (Дополните→Sentence
completion, Выберите→Multiple choice, Сопоставьте→Matching,
Составьте→Sentence building, Перепишите→Rewrite,
Перефразируйте→Paraphrase, Сочинение→writing); `instr` values
(Вставьте→Fill in, Составьте→Build the sentence, Перепишите→Rewrite,
Перефразируйте→Paraphrase, Сочинение→Write, Соедините даты→Match the
dates, Соедините пары→Match the pairs, Соедините даты и города→Match
the dates and cities); registry notes (`X — definition` → `X = English`;
verb forms `X — Y` → `X → Y`; dates `31 декабря`→`31 December`; names
transliterated: Vologda, Yaroslavl, Kamchatka, Kaliningrad, Novosibirsk);
match-set notes (drop ` — `, English/date headword, keep letter);
box/band titles bilingual with U+3000 separator where width allows;
exercise-header `Answers on page 8` notes; bylines; captions + credits;
P2 word-list definitions and examples; P4 sports-word and P5
хочу/мечтаю/обещаю definitions (headwords kept Russian); P6
calendar/chart explanation lines; P7 error-clinic explanations, word
etymology line, reader-letter disclosure, golden-sentence glosses
(`Page N`); P8 writing bridge/model label, answers head + right note,
`— PAGE N —` separators; footer (`Lucerna RUSSIAN WEEKLY VOL.10
Russian text English explanations`) and page line (`Page {n} of {total}`).
NOTE_RIGHT = RIGHT − 10 ported from W52. _D5_READER set to "latin".

Kept Russian (byte-identical to core): masthead and banner, section
heads, band subtitles, article paragraphs, side-box bodies and most
side-box titles, contents list, TO-FILL box bodies, P7 language-column
paragraphs, golden quotes themselves, example letters (labelled
пример от редакции) + disclosure retained, model text, match-set
lefts and rights, exercise stems and keys (except the #150 writing
label, translated). Images as core with credits retained: P1/P2
Retired electrician CC0 (Wikimedia Commons), P7/P8 Ivan Bilibin
public domain (Wikimedia Commons).

## TO-FILL ×10 (carried over verbatim, none filled)

As core KIT list 1–10: P2 Vologda 3 Jan festival place/time; P2 official
Moscow transport schedule night 31 Dec–1 Jan; P2 «Ледовая Москва» final
ticket prices; P3 four films' box office 1–3 Jan; P3 exact TV programme
31 Dec; P4 how many people ran 1 Jan; P4 table number of participants
1 Jan; P4 table scores 30 Dec and 3 Jan; P4 scores of matches 30 Dec
and 3 Jan; P5 exact Ded Moroz train stop times this week.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this directory
  (full read of the English layer in text.md, 150 registry notes checked
  against keys, weekdays verified, 8 cards viewed). Defects found and
  fixed before final render: P1 badge overlap, two bilingual box titles
  over width, P7 disclosure line crossing the rule, and three match-set
  lefts + one key mistranslated by non-contextual note replacements
  (all restored to core Russian; gates re-run green). NOT independent,
  NOT FINAL — ready for independent proofread.
- No insert, commit or push done by the builder; `index.json` untouched.
