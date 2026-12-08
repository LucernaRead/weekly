# Self-proofread round 1 — 2026-w51-it-zh-cn

Builder self-check, 2026-12-08. Source: exported text (2026-w51-it-zh-cn.text.md,
150 exercises) + all 8 rendered cards viewed (build3). Print/web text layers
verified separately after render (see WEEKLY-KIT.md).

## Text read (all 8 pages)

- P1: masthead/kicker/footer Chinese furniture correct; 译注 box correct;
  LA PAROLA second para is the 2-line version, fits above the row-B hline.
  Quiz right side "读头版，选出正确答案　答案见第8版" correct.
- P2: E TU? Italian prompt + 3-line Chinese para, fits the box; 译注 boxes
  correct; ESERCIZI 第2版练习; match_set "把词和释义配对".
- P3: TO-FILL verbatim in article + I 23 BIG box; E TU? + 2-line Chinese para;
  bridges "用近过去时（passato prossimo）填空。" etc. correct.
- P4: E TU? header only (no Chinese para — col3 ends 1112.95, schedule table
  at 1140; deliberate, W50 precedent). Schedule/classifica tables Italian,
  verbatim. TO-FILL verbatim (MD15 results, MD15+Champions).
- P5: E TU? + 1-line Chinese para; 译注 box; 判断 labels; "用简单将来时
  （futuro semplice）填空。" correct.
- P6: 译注 boxes incl. the print-time votes note; bar chart + I NUMERI DELLA
  MANOVRA Italian (facts); TO-FILL verbatim (16 Dec votes).
- P7: three language columns Italian, 译注 boxes with Italian forms kept
  (futuro semplice / congiuntivo / se + congiuntivo → condizionale);
  ERRORI TIPICI Chinese notes; LA PAROLA "tredicesima = 十三薪。…";
  LETTERE editorial-example note; FRASI glosses Chinese; LA PROSSIMA
  SETTIMANA band correct.
- P8: exercises A–H Italian stems/keys; bridges Chinese; H 写作主题 bridge
  + "范文：" model text (87 words); RISPOSTE header + right side Chinese;
  keys 1–150 all present, page separators "— 第 N 版 —"; ex. 150 prints
  "150. ✓ H 区范文（87 词）" (type == "写作" fires — see FIX-LOG).

## Cross-checks

- Dates/weekdays re-checked with `date -d` (Asia/Shanghai): Mon 14 Dec,
  Tue 15 Dec, Wed 16 Dec, Thu 17 Dec, Fri 18 Dec, Sat 19 Dec, Sun 20 Dec,
  plus Thu 3, Sat 5, Sun 6, Mon 7, Wed 9, Thu 10, Fri 11, Sun 13,
  Fri 25 Dec 2026, Thu 7 Jan 2027 — all match the text.
- Numbers consistent across article/exercises/answers: 17,8 mld (+8,4%),
  216, 74, 57,4; Lazio 36 / Roma 33 / Inter 33 / Milan 33 / Como 29 /
  Frosinone 24 / Juventus 24; 36 − 33 = 3; 33 + 33 = 66; 23 Big, 24º
  Campione, 77ª edizione; 6.558 emendamenti; 26 mld / 157 articoli;
  144.028 presenze (Moretti first by presenze); 7.500 spettatori; 100
  punti bonus; 11 vittorie + 3 pareggi = 14 (Lazio unbeaten).
- TO-FILL: 8 markers, 5 items — Sanremo 23 Big list; Serie A MD14 Mon 7 Dec
  results; Champions MD6 8–9 Dec results; Serie A MD15 results 11–14 Dec;
  manovra votes 16 Dec. All verbatim/boxed, nothing invented.
- No Simplified text derived from any Traditional source (built natively;
  it-zh-tw edition never opened).

## Issues found and fixed in this round

1. D2 cross-script junctions: 10 of 102 Latin→CJK junctions read 0–1px on
   build1 cards. Viewed crops: genuinely swallowed spaces (e.g. "—主语",
   "= 逆转" on P8). Applied the ko D2 pattern (trailing-space runs advance
   by unkerned width) + a measured +0.05px/char margin (build3): re-measured
   true ink gaps — 102 junctions, min 3px, 0 at ≤1px; crop of P8 key 44
   visually confirmed ("— 主语" spaced). See FIX-LOG.md.
2. H bridge wrap: "写作主题（没有唯一正确答案），范文（87 词）在下面。"
   breaks after "词" with "）" on line 2 — readable, normal CJK wrap; left as is.

## Result

Round 1 PASS — no remaining defects found. Independent proofread to follow
(coordinator dispatch).
