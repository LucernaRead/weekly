# WEEKLY-KIT — 2026-W52 en-ja (The Lucerna 英語週刊 VOL.9)

English core frozen from core-en FINAL; Japanese explanation layer only.
Week 2026-12-21–27. Headline: "Boxing Day: One Day, Four Countries"
(England/Australia/New Zealand/Canada). 8 pages, 150 exercises
(P1 10 / P2 17 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 39;
A2 60 / B1 68 / B2 22), MODEL 90 words, P8 noted set 75/150.
Types: 選択問題45 文の完成33 言葉のマッチング20 書き換え16
ゴールデンセンテンスの空欄8 空欄補充8 グラフ読解6 対話5 間違い直し4
言い換え4 ライティング1.

## Core (core-en FINAL, recomputed, match core KIT)
- text `0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b` 55,236 B
- print `cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de` 802,322 B
- web `90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c` 352,405 B
- ABSTRACT `73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3` 439 B

## Edition deliverables (measured)
- `2026-w52-en-ja.text.md` `d3640e6b9600f85847b9fbdceb936af249145ee0e8c2f24f4f14b5982734973f` 57,987 B
  first line: `# The Lucerna — 英語週刊 VOL.9 (2026-W52, 21–27 December 2026)`
- `The-Lucerna-VOL9-en-ja.pdf` (print) `b90090e2d97349dbdb3e23e207a26f638342e4b7338f457618ffd810a39e4b56` 940,466 B
- `The-Lucerna-VOL9-en-ja.web.pdf` (web) `3054908691429ffd31673d0443d9fd39e6915e785d4df839fa0b15041e2f1f32` 749,456 B
- `ABSTRACT.txt` `74cd784ce69867eff91130eaa12ef3854c7ad147529028034181fdb9b8d8f145` 583 B
  (Japanese, single line, no ASCII quotes)
- sources (run.py, content12/34/56/7/8.py, bslib4.py, svglib.py,
  dump_reg.py, render.py), assets/ (6 JPG + lucerna-moth.svg),
  svg/ 8 files, cards/ 8 PNG (9,604,544 B total).

## TO-FILL (7 markers, verbatim from core; no answer depends on them)
T1 x2 (P1/P3 Christmas Number One), T2 x2 (P1/P4 Premier League scores),
T3/T4 (P4 Test + Sydney-Hobart), T5 (P5 Canada v Switzerland),
T6 (P5 darts round 3). grep TO-FILL: text.md 7, print text layer 7,
web text layer 7.

## Gates (all green, measured)
- run.py TOTAL 150, MODEL 90, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX
  warnings; P8-keys ends y=2552/2560, P1-headline 1828/1828.
- Freeze baseline 8/8 byte-identical + core integrity; freeze diff added
  CJK 2,721 chars (Japanese layer, expected), added Latin 122 strings
  (run fragments at CJK boundaries — adjudicated as expected, cf. de-ja).
- P8 compare CLEAN: noted 75/75, missing=[] extra=0 uncertain=[]
  keydiff=[] (Q150 key restored to frozen English
  "open question — see the writing box; model text in the box";
  note stays Japanese 内容ポイントで採点).
- Occlusion 0 flags (selftest 6 classes fired); boxtitle 22 titles /
  262 body lines / 0 DEFECT / 0 OBSERVE / 0 marginal; spill 36 boxes /
  149 candidates / 0 SPILL / 149 OBSERVE.
- SVG fonts: Newsreader 1996, Noto Sans CJK JP 552, Noto Serif CJK JP 191,
  UnifrakturMaguntia 1 — JP face only, no SC/TC/KR.
- Golden sentences each occur exactly twice in text.md; no adjacent
  duplicate words; weekdays verified (Dec 21 Mon, 22 Tue, 25 Fri, 26 Sat,
  27 Sun, 28 Mon, 31 Thu, Jan 3 Sun, Jan 5 Tue, Europe/London).
- Qualifiers preserved (e.g. 約2490万台), person consistent
  （あなた/〜しましょう, no 君）, CJK-Latin junctions checked on cards.

## Takeover fixes (predecessor killed by restart drain)
Translated remaining explanation layer: 6 image captions (Sydney,
Stonehenge, Rialto Montreal, Wembley 1923, Alexandra Palace,
Samuel Johnson), P1 date line, word-of-week gloss, golden-sentence
attribution, P8 page separators, Dialogue=対話, Paraphrase=言い換え.
Restored Q150 key to frozen English (was translated; keydiff was [150]).
Repaired garbled P8 notes while preserving core print/no-print status
(rule: pg==8 or len(note)<=12 or type in 間違い直し/グラフ読解）.
Render driver rewritten to q80-first (predecessor used web q85
preemptively).

## Render record
Lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`, atomic mkdir
+ owner.txt, released own only, never touched others'. Extreme
contention + repeated VM restarts killed several own drivers; one claim
released because avail 406MB < 500MB gate. Final claim 2026-12-15
11:32 UTC avail 927MB; mid-render the lock owner changed to another
agent (owner mismatch on release — their lock left untouched).
Inside lock: render.py (cards + print raw 10,929,477 B), webpdf.py
(web raw 1,666,098 B, 47,372 text bytes, families Newsreader /
Noto Sans CJK JP / Noto Serif CJK JP / UnifrakturMaguntia).
Outside lock: print flate_to_jpeg q80 -> 7,332,637 B -> font_dedup ->
940,466 B; web flate_to_jpeg q80 -> 749,456 B (q85 not needed).
- Render diff raw vs final (PyMuPDF 100dpi mean-abs): print worst
  0.000187 mean 0.000085; web worst 0.000293 mean 0.000165 (<= 0.0005).
- pdftotext print vs web byte-identical (47,372 B), also identical to raw.
- pdfinfo both: 8 pages, 1462.5 x 2025 pts.
- pdffonts: Newsreader, UnifrakturMaguntia, Noto Serif/Sans CJK JP only,
  all embedded/subset/unicode.
- Min font: P1-P5/P7 11.62pt, P6 12.75pt, P8 11.25pt; P8 last bbox
  bottom 1971.7/2025 pt (above footer).
- All 8 cards viewed: masthead/kicker/badge, Japanese captions/glosses,
  no overflow/overlap/footer intrusion, JP glyphs, images correct
  (Sydney bridge+city, Stonehenge, Rialto, Wembley 1923, Ally Pally,
  Johnson), P8 keys above footer, box titles/right edge clean.

## Repro
Python `/home/hatch/workspace/weekly-git/tools/venv/bin/python`;
run.py -> dump_reg.py -> export text; render.py + tools/webpdf.py
under render lock with avail >= 500MB; flate_to_jpeg q80 both,
font_dedup on print after q80.

Status: builder self-pass complete (proofread-round1.md); NOT FINAL —
independent proofread still required. No insert/commit/push done.
