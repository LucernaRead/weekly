# Proofread round 1 (builder self-proofread) — 2027-w01-zh-tw-ja

Scope: full visible text (text.md), all 8 cards visually, all 150
answer notes against core keys/facts, furniture/badge/footers,
TO-FILL inventory, dates/weekdays (date -d Asia/Taipei), image
captions vs pictures, CJK boundary glyphs, kinsoku line starts.

Findings fixed during the round (each rebuilt + gates re-run):
1. P7 B1 head HEAD TOO WIDE → shortened to 入試のことば.
2. P2/P5 caption credits wrapped under the next box (occlusion
   COVER ×4) → credits shortened; occlusion re-run 0 flags.
3. P8 page separator ― not parsed by p8.py → — nページ —;
   answer dash likewise; p8 compare CLEAN 150/150.
4. checks.py simplified scan flagged Japanese 国/学 → scan
   restricted to TC-face runs (W53 method); SIMP_ONLY_HITS [].
5. P3 band 文化　文化 and P6 數字一覽　数字一覧 read as duplicates
   → カルチャー / 数字で見る.
6. P7 quote page refs （nページ） digit glued to bracket →
   （第nページ）.

Verified clean in final round: core layer verbatim (freeze
baseline 8/8; removed CJK 41 furniture only), P6 sync sentence
verbatim, TO-FILL 31 verbatim with no dependent answers, badge
pairing visible P1 + footers, Japanese explanation native
throughout (English residue only proper nouns/TO-FILL), word
entries carry Japanese definitions, TC+JP faces in pdffonts,
kinsoku line-start 0, no overflow/overlap/tofu on 8 cards,
pdftotext print=web byte-identical.

Conclusion: builder round 1 zero remaining problems. Not
self-certified FINAL; independent proofread required.
