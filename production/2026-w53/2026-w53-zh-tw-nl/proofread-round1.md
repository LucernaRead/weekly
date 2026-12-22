# Proofread round 1 (builder self-proofread) — W53 zh-tw-nl VOL.10

Builder self-check on the rendered product (8 cards viewed page by
page + SVG/text layer + both PDFs). Not self-certified FINAL;
independent proofread still required. TO-FILL markers are by design
(24, identical to core per page/order/date) and not findings.

## Full-round checks

- All visible text, 8 pages, read on the cards: Traditional Chinese
  core frozen verbatim (freeze baseline 8/8 byte-identical, diff
  added CJK = 0); Dutch explanation layer throughout, no residual
  English gloss (grep for Notes/Fill in/Did you get it/Over to
  you/Photo/Public domain clean in source and SVG).
- Dutch layer: de/het, verb position, prepositions, Dutch
  date/time/decimal-comma conventions checked gloss by gloss and
  note by note; glossed words （倒數/拼假/散場/曙光/分流/躉船/收官/
  學測/試場/即場投票/公眾假期） all occur in the body text.
- All 150 answers re-checked against stems/body/chart via registry
  dump + p8 compare (CLEAN, keydiff=[]); writing item 150 key/note
  carry the "geen eenduidig antwoord" bridge; model 136 chars.
- Numbering continuous 1–150; by page 10/18/18/18/18/18/12/38;
  levels A2 44 / B1 74 / B2 32; MCQ balance A 27 / B 29 / C 23.
- Dates/weekdays verified with `date -d` Asia/Taipei: 2026-12-28
  Mon, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon,
  01-05 Tue, 01-22 Fri, 01-24 Sun, 02-25 Thu — all match print.
- Arithmetic spot-recomputed: 999−360=639; 13 min 14 s=794 s;
  30.900−29.500=1.400; 30.900−20.008=10.892; 106 min=1 h 46 min;
  28 Dec→22 Jan=25 days; 30 Dec→3 Jan=4 days; 31 Dec→3 Jan=3 days.
- Geometry: occlusion 0 flags, boxtitle 0 DEFECT, spill 0 SPILL,
  edge scan 0 TOUCH/0 NEAR, style rc=0 (P8 min 9.75 pt, badges
  138, no mismatch). P8 last answer baseline y=2542.16, margin
  37.84 px above footer band.
- Fonts: pdffonts TC faces only (print NotoSerifCJKtc/
  NotoSansCJKtc, web LucernaNoto*TC), no SC/JP; Traditional glyphs
  visually confirmed on cards （繁體/週報/臺北/躉船/叱咤）.
- pdftotext -layout print/web/raw stages byte-identical
  (104,623 B); render diff vs raw ≤0.000145 (gate ≤0.0005).
- ABSTRACT: Dutch single line, 578 B, no ASCII double quotes,
  exercise framework, VOL.10/A2–B2/150 oefeningen present.
- Excerpt seed recorded verbatim in KIT (zh-tw family).

## Findings

1. First run.py: 3 P7 heads too wide (Nieuwjaarswoorden / Drukte
   en examen / Twee woordenlijsten at 25 pt in 422.5 px column).
   Shortened to Nieuwjaar / Drukte / Twee lijsten (count-checked
   replacements), re-ran: zero warnings, TOTAL 150. Whole issue
   rendered after the fix; all gates above are on the final build.

No other findings. Retained as-is: palette extras in style_check
(chart/moth colours, identical set in core); print PDF >1 MB on
CJK subsets (as core); "shows" in two answer notes is standard
Dutch loanword usage.
