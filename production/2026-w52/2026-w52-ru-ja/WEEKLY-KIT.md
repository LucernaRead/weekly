# WEEKLY-KIT — 2026-w52-ru-ja

Edition: Russian target × Japanese reader, VOL.9, week 21–27 December 2026
(Monday 21 – Sunday 27 December; weekdays verified with `date -d`,
Europe/Moscow). Slug `2026-w52-ru-ja`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-ru/`
  (FINAL, proofread-round4-independent). Core four SHA re-verified:
  text `f8295e3261b1a7f9b5f3df1f1a9f317e4e00e6bd14e494b7bdcfdde1cc9e09f5`
  (74,591 B); print `4c965ecf258129daf4c1e80f4e26e9a53850d41f7a68c14021f1739b4a187ae2`
  (596,250 B); web `15ea7954970013a9504dcbd29ef151a4161aaeee9d3731d6084c3e4f2c666fba`
  (569,015 B); ABSTRACT `72a2bceb9ea8fed7e6fcf9909c3b4181a0bed7a4486941742bee148903c000dc`
  (700 B).
- SOP `/home/hatch/workspace/weekly-direct/SOP.md`, repo AGENTS.md and
  fan-out brief read in full. Scratch:
  `hidden_files/w52/scratch-fanout-ru-ja/` (map.json, apply_map.py,
  gates/render/verify logs, raw PDFs, diffimg/).
- Russian core layer frozen; Japanese explanation layer native rewrite.
  Source-diff adjudication: 385 changed content lines, unexplained=0.
  TO-FILL markers: 19, preserved verbatim. Not published: no
  insert/commit/push, index.json untouched.

## Build / reproduce

Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

    cd production/2026-w52/2026-w52-ru-ja
    $PY run.py                      # 8 SVGs, TOTAL 150, 0 warnings
    $PY dump_reg.py
    $PY check_core.py .
    $PY ../../../tools/occlusion_audit.py svg
    $PY ../../../tools/boxtitle_check.py .
    $PY ../../../tools/spill_sweep.py .
    $PY ../../../tools/p8.py extract --p8 svg/p8-test.svg --total 150
    $PY ../../../tools/p8.py compare --core-p8 ../core-ru/svg/p8-test.svg \
        --edition-p8 svg/p8-test.svg --total 150
    $PY ../../../tools/freeze.py baseline --build . --core-svg svg --out <scratch>
    $PY ../../../tools/freeze.py diff --core-svg ../core-ru/svg --edition-svg svg
    $PY ru_textmd.py . 2026-w52-ru-ja.text.md "Lucerna ロシア語週刊 VOL.9 · 新年カウントダウン：ヨールカと休暇 · 本文はロシア語、解説は日本語"

Translation via scratch `map.json` (354 entries, 565 replacements) +
`apply_map.py` (two-phase count-verified). CJK layering: svglib JP face
index (Noto Serif/Sans CJK JP, never SC default), kinsoku wrap ported;
bslib4 NOTE_RIGHT, Japanese footer/page line, gloss prefix `解説 — `.

Render under shared render lock `tools/render.lock.d` (atomic mkdir +
owner.txt, own lock only released; round2-fix render claimed 2026-12-15T18:31:48Z, MemAvailable
2,231,868 kB at claim, ≥512,000 kB before every step, released
18:33:51Z): render.py (8 cards + print raw 8,392,829 B) →
tools/webpdf.py (web raw 1,785,339 B) → tools/flate_to_jpeg.py
--quality 80 both PDFs →
tools/font_dedup.py on print.

## Counts (registry, verified)

- TOTAL exercises: **150**. By page 10/18/18/18/18/18/12/38.
  By level A2 41 / B1 84 / B2 25.
- By type: 空所補充 54, 選択 55, 組み合わせ 20, 文を作る 12,
  書き換え 4, 言い換え 4, 作文 1. Model text (P8 H): 84 words.
- run.py rc 0, zero FLOW OVERFLOW / HEAD TOO WIDE.

## Files — sizes and SHA-256

- Text `2026-w52-ru-ja.text.md`: 69,925 B
  `b8e75495fa982e777ba67e1108b943b571655c6849770d8f33e79b93de13df27`
  (150 exercises, 304 blocks; first line masthead/VOL.9/theme)
- Print PDF `Lucerna-VOL9-ru-ja.pdf`: 1,034,098 B, 8 pages
  `c47f133027ca6f5e1b6704ce6c7185d5f6f1a5d73d2a4e45a0c940254fcba4ef`
  (raw 8,392,829 B → flate q80 6,022,937 B → font_dedup 1,034,098 B)
- Web PDF `Lucerna-VOL9-ru-ja.web.pdf`: 1,003,946 B, 8 pages
  `81ce4944a1e071c92c99896a99818d501f3a0b09668523efbac9e326333ee569`
  (raw webpdf 1,785,339 B → flate q80 1,003,946 B)
- ABSTRACT.txt: 597 B, Japanese, one line, no ASCII double quotes
  `5ea9142e5c3f45357e9b86960850109607b3b30ab25c97d5466dbbb01e043378`
- SVGs: p1 `7fd0f19b…2c`, p2 `7f458322…8f3`, p3 `5c7a2c3c…e43a`,
  p4 `7b1de19f…680`, p5 `b8d89bbe…e13`, p6 `fc585250…eae`,
  p7 `6bcba25b…07041ee01`, p8 `afcf3364…8290d7`.
- Cards 1950×2700 PNG: p1 1,443,880 B, p2 1,430,619 B, p3 1,217,117 B,
  p4 1,032,231 B, p5 1,147,531 B, p6 961,748 B, p7 1,384,598 B,
  p8 1,320,726 B. All 8 viewed: no overflow/overlap/footer collision.

## Gates (2026-12-15, final build)

- run.py TOTAL 150, 0 warnings; registry by page/level/type as above.
- check_core: golden 8 ×2 each (8th P7 only), BAD 0, gloss fails 0,
  same-baseline collisions 0; orphan line-start list is naive text-node
  starts (）/」), visual-line kinsoku sweep = 0 violations.
- occlusion_audit svg: selftest OK, **0 flags**.
- boxtitle_check: 94 titles, 852 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 39 boxes, 165 candidates, **0 SPILL**, 165 OBSERVE.
- p8 extract noted **150/150**; p8 compare **CLEAN missing=[]
  extra_count=0 uncertain=[] keydiff=[]** (note-set equal to core).
- freeze baseline **8/8 byte-identical**, core SVGs unchanged.
- freeze diff adjudicated: added CJK 3,353 chars = Japanese explanation
  layer; source-diff 385 changed lines, unexplained=0.
- pdftotext: print = web = raw variants, byte-identical 64,724 B,
  TO-FILL ×19 in each.
- Render diff 72 dpi mean-abs: web raw vs flate q80 per-page max
  p1 0.000481 (**≤0.0005**), mean 0.000153; print raw vs final max
  0.000274, mean 0.000177.
- pdffonts: Newsreader / Noto Serif / Noto Sans / UnifrakturMaguntia /
  NotoSerifCJKJP / NotoSansCJKJP embedded; no SC face.
- P8 answer minimum font 9.75 pt (13 SVG units); last answer baseline
  y=2174.4 units = 1630.8 pt; footer rule 2596 units = 1947 pt.

## TO-FILL ×19 (carried over verbatim, none filled)

As core KIT list 1–19: main-tree decoration confirmation; Moscow
weather 21–27 Dec; tree-market opening day; GUM-rink holiday prices;
Nutcracker lowest regular price + auction results; Navka ice show
reviews/box office; «Ёлки 13» weeks 1–2 box office; «Зима в
Простоквашино» opening weekend; figure-skating nationals four champions
+ results table names/medallists; Grand Prix Final + Channel One Cup
results; KHL scores 22 & 24 Dec + standings; Dynamo–Spartak 15 Dec
score; Ded Moroz train exact stop times.

## Proofread record

Builder self-check `proofread-round1.md` (full read of Japanese layer,
150 notes vs keys, weekdays `date -d`, 8 cards viewed). Independent
round2 (`proofread-round2-independent.md`) found 4 issues; all fixed
2026-12-15 (Q23 note 400を超える; ABSTRACT hedge 終わる予定の; P1 caption
街の12月; bracket/punctuation seam rephrases edition-wide) with
same-class sweeps (boundary/modality/captions/seams), rebuilt and
re-gated as above. NOT FINAL — fresh full independent round required.
No insert, commit or push; index.json untouched.
