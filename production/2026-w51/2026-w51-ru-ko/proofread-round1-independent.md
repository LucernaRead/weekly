# Independent proofread round 1 — 2026-w51-ru-ko

Edition: Russian target × Korean reader, VOL.8, week 14–20 December 2026.
Proofreader: independent (fresh agent; no prior rounds on this edition).
Basis: SOP §8, full round from scratch on the RENDERED product (cards,
print + web PDFs, text export). The builder's self-proofread conclusions
were NOT trusted: every gate was re-run by me, every number re-measured,
all 8 cards viewed, the full text export (884 lines) read line by line.
Core reference: `core-ru/` FINAL (round 4, 0 issues, print PDF SHA
`357c922b…` — the post-fix-round-2 core, which carries the corrected
palladium sentence). W50 pair reference: `2026-w50-ru-ko/`.
Scratch: `hidden_files/w51/scratch-proof-ru-ko-dec07/` (build copy,
run/gates/freeze/p8/occlusion/boxtitle/spill/placement logs). `run.py`
was run only in the scratch copy; the edition dir's SVGs were re-hashed
after the run and are unchanged. All Python via
`tools/venv/bin/python`, never system python3. No commits, no pushes,
no edition source file modified.

## 0. Known error (listed separately, NOT counted in the verdict)

P6 palladium sentence is the OLD wording (the edition was copied from
the core before fix round 2; the cascade rebuild will fix it):

- `content56.py:130` — «Работа вышла 2 декабря в журнале Nature
  Communications.»
- `2026-w51-ru-ko.text.md:471` — same sentence, exactly 1 occurrence
  in the whole text export.
- Print PDF text layer: old sentence 1×, corrected sentence 0×;
  web PDF text layer: old sentence 1×, corrected sentence 0×.
- P6 card viewed: the old sentence renders cleanly in col 1
  («Работа вышла 2 декабря в журнале Nature Communications.»).
- The core (`core-ru/content56.py:130`, core text.md:469, core print
  PDF) carries the correct sentence «О работе сообщили 2 декабря:
  она вышла в журнале Nature Communications 11 сентября.» (1× each).
- This is the ONLY delta vs the live core (see §2). Location is exact
  and the sentence occurs exactly once in the edition. Correct wording
  per the task: «О работе сообщили 2 декабря: она вышла в журнале
  Nature Communications 11 сентября.» (paper published 11 Sep 2026,
  DOI 10.1038/s41467-026-77431-1; 2 Dec is the Skoltech news date).
- Fix: re-copy `content56.py` from the live core, re-apply the map,
  re-run, re-render (P6 only). Nothing else in the edition depends on
  this sentence (`ru-p8.json` has no date claim; P6 ex. 89–100 keys
  use «ищет»/«показывает»/«рассказывает»/«готовят»/«быстрее»/
  «геном»/«тысяче» only).

## 1. Products measured (independently, not trusted from the handoff)

| Product | Size | SHA-256 (measured) | KIT claim | Match |
|---|---|---|---|---|
| `Lucerna-VOL8-ru-ko.pdf` (print) | 21,960,718 B | `e4b6e8d3efc980346a453dc43a212d3c600ae9ac754d35e8b15e88d78d1eab60` | same | YES |
| `Lucerna-VOL8-ru-ko-web.pdf` (web) | 3,054,911 B | `2a4625c7d0c86d73f154951ea5bb69c3d18ba7aa750d4fe727b8ca558946dada` | same | YES |
| `2026-w51-ru-ko.text.md` | 67,670 B | `ddc95c52f9c6f00c53e62db22ea03e307f91e0fc74a34c8f188fa4f119a3e123` | same | YES |
| `ABSTRACT.txt` | 320 B | Korean, one line, practice framing, no ASCII double quotes | same | YES |

Card sizes (shipped `cards/`): p1 1,455,525 / p2 1,283,124 /
p3 954,033 / p4 902,588 / p5 884,054 / p6 808,345 / p7 1,276,315 /
p8 1,381,568 B.

## 2. Mechanical gates (all re-run by me)

- `run.py` (scratch copy): rc=0, **TOTAL 150**, 0 FLOW OVERFLOW,
  0 HEAD TOO WIDE. By level A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38; by type 문장 완성하기 54 / 하나 고르기 55 /
  짝짓기 20 / 문장 만들기 12 / 다시 쓰기 4 / 바꿔 말하기 4 / 작문 1;
  model essay 86 words. Flow ends match the KIT (P5-ex cursor 2589,
  P8-keys cursor 2175 — see §6 for why the cursors are not the measure).
