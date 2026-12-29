FINAL

# Independent proofread round 3 — 2027-w01-en-de (VOL.11)

Independent proofreader, 2026-12-28, fresh full round after the
round-2 fix (SOP §8.4). Read SOP in full, proofreader brief,
edition KIT, FIX-LOG.md, proofread-round2-independent.md,
trend-en.md. No files changed except this report; no publish,
no git. Zero findings.

## Round-2 fix verified

- P4 caption (text line 1077, printed card p4): "Das Masters im
  Snooker öffnet hier am Sonntag, 10. Januar." — singular
  neuter, correct.
- Q50 answer note (text lines 919 and 2441): "das Masters lädt
  sechzehn ein" — correct.
- Old plural forms ("Die Masters … öffnen", "die Masters
  laden") absent from text, SVG and sources (grep: 0 hits).

## Full check, zero findings

- All visible text read P1–P8 (full .text.md, 2,641 lines):
  German spelling/grammar/gender/number clean; glossed words
  occur in the body; explanation layer wholly German (English
  furniture scan Note:/Answers on page/Fill in/Match the
  words/Correct it: 0 hits; remaining English is core layer).
  Core-en FINAL text re-hashed
  d0be91a1877c145b50a1af28c7b248ebcaee46c74a5a05c2741fe4ed0318b2d5
  — matches dispatch; core paragraphs unchanged (freeze diff
  removed strings are explanation/furniture/captions only).
- All 150 answers re-verified against stems/articles/chart:
  numbering 1–150 continuous; A2 60 / B1 68 / B2 22; 32 ties,
  7-3, 118 runs (346−228), 1,157 honours, 31 days, 18
  countries, dates all agree; model text 92 words. Contents
  page, cross-references, page numbers, level badges agree.
- Weekdays re-verified with `date -d` (Europe/London):
  2026-12-25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed; 2027-01-03
  Sun, 04 Mon, 05 Tue, 06 Wed, 07 Thu, 08 Fri, 09 Sat, 10 Sun,
  11 Mon, 17 Sun, 25 Mon — every printed weekday/date pair
  agrees, incl. German furniture. Facts match trend-en.md
  sources; no new facts in fan-out; search chart labelled
  practice data in German ("Übungsdaten").
- 8 cards inspected visually: no overflow, overlap, footer
  intrusion or clipping; captions match images; credits
  present (SCG unknown author PD; Edinburgh George Washington
  Wilson PD; Sydney Dinkum CC0; Alexandra Palace Robert-brook
  CC0; Sky Tower August Dominus CC0; Johnson Reynolds PD).
- Promises: VOL.10 honours promise carried as P6 TO-FILL T4
  box; Readers' Corner example letter disclosed in German,
  no real letters, rolled to VOL.12; VOL.12 preview present.
- TO-FILL: 6 markers (T1×2 P1+P4, T2 P4, T3 P5, T4 P6, T5
  P6), same as core/KIT; per dispatch they do not block FINAL
  and no answer depends on them.

## Mechanical gates re-run by me

- occlusion_audit.py svg/: selftest OK, 0 flags.
- boxtitle_check.py (edition dir): 30 titles, 261 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal.
- p8.py compare vs core-en: CLEAN, 76 noted = 76,
  missing=[] extra_count=0 uncertain=[] keydiff=[150]
  (Q150 German writing note, per precedent).
- freeze.py diff vs core-en: added Latin 359; added CJK 23,
  all U+3000 furniture separator, no CJK text.
- pdftotext print vs web: byte-identical, 49,604 B each (>0).
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (emb=yes throughout).

## Four SHA re-computed — all match dispatch/KIT/FIX-LOG

- text 61,848 B — bce750744bdc1d9ca181c328a0e15a0dde346d16e8c94494d52b5bc117a2b55d
- print 740,986 B — af290fccdf435caf646173e0237b13ec588e7ece2ec3d9087e842cff8754ff7b
- web 347,785 B — 21543c62ba2ee46eeef00547f62e36835906479edc08918f82d2cce1093871d4
- ABSTRACT 542 B — 8a79e20c4e9db86e11709083547de354018587852adb2a5e3e9d5a2046a8a844
  (German, single line, no ASCII double quotes; VOL.11, dates,
  150 exercises, A2–B2 present)

Verdict: FINAL — zero findings in this full independent round
(TO-FILL 6 markers retained per dispatch, not blocking).
