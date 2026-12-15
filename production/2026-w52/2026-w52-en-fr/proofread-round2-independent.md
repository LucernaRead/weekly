FINAL — 2026-w52-en-fr (VOL.9), independent proofread round 2: one complete round, zero findings.

## Scope (full, no sampling)
- Read SOP (/home/hatch/workspace/weekly-direct/SOP.md), generic brief
  (/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/brief-proofreader.md),
  edition WEEKLY-KIT.md + builder proofread-round1.md, core-en WEEKLY-KIT.md.
- Rendered product checked: all 8 cards visually inspected (p1-front …
  p8-test), full 2026-w52-en-fr.text.md read P1–P8, all 150 answers checked
  one by one against stems/articles/chart, and the full core↔edition
  text.md diff read line by line (935-line diff).

## English core frozen
- Every diff hunk is explanation layer only: furniture/badge/footer,
  bridges/glosses, instruction and exercise-type labels, AND YOU?,
  Readers' Corner paras + example-letter disclosure, P8 Options/Niveaux,
  ANSWERS header, printed answer notes and registry notes. No article,
  headline, caption/credit, stem, matching option, key, model text or
  TO-FILL box text changed. Band/box/section heads, P7 language-column
  paras, golden-sentence attributions and the example letter stay English
  (target content, W51 en-fr precedent stated in KIT).
- Keys/levels vs core: 149/150 identical; only Q150's label is translated
  (Rédaction — question ouverte …), keydiff=[150] (see p8 gate below).
  MCQ spread and model text unchanged (model 90 words, byte-identical in
  the diff). Golden sentences occur in article + P7 list as in core.

## French explanation layer
- Read in full P1–P8 including all 150 registry notes and printed notes:
  native French, agreement/accents/typography clean (incl. builder fixes
  "pièce familiale", "Wham! étaient numéro un"), no English explanation
  residue (retained English is target content, quoted examples, grammar
  terms past simple/present perfect/second conditional, and arrow/match
  notation). Glossed words (fixture, leftovers, solstice, daylight, bank
  holiday, contender, stream, pantomime, roster, warm-up, fancy dress,
  blackout, wicket, permanent) all occur in the English text and are
  glossed correctly; no gloss mistranslates its English example or
  contradicts a core correction.
- First/order/deadline semantics checked explicitly: Canada first against
  Switzerland in the championship (Q65/Q127, warm-up v Sweden Dec 22 kept
  distinct in the article), counting week ends Dec 24 (Q31, sales/streams
  to 23:59 Dec 24 in article), darts rest Dec 24–26 and third round from
  Sun Dec 27 (Q68), championship ends Jan 5 (Q86), bank holiday moves to
  Monday Dec 28 (Q90/Q140), first sunrise after the solstice Tue Dec 22
  (Q12), announcement Fri Dec 25 13:00–15:00 (Q32). All correct.
- Dates/weekdays re-verified with `date -d` Europe/London: Dec 14 Mon,
  18 Fri, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon,
  30 Wed, Jan 3 Sun, Jan 5 Tue — all match print.

## TO-FILL / P8 header
- 7 markers, byte-identical contexts to core: T1×2, T2×2, T3/T4, T5, T6;
  no answer depends on a TO-FILL result.
- p8.py compare: CLEAN — core noted 75/150, edition noted 75/150, sets
  equal, missing=[], extra_count=0, keydiff=[150]. Printed header
  "ANSWERS　Toutes les réponses (pages 1–8), 75 avec de courtes notes"
  matches the 75/150 noted set; French count wording in sync.

## Mechanical gates (re-run by proofreader)
- occlusion_audit.py svg/: selftest OK (all 6 planted classes fired),
  0 flags.
- boxtitle_check.py: 22 titles, 203 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 36 boxes, 154 candidates, 0 SPILL (154 OBSERVE).
- freeze.py diff core↔edition: rc=0; added CJK only U+3000 ×8 (SOP
  separator), added Latin strings 286 = French layer.
- PDFs: both 8 pages, 1462.5×2025 pts; pdftotext print vs web
  byte-identical (cmp clean, 45,990 B each), web text layer present.
- Cards: no overflow, overlap, footer intrusion or image/credit change;
  French furniture fits on all 8 pages; P8 answers clear of the footer.

## ABSTRACT.txt
- French, one line, no ASCII double quote, 516 B; facts (Boxing Day four
  countries, seven Premier League matches, Melbourne Test, Sydney–Hobart,
  Canada World Juniors, solstice, Christmas Number One, Harry Potter
  Christmas morning, 150 exercises A2–B2, answers page 8) all match the
  issue. "Le Lucerna — Hebdomadaire anglais" follows the W51 en-fr
  abstract precedent.

## Four SHA-256 recomputed (all match dispatch/KIT)
Edition:
- text 1b5fb222c1ab7f8e84ddc0e400839108ba8d367fb3dbffd5723d9db75a72e7c8 — 56,371 B
- print ad0d98c76265d3394097516ca2f7881ed3752148870e6cd32aecf53aa5e66db9 — 810,146 B
- web 88568ab13cc105fa4d1ba869d6bea8eb1797e903d6b0a0b621711fc7604f52fa — 360,223 B
- ABSTRACT 74a68927106c8d1e5a16ec2bbf3fb8d5b3e37aa18efb96173e7d26292db6d11a — 516 B
Core (FINAL round 3, unchanged):
- text 0702756b7cf4418dfeab9ecb0c56eaefc08895d8bf378987cf8bc659cd68b92b — 55,236 B
- print cdeebdc794403d52300f8b0656f23dc3b3ef601694216250f323bf26bd1196de — 802,322 B
- web 90f8080cc02392cb4fd13b3d2f36fd5057a5e6d59241170b0b2a6353d803af8c — 352,405 B
- ABSTRACT 73979a9c80d230695a3e69ac2bb3b2b5415763cab523e45122f11e238a434ff3 — 439 B

## Verdict
FINAL. Zero findings in one complete independent round. No file other
than this report was modified; no insert/commit/push; weekly-direct not
touched (SOP read only, as dispatched).