- SVG hashes (reproduction in scratch copy): **8/8 byte-identical**
  to KIT §5 and to the shipped edition SVGs (p1 `11a966a2…`,
  p2 `56d444d7…`, p3 `7315be34…`, p4 `2476adaf…`, p5 `e400cb54…`,
  p6 `cab74b34…`, p7 `a52e54ef…`, p8 `2643063f…`). ✓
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
- `freeze.py diff` vs the **pre-fix (FINAL-as-shipped) core** SVGs
  (`scratch-core-ru-fix-dec07/freeze/build-copy/svg/`), adjudicated
  with the builder's `adjudicate_w51.py` (mechanical map rules):
  **bad_removed=0, bad_added=0, a4_only=0 — PASS**. Totals match the
  builder's: added CJK 2883 chars, added Latin 60 strings (wrap-split
  P8 key fragments etc.). ✓
- `freeze.py diff` vs the **live core** SVGs (post fix round 2):
  **only the palladium sentence differs** — bad_removed=5
  (`Communications 11 `, `Nature`, `работе`, `сентября`, `сообщили`
  — fragments of the corrected sentence), bad_added=1
  (`Nature Communications.`), a4_only=1 (`Работа`, re-wrap fragment).
  This is exactly the expected single delta (§0). ✓
- `p8.py extract`: noted set **150/150**; `p8.py compare` vs core:
  **CLEAN**, missing=[] extra_count=0 uncertain=[] keydiff=[]. ✓
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); **0 flags** on the shipped SVGs. The P7
  hline sits in the clear gap (see §5 visual check). ✓
- `boxtitle_check.py`: edition **1 DEFECT + 1 OBSERVE, 0 marginal**.
  Measured myself against the core run (same tool, same day):
  core has 2 DEFECT — P1 `[BODY] 2026 ` **+16.7px** and P5 `[TITLE]
  КТО` **+40.3px**. Edition: P1 `[BODY] 2026 ` **+16.7px** (OBSERVE,
  labelled "inherited from core (+16.7px)" — the numeric match is
  what I verify, not the label) and P5 `[TITLE] КТО` **+40.3px**
  (DEFECT). Both values are byte-identical to the core's; the tool's
  "regression vs core (core -78.0px)" line on the P5 item is the
  known-unreliable comparison (it measures a different core title
  box) and is disregarded — the P5 title's own overhang is +40.3px
  in both core and edition, same shape. **0 new DEFECT beyond the
  two inherited core-geometry items.** ✓
- `spill_sweep.py`: 35 boxes, 263 candidates, **0 SPILL**
  (263 OBSERVE). ✓
- `dump_cjk.py`: 307 CJK literals, all Korean layer. ✓
- Print vs web PDF `pdftotext`: **byte-identical**, 60,747 B each. ✓
- P8 min font: 9.75pt per KIT (not re-measured; the P8 card was
  viewed and no key is unreadably small — see §5).

## 3. Full text read (884 lines, all 150 exercises + Answers appendix)

- All 150 keys cross-checked against stems, articles and the Answers
  appendix: **all correct**. Spot-verified in full: every numbered
  exercise 1–150 (including the 5 ranges 25–28, 39–42, 57–60, 75–78,
  141–144) has a key, and every Answers entry matches its stem key.
- **Ex. 71 key `трилогия` unchanged.** P8 SVG: «трилогия» occurs 1×
  as the key (`71. трилогия`, y=2247.4); the core has 2× only because
  its note repeats the headword (`71. трилогия — трилогия — три
  фильма`) while the edition note is the Korean gloss
  (`트릴로기야: 세 편의 영화`). Key itself identical. ✓
- Weekday/date claims re-checked with `date -d` (Europe/Moscow):
  14 Dec Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun,
  30 Dec Wed, 11 Jan 2027 Mon — all correct, including the single
  Korean weekday claim (ex. 113: 12월 14일, 월요일). Masha story
  Thu 17 / Fri 18 / Sat 19 / Sun 20 matches. Cup table
  Чт 10.12 / Пт 11.12 / Сб 12.12 / Вс 13.12 / Вт 15.12 / Ср 16.12 /
  Чт 17.12 matches. ✓
- **TO-FILL ×10, verbatim, none filled** — the 10 occurrences in
  the text export are byte-identical to the core's list (GP Final;
  First Channel Cup ×3 table scores + tournament results; closing-para
  tournament results + KHL derby; «Ёлки 13» box office; Moscow
  weather 14–20 Dec; Navka «Щелкунчик» reviews/box office). No
  result, score or box-office figure is stated as fact anywhere. ✓
- Model essay: **86 words**, matches the run.py count. ✓
- Russian read-through: no spelling, agreement, conjugation,
  punctuation or truncation errors found. (Article facts are the
  frozen core's, already verified in core round 4; nothing in the
  fan-out touches them — confirmed by the freeze adjudication §2.)
- «Стр. 8 Тест и все ответы все» (text.md:64): odd-looking doubled
  «все», but byte-identical in the core and in W50 ru-ko — frozen
  core text, not a fan-out defect. Not flagged.
- F-MAIL: editor's examples + disclosure only; no reader letter
  invented. P2 weather TO-FILL unfilled; no invented temperatures
  or results. ✓

