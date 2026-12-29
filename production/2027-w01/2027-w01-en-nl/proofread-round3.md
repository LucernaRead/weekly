FINAL — 0 problems

# Proofread round 3 (independent, full re-proof after round2 fixes) — 2027-w01-en-nl (VOL.11)

Full round, no sampling: all visible text read page by page against
core-en (text sha256
22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e,
re-hashed and matching the dispatch/KIT), all 150 answers re-checked
against stems, articles and chart, 8 cards inspected visually, dates
re-verified with `date -d` (Europe/London), key facts spot-re-searched
2026-12-28 (Sydney Festival Thu 7–Mon 25 Jan 2027, Kite Choir 7–10 Jan;
Pink Test Mon 4–Fri 8 Jan 2027, Jane McGrath Day Wed 6 Jan, day three).

## Round2 fixes verified in text and on the cards

- ABSTRACT: "de eerste maandag van de nieuwe schoolperiode" (no
  "schooljaar"); single line, no ASCII double quotes.
- P2 AND YOU?: "Hoe bevalt je eerste week weer op school of aan het
  werk?" — renders inside the box, no overflow.
- P4 caption: "Het snookertoernooi The Masters opent hier op zondag
  10 januari."
- P5 gloss: "a medal = een rond metalen ereteken."
- Q111 note (registry + printed P8): "dingen die je je voorstelt:
  past simple".
- Q50 note: "The Masters nodigt zestien uit".
- Q115 answer key: "wears" (note "wears = derde persoon"),
  consistent with P7 Q110 "crowd staat met wears".

## Verified clean

- Answers 1–150 continuous, all keys correct against stems/articles/
  chart (346−228=118; league 5+4+1=10; 32 ties; 18 countries;
  31 days; 1,157 on the 2026 honours list; model text 92 words).
  Matching sets (24–27, 38–41, 56–59, 74–77, 141–144) letter-correct.
  Golden sentences verbatim from P1–P6 articles with correct Dutch
  page attributions.
- Dutch explanation layer complete: furniture, opmerkingen, glosses
  (glossed words occur in body), instructions, captions and credits,
  Readers' Corner + example-letter disclosure (no real letters,
  promise rolled to VOL.12), answer notes — no English explanation
  residue; core layer unchanged per freeze diff.
- Weekdays all agree: Dec 25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed
  2026; Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri, 9 Sat,
  10 Sun, 11 Mon, 17 Sun, 25 Mon 2027.
- TO-FILL: 6 markers (T1 P1+P4, T2 P4, T3 P5, T4 P6, T5 P6),
  matching KIT/core; per adjudication design-internal, does not block
  FINAL; no answer depends on them. P8 printed-note extract 76/150
  per adjudication design; translation/paraphrase keys per adjudication.
- 8 cards: no overflow, overlap, footer intrusion or clipped text;
  captions match images; credits present on all six photos.

## Gates re-run by proofreader

- occlusion_audit svg/: selftest OK (all classes fired), 0 flags.
- boxtitle_check: 30 titles, 261 body lines, 0 DEFECT / 0 OBSERVE.
- p8.py extract: noted set 76 of 150; p8.py compare vs core CLEAN,
  missing=[] extra_count=0 uncertain=[] keydiff=[150] (translated
  writing note).
- freeze diff vs core-en: added Latin 355 (Dutch layer + re-wrapped
  core lines), added CJK 21, all U+3000 furniture separator.
- pdftotext print = web byte-identical, 49,458 B each (>0);
  pdfinfo 8 pages both, 1462.5×2025 pt.

## Four SHA re-computed (match dispatch/KIT)

- 2027-w01-en-nl.text.md — 60,317 B — a6db5e8eed876be41039bfc7ae3fa7361d434e7678fb457840877895ff239c75
- The-Lucerna-VOL11-en-nl.pdf — 737,969 B — 4ff3c4a9444708984a9b392c01776441ffd2baecaa949ac08c9e2ee427607c2e
- The-Lucerna-VOL11-en-nl.web.pdf — 344,779 B — 45c2b489f9f8a95d437995d20b992f9fcf6a8d73947814ce2e84de521e7eceb1
- ABSTRACT.txt — 528 B — 600aba536b1dba2214d0095586d6a322cc41edd2e7d36a17643f6891dd34a925
