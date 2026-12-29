FINAL
# proofread round 2 (independent) — 2027-w01-ko-pt, VOL.11

Scope: full read of all visible text (P1–P8, text.md + cards + PDF text),
all 150 answers re-derived against stems/body/chart, facts/dates rechecked,
8 cards viewed, mechanical gates re-run by me. Builder conclusions not used
as evidence. No file changed except this report; no git.

## SHA (recomputed, all match dispatch)
- core text 18286ecc…0362b (core-ko text.md, verified)
- text 84738bb4…670b / 40,421 B
- print 20e500da…e186 / 666,970 B
- web f44312aa…d065 / 1,212,543 B
- ABSTRACT e7dbcaa9…bcac / 509 B

## Content
- Korean core byte-identical to core except adjudicated Q137–139 PT keys,
  Q140 PT→KO stem, masthead pairing badge (text diff vs core inspected
  line by line; only explanation-layer lines differ).
- Portuguese layer (EU-PT: comboio, prémios, facto, registo, desporto):
  spelling/accents/agreement clean; glosses all occur in body
  (check_gloss 0 fails, check_core gloss 0, P7 quotes 8/8 verbatim,
  orphan 0); 0 Han, 0 U+FFFD, no leakage strings.
- Answers 1–150 all correct incl. matching sets, past forms, sentence
  building, Q137–140 translation keys, Q150 model 154 chars excl. spaces
  (within 150–200). Numbering continuous 1–150, page/level badges and
  contents cross-refs (P1 contents, (4면)/(5면)/(6면), pág. 8 refs) correct.
- Numbers recomputed: 5%×334/365≈4.58%, 519,740−495,950=23,790,
  chart 4.58/3.77/2.5/1.25, 4.58−3.77=0.81; 40+40+20=100%.
- Dates/weekdays verified `TZ='Asia/Seoul' date -d`: Jan 3 Sun, 4 Mon,
  5 Tue, 6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 15 Fri, 16 Sat, 20 Wed,
  31 Sun, Feb 1 Mon, 5 Fri, 7 Sun, 9 Tue — all as printed. Facts match
  trend-ko.md sources; no new facts in PT layer.
- TO-FILL: exactly 11 markers, same items/dates as KIT list (design,
  non-blocking per adjudication). Promise (reader letters / best P8)
  disclosed as deferred on P3 and P7; editor example labelled as such.
- ABSTRACT: PT single line, no ASCII quotes, VOL.11, A2–B2, 150
  exercises, topics all from this issue.

## Gates (re-run by me)
- occlusion_audit: 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check: 97 titles, 1076 body lines, 0 DEFECT/OBSERVE/marginal.
- p8 extract 150/150; compare CLEAN, missing=[], extra=0,
  keydiff=[137,138,139] (adjudicated PT keys).
- freeze diff: added CJK = 5 (P7 날/에/기/팀/전, adjudicated), added
  Latin 477 (PT layer); no other core change.
- pdftotext print = web byte-identical, 51,365 B > 0; 8 pages,
  1462.5×2025 pt. pdffonts: Newsreader + Noto Serif/Sans CJK KR +
  UnifrakturMaguntia only, no SC face.
- Visual P1–P8: no overflow, overlap, truncation or footer intrusion;
  6 images match captions/credits (PD/CC0 per CREDITS.md); P6 chart
  bars/labels consistent with Q83–87.

Zero findings this round.
