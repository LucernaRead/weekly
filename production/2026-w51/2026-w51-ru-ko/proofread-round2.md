# Independent proofread round 2 — 2026-w51-ru-ko

Edition: Russian target × Korean reader, VOL.8, week 14–20 December 2026.
Proofreader: independent (fresh agent; did not build or fix this edition).
Basis: SOP §8, full round from scratch on the RENDERED product (cards,
print + web PDFs, text export). The builder's self-proofread, the
round-1 reports and the Fix-4 self-check were NOT trusted: every gate
was re-run by me, every number re-measured, all 8 cards viewed, the
full text export (882 lines) read line by line. Core reference:
`core-ru/` live (post-Fix-4 core, print PDF SHA `357c922b…` — verified
on disk, §1). W50 pair reference: `2026-w50-ru-ko/`.
Scratch: `hidden_files/w51/scratch-proof-ru-ko-round2/` (build copy,
run/gates/freeze/p8/occlusion/boxtitle/spill/placement/junction/cjk/
measure logs). `run.py` was run only in the scratch copy; no edition
source file was modified; no render was needed (reproduction 8/8
byte-identical), so the render lock was never touched. All Python via
`tools/venv/bin/python`. No commits, no pushes.

## 0. Fix-4 verification (the reason round 1's FINAL was invalidated)

The round-1 independent FINAL predated the P6 palladium fix. The fix
is verified correct and complete:

- `content56.py:130` carries the NEW sentence verbatim, 1×:
  «О работе сообщили 2 декабря: она вышла в журнале Nature
  Communications 11 сентября.» Old wording 0× in the source.
- `2026-w51-ru-ko.text.md:471` — new sentence 1×, old wording 0×.
- Print + web PDF text layers (plain `pdftotext`, 60,794 B each,
  byte-identical): fragments `О работе сообщили` 1× and
  `Communications 11 сентября` 1× in BOTH layers; old fragment
  `Работа вышла 2 декабря` 0× in both.
- Live core source `core-ru/content56.py:130` carries the same new
  sentence (1×, old wording 0×); core text.md:469 likewise. The
  edition now matches the live core on this sentence (freeze diff
  §2: the palladium delta is gone).
- Scope: only the p6 SVG changed (`cab74b34…` → `5708772e…`, other
  7 SVGs byte-identical to pre-fix); only `p6-razbor.png` changed
  (808,345 → 812,760 B, other 7 cards same byte sizes as pre-fix).

## 1. Products measured (independently, not trusted from the handoff)

| Product | Size | SHA-256 (measured) | KIT claim | Match |
|---|---|---|---|---|
| `Lucerna-VOL8-ru-ko.pdf` (print, slim) | 749,365 B | `7b271ab691f4c02708105c87b597455cf5a66a37a7d492edfde1288d5c38b65d` | same | YES |
| `Lucerna-VOL8-ru-ko-web.pdf` (web) | 3,054,923 B | `6e72586d8a43806c6eb1d1f85f2081056038a8f9faec83a2919be59cae362d2a` | same | YES |
| `2026-w51-ru-ko.text.md` | 67,718 B | `1081a1759e74a8452ec4910e81963b3a51a37f07279a7dd0454e6e34406f3daf` | same | YES |
| `ABSTRACT.txt` | 320 B | `f35aba9fad6e370e5ba514aa6ee2b397afd9ba03985a488aa2ee53c2bc017842` | same | YES |

- ABSTRACT.txt: Korean, one line, practice-framed («150개 연습
  문제(A2–B2)», «러시아어로 읽으며 배우는»), no ASCII double quotes.
- Core SHAs in KIT §Source also verified on disk: core print PDF
  17,000,688 B `357c922b…`, core web PDF 2,454,831 B `832283a1…`,
  core text 70,266 B `9702c3d5…` — all match.
- Print PDF 749,365 B (< 1 MB, slim); web PDF 3,054,923 B (< 7 MB);
  both 8 pages; web PDF text layer real (60,794 B, byte-identical
  to print).
