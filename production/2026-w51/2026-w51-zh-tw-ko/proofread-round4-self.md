# Self-proofread — W51 zh-tw-ko build 9 fix (Hi-Life 10-share mechanism split)

Date: 2026-12-08. Fix agent: cascade-fix-zh-tw-ko-10share-dec08. Scope: the
10-share mechanism error ported from core build 9, fixed in-edition only
following core build 10 (round-8 proofread FINAL, 0 issues). Core files
untouched. This is a SELF-proofread of the rendered build-9 product —
**0 issues**. It does NOT self-certify FINAL; independent re-proof
(SOP §8) is the coordinator's separate dispatch.

## What was read

- Print PDF text layer (`print9.txt`, 99,156 bytes, byte-identical to the
  web PDF text layer): P5 福袋 article + gloss + fiche, P6 spoonbill
  article/gloss/fiche/exercises, P8 spoonbill MCQ + keys 90/97/128,
  P7 VOL.9 preview line.
- SVG text layers (p5) + source greps for every changed string.
- KIT §6 gates re-run from scratch (see FIX-LOG §"BUILD 9").
- All 8 cards viewed in full (`cards/*.png`).

## Fix — Hi-Life 10-share mechanism split: VERIFIED

Source (re-verified first-hand by me, not taken from the brief):
applealmond.com/posts/334947 (crawled 2026-12-08 12:45 UTC):
L42 「抽獎分為「序號登錄抽大獎」及「開卡立即抽」兩種方式」;
L44–56 第一重 登錄序號抽 = 台積電股票1張 (2名) + 現金10,000元 (20名),
「這兩項大獎都必須在指定期限內完成抽獎序號登錄，並等到 2027 年 2 月
19 日統一抽出」; L58–76 第二重 開卡立即抽 = 台積電股票10股 (300名),
「與登錄序號抽出的整張台積電股票是不同獎項」; L250/L262 大獎開獎
2027/2/19 15:00; L306 Q3 「登錄抽獎的台積電股票大獎為每人 1 張
（1,000 股），共 2 名；開卡立即抽則有台積電股票 10 股，共 300 名」.
Two mechanisms, as briefed. (CTEE 2026-12-03 per core build 10 FIX-LOG;
not re-fetched — the applealmond source alone confirms the split.)

Changes (`content56.py`, mirror of core build 10):

- `:32` para (core build 10 verbatim): 「登錄序號抽台積電股票1張（2名，
  約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電
  股票10股（300名），當場揭曉。」 Print text: the full sentence reads
  across the wrapped -layout lines (「…登錄序號抽台積電股票1張（2名，
  約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電
  股票10股（300名），當場揭曉。」); 「及10股」 ×0 in print/web/SVG/export.
- `:34` Korean gloss: 「라이프마트 2027년 양의 해 럭키백은 12월 1일 판매
  시작, 한 봉지 NT$249, 한정 10만 봉지. 일련번호 등록 시 TSMC 주식
  1주(2명)와 현금 NT$10,000(20명) 추첨, 2027년 2월 19일 추첨한다; 카드
  개봉 즉시 TSMC 주식 10주(300명) 추첨.」 Cash as NT$10,000 (KIT §2
  convention: NT$ never 원). Print text reads the full gloss across
  wrapped lines. 「현금」「개봉」「즉시」「NT$10,000」 each ×1 in SVG p5.
- Fiche: 「現金獎：1萬元，20名」 added between 頭獎 and 二獎; 二獎 →
  「二獎：台積電10股，300名，開卡立即抽」 (wraps 「開卡立 / 即抽」 over
  two lines inside the box, as in core build 10); 「開獎：2027年2月19日」
  → 「登錄抽開獎：2027年2月19日」. Print: 「現金獎」 ×1, 「登錄抽開獎」
  ×1; bare 「開獎：2027年2月19日」 occurs only as the substring of the
  登錄抽開獎 line. The Feb 19 line now attaches to the registration
  prizes only — never to the instant 10-share prize.
- Fiche box 470 → 570 (`content56.py:119`, as core build 10 measured).
  spill_sweep: 0 SPILL. The box bottom sits clear of the footer; P5 card
  viewed: all six fiche lines + the Korean line inside the box.
- NOT changed, verified intact: `:33` registration
  「序號登錄12月9日到2027年2月17日，2027年2月19日開獎」 ×1; ex. 70
  (registry) 「福袋頭獎是什麼？」 key C 台積電股票1張 — 頭獎 is still
  1張; distractor A. 10股台積電 stays valid (a real instant prize, not
  the 頭獎); distractor B. 10萬元 stays valid (cash prize is 1萬元, not
  10萬元, and not the 頭獎); ex. 76 「福袋2027年___開獎。」 key 2月19日
  (registration draw date, correct); Korean fiche line
  「럭키백: NT$249, 10만 봉지. 1등: TSMC 주식 1주(2명). 추첨은 2027년
  2월 19일.」 — names only the top prize and its Feb 19 draw, stays true
  (same call as core build 10 for its English line). No exercise
  stem/option/key depends on the 10-share mechanism or the cash prize.
  NO key changed (p8 compare keydiff=[]).

## Record correction (documentation, not an edition defect): VERIFIED

