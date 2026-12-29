NOT FINAL — 1 problem
# Proofread round 2 (independent) — 2027-w01-fr-ru (VOL.11, fr target / ru reader)
## Problem
1. WEEKLY-KIT.md:86 web PDF SHA is malformed: recorded `627c1aae45280170f68a07d4fbd1528797ca537691690101f50dfba78a` (58 hex chars, not a SHA-256). Recomputed from the file (629,016 B): `627c1aae45280170f68a07d4fbd1528797ca537691690101f50abc4bde48b766`. First 51 hex chars agree; the edition file is byte-identical to the builder scratch output `scratch-fanout-fr-ru/web-q90.pdf`, so the file is the built artifact and the KIT line is a transcription error. Fix: correct the KIT SHA line to the recomputed value; no re-render needed. (The dispatch note carried the same wrong suffix …78a.)
## Four SHA recomputed
- text 56,238 B 204d8c3b…449b = KIT/dispatch ✓
- print 931,271 B 48030af7…8e89 = KIT/dispatch ✓
- web 629,016 B 627c1aae…b766 ≠ KIT/dispatch …78a ✗ (problem 1)
- ABSTRACT 766 B f0d1adb3…a1c0 = KIT/dispatch ✓; single line, Russian,
  no ASCII double quotes, names Le Lucerna / A2–B2 / 150 exercises / dates.
- Core fr text SHA recomputed 6eb84939…dd11 (48,680 B) = frozen baseline ✓
## Frozen core / fan-out integrity
- content12/34/56/7.py, bslib4.py, run.py, dump_reg.py byte-identical to
  fr-fr core (cmp); content8.py differs only badge_opt size 19.5→19
  (adjudicated layout deviation, text unchanged); svglib _D5_READER cjk→ru;
  render.py PDF name only. expl.py: 309 keys, same key set as core; values
  identical to core only for note_wrap, two French heads, frozen stems
  stem_e1–e5 and French-formula notes — no residual French explanation layer.
- Registry vs core: 150 entries, n=1–150 continuous, pages 10/15/18/18/17/
  18/12/42, levels A2 50 / B1 76 / B2 24; diffs only note (140) and
  #150 key+note (translated writing label). Answer keys/stems frozen.
## Mechanical gates (rerun by proofreader)
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 38 titles, 394 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- p8 compare: CLEAN, noted 121/150 both (PRINT_NOTES, adjudicated),
  missing=[] extra=0, keydiff=[150].
- freeze diff core→edition: added CJK 22, all U+3000 (adjudicated legal);
  removed strings are the French explanation layer only.
- pdftotext print = web byte-identical, 56,708 B each; both PDFs 8 pages,
  1462.5×2025 pt; web fonts all embedded/subset/ToUnicode.
- TO-FILL: 9 in text.md, 9 in print text, 9 in web text, matching the KIT
  list verbatim (adjudicated, non-blocking); none filled.
## Text / language / facts
- Russian explanation layer read in full (expl.py 309 strings + P8 notes):
  grammar, cases, date/time forms (4 января, 8:00, 21:00) correct; gloss
  headwords g1–g6 all occur in the French body (passe Navigo / classement /
  Conseil constitutionnel present under le-form or line break).
- Dates/weekdays verified with date -d (Europe/Paris): 2 Jan Sat, 3 Sun,
  4 Mon, 6 Wed, 8 Fri, 10 Sun, 9 Feb Tue, 11/25 Apr Sun — all as printed.
  Facts consistent with trend-fr.md and the frozen FINAL core; French core
  layer not re-edited (byte-identical sources above).
- W53 promises (fr): rentrée 4 janv. and soldes 6 janv. with Lorraine/
  Guadeloupe 2 janv. + five weeks on P1/P2/P6; Ligue 1 2–3 janv. results
  TO-FILL 2027-01-03 on P4; reader mail: no real letter, editorial example
  disclosed as such on P7 (comment + disclosure in Russian), promise
  carried to VOL.12. Nothing invented.
## Visual (8 cards viewed)
No overflow, overlap, footer intrusion or tofu; badge pairing visible P1,
footer pairing + «Страница n из 8» every page; images credited (Galeries
Lafayette CC0 Joe deSousa, Serre Chevalier public domain, galette CC0 Syced,
Concarneau public domain Paul Géniaux) and captions match pictures.
P8: dialogue Q145–149 fully visible, not covered by the model box
(badge_opt 19 adjudication verified on the card); answers legible.
Verdict stands at NOT FINAL for problem 1 only; all content, answer,
geometry and text-layer gates pass. Correcting the KIT web SHA line makes
this round zero-problem without touching the edition files.