- Card sizes (shipped `cards/`): p1 1,455,525 / p2 1,283,124 /
  p3 954,033 / p4 902,588 / p5 884,054 / p6 812,760 / p7 1,276,315 /
  p8 1,381,568 B. Only p6 differs from the round-1 record (the fix).

## 2. Mechanical gates (all re-run by me)

- `run.py` (scratch copy): rc=0, **TOTAL 150**, 0 FLOW OVERFLOW,
  0 HEAD TOO WIDE. By level A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38; by type 문장 완성하기 54 / 하나 고르기 55 /
  짝짓기 20 / 문장 만들기 12 / 다시 쓰기 4 / 바꿔 말하기 4 / 작문 1;
  model essay 86 words. Flow ends match the KIT (P5-ex cursor 2589,
  P8-keys cursor 2175 — see §6 for why the cursors are not the measure).
- SVG hashes (reproduction in scratch copy): **8/8 byte-identical**
  to the shipped edition SVGs and to KIT §5 (p1 `11a966a2…`,
  p2 `56d444d7…`, p3 `7315be34…`, p4 `2476adaf…`, p5 `e400cb54…`,
  p6 `5708772e…`, p7 `a52e54ef…`, p8 `2643063f…`). ✓
- `freeze.py baseline` (edition sources): **8/8 byte-identical**.
  `freeze.py baseline` (live core sources, regenerated from current
  core): **8/8 byte-identical**. (Note: `freeze.py` writes the
  regenerated SVGs into `<out>/build-copy/svg/`, not `<out>/svg/`
  — my first diff run pointed at the empty `<out>/svg/` and produced
  a meaningless PASS; I caught it, re-ran against
  `freeze-core/build-copy/svg/`, and report only the corrected run
  below.)
- `freeze.py diff` vs the **live core** SVGs (regenerated from the
  current core sources), adjudicated with `adjudicate_w51.py`:
  **bad_removed=0, bad_added=0, a4_only=0 — PASS**. Totals: added
  CJK 2883 chars, added Latin 60 strings (wrap-split P8 key
  fragments etc.). The palladium delta is gone. ✓
- `gates.py` (edition checks): **18/18 PASS**, rc=0 — footer + page
  line 8/8, no VOL.7/6/5/4 residue, TO-FILL == 10, P1 top-strip gap
  354.9px, same-baseline collisions 0, page-frame crossings 0
  (min margins L/R/T/B = 47.0/7.7/35.0/34.0), P6 chart-label coverage
  0.0% for 34/27/21/18%, gloss items 21 (all headwords survive),
  P7 quotes 8/8 (2× + page tag + note), readers-corner disclosure
  verbatim, images + credits 3/3, P8 Morozko drawn, P7 quotes clear
  of preview box (max 2372.67 < 2404), headline 42 chars ≤ 56. ✓
- `check_core.py` (scratch build): GOLDEN 8, BAD 0, gloss fails 0,
  orphan line-starts [], same-baseline collisions 0. ✓
- `p8.py extract`: noted set **150/150**; `p8.py compare` vs live
  core: **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[]. ✓
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); **0 flags** on the shipped SVGs. ✓
- `boxtitle_check.py`: edition **1 DEFECT + 1 OBSERVE, 0 marginal**.
  Measured myself against the core run (same tool, same day):
  core has 2 DEFECT — P1 `[BODY] 2026 ` **+16.7px** and P5 `[TITLE]
  КТО` **+40.3px**. Edition: P1 `[BODY] 2026 ` **+16.7px**
  (OBSERVE, "inherited from core") and P5 `[TITLE] КТО` **+40.3px**
  (DEFECT). Both values are identical to the core's; the tool's
  "regression vs core (core -78.0px)" line on the P5 item is the
  known-unreliable comparison (it measures a different core title
  box) and is disregarded. **0 new DEFECT beyond the two inherited
  core-geometry items** (see §7, O1). ✓
