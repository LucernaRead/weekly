# Self-proofread — W51 zh-tw-ko build 8 cascade fix (Hi-Life 12/1 + spoonbill 1/4)

Date: 2026-12-08. Fix agent: cascade-zh-tw-ko-dec08. Scope: the two
core-inherited defects ported from core build 9, in-edition only. Core
files untouched. This is a SELF-proofread of the rendered build-8
product — **0 issues**. It does NOT self-certify FINAL; independent
re-proof (SOP §8) is the coordinator's separate dispatch.

## What was read

- Print PDF text layer (`print8.txt`, 883 lines, byte-identical to the
  web PDF text layer): P5 福袋 article + fiche + exercises, P6 spoonbill
  article + gloss + fiche + exercises, P8 spoonbill MCQ + all three
  changed keys (90, 97, 128), P7 VOL.9 preview line.
- SVG text layers (p5/p6/p8) + source greps for every changed string.
- KIT §6 gates re-run from scratch (see FIX-LOG §"BUILD 8").

## Fix 1 — Hi-Life 福袋 on-sale date 12月9日 → 12月1日: VERIFIED

- P5 article: 「萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。」
  Korean gloss: 「라이프마트 2027년 양의 해 럭키백은 12월 1일 판매 시작」
  (the gloss wraps across two lines in the PDF text layer; the date
  itself is intact on the first line).
- P5 fiche: 「開賣：12月1日，一袋249元」.
- Print text: 「12月1日開賣」 ×1 (article; the fiche reads 「開賣：12月1日」,
  a different word order), 「12月9日開賣」 ×0 in print, web, SVG and
  export. Korean 「12월 1일 판매 시작」 present in the SVG text layer.
- NOT changed, verified intact: registration
  「序號登錄12月9日到2027年2月17日」 ×1, draw 「2027年2月19日開獎」,
  WTT finals 「12月9日到13日」 (content34, a different fact).
- No other 福袋 date anywhere in the edition carries Dec 9 as the
  on-sale date (whole-edition grep).

## Fix 2 — Spoonbill fraction 三分之一 → 四分之一: VERIFIED

- P6 article: 「全球約四分之一的黑面琵鷺選擇在台南過冬。」
  Korean gloss: 「전 세계 저어새의 약 4분의 1이 타이난에서 겨울을 난다。」
- P6 fiche: 「黑琵：全球約四分之一在台南過冬」.
- Ex. 90 (P6 B2 單選): key **C**, note 「전 세계 저어새의 약 4분의 1이
  타이난에서 겨울을 난다.」; options unchanged (B. 三分之一 stays as a
  distractor).
- Ex. 97 (P6 B2 完成句子): key **四分之一**, same Korean note.
- Ex. 128 (P8 B2 單選): key **C**, same Korean note; options unchanged.
- Print text: 「四分之一」 ×5 (article, P6 option C, fiche, P8 option C,
  key 97), 「三分之一」 ×2 — both are the B distractors in the two
  MCQs, nothing else. Korean 「4분의 1」 ×4 (gloss + 3 key notes),
  「3분의 1」 ×0. MCQ key balance now A 27 / B 25 / C 27 (registry).
- Facts: 2026 census (HKBWS, released Mar 20, 2026): global 7,746,
  Taiwan 4,719, Tainan 2,034 → 2,034 ÷ 7,746 = 26.3% ≈ 四分之一.
  The 1/3 figure is the superseded 2025 census (2,439 ÷ 7,081 = 34.4%).
  (Per core build 9 FIX-LOG; this agent did not re-fetch the sources —
  the cascade brief and the core's verified fix are the authority.)

## No regressions

- 冬至: 「冬至12月22日」 ×1 in print/web text; 「冬至12月21日」 ×0
  everywhere (source, SVG, PDF text, export — export stores it
  per-character: 下週：冬至 / 12 / 月 / 22 / 日, same as build 7).
  「平安夜8年最大滿月12月24日」 ×1, untouched.
- P8 key-52 D2 guard: gap **2.37 pt** in BOTH PDFs (T ink ends 463.2 pt,
  홍 starts 465.6 pt, space glyph present); `WTT 홍콩` ×2,
  `WTT홍콩` ×0 in the print text layer. P8 SVG `홍콩` x = 620.8,
  unchanged.
- P8 last baseline MEASURED from PDF span origins: min 106.5 pt,
  max 1968.0 pt — identical to build 7. Font minima per page
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt,
  0 spans below 9.75 pt — identical to build 7 and the core.
- Only p5, p6, p8 SVGs changed vs build 7; p1–p4, p7 byte-identical.
- No other text changed: print/web pdftotext byte-identical (98,932
  bytes each); freeze diff vs core adjudicated PASS with totals
  identical to build 7 (5,039 added CJK, all Hangul, 408 distinct;
  54 added Latin strings).

## Open items (not defects)

- P2 weather box TO-FILL (fill round's item, untouched).
- Independent proofread round (SOP §8) is the coordinator's dispatch.
