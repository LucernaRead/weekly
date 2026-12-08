# Self-proofread round 1 — 2026-w51-it-ja (builder, 2026-12-07)

Scope: full skeptical re-read of the RENDERED product (print PDF
`La-Lucerna-VOL8-it-ja.pdf`, web PDF, `.text.md`, all 8 cards at half
scale + P1-top / P8-bottom full-scale crops). Italian target content is
frozen from core-it (round-3 FINAL, 0 issues); this round checks the
Japanese explanation layer I wrote and the rendered assembly.

## 1. Dates (verified with `date -d`, Europe/Rome)

- 11 Dec 2026 Friday — «Sarà Sanremo» / cast announcement ✓
- 13 Dec Sunday — derby Lazio–Roma ✓
- 16 Dec Wednesday — Dunesday in Italy ✓
- 17 Dec Thursday — Özpetek film ✓
- 18 Dec Friday — US Dunesday, autotrasporto strike ✓
- 19 Dec Saturday — Roma–Juventus, Ballando final ✓
- 3 Dec Thursday — X Factor final ✓
- 6 Jan 2027 Wednesday — Mercatino closes ✓
- 7 Jan 2027 Thursday — tregua ends ✓
- 16–20 Feb 2027 Tue–Sat — Sanremo 2027 ✓
- 30–31 Dec 2026 Wed–Thu — manovra deadline ✓
- 25 Dec 2026 Friday — Natale (P7 NEXT WEEK) ✓

## 2. Numbers in the Japanese notes (vs the Italian source strings)

Spot-checked every number-bearing note against its Italian original
(full list in `map.json`): 17,8 miliardi → 178億; 216 euro → 216ユーロ;
74 euro → 74ユーロ; 6.558 emendamenti → 6,558件; Lazio 36 / Roma 33 /
Como 29 / Juventus 24 / Frosinone–Inter 4–4 / Bologna–Roma 1–0;
100 punti bonus; 2,5 miliardi → 25億; 26 miliardi; deficit 3,4% PIL;
144.028 presenze (P3 article, not a note); 26% riscaldamento. All match.
No number was re-derived; all are translations of the core's Italian
notes, which are round-3 FINAL.

## 3. All 150 keys

- Three-way check (`three_way_check.py`, scratch): (a) registry keys vs
  core 150/150; (b) keys printed in the rendered print PDF P8 answers
  region 150/150 (PyMuPDF word extraction); (c) key-in-article 150
  checked, 0 missing.
- `p8.py extract`: noted set 150/150 on both core and edition SVGs.
- `p8.py compare`: CLEAN, missing=[], extra_count=0, keydiff=[150]
  (Q150 only — the W50 it-ja precedent: the open-question key parses
  differently because the type label was translated, so the renderer
  uses the dash form; the W50 it-ja KIT records the identical
  keydiff=[150] as informational. The full key text is printed
  verbatim on the card, verified visually and in the PDF text.)
- Model text: 87 words (run.py), bridge + note agree ("87 語").

## 4. Japanese layer — fresh-eyes re-read

- Re-read all 225 map entries (Italian old → Japanese new) after the
  build: no mistranslation, no dropped fact, no wrong date/number.
  Two shortenings made for the P8 flow (10 note strings, 11 key
  occurrences) preserve meaning (e.g. "フォンタナは12月3日木曜日、
  Xファクターで優勝した。" keeps the X Factor fact).
- One false alarm checked and cleared: the P7 FRASI gloss looked like
  "ファクターで優勝する" at half scale, but the SVG run list shows
  the "X" is present as its own run ("Xファクターで優勝する") —
  verified in the SVG text elements and in the P8-bottom crop
  (key 65 prints "Xファクターで優勝した。").
- Terminology is consistent across the edition: デューンズデイ,
  Xファクター, サンレモ, セリエA, 予算法案 (manovra), 13か月目 /
  tredicesima, クリスマス休戦 (tregua).
- No ASCII double quotes in ABSTRACT.txt; single line; practice
  framing ("150問の練習と解答"), never news framing.

## 5. Cards — 8/8 visually inspected

- P1: masthead/kicker clean; word-of-week sub-para 2 lines, clear of
  the image row; quiz 1–10; IN BREVE; footer.
- P2: E TU? box (4-line Japanese para) fits with space below; LO
  SAPEVI?; LA TREGUA strip; exercises 11–28; footer.
- P3: E TU? box (3-line para) fits; I 23 BIG (TO-FILL) boxed;
  Mina photo + caption; exercises 29–46; footer.
- P4: E TU? box (1-line para, tight 7/7 gaps) ends clear of the
  schedule-table title (box ≈1135.95 vs title y=1140) and first row
  (y=1156); classifica chart; TO-FILLs in article text; footer.
- P5: E TU? box (2-line para) fits; I GIOVANI IN NUMERI; IL PIANO
  DELLA SETTIMANA; exercises 65–82 incl. Vero o falso stems
  (Italian stems kept, instr 正誤判定); footer.
- P6: bridge note on the Dec-16 vote (TO-FILL) reads correctly;
  chart + I NUMERI DELLA MANOVRA; exercises 83–100; footer.
- P7: three grammar columns + glosses; Manzoni slot; ERRORI TIPICI
  (4, Japanese notes); LA PAROLA sub-note; LETTERE disclosure in
  Japanese (VOL.9); FRASI DELLA SETTIMANA (8, Japanese glosses +
  Pagina n); LA PROSSIMA SETTIMANA (VOL.9); footer.
- P8: exercises A–H; model text (87 words); Vermeer image + caption;
  RISPOSTE header + note; answers 1–150 in 4 columns; last key 150
  baseline y=2468.8 (SVG) with a clean gap to the footer rule;
  full-scale bottom crop read end to end — all keys legible.
- No overflow, overlap, or footer intrusion on any page.
  Occlusion audit 0 flags; spill sweep 0 SPILL.

## 6. Gates (re-verified on the final artifacts)

- run.py TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE; by level
  A2 46 / B1 71 / B2 33; by page 10/18/18/18/18/18/12/38.
- checks.py PASS (footer + page lines 8/8, instr counts
  56/7/3/4/3/1, no leftover Italian labels, no internal labels).
- freeze baseline 8/8; freeze diff adjudicated (added CJK 3639 chars,
  added Latin 256 — all fragments of translated explanation strings
  or re-split furniture; removed strings all explanation-layer).
- pdftotext print vs web plain + layout byte-identical (50,129 B).
- D2 spaced junctions: 73 measured + 9 verified by hand, minimum ink
  gap 0.604 pt (> 0; same range as the W50 it-ja baseline 0.32–1.43).
- P8 minimum font size 9.75 pt (PyMuPDF, print PDF).
- TO-FILL: 8 nodes, all boxed/unfilled, all from the core (see KIT).

**Verdict: FINAL — 0 issues.**
