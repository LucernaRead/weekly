# Proofread round 1 (builder self-proofread) — 2026-w53-en-ru

Scope: full text export P1–P8 read; all 150 answers checked against the
articles, chart and registry; Russian explanation layer read in full (glosses,
bridges, instructions, notes, captions, furniture); all 8 cards visually
inspected, Cyrillic spacing crop-checked (P1 caption, P1 word of the week).
This is NOT a FINAL certification.

## Findings and fixes

1. P8 keys flow overflowed (ended y=2664, bottom 2560) — Russian printed
notes longer/wider than core. Shortened 45 printed notes (paraphrase note
"единственно верного ответа нет", cloze/chart/correct/golden/MCQ notes);
keys now end 2512/2560. Note print-status (12-char threshold, pages 1–7)
unchanged; note-set still 73 = core.
2. boxtitle_check 1 DEFECT: P1 practice-data line over by 32.5px — shortened
to "столбцы — относительный интерес,". Re-check 0 DEFECT.
3. P5 section D bridge left in English ("Rewrite in the present
continuous…") — translated to Russian.
4. Q112 answer note left in English ("New Year's Eve is Thursday") —
translated ("канун — четверг"). Registry scan confirms remaining non-Cyrillic
notes are arrow/match language-neutral notes only.

After fixes: whole issue rebuilt, re-rendered under the shared lock
(available 1,102 MB, own lock released), font_dedup on print (988,567 B),
all gates re-run green (freeze baseline 8/8 + diff CJK 14 all U+3000, p8
CLEAN keydiff=[], occlusion 0, boxtitle 0 DEFECT, spill 0, style rc=0, edge
0 TOUCH/0 NEAR, pdftotext print/web byte-identical 56,388 B). P5 card
re-viewed after fix.

## Checks with no findings

- English body/stems/keys frozen: freeze diff removed strings are explanation
layer only; p8 keydiff=[] incl. Q139 key verbatim from core content8.py.
- Gloss terms all occur in body text (countdown, fireworks, vantage point,
resolution, challenge, bank holiday, Hogmanay, the bells, first footing,
ceilidh, fixture, transfer window, quarter-final, comeback, tie, vineyard,
honour, citation, medal, service).
- Dates/weekdays verified with date -d (Europe/London): Dec 21 Mon, 25 Fri,
26 Sat, 28 Mon, 29 Tue, 30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon,
5 Tue — all as printed. Russian forms: 31 декабря, 1 января, 13:00, 21:00,
5:46, 1 157.
- Golden sentences each occur exactly twice in the text export.
- TO-FILL sequence identical to core (T1/T2, T7, T2, T1, T6/T7, T3/T4, T5,
T8); no answer depends on a TO-FILL result; nothing pre-filled.
- No US-news framing, no internal-structure semantics in reader-facing text.
- Captions match images (Sky Tower above trees; English Bay old postcard;
Edinburgh Castle above Grassmarket; Alexandra Palace; Sydney summer sky,
bridge at edge; Samuel Johnson portrait).

Final round: zero issues found. Independent proofreading still required.