- `spill_sweep.py`: 35 boxes, 264 candidates, **0 SPILL**
  (264 OBSERVE). ✓
- `dump_cjk.py`: **311 CJK literals**, all Korean layer. The 9
  Cyrillic-only literals are the expected masthead furniture
  (`От редакции Lucerna…` ×5) and the 3 P7 clinic heads
  (`A2　ЗИМА В СЛОВАХ` etc., W50 precedent, Russian-only topic
  heads). ✓
- Print vs web PDF `pdftotext`: **byte-identical**, 60,794 B each. ✓
- P8 min font: **9.75pt** in both PDFs (PyMuPDF spans). ✓

## 3. Full text read (882 lines, all 150 exercises + Answers appendix)

- All 150 exercises numbered 1–150 with no gaps/duplicates
  (single-number stems 130 + range items 25–28, 39–42, 57–60, 75–78,
  141–144 = 20); Answers appendix has all 150 entries.
- Every inline key matches its Answers entry (verified
  mechanically + by eye; the only apparent mismatches are
  separator punctuation — ex. 137–139 carry the gloss in
  parentheses in the stem and after an em-dash in the appendix,
  same sentence, same gloss; ex. 150 is the open writing task,
  both sides point to the 86-word model essay).
- **Ex. 71 key `трилогия` unchanged.** P8 key `71. трилогия`
  identical to the core's.
- Weekday/date claims re-checked with `date -d`: 14 Dec Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 30 Dec Wed,
  11 Jan 2027 Mon — all correct, including the single Korean
  weekday claim (ex. 113: 12월 14일, 월요일). Masha story Thu 17 /
  Fri 18 / Sat 19 / Sun 20 matches. Cup table Чт 10.12 / Пт 11.12 /
  Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 / Чт 17.12 matches.
  Chart percentages 34+27+21+18 = 100; ex. 83 (2 weekend days)
  and ex. 84 (5 working days) both correct.
- **TO-FILL ×10, verbatim, none filled** (GP Final; First Channel
  Cup ×3 table scores + tournament results; closing-para tournament
  results + KHL derby; «Ёлки 13» box office; Moscow weather 14–20
  Dec; Navka «Щелкунчик» reviews/box office). No result, score or
  box-office figure is stated as fact anywhere. ✓
- Model essay: **86 words**, matches the run.py count. ✓
- Russian read-through: no spelling, agreement, conjugation,
  punctuation or truncation errors found. (Article facts are the
  frozen core's, already verified in core round 4; nothing in the
  fan-out touches them — confirmed by the freeze adjudication §2.)
- «Стр. 8 Тест и все ответы все» (text.md:64): odd-looking doubled
  «все», but byte-identical in the core and in W50 ru-ko — frozen
  core text, not a fan-out defect (see §7, O3).
- F-MAIL: editor's examples + disclosure only; no reader letter
  invented. P2 weather TO-FILL unfilled; no invented temperatures
  or results. ✓

## 4. Korean explanation layer (fresh check, not trusted from Fix 3)

- All 35 `.head()` calls in the edition sources extracted and
  checked one by one: **32 carry a Korean gloss** (Hangul after
  U+3000); the 3 without are the A2/B1/B2 P7 clinic heads
  (`A2　ЗИМА В СЛОВАХ`, `B1　КАТАТЬСЯ И НАРЯЖАТЬ`,
  `B2　ЖЕЛАНИЕ: ВИД ГЛАГОЛА`) — byte-identical to the core and
  matching the W50 precedent. Not a defect. ✓
