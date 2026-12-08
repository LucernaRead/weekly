# Independent proofread round 2 — 2026-w51-ru-zh-tw

Proofreader: independent (did not build this edition). Method: fresh re-run of
every gate from a scratch copy (`hidden_files/w51/scratch-proof-ru-zh-tw-r2-dec07/`;
build + all checks run there, edition files never modified), full read of the
878-line `.text.md`, fresh-source fact re-checks, 3× crops for the D2/CJK
junctions, and a visual read of all 8 rendered cards. No render was needed
(cards shipped with the edition); no render lock was touched.

## 0. Claimed SHAs — verified on disk first, all 4 match

| file | bytes | sha256 |
|---|---|---|
| `Lucerna-VOL8-ru-zh-tw.pdf` (print) | 20,904,253 | `497d4c30…6e16eaa` ✓ |
| `Lucerna-VOL8-ru-zh-tw.web.pdf` (web) | 3,118,481 | `d5581357…29da51119` ✓ |
| `2026-w51-ru-zh-tw.text.md` | 65,851 | `ba98b4ce…7206c0b` ✓ |
| `ABSTRACT.txt` | 332 | `b1f558f4…df5e1c3` ✓ |

## 1. Palladium P6 — verified against fresh sources, wording correct

- New sentence present exactly as required in `content56.py:130`, `.text.md:469`,
  and both PDF text layers (line-wrapped across `print.txt:1503–1504,1516`):
  «О работе сообщили 2 декабря: она вышла в журнале Nature Communications
  11 сентября.»
- Old wording «Работа вышла 2 декабря» = **0×** in all edition sources,
  `.text.md`, and both PDF text layers (only occurrence in the whole
  production tree is the historical record in `FIX-LOG.md`).
- Fresh sources (2026-12-07): Nature Communications article page for DOI
  10.1038/s41467-026-77431-1 states “Published: 11 September 2026”
  (PubMed: 2026 Sep 11;17(1):10748; Received 22 May 2025, Accepted 24 Aug 2026).
  phys.org “AI spots palladium in chemical mixtures” is dated 2 Dec 2026
  (13:00 ET); Skoltech press release same day. Detection “down to 10⁻⁸ mol L⁻¹”
  (= 10 nmol/L) and “about eight times faster” both confirmed by the same
  sources. The sentence is factually correct.

## 2. Boxtitle — both overflows are inherited core geometry (OBSERVE, do-not-fix)

- P5 title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`, +40.3 px: title text nodes are
  **byte-identical to the core** (`p5-molodezh.svg`: `ПРОСТОКВАШИНО` x=1475.6,
  `КТО` x=1735.0 / 1853.3, y=738.5, 24 pt, weight 700) and the cream box rect
  is byte-identical too (x=1439.5, y=696.5, w=422.5, h=442.0, `#f0eee5`).
  A core-only `boxtitle_check.py` run measures the core's own P5 title at
  **+40.3 px** — identical. Inherited.
- P1 `2026 `, +16.7 px: nodes byte-identical to the core (x=1757.8, y=92,
  17 pt); edition run reports core=16.7 (“inherited from core”); core-only run
  also +16.7 px. Inherited.
