# WEEKLY-KIT — 2026-w52-ru-ko

Edition: Russian target × Korean reader, VOL.9, week 21–27 December 2026
(Monday 21 – Sunday 27 December; weekdays verified with `date -d`,
Europe/Moscow). Slug `2026-w52-ru-ko`. Takeover build: the first builder
was killed by a restart drain after translation + gates; progress was
audited, found credible, and finished (fixes below, rebuild, re-gate,
render). Independent round 1 then returned NOT FINAL (6 edition
findings + 2 KIT inaccuracies); all fixed, rebuilt and re-gated
(fix round below). Not published: no insert/commit/push,
`index.json` untouched. Not FINAL: awaiting a fresh independent round.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
  (FINAL, proofread-round4-independent whole round zero issues).
  Core four SHA re-verified, match core KIT:
  text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  (74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  (596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  (569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
  (700 B).
- SOP `/home/hatch/workspace/weekly-direct/SOP.md`, trend
  `hidden_files/w52/trend-ru.md`, core KIT read in full.
- Reference: W52 `2026-w52-ru-en` KIT (same family; NOTE_RIGHT, bilingual
  band/box titles, gloss prefix form) and W52 `2026-w52-fr-ko` KIT
  (Korean layer, font_dedup, web q85 precedent).
- Scratch: `hidden_files/w52/scratch-fanout-ru-ko/` (gen_map.py,
  map.json 347 entries / 533 replacements, apply_map.py two-phase
  count-verified, build/gate/freeze/render logs, raw PDFs, pdftotext
  outputs, diffimg.py/log).
- Russian core layer byte-identical: source diff vs core confined to
  explanation-layer lines (content12 84/85, content34 88/88,
  content56 99/99, content7 53/55, content8 63/63, bslib4 3/4,
  svglib 3/3 CJK SC→KR, render 2/2). TO-FILL ×19 verbatim, none filled.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w52/2026-w52-ru-ko
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py
    $PY check_core.py .
    $PY ru_textmd.py . 2026-w52-ru-ko.text.md "Lucerna 러시아어 주간지 VOL.9 · 새해 카운트다운 · 러시아어 텍스트 · 한국어 해설" "작문"
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py extract --p8 svg/p8-test.svg --total 150
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>

Render under the shared render lock (`tools/render.lock.d` atomic mkdir
+ owner.txt, only own lock released; memory gate available ≥ 500 MB
waited inside the lock). Fix-round render claimed after a 3,415 s lock
queue at MemAvailable 1,373,848 kB (846,132 kB before webpdf):
render.py (8 cards + print raw 6,157,459 B) → tools/webpdf.py
(web raw 1,708,935 B) → tools/flate_to_jpeg.py q80 print
(3,787,567 B) → tools/font_dedup.py print (890,764 B) → flate web
q80 measured (927,542 B, diff max 0.000533 > 0.0005) then q85 final
940,099 B (see Measurements).

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: 문장 완성하기 54, 하나 고르기 55, 짝짓기 20, 문장 만들기 12,
  다시 쓰기 4, 바꿔 말하기 4, 작문 1. Model text (P8 H): 84 words.
- run.py rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends:
  P1-headline col 2/2 y=1790/1838; P1-quiz col 3/3 y=2491/2560;
  P2-ex y=2336/2580; P3-ex y=1910; P4-ex y=1693; P5-ex y=1949;
  P6-ex y=2481; P7 col3 ends 1853.6; P8-ex y=821/1252;
  P8-keys col 3/3 y=2203.1/2560; P8 Morozko caption ends 2524.5
  (footer rule 2596).

## Files — sizes and SHA-256

- Text `2026-w52-ru-ko.text.md`: 72,353 B
  `6488b26d42aeacf0944e6e2d40ef8128772f8b6a33a8513a34f2d34eec81b47b`
  (150 exercises, 306 blocks; first line masthead + VOL.9 + theme +
  Russian text / Korean explanations)
- Print PDF `Lucerna-VOL9-ru-ko.pdf`: 890,764 B, 8 pages (< 1 MB)
  `80ba9df5f9fce6fc08c4b771bc857cdfca420f13c88db39326954cf26330aac1`
- Web PDF `Lucerna-VOL9-ru-ko.web.pdf`: 940,099 B, 8 pages
  `bcb1fe5c724f24834f7c95307a43989a2f37ba669727fa7af67ffbfdd72e71be`
  (raw webpdf 1,708,935 B → flate q85, 4 images swapped; q80 first
  measured 927,542 B but render diff max 0.000533 > 0.0005, redone q85)
- ABSTRACT.txt: 586 B, Korean, one line, no ASCII double quotes
  `528bdb982b37d844efb8da7c176d832ea7263fd149f0546c580fef14d21bfea4`
- Cards (1950×2700 PNG): p1 1,435,348 B, p2 1,428,344 B,
  p3 1,194,995 B, p4 1,022,240 B, p5 1,139,007 B, p6 949,151 B,
  p7 1,384,647 B, p8 1,323,769 B. Changed cards p2/p5/p6/p8 viewed
  after the fix render (p1/p3/p4/p7 byte-size unchanged from the
  round-1 viewing): no overflow, overlap, clipped box title or
  footer collision.

## Gates (2026-12-15, final build)

- run.py: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- check_core.py: golden 8 ×2 each (8th on P7 only, as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0.
- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 123 titles, 1,036 body lines, 0 DEFECT /
  0 OBSERVE / 1 marginal (P3 `ГЛАВНОЕ — КОРОТКО 핵심만 짧게` reaches
  the box right edge, not clipped; card viewed).
- spill_sweep.py: 39 boxes, 253 candidates, **0 SPILL**, 253 OBSERVE.
- p8.py extract: noted set **150 of 150**. p8.py compare vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**.
- freeze.py baseline (edition self-reproduction): **8/8 byte-identical**.
- freeze.py diff core-vs-edition: adjudicated PASS — added CJK 3,005
  chars are the Korean explanation layer (incl. U+3000 separators);
  added Latin 75 strings are furniture/credits; removed strings are
  the Russian explanation layer and re-wrapped core lines (source diff
  proves no article, headline, stem, key or TO-FILL line changed).
- Seam scan: no Hangul directly adjacent to Cyrillic/Latin letters in
  sources (U+3000 / space / punctuation at every junction); grey
  right-edge notes anchored at NOTE_RIGHT = RIGHT − 10.
- pdftotext: print raw = print final = web raw = web final,
  byte-identical, 66,170 B each; TO-FILL ×19 in extracted text;
  footer `Lucerna 러시아어 주간지 VOL.9` ×8, page line 제 N 면 / 총 8 면 ×8.
- Render diff (72 dpi, mean abs): print raw vs final (flate q80 +
  font_dedup) max page p1 0.000192 ≤ 0.0005, mean 0.000043;
  web raw vs flate q80 max p1 0.000533 > 0.0005 → redone q85:
  max p1 0.000190 ≤ 0.0005, mean 0.000052.
- Slimming: print raw 6,157,459 → flate q80 3,787,567 → font_dedup
  (Sans KR Bold 8→1, Sans KR Regular 8→1, Serif KR Bold 1→1,
  Serif KR Regular 8→1; pages remapped 8/8) → 890,764 B;
  pdftotext byte-identical before/after dedup.
- pdffonts (print): NotoSansCJKkr / NotoSerifCJKkr Regular+Bold (KR
  layer), Noto Serif / Noto Sans (Cyrillic), Newsreader (Latin),
  UnifrakturMaguntia — dual-layer CJK KR, no SC face.
- P8 answer minimum font size: 9.75 pt. Last answer (150.) bbox
  bottom 1643.7 pt; footer rule 1947 pt; page height 2025 pt.

## Translation decisions

Korean explanation layer, native 해요체 throughout (no 합니다/입니다
mixing): gloss prefix `해설 — `; exercise types/instructions, registry
notes (definition `X = 한국어`, verb form `X → Y`, dates `12월 25일`),
bilingual band/box titles with U+3000 (band subtitles keep the Russian
with Korean appended, P8 included), captions + credits, word lists,
P7 clinic/etymology/disclosure/golden glosses (`1면`…), P8 writing
bridge/model label, answers head, `— N쪽 —` separators, footer
(`Lucerna 러시아어 주간지 VOL.9 텍스트는 러시아어 해설은 한국어`) and
page line (`제 {n} 면 / 총 {total} 면`). каникулы rendered 신년 연휴
at all 4 occurrences in the paper (P1 gloss, P2 band, P2 words note,
P7 golden gloss) plus ABSTRACT; выходной
쉬는 날, праздник 공휴일 kept distinct. No facts added beyond the core
glosses; golden-sentence glosses keep every qualifier.

Takeover fixes to the first builder's layer (rebuilt + re-gated):
그리예로비치 → 그리고로비치 (Grigorovich transliteration);
명절 상 → 새해 상; `с наступающим` gloss 명절이 다가와요 → 곧 새해예요;
P2 reader-call Korean restored the dropped qualifier
(VOL.10(7면 독자 편지)).

Kept Russian (byte-identical to core): masthead, section heads, band
subtitles (Korean appended), articles, side-box bodies, contents,
TO-FILL bodies, P7 columns, golden quotes, example letters, model
text, match sets, stems and keys (except #150 writing label).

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

- Builder self-check round 1: `proofread-round1.md` (full read of the
  Korean layer via map.json + exported text, 150 registry notes vs
  keys, weekdays verified, 8 cards viewed). Four defects found and
  fixed before final render (above). NOT independent, NOT FINAL.
- Independent round 1: `proofread-independent-round1.md` — NOT FINAL,
  6 edition findings + 2 KIT inaccuracies. Fix round (this build):
  (1) 수염소 → 숫염소 (P5 box); (2) 언어 학자 → 언어학자 (ex. 106);
  (3) 따뜻한 차 → 뜨거운 차 (ex. 147); (4) 대여하는 스케이트 →
  대여 스케이트 (ex. 128); (5) 니치한 → 작은 집단을 위한 (ex. 124);
  (6) P6 chart Korean title regained the 4인분 qualifier;
  (7a) каникулы count corrected to 4 + ABSTRACT (above);
  (7b) P8 band subtitle Russian restored with Korean appended, so
  the band description above now holds for every page. Same-class
  sweep of the whole Korean layer vs core (source diff re-read):
  링크 (rink) → 스케이트장 at all 5 occurrences (P2 reader call ×2
  source lines, P2 caption, ex. 132/148 notes) to remove the
  link/rink ambiguity; 밝은 색/노란 색 → 밝은색/노란색 (P6);
  ABSTRACT 크렘린 주 트리 → 크렘린의 대표 트리. No other Korean
  spacing/typo, dropped-qualifier or golden-gloss defects found.
  Rebuilt clean, all gates re-run (above), re-rendered under the
  render lock. NOT FINAL — ready for a fresh independent round.
- No insert, commit or push done by the builder; `index.json` untouched.