- All **18 HEADS_KO glosses verified present in the edition
  sources with the exact mapped values**, and each rendered in the
  SVGs: `ПОНИМАНИЕ→이해하기`, `СОБЕРИТЕ ПРЕДЛОЖЕНИЯ→문장 만들기`,
  `СЛОВА НЕДЕЛИ→이번 주 단어`, `ЧИСЛА И ДАТЫ→숫자와 날짜`,
  `РОЖДЕСТВО И ДАТЫ→크리스마스와 날짜`, `ВРЕМЯ ГЛАГОЛА→동사의 시제`,
  `СПОРТСМЕНЫ→운동선수`, `СОЕДИНИТЕ ПРЕДЛОЖЕНИЯ→합치기`,
  `КУЛЬТУРА→문화`, `КИНО→영화`, `СЧЁТ И ДАТЫ→점수와 날짜`,
  `ПО ТЕКСТУ→지문으로`, `ГЛАГОЛЫ И ФОРМЫ→동사와 형태`,
  `КАЛЕНДАРЬ И ДИАГРАММА→달력과 도표`, `ПОГОДА НА НЕДЕЛЕ?→이번 주 날씨`,
  `КАК ПРОВЕСТИ ВЫХОДНЫЕ?→주말 보내기`,
  `А ЧТО ЕЩЁ 17 ДЕКАБРЯ?→17일의 다른 소식`,
  `А ВЫ СМОТРЕЛИ?→보셨어요?`. ✓
- No Russian residue in the explanation layer: the freeze
  adjudication (§2) proves every removed string is a map-covered
  Russian source and every added string is a Korean map value or a
  core re-wrap fragment (0 bad either way). Types, instructions,
  glosses, bridges, notes, heads, furniture, captions and disclosure
  are all Korean where the map requires it. ✓
- P8 head D `D　СОБЕРИТЕ ПРЕДЛОЖЕНИЯ　문장 만들기` measures
  421.3/422.5 (0.3 over nominal column width) — kept as in W50;
  head() check passes, render shows no overflow (viewed §5). ✓
- P6 head A renders at 18pt (20pt tripped HEAD TOO WIDE) —
  visibly slightly smaller than its 25pt neighbours; acceptable,
  W50 precedent. ✓

## 5. Cards viewed (all 8, full resolution + crops)

p1-pervaya, p2-zhizn, p3-kultura, p4-sport, p5-molodezh, p6-razbor,
p7-yazyk, p8-test — all viewed at 780×1080, plus full-resolution
crops of the P1 masthead, P5 КТО box, P6 palladium paragraph,
P7 hline/disclosure and P8 bottom. No overflow, no overlap, no text
pressed against the footer, no truncated lines, no watermark, no
image/caption problems.

- P1: masthead pairing badge visible
  (`러시아어 텍스트　한국어 해설 — 한국어 독자를 위한 판` under
  `러시아어 주간지　VOL.8　СПОРТ　КИНО　ЗИМА`); St Basil's photo +
  Korean caption + credit; quiz ex. 1–10 clean.
- P2: `РОЖДЕСТВО: ДАТЫ　날짜` fits its box (Fix 2 confirmed visually);
  Bolotnaya rink photo + caption + credit; D-section head at the
  foot of col 3 with items 25–28 in col 4 — layout as designed.
- P3: ex. 46 located at the top of the right column, visible;
  max non-footer baseline 2554.2, footer hline 2596 — clear.
- P4: Cup/KHL tables clean, TO-FILLs boxed and unfilled; closing
  para TO-FILLs present.
- P5: «ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО title overhang is the inherited
  core geometry (§2, §7 O1 — visible at full resolution, title end
  slightly past the box edge, same as core); ex. 82 last line clean.
- P6: **the new sentence renders cleanly in col 1 over three lines
  at full resolution** («О работе сообщили 2 декабря: она /
  вышла в журнале Nature / Communications 11 сентября.»), no
  overflow, no overlap, no collision with neighbouring columns;
  chart labels 34/27/21/18% clear of the bars; week strip
  14 пн–20 вс correct.
- P7: hline at y=1728 sits in the clear gap between the Russian
  disclosure (last baseline ~1703) and the Korean disclosure (first
  baseline 1763.6) — Fix 1 confirmed visually at full resolution,
  no strike-through; Pushkin portrait + Korean caption + credit;
  8 quotes with page tags; next-week strip clean.
