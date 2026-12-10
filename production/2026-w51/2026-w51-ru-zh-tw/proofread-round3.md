**Verdict: FINAL — 0 issues.**

# Independent proofread round 3 — 2026-w51-ru-zh-tw correction (2026-12-10)

Proofreader: independent (did not build this edition or the fix). Fresh full
proofread of the corrected render: all four SHAs re-verified on disk first,
the entire 878-line `.text.md` read, all 150 answers re-verified against the
core and against fresh external sources, all 8 pages viewed from fresh
150-dpi renders of the installed slim print PDF, fonts re-verified with
`pdffonts` plus eye-checked TC glyph crops, the line-break scan re-run, and
every gate re-run from a scratch copy
(`/tmp/r3proof/ed`; edition files never modified). No render lock was touched
(no re-render was needed — the installed PDFs were verified as shipped).

## 0. Claimed SHAs — verified on disk first, all 4 match

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-ru-zh-tw.text.md` | 65,851 | `ba98b4ceec7d65ce2167bf25ab442da5acb3925de3071f4b3acdcd3447206c0b` ✓ |
| `Lucerna-VOL8-ru-zh-tw.pdf` (print, slim) | 960,818 | `87cadca84fde19191daa8549f103a11b1050a6b57485b15e0cd1c5d6080405db` ✓ |
| `Lucerna-VOL8-ru-zh-tw.web.pdf` (web, slim) | 1,091,356 | `82168fd3b471a11a8d15302d835aea5ec888bae296d4fc0bf60453e9d8da0fb2` ✓ |
| `ABSTRACT.txt` | 332 | `b1f558f414413d13d8cb1410a3101a66b4068fb9f59f04c08c394c39adf5e1c3` ✓ |

Both PDFs 8 pages, 1462.5 x 2025 pt. `text.md` / `ABSTRACT.txt` SHAs are
unchanged from the pre-fix render (confirmed: `svglib.py` is the only source
file whose content differs from the pre-fix build; the fix is font +
line-break only).

## 1. The fix — verified, no regressions

- **Font fix**: `svglib.py` uses `_tc_index` (TTC index 3, verified at
  import by the fix agent and confirmed by the fonts actually embedded —
  see §2). Rebuilt SVGs: **551 `CJK TC` refs, 0 `CJK SC` refs** (recounted
  independently with `grep -o`, per-page 27/48/43/42/44/48/59/240 — exactly
  the fix log's 551).
- **Line-break fix**: the 3 pre-fix `：` line-start violations are gone.
  Geometry confirmed in the shipped SVGs — headword and colon-gloss now
  share one baseline: p2 y=518.625 `заранее` + `：出行之前。`, p3
  y=1095.55 `телеверсия` + `：電視電影。`, p5 y=1344.98 `пустыня` +
  `：沒有水、只有沙的地方。`. Line counts unchanged; the fixed glosses were
  also read on the fresh p2/p3/p5 renders (§8).
- **Text unchanged**: whitespace-stripped `pdftotext` output is
  byte-identical pre-fix vs post-fix (27,279 chars both); the only
  differences are newline/space placement from the pull-down (plain
  59,260 B → 59,257 B, `-layout` 106,867 B → 106,862 B).
- **Web PDF slimmed for the first time**: pre-fix web was FAT
  (3,118,481 B); installed web is now 1,091,356 B, all 4 images `jpeg`,
  0 Flate — and its text layer is byte-identical to print in both
  `pdftotext` modes (§7).

## 2. Fonts — independently re-verified, TC only

- `pdffonts` print: 53 faces; CJK 3 faces, all TC
  (`NotoSansCJKtc-Regular`, `NotoSansCJKtc-Bold`,
  `NotoSerifCJKtc-Regular`), **0 SC**. (The single `grep -i SC` hit on the
  web listing is the subset prefix `NECSCJ+` on a
  `LucernaNotoSansCJKTC-Regular` face — a false positive, not an SC face;
  `CJKSC` count is 0.)
- `pdffonts` web: 71 faces; CJK 21 faces, all TC
  (`LucernaNotoSansCJKTC-*`, `LucernaNotoSerifCJKTC-*`), **0 SC**.
- **Glyph eye-check** (my own crops, 300-dpi renders of the installed web
  PDF, compared against SC/TC references rendered from the system TTCs):
  週 p1 (TC 吉 with 口, not SC 周), 選 p2 (TC 巽 with 共, not SC 选),
  逐 p6 (TC full 豕) — all three render in unmistakable TC form.
  Note: my quick automated pixel comparison was noise-dominated (all four
  test chars marginally "SC" at 0.002–0.017 with both diffs ~0.24–0.33 —
  the card matching neither reference well), the same method noise the
  fix log documents for its full-154 run; it is not evidence of SC
  glyphs. The verdict rests on the eye-check above plus the structural
  proof: no SC font data exists in either PDF, so no glyph can render
  in SC form.
- `.text.md`: 0 Simplified-only characters in the checked set, 0 `ー`/`ヶ`.

## 3. Line-break / kinsoku — re-run, 0 violations

- `linebreak.py` on the shipped `svg/`: **346 segments, 0 violations** —
  output byte-identical to the fix log's saved `linebreak-post.txt`.
- ASCII `:` line-starts: a true-line-start analysis (a node counts only
  if no text shares its baseline to its left) finds **0 true `:` line-starts
  in the edition and 0 in the core** — the three frozen colons the brief
  mentions are mid-line label separators in both, not line-starts, and
  nothing new was introduced.

## 4. TO-FILL — all 10 still correctly pending (nothing invented)

10 markers in `.text.md` and in both PDF text layers, all carried over
verbatim from the core: GP Final results (after 13 Dec), Moscow weather
14–20 Dec, Navka-show reviews/box office (after 17 Dec), cup scores
11–13 Dec + tournament results, KHL derby score (15 Dec), Yolki 13 box
office (after 17 Dec). Today is 10 Dec: the GP Final (10–13 Dec, Chongqing)
is still in progress, the cup matches of 11–13 Dec and the 15 Dec derby
have not been played, and the 17 Dec items have not happened. None of the
10 is fillable yet; all are correctly left as TO-FILL. No result, score or
box-office figure has been invented anywhere in the edition.

## 5. Facts — re-checked against fresh sources (2026-12-10)

- **Kornev**: Beijing 1–6 Dec, Russia 16 medals (3-9-4), 4th place;
  Kornev 3 golds, 7 medals total, 22, St Petersburg; 50 m fly 21.31 CR
  (2 Dec), 100 m free 44.66 CR+ER (3 Dec), 100 m IM 49.96 CR beating
  9× Olympic champion Dressel (4 Dec); anthem first since 2019; Ministry
  of Sport Athlete of the Year. All confirmed (TASS/RIA via BRICS24).
- **Ovechkin**: goal 5 Dec in Calgary, Washington 10–3, 1,600th NHL game,
  21-game drought ended, 2nd goal of the season, 41, final (22nd) season —
  all confirmed (NHL.com, AP/TSN/Sportsnet). The Edmonton game "4 декабря"
  follows the paper's Moscow-date convention (3 Dec ET), as round 2 noted.
- **Palladium**: sentence «О работе сообщили 2 декабря: она вышла в
  журнале Nature Communications 11 сентября.» re-verified fresh:
  Nature Communications article page for DOI 10.1038/s41467-026-77431-1
  states "Published: 11 September 2026"; phys.org piece dated 2 Dec 2026;
  Skoltech + Zelinsky Institute; detection down to 10⁻⁸ mol/L
  (= 10 nmol/L); ~8× faster. Correct.
- **Dune**: CIS cinemas 17 Dec, US/world 18 Dec — confirmed; the paper's
  "17 декабря … в кино" + "В мире «Дюна» выходит 18 декабря" is right.
- **Trusova**: only Russian skater (only Russian woman) qualified for the
  Grand Prix Final, Chongqing 10–13 Dec — confirmed (TASS, 28 Nov);
  ex. 125/138 correct.
- **Box office**: Cheburashka 2 = 6.24 bn ₽ (Russia+CIS), year's top
  grosser; Prostokvashino = 2.46 bn ₽ — confirmed.
  (One source lists Cheburashka 2 at 6.28 bn ₽ on a later tally; the
  paper's 6.24 bn ₽ is the Russia+CIS figure as cited in round 2 and is
  not wrong.)
- **December Evenings**: 45th festival, 1–24 Dec 2026, Pushkin Museum,
  Bashmet, Pompadour/rococo theme, French 18th-century music — confirmed.
- **Weekdays** re-checked with `date -d` (Asia/Taipei): 14 Dec Mon,
  15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun,
  30 Dec Wed, 31 Dec Thu, 10 Jan 2027 Sun, 11 Jan 2027 Mon, 10 Dec Thu,
  11 Dec Fri, 12 Dec Sat, 13 Dec Sun, 2 Dec Wed, 5 Dec Sat, 1 Dec Tue,
  6 Dec Sun, 19 Nov Thu. Every weekday claim in the text is consistent,
  including the cup/KHL table and the Masha story + model essay.
- No international politics; no internal labels/codes/week numbers on
  reader-facing pages (forbidden strings 0 in the PDF text layer;
  `VOL.8`/`VOL.9` are the publication's own volume labels).
- **ABSTRACT.txt**: 332 B, Traditional Chinese only, practice framing,
  dates (14–20 Dec) and facts all check out.

## 6. All 150 answers — verified

- Inline keys vs Answers appendix, scripted over the whole file:
  130 single-item keys match exactly; the 20 matching-exercise keys
  (25–28, 39–42, 57–60, 75–78, 141–144) match exactly.
- Ex. 137/138/139: appendix lines split on ` — `, but the full keys
  («Корнев — чемпион в трёх дисциплинах.»,
  «В финале Гран-при только одна россиянка — Трусова.»,
  «20 декабря — не рабочий день.») are verbatim in the appendix — the
  known parser artifact, not a mismatch.
- Ex. 150: open essay, legitimately labelled
  (`（開放式習題，範文見下）` inline vs `✓ 範文見本版 H 節（86 詞）` in
  the appendix); model essay recounted by hand: **86 words**.
- Printed keys: all 149 keyed answers (excl. 150) are present in the
  whitespace-normalised print text layer; key-in-article first word:
  150/150 present in the article body.
- Spot-checks against the articles: ex. 74 (Арракис — пустыня),
  ex. 73 (рецепт), ex. 95 (рабочие), ex. 96 (тысяче), ex. 128
  (коньки — the only rentable item), ex. 146 (`到 1 月 10 日`, no
  `之前` attached), ex. 120 (1 月 10 日) — all correct and consistent.
- The 8 golden phrases occur 2× each (article + P7 list) once SVG
  line-wrap space-dropping is accounted for (the article instance is
  split across two text lines with the wrap space dropped in the node
  stream; the rendered cards show the space).

## 7. Full SOP §8 sweep — all re-run fresh, all green

- `run.py` (scratch copy): **TOTAL 150** (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38; types 補全句子 54 / 選擇題 55 / 連線配對 20 /
  組句 12 / 改寫句子 4 / 換一種說法 4 / 作文 1; model essay 86 words),
  **0 FLOW OVERFLOW / HEAD TOO WIDE**. Rebuilt SVGs byte-identical to
  shipped (8/8 `cmp` clean).
- `check_core.py`: golden BAD 0, gloss fails 0, same-baseline
  collisions 0, P8 SVG text chars 8221.
- `freeze.py diff` core vs edition: distinct added 419 / removed 575
  (exactly round 2's numbers); 0 Simplified-only characters in added
  values; removed Russian strings are the mapped core instruction words
  (Пояснение, Прочитайте, Вставьте, Соедините…) replaced by TC
  instructions, as expected.
- `p8.py compare` vs core: **CLEAN**, missing=[] extra_count=0
  uncertain=[] keydiff=[].
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent), **0 flags**.
- `boxtitle_check.py`: 2 DEFECT, 0 OBSERVE — P1 `2026 ` +16.7 px and
  P5 `КТО` +40.3 px. Both re-verified as inherited core geometry: a
  core-only run reports the identical two defects (+16.7 / +40.3).
  Not defects; do not fix.
- `spill_sweep.py`: **0 SPILL** (35 boxes, 204 candidates, 204 OBSERVE).
- `pdftotext` print vs web (each page separately): plain 59,257 B and
  `-layout` 106,862 B, **byte-identical**; TO-FILL 10.
- P8 last key baseline measured on the rendered print PDF: `82. «` at
  **1918.09 pt = 2557.45 px** — exactly round 2's value, inside the
  2560 guide. P8 min font 9.75 pt (spans=1234).
- `pdfimages -list` on both installed PDFs: all 4 images `jpeg`,
  0 Flate.

## 8. Print-dedup render diff — re-run and eye-checked myself

Re-ran the fix agent's `renderdiff-noscipy.py` (FAT post-render vs
installed slim, 100 dpi, photo rects masked) and reproduced its numbers
exactly: p1 0.000304, **p2 0.000539**, p3 0.000399, p4 0.000385,
p5 0.000368, p6 0.000471, **p7 0.000919**, p8 0.000334. Non-photo exceeds
the 0.0005 gate on p2 and p7, as reported. Adjudication, verified
independently: dark-ink pixel ratios 0.9998–1.0001 (ink counts
essentially identical — no glyph gained or lost), and 100% of
strong-diff pixels (>0.1) lie within 1 px of existing ink on every page
(near-ink 1.000 on all 8 pages). I viewed fresh 150-dpi renders of the
installed slim PDF against the FAT renders for both pages: text, layout
and glyphs are identical; no missing/tofu/shifted glyphs; TC forms
(填空, 掃, 樣, 尋寶遊戲, 倒數日子, 常見錯誤) render correctly; only the
photos are slightly softer from the intended A4/150 PPI downscale.
**Antialiasing-only — accepted.** Web FAT-vs-slim diff: non-photo
**0.000000 on all 8 pages**, ink ratios 1.0000 — PASS.

## 9. Cards — all 8 viewed in full from fresh renders, 0 issues

Fresh 150-dpi renders of the installed slim print PDF (the shipped
`cards/` PNGs predate the fix, so the installed PDF was rendered
instead): P1 masthead/kicker/banner/numbers box/quiz/Red Square
image/weather TO-FILL; P2 word cards + 譯注 boxes (fixed gloss on one
line) + ex. 11–28; P3 boxes + ex. 29–46 (fixed gloss on one line);
P4 cup/KHL tables + ex. 47–64; P5 boxes + ex. 65–82 (inherited +40.3 px
title, §7); P6 palladium paragraph with the corrected wording, day
cells 14–20 (19–20 yellow), practice-data chart with disclosure,
ex. 83–100; P7 error clinic, reader-letter disclosure, phrases of the
week, Pushkin image (band-cropped top of head — inherited from the
core), ex. 101–112; P8 test A–H, all 150 keys, Morozko illustration +
caption, model essay. No occlusion, no overflow, no tofu, no wrong
glyphs anywhere.

## Observations (not issues)

1. P5 title +40.3 px / P1 `2026 ` +16.7 px inherited core geometry (§7) —
   observed, do-not-fix.
2. "Стр. 8 Тест и все ответы все" (P1 contents list) carries a duplicated
   trailing "все" — byte-identical to the FINAL core, inherited core text,
   not an edition defect.
3. Pushkin portrait on P7 is band-cropped at the top of the head —
   inherited from the core (noted in round 2).
4. Print dedup render diff exceeds 0.0005 on p2/p7 — adjudicated
   antialiasing-only with numbers + eye checks (§8).
5. My quick automated SC-vs-TC pixel comparison was noise-dominated
   (§2) — the eye-check + no-SC-font structural proof is the verdict
   here, not the automated comparison.

**Verdict: FINAL — 0 issues.**
