# Proofread round 1 (builder self-check) — 2026-w53-it-en, VOL.10

Date: 2026-12-21. Scope: SOP + fan-out brief read in full; core-it
KIT, trend-it.md and W52 it-en KIT read; all 8 cards visually
inspected page by page; text export read; all 150 answer keys
compared with the core registry; English explanation layer read
through (glosses, instructions, captions, P8 notes, furniture);
weekdays verified with `date -d` Europe/Rome; mechanical gates run
by me (see WEEKLY-KIT §6). This is a builder self-check only — NOT
FINAL; a fresh full independent proofread round is still required.

## Finding fixed
1. P8 exercise 150 instruction still read «Scrivi» (Italian) in the
   first render. Fixed to «Write» in source, whole issue re-rendered
   under the render lock, PDFs re-compressed q80, all gates re-run
   green (values in WEEKLY-KIT §6 are post-fix).

## Verified with no further findings
- Italian core layer frozen: freeze diff adjudicated (added CJK only
  U+3000 ×44; only removed string >90 chars is the P1 caption, which
  is explanation layer); registry keys identical to core except the
  no. 150 open-task label; p8 compare CLEAN, keydiff=[].
- Explanation layer English throughout; Italian remains only as core
  text, quoted terms, gloss word lists and verb-form answer notes,
  mirroring W52 it-en. No «Nota», «Le risposte», «dominio pubblico»
  or Italian instruction residue in the text export.
- TO-FILL: 11 printed occurrences, grouped as WEEKLY-KIT §7's 8
  items; no result, cast, score, vote or lyric pre-written.
- Reader letters: editors' example with English disclosure on P7,
  promise rolled to VOL.11, as printed in the core; P2 solicits
  entries for VOL.11.
- Masthead/footer pairing badge visible: ITALIAN WEEKLY, TEXT IN
  ITALIAN, EXPLANATIONS IN ENGLISH (footer ×8, checks.py PASS).
- 8 cards: no overflow, overlap, footer intrusion or caption/image
  mismatch; captions match pictures with printed credits (PD/CC0
  per assets/CREDITS.md, as verified in the core).
- ABSTRACT.txt: single line, English, no ASCII double quote, names
  the issue's real themes, A2–B2, 150 exercises.
- Dates/weekdays as printed (28 Mon – 31 Thu Dec 2026; 1 Fri, 2 Sat,
  3 Sun, 5 Tue, 6 Wed Jan 2027; Sanremo 16 Tue – 20 Sat Feb 2027).

## Gates (post-fix, 2026-12-21)
run.py TOTAL 150 zero warnings; checks.py PASS; freeze baseline 8/8;
freeze diff adjudicated as above; p8 extract 150/150, compare CLEAN;
occlusion_audit 0 flags; boxtitle 0 DEFECT/0 OBSERVE; spill 0 SPILL
(99 OBSERVE adjudicated); pdftotext print vs web byte-identical
(plain 52,025 B, -layout 113,848 B); q80 text unchanged, render
diff worst print 0.000070 / web 0.000266; P8 min answer font
9.75 pt, last answer baseline 1911.7 pt.

Verdict: builder self-check complete, ready for independent
proofread. Not self-certified FINAL; nothing published.