- P8 spoonbill MCQ is ex. **128**, not ex. 122 (ex. 122 is the Monet
  ticket-price MCQ 「莫內展全票幾元？」, key C, unchanged). Fixed the
  "122" label in FIX-LOG §BUILD 8 (3 spots), WEEKLY-KIT §3.4/§5/§6
  (3 spots), and the build-8 self-proofread (2 spots). P8 card viewed:
  ex. 122 stem reads the Monet price question; ex. 128 stem reads the
  spoonbill question (B. 三分之一 distractor kept); key list shows
  122. C and 128. C. The independent round-3 proofread was NOT edited
  (it is the record that documented the mislabel).

## P5 cascade lesson — Korean notes re-grepped: VERIFIED

Whole-edition grep for 10股 / 10주 / 2月19日 / 2월 19일 / 현금 / 개봉 /
登錄序號 / 일련번호: the only Korean notes touching the mechanism are the
fixed `:34` gloss, the correct ex. 76 note (「럭키백은 2027년 2월 19일에
추첨한다」 — registration draw date), the fiche Korean line (top prize +
Feb 19 only, true), and ex. 70's note (「럭키백 1등은 TSMC 주식 1주다」 —
true). P8 Korean key notes about 福袋 state only the NT$249 price. No
stale wording left in any native-language note.

## Earlier core fixes intact (no regression)

- 冬至: 「冬至12月22日」 ×1 in print/web text; 「冬至12月21日」 ×0
  everywhere. 「平安夜8年最大滿月12月24日」 ×1, untouched. P7 card
  viewed: preview line 「下週：冬至12月22日、平安夜8年最大滿月12月24日、
  HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！」
- Hi-Life 福袋: 「12月1日開賣」 ×1 (article; fiche reads 「開賣：12月1日」);
  「12月9日開賣」 ×0. Remaining 「12月9日」 only registration Dec 9–Feb 17
  and WTT finals Dec 9–13 (both correct).
- Spoonbill: 「四分之一」 ×5 in print/web (article, P6 option C, fiche,
  P8 option C, key 97); 「三分之一」 ×2 — both are the B distractors in
  the two MCQs, nothing else. Korean 「4분의 1」 in gloss + keys 90/97/128.
- MCQ key balance (registry recount, 79 MCQs): **A 27 / B 25 / C 27** —
  unchanged from build 8; KIT §5 already said this and needed no fix.

## Gates (re-run from scratch on build 9)

- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
  by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1),
  zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py (edition-local): PASS — all 8 P7 quotes exactly 2×;
  SIMP_ONLY_HITS []; chart dots exact.
- freeze baseline 8/8 byte-identical; only p5 SVG changed vs build 8
  (p5 `3e5998d5…` → `c688b166…`; p1–p4, p6–p8 byte-identical).
- freeze diff --strict-cjk vs core build 10: rc=1, adjudicated PASS —
  TOTAL added CJK 5,052, all Hangul, 408 distinct, 0 non-Hangul; 56 added
  Latin strings, all Korean-note fragments. Delta vs build 8 (+13 CJK,
  +2 Latin) is exactly the new gloss words (현금/개봉/즉시/추첨/명/주/식/
  카드 + NT$10,000 + one more TSMC) — no other page moved.
- p8 extract 150/150, compare vs core build 10 CLEAN, keydiff=[].
- occlusion selftest OK, 0 flags. boxtitle 57 titles, 1605 body lines,
  0 DEFECT, 0 OBSERVE. spill 42 boxes, 212 candidates, 0 SPILL.
- Print/web pdftotext byte-identical (99,156 bytes each; build 8 was
  98,932 — +224 from the longer fiche/gloss). Font minima per page
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt, 0 spans
  below 9.75 pt — identical to build 8 and to the core.
- P8 last baseline MEASURED from PDF span origins (both PDFs identical):
  lowest key-content baseline **1917.5 pt** (key 117's note, 3rd column,
  9.75 pt) — identical to build 7/8 and to round-2/round-3 independent
  measurements (the brief's "1911.9 pt" occurs nowhere in the record).
  Footer rule 1947.0 pt, footer text 1968.0 pt — 29.5 pt clear.
- P8 key-52 D2 guard re-verified in BOTH PDFs (rawdict chars): T ink ends
  463.2 pt, 홍 starts 465.6 pt, **gap 2.37 pt, space glyph present** —
  exactly the build-6/7/8 value. `WTT 홍콩` ×2, `WTT홍콩` ×0. D2 scan:
  no `T홍` anywhere; all Latin↔Hangul abutments are the known legitimate
  ones (IMAX관, 는+NT$, etc.).
- Cards — all 8 viewed in full: p1-front, p2-life, p3-culture, p4-sport,
  p5-youth, p6-deep, p7-lang, p8-test — all in frame, no overflow, no
  overlap, no footer contact. P5 shows the split para/gloss/fiche with
  the 現金獎 line and the enlarged fiche box containing the Korean line.
  P2 weather box TO-FILL (待補) present as specified — the fill round's
  item, unchanged.

## Open items (not defects)

- P2 weather box TO-FILL (fill round's item, untouched).
- Independent proofread round (SOP §8) is the coordinator's dispatch.
