# Builder self-proofread round 1 — 2027-w01-ja-es

Scope: full visible text read (source literals + text.md + P8
answers), all 150 keys checked against core (AST diff: only
#137–140 translation keys and #150 writing key differ, Spanish as
expected), Spanish notes checked against stems/core facts, dates/
weekdays verified with `date -d` Asia/Tokyo, all 8 cards viewed
page by page, mechanical gates run (see WEEKLY-KIT).

Findings fixed during build (source via map, whole issue
re-rendered): P4 FLOW OVERFLOW; P7 strict-CJK +1 U+3000; P7
frame-box title overflow +52.8 px.

Retained observations (not defects): a few gloss pairs wrap with
the Japanese headword at line end and Spanish gloss on the next
line (P1 官公庁 split across lines, P2 取引/松の内, P3 成年年齢,
P5 本番/応援, P6 契約/範囲); P7 error-clinic "-te" wraps alone.
All readable, no overflow/overlap; gates green.

Spanish layer check: explanation layer fully Spanish (glosses,
notes, furniture, footer, ABSTRACT); Japanese core byte-preserved
(freeze strict-CJK added = 0, golden phrases PHRASE=1 ×8,
TO-FILL 7 verbatim). No Chinese explanation residue found in
sources, text.md or pdftotext output.

Conclusion: builder self-check zero remaining defects. NOT
self-certified FINAL — independent full proofread required
(SOP §8), and the 7 TO-FILL bridges must be filled after their
events with a full re-proofread before publication.