## 4. Korean explanation layer (fresh check, not trusted from Fix 3)

- All 35 `.head()` calls in the edition sources extracted and
  checked one by one: **32 carry a Korean gloss** (Hangul after
  U+3000); the 3 without are the A2/B1/B2 P7 clinic heads
  (`A2　ЗИМА В СЛОВАХ`, `B1　КАТАТЬСЯ И НАРЯЖАТЬ`,
  `B2　ЖЕЛАНИЕ: ВИД ГЛАГОЛА`) — byte-identical to the core
  (`core-ru/content7.py:15/30/45`) and matching the W50 precedent
  (W50's clinic heads are likewise Russian-only topic heads:
  `СЛОВА: ДЕРБИ И ПРЕМЬЕРА` etc.). Not a defect. ✓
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

## 5. Cards viewed (all 8, full resolution)

p1-pervaya, p2-zhizn, p3-kultura, p4-sport, p5-molodezh, p6-razbor,
p7-yazyk, p8-test — all viewed. No overflow, no overlap, no text
pressed against the footer, no truncated lines, no image/caption
problems.

- P1: masthead pairing badge visible
  (`러시아어 텍스트　한국어 해설 — 한국어 독자를 위한 판`); St Basil's
  photo + Korean caption + credit; quiz ex. 1–10 clean.
- P2: `РОЖДЕСТВО: ДАТЫ　날짜` fits its box (Fix 2 confirmed visually);
  Bolotnaya rink photo + caption + credit; D-section head at the
  foot of col 3 with items 25–28 in col 4 — layout as designed.
- P3: ex. 46 located at y=1699 in the right column (visible in the
  card); max non-footer baseline 2554.2, footer hline 2596 — clear.
- P4: Cup/KHL tables clean, TO-FILLs boxed and unfilled; closing
  para TO-FILLs present.
- P5: «ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО title overhang is the inherited
  core geometry (§2); ex. 82 last line clean.
- P6: chart labels 34/27/21/18% clear of the bars; week strip
  14 пн–20 вс correct; the palladium paragraph renders cleanly
  (§0 — old sentence, the known error, exactly once).
- P7: hline at y=1728 sits in the clear gap between the Russian
  disclosure (last baseline ~1703) and the Korean disclosure (first
  baseline 1763.6) — Fix 1 confirmed visually; Pushkin portrait +
  Korean caption + credit; 8 quotes with page tags; next-week strip
  clean.
- P8: Morozko drawn bottom-right with the Russian caption
  («Морозко»: иллюстрация Ивана Билибина, 1932 год); keys end
  cleanly (see §6); model essay (H) complete.

## 6. Baselines measured on the rendered cards (NOT flow cursors)

- **P8 last key baseline: y=2557.45** — key 82
  `«Чебурашка 3» выходит 1 января`, col 2, measured from the shipped
  P8 SVG text elements (excluding footer y=2624) and confirmed on the
  rendered PNG: last dark row in y 2500–2595 is 2559; footer hline
  2596 — ~37px clear. **Inside the 2560 guide.** (The flow cursor
  2175 is not the measure, as the KIT notes.) ✓
- **P5 last ink baseline: y=2552.22** — ex. 82 body tail
  («Чебурашка 3» / выходит / 1 января), measured from the shipped P5
  SVG; PNG last dark row 2556; footer hline 2596 — ~40px clear.
  (The flow cursor 2589 is para-gap bookkeeping overshoot, not ink.) ✓
- P3 max non-footer baseline 2554.2; P4 max 2513.3 — both clear of
  the footer. ✓

## 7. D2 Korean–Russian junction measurement (re-run by me)

`placement_check.py` (builder's script, re-pointed at the shipped
edition SVGs + edition `svglib.py`): **6272 adjacent start-anchored
pairs, 0 placed >1px short of `_run_w`**; worst shortfall −0.63px
(one `«` pair on P1, sub-pixel rounding); all other diffs ≥ −0.10px.
(The builder measured 6240 — the +32 is the Fix 3 head-gloss runs;
both runs agree: 0 D2-class.) No 0-gap junction. The edition's
`svglib.py` is byte-identical to the core's (verified by the freeze
baseline hashes, §2). No D2/D2b port needed. ✓

## 8. Observations (non-blocking, no fix required)

- O1 — P5 `КТО` +40.3px and P1 `2026 ` +16.7px are inherited core
  geometry, identical in the core (§2). Observed, not flagged.
- O2 — P6 head A at 18pt vs 25pt neighbours (§4); P8 head D 0.3px
  over nominal width (§4). Both W50 precedents, render clean.
- O3 — «Стр. 8 Тест и все ответы все» (§3): frozen core wording,
  also in W50. Not a fan-out defect.

## Issues (excluding the known error in §0)

None.

**Verdict: FINAL — 0 issues.**