- Note: the edition-run line reads “regression vs core (core -78.0px)” for P5.
  That label is a cross-edition matcher artifact — the matcher measures the
  core title against a different (wider) core box. The direct evidence
  (identical text-node coordinates + identical box rect + core-only run at
  +40.3 px) is conclusive. Not a defect; do not “fix” by shrinking the title
  (the ru-fr sibling's unilateral shrink was already ruled a revert).

## 3. Builder's two fixes — both verified on the rendered cards

- Ex. 146 note is `到 1 月 10 日` (`.text.md:696,874`; registry note
  `到 1 月 10 日`). No `之前` attached to that date anywhere; the only other
  `之前` in the text is `заранее：出行之前` (correct: заранее = beforehand).
  Ex. 120's `1 月 10 日` is consistent.
- P3 gloss is `在家收看` (`content34.py:25`, `.text.md:214`); the 3× crop of
  the P3 card shows `смотреть по телевизору：在家收看。` on one line — the lone
  `。` orphan is gone.
- The 3 remaining `：` line-start orphans are real and were re-adjudicated
  independently (my own adjudicator: a flagged node counts as a true
  line-start only if no text shares its baseline to its left — exactly 3
  TRUE-STARTs out of 59 flagged): P2 y=519 `：出行之前。` (заранее),
  P3 y=1096 `：電視電影。` (телеверсия), P5 y=1345
  `：沒有水、只有沙的地方。` (пустыня). All three are `headword：gloss`
  wraps in `譯注｜` boxes; viewed on 3× crops, each reads fine — the colon
  visibly belongs to the headword on the line above. Non-blocking
  observation (same class as the zh-cn sibling's documented orphans; no SOP
  rule makes them blocking; rewording would gut the glosses). Not issues.

## 4. D2 junctions — verified by visual crops, all claimed artifacts confirmed

- Cyrillic↔Latin: 24 junctions, min space width **2.64 pt**, BAD 0, MARGINAL 0.
  Space chars overall 4,144, min inter-ink gap 2.26 pt.
- CJK: exactly 2 adjacent pairs, both `「метель」源自` (P7), both 0.0 px bbox
  readings. 3× crop viewed: clear gaps between `「`/`м`, `ь`/`」`,
  `」`/`源` — bracket side bearings, glyphs do not touch. Artifact, not a defect.
- `d2_scan_v2.py` (b): 1,305 different-font gap<1 pt entries. Sampled
  boundaries viewed on 3× crops (P1 top strip `ПО-РУССКИ`, P5
  `«Дюна: Часть третья»`): clean letterspacing, no touching glyphs. These are
  span-boundary artifacts (adjacent runs placed contiguously; PyMuPDF char
  boxes are advance boxes, not ink boxes). 0 real defects.
- P8 legend `每道題都有簡短解析；✓ 表示作文題` — ✓-to-表 ink gap 3.6 pt
  (builder's measurement; legend viewed clean on the P8 card).

## 5. ABSTRACT.txt — clean

332 B, single line, Traditional Chinese only (0 Simplified-only characters),
practice framing (“面向俄語學習者：A2、B1、B2 級別，150 道練習題，附答案與
繁體中文講解”), no ASCII double quotes. Dates (14–20 Dec) and facts
(Chelyabinsk championships, 17 Dec films + Nutcracker, Kornev 3 golds,
Ovechkin Calgary goal) all check out.

## 6. P8 last key baseline — TRUE baseline measured, inside 2560

Span-`origin` (baseline) measurement on the rendered print PDF, p. 8:
last key-number span is `82. «` at **1918.09 pt = 2557.45 px** — exactly the
claimed value, inside the 2560 guide. (The 1920.94 pt / 2561.26 px figure is
the line bbox-bottom, not the baseline.) Footer first span at 1968 pt =
2624 px, ~63 px below the last baseline. P8 min font 9.75 pt
(spans=1234, max 34.50 pt). Visually confirmed on the P8 card: key 82
`«Чебурашка 3» выходит 1 января. — 主語 + 動詞 + 時間` is the last key line,
well clear of the footer rule. Morozko illustration + Russian caption drawn
bottom-right (keys end y=2175, image ends y=2516.49).

## 7. Full SOP §8 sweep — all re-run fresh, all green

- `run.py` (scratch copy): **TOTAL 150** (A2 41 / B1 84 / B2 25; by page
  10/18/18/18/18/18/12/38; types 補全句子 54 / 選擇題 55 / 連線配對 20 /
  組句 12 / 改寫句子 4 / 換一種說法 4 / 作文 1; model essay 86 words —
  recounted by hand, 86), **0 FLOW OVERFLOW / HEAD TOO WIDE**. Rebuilt SVGs
  byte-identical to shipped; hashes match KIT §5 (p1 `d3666cb95279` …
  p8 `586a08fc5062`).
- `checks.py`: **CHECKS PASS** — 8 golden quotes 2× each, top strip 1,
  footer 8, TO-FILL 10, forbidden strings 0, page lines 1 each.
- `check_core.py`: rc=0, golden BAD 0, gloss fails 0, same-baseline
  collisions 0, P8 SVG text chars 8221.
- `freeze.py baseline` (core rebuilt in scratch): **8/8 SVGs byte-identical**,
  shipped core SVGs unchanged.
- `freeze.py diff` core vs edition, adjudicated with the map:
  removed 575, added 419 (builder's log says 420 — a 1-count raw-total
  difference, immaterial), **bad_removed=0 bad_added=0**. Text-node diff
  (`textdiff.py`): **BAD 0** on all 8 pages. `verify_diff.py`: **BAD 0** —
  the core→edition diff is exactly the mapped changes (449 changed string
  tokens), no Simplified-only characters in new values.
- `p8.py extract`: **150/150** noted. `p8.py compare` vs core: **CLEAN**,
  missing=[] extra_count=0 keydiff=[].
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean controls
  silent), **0 flags**.
- `boxtitle_check.py`: 1 DEFECT + 1 OBSERVE, both inherited core geometry
  (§2 above); 71 titles, 728 body lines, 0 marginal; 0 new defects.
- `spill_sweep.py`: **0 SPILL** (35 boxes, 204 candidates, 204 OBSERVE).
- `pdftotext` print vs web (each page separately, no globs): plain 59,260 B
  and layout 106,867 B, **byte-identical**; TO-FILL 10.
- Three-way key check: (a) registry vs core 149/150 — only #150, the 作文
  label, legitimately translated (`（開放式習題，範文見下）` vs
  `(открытое задание, образец ниже)`); ex. 71 key `трилогия` unchanged.
  (b) printed keys parsed 150/150, missing=[]; registry vs printed 146/149
  with mismatches only at 137/138/139 — confirmed parser artifact (keys are
  full sentences containing ` — `); all three full keys verified verbatim in
  `print.txt:2415/2430/2439`; #150 printed as
  `150. ✓ 範文見本版 H 節（86 詞）`. (c) key-in-article (first word):
  150 checked, missing=[].
- All 150 keys verified (registry + printed + answers appendix in `.text.md`
  cross-checked).

## 8. Text round — full 878-line read

- Weekdays re-checked with `date -d` (Asia/Taipei): 14 Dec Mon, 17 Dec Thu,
  20 Dec Sun, 30 Dec Wed, 11 Jan 2027 Mon; 11/18 Dec Fri, 19 Dec Sat,
  10/13 Dec Thu/Sun, 15 Dec Tue, 16 Dec Wed, 31 Dec Thu, 2 Dec Wed,
  5 Dec Sat, 1/6 Dec Tue/Sun, 19 Nov Thu. All weekday claims in the text
  are consistent, including the KHL/cup table (Чт 10.12, Пт 11.12, Сб 12.12,
  Вс 13.12, Вт 15.12, Ср 16.12, Чт 17.12) and the Masha story + model essay.
- TO-FILL ×10 carried over verbatim, all boxed/unfilled (P1 GP Final results,
  P1 weather, P3 Navka-show reviews/box office, P4 cup scores + results +
  derby score, P5 Yolki 13 box office). Nothing invented.
- No international politics (no wars/geopolitics/foreign affairs); the
  anthem line is domestic sports. No internal labels/codes/week numbers on
  reader-facing pages (checks.py forbidden strings 0; `VOL.8`/`VOL.9` are the
  publication's own volume labels, as on the masthead). No Simplified-only
  characters in `.text.md`.
- Gloss accuracy spot-checked against the Russian source throughout
  (e.g. `заранее：出行之前`, `бронируйте：提前預訂`, `телеверсия：電視電影`,
  `пустыня：沒有水、只有沙的地方`, `метель：風雪`, `геном：全部遺傳資訊`);
  Traditional Chinese renderings follow W50 ru-zh-tw precedent.

## 9. Facts re-checked against NEW sources (fresh searches, 2026-12-07)

- Kornev: Beijing 1–6 Dec, Russia 3-9-4 = 16 medals (4th); Kornev 50 m fly
  21.31 CR (2 Dec), 100 m free 44.66 CR+ER (3 Dec), 100 m IM 49.96 CR
  beating 9× Olympic champion Dressel (4 Dec); 22 years old; 7 medals total
  (3 gold + 50 free silver + 3 relay medals); anthem first since 2019;
  Ministry of Sport Athlete of the Year. All confirmed.
- Ovechkin: goal 5 Dec in Calgary, Washington 10–3, 1,600th NHL game,
  21-game drought ended, 2nd goal of the season, 41, final (22nd) season —
  all confirmed (NHL.com, AP/TSN). Gretzky's longest drought 21 games
  (31 Dec 1996–19 Feb 1997) confirmed (NHL stats pack). Note: the Edmonton
  game was 3 Dec ET = **4 Dec Moscow time**; the paper's “4 декабря в
  Эдмонтоне” follows its consistent Moscow-date convention (cf. the first
  goal “12 октября, «Сиэтлу»” = 11 Oct ET), so it is not an error.
- Trusova: only Russian skater (only Russian woman) qualified for the Grand
  Prix Final, Chongqing 10–13 Dec — confirmed (TASS via multiple outlets);
  ex. 125/138 correct.
- December Evenings: 45th festival, 1–24 Dec 2026, Pushkin Museum, Bashmet,
  Pompadour/rococo theme, French 18th-century music — confirmed.
- Dune Part Three: CIS cinemas 17 Dec, US/world 18 Dec — confirmed; the
  paper's “17 декабря … в кино” + “В мире «Дюна» выходит 18 декабря” is right.
- 260 ancient genomes, 9th–13th c. Old Russian burials, results to be
  published — confirmed (RIA Novosti, 5 Dec 2026).
- Box office: Cheburashka 2 = 6.24 bn ₽ (Russia+CIS), Prostokvashino =
  2.46 bn ₽, Cheburashka 2 the year's top grosser — confirmed.

## 10. Cards — all 8 visually inspected in full, 0 issues

P1 masthead/kicker/banner/numbers box/quiz/Red Square image/weather TO-FILL;
P2 word cards + 譯注 boxes + ex. 11–28 (D-header below its exercise is
byte-identical core geometry); P3 boxes + ex. 29–46 (fixed gloss on one line);
P4 cup/KHL tables + ex. 47–64; P5 boxes + ex. 65–82 (inherited +40.3 px
title, §2); P6 palladium paragraph with the fixed wording, day cells 14–20
(19–20 yellow), practice-data chart with disclosure, ex. 83–100; P7 error
clinic, reader-letter disclosure, phrases of the week, Pushkin image
(band-cropped top of head — inherited from the core), ex. 101–112; P8 test
A–H, all 150 keys, Morozko illustration + caption, model essay.

## Observations (not issues)

1. The 3 `：` line-start gloss wraps (§3) — cosmetic, read fine, same class
   as the zh-cn sibling's documented non-blocking orphans.
2. P5 title +40.3 px / P1 `2026 ` +16.7 px inherited core geometry (§2) —
   observed, do-not-fix.
3. “Стр. 8 Тест и все ответы все” (P1 contents list) carries a duplicated
   trailing “все” — byte-identical to the FINAL core (`core.text.md:64`),
   so it is inherited core text, not an edition defect; the edition must
   match the core. Left as an observation for the core, not counted here.
4. Freeze-diff raw added total is 419 in my re-run vs 420 in the builder's
   log; bad_removed/bad_added are 0 in both. Immaterial counting difference.

**Verdict: FINAL — 0 issues.**
