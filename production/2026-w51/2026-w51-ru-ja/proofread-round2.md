# Independent proofread round 2 — 2026-w51-ru-ja (FRESH, post-palladium-fix)

**Role:** independent proofreader. I did not build or fix this edition.
**Scope:** the FIXED build (print `eb588dfe…`, 25,029,896 B; web `bebd368b…`, 3,069,379 B;
text `a8fa890d…`, 65,102 B; ABSTRACT `e2262f3c…`, 543 B — all four SHAs re-verified by me,
unchanged at the end of this round). Core reference: `core-ru` (round-7 FINAL equivalent).
**Date:** 2026-12-08 UTC. **Method:** full read of `2026-w51-ru-ja.text.md` + visual check of
all 8 rendered PDF pages (110 dpi) + 3 D2/D3 crops at 300 dpi + all gates re-run myself
in a scratch copy (`hidden_files/w51/scratch-proofread-ru-ja-r2/edition/`); edition files
untouched (mtimes all ≤ 06:37 UTC, before this round started; SHAs re-verified identical).
The builder self-check (`proofread-fix-palladium-builder-selfcheck.md`) was read only as a
pointer to what changed — every claim below was re-verified independently.

## 1. Palladium fix — VERIFIED VERBATIM

New sentence: «О работе сообщили 2 декабря: она вышла в журнале Nature Communications 11 сентября.»
Old sentence: «Работа вышла 2 декабря в журнале Nature Communications.»

| Layer | New | Old |
|---|---|---|
| `content56.py:130` | 1 | 0 |
| `2026-w51-ru-ja.text.md:469` | 1 | 0 |
| `svg/p6-razbor.svg` (flat text; split across runs) | 1 | 0 |
| print PDF text layer (`pdftotext`) | 1 | 0 |
| web PDF text layer (`pdftotext`) | 1 | 0 |

Old wording survives only in historical docs (FIX-LOG Fix 3 record, WEEKLY-KIT §3, round-1
reports) that document the change — not in any product layer.

**Source check (fresh web search, primary sources):** Nature Communications paper
«Automatic recognition of Pd ions in high-resolution mass spectra…» — Published:
11 September 2026, DOI 10.1038/s41467-026-77431-1; Skoltech news release 2 December 2026;
Skoltech + Zelinsky Institute of Organic Chemistry; detection down to 10 nmol/L;
«up to eight times faster». The new sentence is exactly right.

## 2. P6 re-wrap — VERIFIED VISUALLY

Full P6 page render inspected: the new sentence reads cleanly in column 1
(«О работе сообщили 2 декабря: она вышла в журнале Nature Communications 11 сентября.»);
the article repacks into column 2 and ends «А пока — учите слова: «нейросеть», «спектр»,
«геном».» — last baseline y=985.12 (SVG coords), inside bottom 1180; no overflow, no
overlap, no orphaned line. Calendar 14–20 intact, chart 34/27/21/18% intact, gloss box
intact, exercises 83–100 present, footer clear. (Builder's «col 2/2 y=358» is a flow-local
figure; the absolute last baseline 985.12 is what I measured and what matters.)
Freeze baseline: 8/8 SVGs byte-identical on reproduction; `p6-razbor.svg` hash
`a84eaadc56283036` (post-fix).

## 3. Gates — ALL RE-RUN BY ME

- `run.py`: rc=0, TOTAL **150** (A2 41 / B1 84 / B2 25; by page 10/18/18/18/18/18/12/38),
  model essay 86 words, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE.
- `gates.py`: **17/17 PASS**, rc=0, FAILURES: none (TO-FILL count == 10 gate passes).
- `check_core.py`: GOLDEN 8, BAD 0, gloss fails 0, same-baseline collisions 0;
  orphan `」`-initial line-starts 15 — same known class as W50 ru-ja, all `」` wraps on
  P7 clinic notes + P8 key notes. Observed, not a defect.
- `p8.py extract`: **150/150 noted**; `compare` vs core **CLEAN**
  (missing=[] extra=0 uncertain=[] keydiff=[]).
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired), **0 flags**.
- `boxtitle_check.py`: 2 flags — P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px.
  I ran the same tool on `core-ru` myself: **identical two flags, identical values,
  identical run coordinates** (P1 x=1757.8/1829.7, P5 x=1735.0/1853.3) — inherited core
  geometry, tool artifact on the duplicate КТО run; both visually clean on the renders.
  Not defects (STRADDLE rule).
- `spill_sweep.py`: **0 SPILL**, 203 OBSERVE (all false positives).
- `freeze.py diff` (core vs edition): adjudicated by me — **PASS, bad_removed=0,
  bad_added=0**. Removed Cyrillic strings are all single words of the core's
  Russian-language explanation layer (instructions/glosses/notes). Added Cyrillic:
  P7 Russian headwords quoted inside Japanese explanations (by design); P8 Morozko
  caption («Морозко»: иллюстрация Ивана Билибина…) — the conditional P8 image that
  fits in this edition (run log «P8 morozko ends 2516.49») but was skipped in the core
  for room; caption is Russian in both builds. Added Latin: P8 key fragments, `VOL.9`,
  `(Wikimedia Commons)` — all key/answer content, p8 compare CLEAN.

## 4. P8 true baseline

- SVG `<text y>`: last key baseline **y=2557.448, key 82**
  («82. «Чебурашка 3» выходит 1 января. — 主語＋動詞＋時»).
- PDF span origin cross-check: key 82 origin y=1918.086 pt × 1950/1462.5 = **2557.448 px** —
  exact agreement. Unchanged from the task statement. Inside the 2560 guide; footer ink
  from 2609.

