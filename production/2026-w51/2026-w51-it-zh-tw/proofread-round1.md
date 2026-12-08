# Proofread round 1 (self) — 2026-w51-it-zh-tw

Italian target text, Traditional Chinese explanations. Fan-out of core-it
(round-3 independent proofread FINAL, build 4). Self-proofread against the
core: every SVG text line read (build 2, `svg-text.txt`, 2623 lines, P1–P8),
all 8 rendered cards visually inspected (build 3), all gates re-run.

## Final status: 0 issues

Issues found during the build were fixed and re-verified; none remain open:

1. **P1 word-of-week gloss overflow (build 1, LINEX).** The TC gloss wrapped
   to 3 lines; its last line (`週五。`, baseline 1867.5) was crossed by the
   row-B divider hline at y=1864 (occlusion audit 1 LINEX flag). Shortened
   the gloss to `「il Dunesday」：Dune與Avengers同日上映。義大利12月16日週三，美國12月18日週五。`
   (verified 2 lines). Build 2: occlusion 0 flags. Visually confirmed on
   the build-3 P1 card: gloss sits cleanly in its box, 2 lines, no divider
   crossing.
2. **P2 E TU? box untranslated in the first pass** (`__ETU_P2__` marker missing
   from the first apply script). Fixed with a follow-up script; diff vs core
   then showed only explanation-layer lines changed.
3. **D2 swallowed spaces on P8 (build 2).** True ink-gap measurement found
   7 space-boundary junctions at 0–1 px, all trailing-space runs ending
   `— ` (key 44 `—主語` crop-verified touching). Fixed by porting the ko D2
   pattern (+0.05 px/char extension) into the edition's `svglib.py`.
   Build 3 re-measured: 98 space junctions (excluding U+3000 heads), min
   gap 3 px, 0 at ≤1 px; key 44 crop-verified `— 主語` properly spaced.
   The 20 remaining `gap=0` rows are U+3000 band/masthead heads, crop-verified
   as scan artifacts (clear full-width gap visible, same as sibling it-zh-cn).

## Text-level check (build 2, all 8 pages read in full)

- TC explanations read correctly throughout: type labels (完成句子/單選/
  造句/判斷對錯/找錯誤/詞彙配對/寫作), bridges (`譯註｜…`), verb-form notes
  (Italian infinitive + `→` + form), match answers (`<term> = <gloss> (letter)`),
  band subtitles (Italian + TC gloss), heads (`LA NOTIZIA　頭條`,
  `ESERCIZI　第 N 版練習`, `E TU?　說說你自己`).
- Dates/weekdays verified against core and `date -d` (Asia/Taipei):
  Dunesday Italy Wed 16 Dec / US Fri 18 Dec; Özpetek Thu 17 Dec;
  Roma–Juventus Sat 19 Dec 20:45; Sanremo Big reveal Fri 11 Dec;
  Sanremo 2027 16–20 Feb; Serie A MD15 11–14 Dec; Manovra votes 16 Dec
  (TO-FILL); P7 FRASI glosses 17–18 Dec tregua, 11 Dec Big reveal.
- Note↔stem consistency checked on all 150 exercises; answer keys match
  the core (p8 compare CLEAN, keydiff=[]).
- Italian target text byte-identical to core: stems, keys, captions, bylines,
  articles, TO-FILL text untouched (freeze diff adjudicated PASS).
- TO-FILL: 8 printed markers, 5 items, all boxed/unfilled, no invented data.
- Footer/badge pairing on all 8 pages: `La Lucerna　義大利語週報 VOL.8　
  正文義大利語　講解繁體中文`, page lines `第{n}版／共8版`.
- No `2026-w51` / `W51` / `TODO` strings in SVG text; no leftover Italian
  type/instr labels or `Nota —` strings.

## Visual check (build 3 cards, all 8 viewed at full page)

- P1: masthead, headline, Dunesday article + word gloss, schedule,
  IN QUESTO NUMERO, IN BREVE, QUIZ LAMPO, dune image — clean, no overflow.
- P2: Caro Natale feature, LA FRASE PER RICORDARE, LA SETTIMANA SCORSA,
  LO SAPEVI?, E TU?, mercatino image, LA TREGUA DI NATALE, ESERCIZI — clean.
- P3: Sanremo, Özpetek, I 23 BIG (TO-FILL), IL CINEMA ITALIANO VINCE,
  IL PROGRAMMA, E TU?, Mina photo, ESERCIZI — clean.
- P4: Serie A, MD15 schedule table, LA CLASSIFICA, E TU? (head-only, as
  designed — no room for a TC paragraph), stadio image, ESERCIZI — clean.
- P5: Alex Fontana feature, IL PIANO DELLA SETTIMANA, I GIOVANI IN NUMERI,
  E TU?, concerto photo, ESERCIZI — clean.
- P6: Manovra feature, LA STRADA DELLA MANOVRA, LEGGERE I NUMERI, Serie A
  bar chart, I NUMERI DELLA MANOVRA, ESERCIZI — clean.
- P7: three grammar columns, ERRORI TIPICI, LA PAROLA, LETTERE DEI LETTORI,
  Manzoni portrait, FRASI DELLA SETTIMANA, LA PROSSIMA SETTIMANA — clean.
- P8: VALUTAZIONE E RISPOSTE, sections A–H, model text (87 words), lettera
  image, RISPOSTE key in 3 columns ending with key 150
  (`150. ✓ H 區範文（87 詞）`) — clean, inside the page; last key baseline
  measured from the print PDF: 1851.63 pt = 2468.84 SVG units (guide 2560).
- No overflow, overlap, missing image, or footer defect on any page.
- Print/web PDF text layers byte-identical (plain + layout); slim vs fat
  and deduped vs pre-dedup likewise.