- P8: Morozko drawn bottom-right with the Russian caption
  («Морозко»: иллюстрация Ивана Билибина, 1932 год); keys end
  cleanly (see §6); model essay (H) complete.

## 6. Baselines measured on the rendered cards (NOT flow cursors)

- **P8 last key baseline: y=2557.45** — key 82
  `«Чебурашка 3» выходит 1 января`, col 2, measured two ways:
  SVG `<text y>` max non-footer baseline 2557.448, and print-PDF
  span origin 1918.09pt → svg y=2557.45 (same in the web PDF).
  Footer hline 2596 — ~39px clear. **Inside the 2560 guide.**
  (The flow cursor 2175 is not the measure, as the KIT notes.) ✓
- **P5 last ink baseline: y=2552.22** — ex. 82 body tail,
  measured from the shipped P5 SVG; footer hline 2596 — ~44px
  clear. (The flow cursor 2589 is para-gap bookkeeping overshoot,
  not ink.) ✓
- Per-page max non-footer baselines (SVG `<text y>`): P1 2479.9,
  P2 2512.1, P3 2554.2, P4 2513.3, P5 2552.2, P6 2554.2, P7 2532.6,
  P8 2557.4 — all inside the 2560 guide, all clear of the footer. ✓

## 7. D2/D3 junction measurement (re-run by me)

- `placement_check.py` (D2): **6277 adjacent start-anchored pairs,
  0 placed >1px short of `_run_w`**; worst shortfall −0.63px
  (one `«` pair, sub-pixel rounding). The edition's `svglib.py` is
  byte-identical to the core's. No D2/D2b port needed. ✓
- `junction_check.py` (D3 ink-gap scan): log byte-identical to the
  Fix-4 run (2601 gaps < 2.0px — the same font ink-overhang class
  as the pre-fix scan; the space advance IS in the placement per
  the D2 measurement). The P6 delta is confined to the re-wrapped
  sentence fragments at y=723.1 / 796.0 (Russian↔Russian, gaps
  −0.6..+0.4px) — **no new CJK↔Cyrillic junction from this fix**. ✓

## 8. Reader-facing surface

- No internal labels/codes: `2026-w51`, `ru-ko`, `w51`, `W51`,
  `cover` occur 0× in the PDF text layers, the SVGs and the text
  export. (VOL.8 + issue dates 14–20 Dec 2026 are legitimate
  printed issue data, not internal codes.)
- Title: P1 headline «17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!»
  is in the target language (42 chars ≤ 56), contains no masthead
  name. ✓
- Explanations fully in Korean (reader native) — freeze
  adjudication §2 + full read §3–§4. The text-export header
  (`# VOL.8 · Russian text · Korean explanations`, `## Page N`) is
  the tool-generated convention shared byte-for-byte in pattern
  with the core and the ru-es sibling, not edition content.
- 8 pages (both PDFs, 8 cards, 8 SVGs); exactly 150 exercises;
  pairing badge visible on P1 (§5).
- VOL.9 mentions (4× in text.md) are the legitimate next-issue
  promise (readers' letters in VOL.9), in-content, not a label.

## 9. Observations (non-blocking, no fix required)

- O1 — P5 `КТО` +40.3px and P1 `2026 ` +16.7px are inherited core
  geometry, identical in the core (§2). Observed, not flagged.
- O2 — P6 head A at 18pt vs 25pt neighbours (§4); P8 head D 0.3px
  over nominal width (§4). Both W50 precedents, render clean.
- O3 — «Стр. 8 Тест и все ответы все» (§3): frozen core wording,
  also in W50. Not a fan-out defect.
- O4 — P5-ex flow cursor 2589 vs bottom 2580 is cursor overshoot,
  not ink (§6).
- O5 — P8-keys flow cursor 2175 is not the measure; the true last
  baseline is 2557.45 (§6).

## Issues

None.

**Verdict: FINAL — 0 issues.**