## 5. D2/D3

Same 3 zero-gap junctions as round 1, all three crop-inspected at 300 dpi by me:
- `は`→`V` (P7 disclosure «約束はVOL.9に») — adjacent but separated, legible; no space in
  source; standard Japanese typesetting.
- `И`→`（` (P7 title «ФРАЗЫ НЕДЕЛИ（…») — clear space between И and （.
- `h`→`の` (P8 key 131 «VDNKhのリンクへ») — separated and legible.
Cross-script spaces: 5,264, min width 2.26pt, 0 collapsed. Spaces before `＝`: 19,
2.32–2.44pt, none collapsed (the 6 `＝` with no preceding space follow `」`/`✓` by design,
no space in source). 0 real defects.

## 6. Facts — spot-verified against live sources

- **Palladium:** §1 above (Nature Communications 11 Sep 2026; Skoltech news 2 Dec).
- **Kornev (P4):** 3 golds Beijing short-course worlds 1–6 Dec 2026 — 50m fly 21.31 (CR,
  2 Dec), 100m free 44.66 (European + championship record, 3 Dec), 100m IM 49.96 (CR,
  4 Dec, beat 9-time Olympic champion Dressel); 7 medals total; team 16 (3 gold, 9 silver,
  4 bronze); 22 years old, St Petersburg; first Russian anthem since 2019. All confirmed
  (World Aquatics results + Russian reports).
- **Ovechkin (P4):** 5 Dec 2026 Calgary, Washington 10–3, 1,600th NHL game, 21-game
  drought ended, 2nd goal of the season, 41 years old, 22nd season. First goal of the
  season «12 октября, «Сиэтлу»» — Russian media (TASS/Forbes) date it 12 October
  (Moscow time; game played 11 Oct Washington time). Both dates match Russian reporting.
- **Nutcracker (P3):** Bolshoi 17 Dec – 11 Jan, tickets 5,000–50,000 ₽, Grigorovich 1966,
  named tickets via bolshoi.ru, auction (4-seat set >1,000,000 ₽ last season); Mariinsky
  18–31 Dec; Stanislavsky 19, 20, 23, 25, 27–31 Dec. Confirmed.
- **Cinema (P5):** «Дюна: Часть третья» 17 Dec in the region / 18 Dec world (Warner Bros.);
  «Зима в Простоквашино» 17 Dec; «Чебурашка 3» 1 Jan; «Три богатыря» (Millenitsa);
  «Ёлки 13» 10 Dec. Confirmed.
- **Figure skating (P1):** Chelyabinsk 16–21 Dec, competition days 17–20; Valieva not
  competing (missed autumn Grand Prix series on medical grounds, not in preliminary list);
  Navka «Щелкунчик» show from 10 Dec for a month. Confirmed.
- **GTA VI (P5):** released 19 Nov 2026 (Take-Two press release). Confirmed.
- **Weekdays** re-checked with `date -d` (Europe/Moscow): 14 Mon, 15 Tue, 16 Wed, 17 Thu,
  18 Fri, 19 Sat, 20 Sun, 30 Dec Wed, 11 Jan 2027 Mon, 10–13 Dec Thu–Sun. All match the text.
- **Spot keys vs articles:** 1. 18 ✓, 9. B (3 golds) ✓, 49. A 44.66 ✓, 71. трилогия ✓,
  83. B (2 weekend days) ✓, 84. 5 ✓, 89. ищет ✓, 96. тысяче («в тысяче тонн воды»,
  prepositional — correct; matches core key verbatim) ✓, 126. C 44.66 ✓, 127. B 10:3 ✓.
- **No international politics:** text scan finds only the substring «нато» inside
  «Игнатова» / «чемпионатов» (3×) — false positives. Nothing else.

## 7. Reader-facing / SOP §8 items

- 8 pages (pdfinfo both PDFs). 150 exercises. Print vs web extracted text **byte-identical**
  (107,989 B each) — web PDF has a real text layer. Web PDF 3,069,379 B.
- Abstract: Japanese, practice-framed (150問, 答えと日本語の解説付き). ✓
- Title: «17 ДЕКАБРЯ — ДЕНЬ БОЛЬШОГО КИНО И БАЛЕТА!» — no masthead name; P1 headline
  42 non-space chars ≤ 56 (gates). Excerpt in target language (Russian). Pairing badge
  visible on P1 masthead. ✓
- No internal labels/codes/week numbers on reader-facing pages: the only «2026-w51» /
  «ru-ja» / «SOP» / «W51» hits in SVGs are random substrings inside base64 image data.
- **TO-FILL ×10, inherited verbatim from core, none filled** (Grand Prix Final results P1,
  Moscow weather P1, Navka show reviews P3, First Channel Cup scores + closing para P4,
  KHL derby P4, «Ёлки 13» box office P5). Same 10 as round 1, already adjudicated there;
  no invented temperatures, scores, or results anywhere. Known, not new — not counted.
- All 8 pages viewed in full: no overflow, no overlap, no cut text, footers clear.
  P1 Red Square, P2 rink, P7 Pushkin images + credits present (gates).

## 8. Edition untouched by this proofread

All gate runs executed in the scratch copy; edition SHAs re-verified after the round and
identical to the task statement (print `eb588dfe…`, web `bebd368b…`, text `a8fa890d…`,
ABSTRACT `e2262f3c…`). No commit, no push, nothing published.

**Verdict: FINAL — 0 issues.**
