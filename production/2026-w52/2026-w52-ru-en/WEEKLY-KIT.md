# WEEKLY-KIT — 2026-w52-ru-en

Edition: Russian target × English reader, VOL.9, week 21–27 December 2026
(Monday 21 – Sunday 27 December; weekdays verified with `date -d`,
Europe/Moscow). Slug `2026-w52-ru-en`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified at start, all match dispatch:
  text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  (74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  (596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  (569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
  (700 B).
- Reference: W51 ru-en fan-out (`2026-w51/2026-w51-ru-en/WEEKLY-KIT.md`) —
  gloss prefix `Note — `, footer forms, bilingual band/box titles,
  NOTE_RIGHT port copied from it.
- SOP: `/home/hatch/workspace/weekly-direct/SOP.md` read in full;
  trend file `hidden_files/w52/trend-ru.md`; core KIT read in full.
- Scratch: `hidden_files/w52/scratch-fanout-ru-en/` (gen_map.py, map.json,
  apply_map.py, build logs, registry.txt, freeze-diff.json/log,
  freeze-baseline.log, p8-extract/compare.json, occlusion/boxtitle/spill/
  check_core logs, render_all.sh, raw PDFs, pdftotext outputs, diffimg/).
- Russian core layer byte-identical (source diff symmetric per file, only
  explanation-layer lines changed: content12 70/70, content34 72/72,
  content56 86/86, content7 46/46, content8 55/55, bslib4 3/7,
  render 2/2; svglib.py and run.py identical). TO-FILL markers: 19,
  preserved verbatim. Not published: no insert/commit/push, index.json
  untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w52/2026-w52-ru-en
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py                 # registry
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py extract --p8 svg/p8-test.svg --total 150
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-en.text.md "VOL.9 · Russian text · English explanations"

Translation applied via scratch `map.json` (286 entries, 471 replacements)
+ `apply_map.py` (two-phase: verify every [file, old, new, count] on
in-memory copies, abort writing nothing on any mismatch, then write).

Render under the shared render lock (`tools/render.lock.d` atomic mkdir +
owner.txt; waited 1,480 s in 5 s tight poll; MemAvailable 2,886,120 kB at
claim, 3,032,288 kB before webpdf; only own lock released):
render.py (8 cards + print PDF 3,239,355 B) → tools/webpdf.py (web raw
1,382,058 B) → tools/flate_to_jpeg.py --quality 80 on both PDFs.
Print final is the flate-q80 version (869,462 B, < 1 MB; render diff vs
raw max page 0.000090). A jpeg_passthrough print variant (621,429 B,
A4-150PPI downscale, render diff max 0.003360) was measured and not used;
it is kept in scratch.

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: Sentence completion 54, Multiple choice 55, Matching 20,
  Sentence building 12, Rewrite 4, Paraphrase 4, writing 1.
- Model text (P8 H): 84 words.
- run.py: rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends:
  P1-headline col 2/2 y=1793/1838; P1-snow y=2264/2300; P1-quiz col 3/3
  y=2491/2560; P2-feature y=1425/1540; P2-ex col 3/3 y=2341/2580;
  P3-feature y=1282/1540; P3-ex col 3/3 y=1910; P4-main y=816/960;
  P4 tables end 1497.3; P4-ex col 3/3 y=1693; P5-feature y=1282/1540;
  P5-ex col 3/3 y=1949; P6-main y=896/1180; P6 chart ends 1794;
  P6-ex col 3/3 y=2488; P7-a2 y=1160, b1 y=1246, b2 y=1344 (bottom 1560);
  P7 col3 ends 1757.1; P8-ex col 3/3 y=824/1252; P8-keys col 3/3
  y=2246.0/2560; P8 Morozko caption ends 2587.6 (footer rule 2596).

## Files — sizes and SHA-256

- Text `2026-w52-ru-en.text.md`: 69,640 B
  `1895cd6554e05e791652bfa16e1e6af8d6d598bb044156d6b7035100b50ded0f`
  (exported from build sources via ru_textmd.py, 150 exercises, 304 blocks)
- Print PDF `Lucerna-VOL9-ru-en.pdf`: 869,462 B, 8 pages
  `af2190a3b4932abb7e21e1d8d8da69ddd3b8b76e15b2b31cd31683a1a8e6a297`
- Web PDF `Lucerna-VOL9-ru-en.web.pdf`: 600,665 B, 8 pages
  `e0929e6ec102f0c9589e6d768eba89f7cdfd0ec041d0fa020fcedb3180b5c9c7`
  (raw webpdf 1,382,058 B → flate q80 600,665 B, 4 images swapped)
- ABSTRACT.txt: 485 B, English, one line, no ASCII double quotes
  `9266c585f3c460f45e8e4272fa350c189559e3d0e76d88e95aa59fac38129c2b`
- SVGs: p1 `63861690…f850`, p2 `ca88c2e9…82d1`, p3 `2c316b1b…f18`,
  p4 `56702c6a…f30e30f7`, p5 `215cb993…3373d0d`, p6 `1265e430…13d0e30f7`,
  p7 `688c11a2…883dfef9`, p8 `05d89f4a…b362a68` (full hashes in
  scratch freeze-baseline.log).
- Cards (1950×2700 PNG): p1 1,434,686 B, p2 1,377,759 B, p3 1,180,726 B,
  p4 1,008,626 B, p5 1,135,261 B, p6 934,201 B, p7 1,317,784 B,
  p8 1,308,273 B. All 8 viewed: no overflow, overlap or footer collision.

## Gates (2026-12-14, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0.
- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 80 titles, 804 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. (First build had 1 DEFECT: bilingual `СЛОВА СПОРТА
  SPORTS WORDS` over +16.9 px; that title reverted to Russian-only,
  sources restored from core and map re-applied, gate re-run green.)
- spill_sweep.py: 39 boxes, 174 candidates, **0 SPILL**, 174 OBSERVE.
- p8.py extract: noted set **150 of 150**. p8.py compare vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**
  (printed keys identical to core, incl. #150 writing label form).
- freeze.py baseline (edition self-reproduction): **8/8 byte-identical**.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK is only
  U+3000 separators (50 chars total); added Latin 455 strings are the
  English explanation layer; removed strings are the Russian explanation
  layer and re-wrapped core lines (source diff proves no article,
  headline, stem, key or TO-FILL line changed).
- dump_cjk.py: 75 hit lines, CJK only U+3000. Cyrillic↔Latin direct
  junctions in SVG text: 0.
- pdftotext: print raw = print q80 = web raw = web q80, byte-identical
  plain (63,641 B each) and `-layout` print = web.
- Render diff (72 dpi, mean abs): web raw vs flate q80 max page
  p1 0.000481 (≤ 0.0005), mean 0.000153; print raw vs flate q80 max
  p1 0.000090, mean 0.000018.
- pdffonts (web): Newsreader / Noto Sans / Noto Serif /
  UnifrakturMaguntia / NotoSansCJKSC / NotoSerifCJKSC subsets embedded
  (Cyrillic in Noto Serif/Sans, Latin in Newsreader/Noto Sans, CJK SC
  only for U+3000 separators — no reader-CJK layer in this edition).
- P8 answer minimum font size: 9.75 pt (13.0 SVG units). Last printed
  answer baseline (150.) y=2230.8 SVG units = 1673.1 pt; footer rule
  2596 SVG units = 1947 pt; page height 2025 pt.
- Footer `Page N of 8` ×1 each, `RUSSIAN WEEKLY VOL.9` ×8, TO-FILL ×19
  in extracted print text; no `2026-w52` / `W52` / `TODO` / `Пояснение`
  in reader text.

## Translation decisions

Translated into English (W51 pair precedent): gloss prefix
`Пояснение｜` → `Note — `; exercise type names (Дополните→Sentence
completion, Выберите→Multiple choice, Сопоставьте→Matching,
Составьте→Sentence building, Перепишите→Rewrite,
Перефразируйте→Paraphrase, Сочинение→writing); `instr` values
(Вставьте→Fill in, Составьте→Build the sentence, Перепишите→Rewrite,
Перефразируйте→Paraphrase, Сочинение→Write, Соедините даты→Match the
dates, Соедините пары→Match the pairs, Соедините даты и города→Match
the dates and cities); registry notes (`X — definition` → `X = English`;
verb forms `X — Y` → `X → Y`; dates `25 декабря`→`25 December`; names
transliterated: Vologda, Grigorovich, Lokomotiv v CSKA); match-set notes
(drop ` — `, English/date headword, keep letter); box/band titles
bilingual with U+3000 separator; exercise-header `Answers on page 8`
notes; bylines; captions + credits; P2 word-list definitions and
examples; P4 sports-word and P5 goat/sheep definitions (headwords kept
Russian); P6 calendar/chart explanation lines; P7 error-clinic
explanations, word etymology line, reader-letter disclosure, golden
sentence glosses (`Page N`); P8 writing bridge/model label, answers
head + right note, `— PAGE N —` separators; footer (`Lucerna RUSSIAN
WEEKLY VOL.9 Russian text English explanations`) and page line
(`Page {n} of {total}`). NOTE_RIGHT = RIGHT − 10 ported from W51.

Kept Russian (byte-identical to core): masthead and banner, section
heads, band subtitles, article paragraphs, side-box bodies and most
side-box titles, contents list, TO-FILL box bodies, P7 language-column
paragraphs, golden quotes themselves, example letters, model text,
match-set lefts and rights, exercise stems and keys (except the #150
writing label, translated). No badge line (top strip carries
`TEXT IN RUSSIAN EXPLANATIONS IN ENGLISH`).

## TO-FILL ×19 (carried over verbatim, none filled)

As core KIT list 1–19: main-tree decoration confirmation; Moscow
weather 21–27 Dec; tree-market opening day; GUM-rink holiday prices;
Nutcracker lowest regular price + auction results; Navka ice show
reviews/box office; «Ёлки 13» weeks 1–2 box office; «Зима в
Простоквашино» opening weekend; figure-skating nationals four champions
(article) + results table champion names ×4 + all medallists; Grand
Prix Final + Channel One Cup results; KHL scores 22 & 24 Dec (table and
article) + standings; Dynamo–Spartak 15 Dec score; Ded Moroz train
exact stop times.

## Proofread record

- Builder self-check round 1: `proofread-round1.md` in this directory
  (full read of the English layer, 150 registry notes checked against
  keys, weekdays verified, 8 cards viewed). One defect found and fixed
  before final render: boxtitle overflow above. NOT independent,
  NOT FINAL — ready for independent proofread.
- No insert, commit or push done by the builder; `index.json` untouched.
