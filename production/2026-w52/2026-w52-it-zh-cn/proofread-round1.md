# Proofread round 1 (builder self-proofread) — 2026-w52-it-zh-cn

Date: 2026-12-14. Builder self-check only. **Not FINAL** — an
independent proofread round is still required before insert.

Scope: all visible text P1–P8 read in full (cards at full size +
`2026-w52-it-zh-cn.text.md`), Italian core against core-it, Chinese
explanation layer for accuracy and Simplified-only, all 150 answers
against stems/text/chart, numbering, contents/page references,
badges, dates/weekdays, TO-FILL verbatim.

## Findings

Two defects found and fixed before final render (build 2):

1. P2 gloss bridge wrapped with `。` at line start
   (`…不能缺少的。gli avanzi…`). Reworded to `缺不得。gli avanzi…`.
2. P8 writing bridge wrapped with `）` at line start
   (`写作主题（没有唯一正确答案），范文（95 词）在下面。`).
   Reworded to `写作主题没有唯一正确答案，范文（95 词）在下面。`.

After the fix: Chinese line-start punctuation scan 0 flags
(inherited Italian `·` option line-starts remain, as in core).
No other findings in this round.

## Checks recorded

- Italian layer: freeze diff removed strings adjudicated one by one —
  all are Italian explanation/furniture/captions/answer notes; no
  article, headline, stem, key, table or TO-FILL string removed
  (P8 model text rewraps only, `范文：` prefix). Registry vs core:
  page/level/key identical 150/150, keydiff [], types match rename
  map, notes changed 148/150 (85/86 arithmetic notes kept identical).
- Chinese layer: native Simplified rewrite, no Traditional
  characters found; glossed words occur in page text; answer notes
  rechecked against stems (facts, dates, grammar forms).
- Dates/weekdays re-verified with `date -d` Europe/Rome:
  21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu Dec 2026; 1 Fri, 2 Sat, 6 Wed, 7 Thu, 8 Fri Jan 2027.
- TO-FILL: 11 markers present verbatim (text lines 66, 174, 480,
  504, 508, 719, 722, 740, 773, 953, 1156).
- Visual: all 8 cards inspected at full size — no overflow, overlap,
  footer intrusion or caption defect; P8 answers end inside guide.

## Status

Self-proofread complete, 2 findings fixed. **Not FINAL.**
