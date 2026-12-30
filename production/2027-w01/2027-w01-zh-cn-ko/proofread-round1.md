# proofread-round1 — 2027-w01-zh-cn-ko (builder self-proofread, not FINAL)

Scope: full Korean explanation layer (masthead badge, band subtitles,
glosses with Korean definitions, word cards, instructions, And-you
boxes, error clinic, golden phrases, P8 answer notes 1–150 via registry
dump), furniture, ABSTRACT; core Chinese checked against core via
freeze diff (added Han 0, removed Han only badge line + re-wrapped
fragments); all 8 cards viewed full-size including CJK↔Latin/digit
junctions; dates/weekdays `date -d` Asia/Shanghai.

Findings fixed during build:
1. P6 byline left in English (B2 variant missed by map) — translated.
2. P1 headline flow overflow (Korean gloss/date prefixes longer) —
   gloss shortened, date prefixes to 1월 5일(화) form; zero warnings.
3. Hangul junction ink overlap: seam scan 300 negative gaps with the
   W53 svglib — ported ja-ko D2c/D2d + KR kern-off measurement;
   re-scan 690 junctions, min 0.85 pt, 0 negative; cards re-checked.

Checked clean: Korean word spacing throughout, 해요체 register,
여러분은요? consistent, gloss headwords all occur in body text,
answer notes match keys (p8 CLEAN, keydiff []), TO-FILL 7 items /
8 occurrences verbatim with due dates, no answer depends on them,
badge pairing visible P1 masthead + all footers, pdffonts SC+KR only,
print/web pdftotext byte-identical 52,938 B, occlusion 0 flags.

Retained: photo credits keep photographer names + CC0 (Wikimedia
Commons); pinyin kept beside headwords; 여러분은요? per W53 zh-cn-ko.

Conclusion: builder round 1 zero remaining findings. Not FINAL —
independent proofread still required.
