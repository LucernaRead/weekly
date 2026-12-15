# Proofread round 1 (builder self-proofread) — 2026-w52-ja-zh-cn VOL.9

Date: 2026-12-15. Builder self-check only; **not FINAL** — a full
independent proofread round is still required (SOP §8). This
edition is byte-identical in sources/SVG/text to core-ja
(round-4 FINAL), rebuilt and re-rendered in its own directory.

## What was checked

- Full visible text read page by page (`2026-w52-ja-zh-cn.text.md`,
  exported from source literals, byte-identical to core) against
  all 8 cards viewed full-size: Japanese spelling/particles,
  Chinese explanation layer, gloss words present in page text,
  contents/cross-references （2面・4面， 3面， 7面）, level badges,
  footers （第N版／共8版）, captions/credits (CC0 microphone,
  osechi, Kiyomizu-dera, Tokyo Tower). No overflow, overlap,
  footer intrusion or wrong-glyph spots; p6「約 2.7倍」and
  p7「作文は 8面です」junctions clean (4× supersample).
- Explanation layer Simplified Chinese native: 優勝→冠军，
  風物詩→季节的风物， 冬至→一年中白天最短的一天，
  男女各58校→男女各58所学校， 品目→12月涨价167个品目，
  〜までに→表示期限要用「までに」. Traditional-looking
  characters in sources are Japanese core words/proper nouns
  （東京會舘， 門真市， 木原龍一 etc.); no Traditional residue in
  glosses/notes/furniture/ABSTRACT.
- Registry: TOTAL 150 continuous (10/18/18/18/18/18/12/38;
  A2 48/B1 75/B2 27), dump_reg Q31 key A with note
  「红白共42组出演（红组21组＋白组21组，特别企画2个另计）」
  matching P3 body 紅組21組・白組21組＋特別企画2つ and P8
  printed answer 31. A. Arithmetic spot-checked:
  45,473/218,570=20.8%, 45,473/17,076≈2.7倍， 167 vs 217,
  20,368, 4,144≈4倍， 約5.6億 vs 約7.5億 ≈25%減.
- TO-FILL exactly 5 (P1 M-1 champion, P3 紅白曲目， P4 フィギュア
  優勝者， P4 駅伝優勝校， P4 天皇杯結果） in text.md, SVG and
  pdftotext; no invented winners/quotes/polls/letters; reader
  letter labelled editor's example + disclosure in Japanese and
  Chinese. No international politics.
- Dates/weekdays `TZ=Asia/Tokyo date -d`: Dec 20 Sun, 21 Mon,
  22 Tue （冬至）, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu — all printed weekdays agree.
- Mechanical gates: freeze baseline 8/8 byte-identical, diff
  --strict-cjk added CJK 0; p8 compare CLEAN 150/150 note-set
  equal, keydiff []; occlusion_audit selftest OK 0 flags;
  boxtitle 0 DEFECT (35/490); spill 0 SPILL (145 OBSERVE);
  ja-core-checks PHRASE=1×8, kinsoku [], TO-FILL=5, VOL.9=10,
  VOL.8=0; pdftotext print=web 51,255 B identical; 8 pages
  both PDFs; pdffonts JP+SC dual-layer both PDFs; web q80
  render diff mean 0.000069 / max 0.000187 ≤0.0005.
- ABSTRACT.txt Simplified Chinese single line, no ASCII double
  quotes, topics/VOL.9/A2–B2/150题 true to the issue.

## Result

Zero issues found in this builder round. Not self-certified
FINAL; independent proofread required before FINAL.
