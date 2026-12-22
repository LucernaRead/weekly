# Builder self-proofread round 1 — 2026-w53-ko-zh-cn (VOL.10)

Date: 2026-12-22. Not FINAL; independent proofread follows.
Scope: SOP + fan-out brief read in full; core-ko KIT + round-4
independent FINAL; W52 ko-zh-cn furniture/ABSTRACT frame.
Full .text.md read page by page (1,143 lines), 8 cards viewed
in full, all gates re-run by me (logs in scratch-fanout-ko-zh-cn,
QC in its qc/, non-f names).

## Findings and fix

1. Q140 Chinese stem 「从周五到周日是三天连休。」 sat on the
   Noto Serif CJK KR face (11 Han glyphs, serif branch had no
   SC routing). Fixed in svglib.py (serif_sc class, count-
   asserted replace script): Han in serif runs now takes
   Noto Serif CJK SC. Rebuilt + re-rendered whole issue;
   per-glyph census Han-not-SC 0, Hangul-not-KR 0; SVG P1–P7
   byte-identical to core, P8 diff is that run's font-family
   only; freeze diff added CJK 0 / added Latin 0.
No other problem found.

## Checks

- Korean frozen: freeze baseline 8/8, diff zero drift
  (P8 +2/−1 strings = Q140 split only).
- Explanation layer all Simplified Chinese, qualifiers kept
  incl. source lines (P1 자료: 서울시·한국천문연구원…,
  P6 chart 행정안전부 공식 예상 / 연습 데이터가 아니에요,
  안내됐어요/보도됐어요 hedges, P5 저자들의 전망이에요.
  통계 사실이 아니에요, P6 예상은 실제와 다를 수 있어요,
  letters disclosure 编辑部示例信，非真实来信 + 郑重说明…顺延
  至 VOL.11). Traditional-only probe {}, no kana/cyrillic,
  no Korean explanation residue (Korean = core text, gloss
  headwords, captions as core).
- Chinese kinsoku scan 0 (scanner validated: it-zh-cn = 8).
- Answers three-way 150/150 (registry = P8 printed = core,
  keydiff []; no. 150 ✓ open task, model 161 chars).
  p8 note-set equality CLEAN 150/150.
- occlusion 0, boxtitle 0/0, spill 0 SPILL, check_core/
  check_gloss 0, P7 quotes 8/8 verbatim.
- .text.md internal-semantics grep all 0 (see KIT).
- Dates/weekdays Asia/Seoul date -d all match.
- pdftotext print = web byte-identical 50,343 B; TO-FILL 14
  in text.md/print/web, contexts as core.
- Excerpt verbatim vs donor ko-en/ko-it frontmatter,
  exercises=150 (recorded in KIT).
- 8 cards: no overflow/overlap/footer intrusion; images and
  credits as core; SC glyph forms correct.

Conclusion: builder self-check clean after the one font fix;
awaiting independent proofread. Not published.
