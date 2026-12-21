FINAL

# Proofread round 4 — independent, 2026-w53-ko-de (VOL.10)

Fresh full independent proofreading (sceptical) per SOP + W53 proofreader
brief, after fix round 3. No source files changed, no git, no publication.
Zero problems found in the whole round.

## Round-2 problem — verified fixed

- P5 gloss now reads `제시하다 zeigen · 띠 Tierzeichen · 입춘 Frühlingsbeginn · 전망 Ausblick.`
  (text.md line 645; pdftotext 2 hits for Frühlingsbeginn: P5 gloss + Q73
  note `73. 4 — Frühlingsbeginn, 4. Feb.`). All four headwords occur in the
  article (제시했어요 / 띠가 / 입춘은 2월 4일 / 전망이에요) and all four
  German glosses are correct; entry order not following article order is
  acceptable per coordinator ruling. On the P5 card the gloss sits in its
  box on exactly 2 lines, no overflow.

## Four SHA — recomputed, all match the dispatch exactly

- text `2026-w53-ko-de.text.md`: 40,568 B,
  sha256 `65c9d44e2d0eab1f6f13b2bb1b497812b5592eb8bae27263d1023116441f1ae7` ✓
- print `Lucerna-VOL10.pdf`: 658,593 B,
  sha256 `0bbff7ffb74d562056334e1382b2fa89c9e3a2684e6983c44196b89ec2c2c608` ✓
- web `Lucerna-VOL10-web.pdf`: 1,233,593 B,
  sha256 `1f09ac7f5c75891b833d1f2de3220e0f25405efdacfa8fe501bc42b89dd24480` ✓
- `ABSTRACT.txt`: 551 B,
  sha256 `27808ff452cf6eb3f81a5cab199380f68e2f2abf4e10a7173a53458d51f2ed84` ✓

## Mechanical gates — independently re-run

- `freeze.py diff` (core-ko svg vs edition svg): added CJK = **5 chars**,
  all on P7 — 날 / 에 / 기 / 번 / 전 — Korean words quoted inside the
  German clinic/pattern notes, adjudicated legitimate; added Latin
  strings 473. Korean core frozen except sanctioned Q137–139 German keys
  and Q140 DE→KO stem (coordinator ruling).
- `p8.py extract`: noted set **150/150**. `p8.py compare`: **CLEAN**,
  missing=[], extra=0, keydiff=[137, 138, 139] exactly.
- `occlusion_audit.py` (with --core): selftest fired, **0 flags**,
  NEW vs core 0.
- `boxtitle_check.py`: 77 titles, 1005 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. `spill_sweep.py`: 53 boxes, 0 SPILL (387 OBSERVE,
  non-spill adjacency).
- `check_core.py`: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0.
  `check_gloss.py`: gloss fails 0.
- pdftotext print vs web: byte-identical, 51,546 B each (>0); both PDFs
  8 pages, 1462.5×2025 pt.
- pdffonts (print + web): Newsreader, Noto Serif/Sans CJK **KR**,
  UnifrakturMaguntia only — **no SC face**; Han ideographs 0, U+FFFD 0.

## Full read — checklist

- All visible text read page by page (text.md 1,143 lines + P8 printed
  answers): Korean frozen vs core; German explanation layer throughout
  (glosses, furniture, And-you prompts, P7 clinic/pattern/letter/quote
  translations, answer notes), no residual Chinese/English explanation
  (English only in event/proper names).
- Badge on all 8 pages (cards + pdftotext ×8):
  `Lucerna KOREANISCHE WOCHENZEITUNG VOL.10 Koreanischer Text Deutsche Erklärungen`;
  `Seite n von 8` ×8; `Jede Woche` on P1.
- ABSTRACT.txt: German, single line, no ASCII double quotes; facts
  (33 strikes, 7:31 Ganjeolgot, three free days, six shows / 37 acts,
  wage 10,700, pension 10%, 150 exercises A2–B2, VOL.10, dates) match.
- 150 exercises re-checked against stems/articles/chart: numbering
  continuous 1–150 (P1 10, P2–P6 18 each, P7 12, P8 38), level badges
  present, Q137–139 KO→DE German keys, Q140 DE→KO Korean key
  (금요일부터 일요일까지 사흘 연휴예요), Q150 model 161 chars
  (spaces excluded) in the printed 150–200 range. Arithmetic recomputed:
  chart 210,000−115,000=95,000, 210,000+115,000+105,000=430,000;
  wage 10,700−10,320=380 (3.68% ≈ 3.7%), 10,700×209=2,236,300;
  flu week 50 48.6 / 1,580 / 20.1.
- Weekdays verified `TZ='Asia/Seoul' date -d`: 2026-12-28 Mon …
  12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-09 Sat,
  01-10 Sun, 01-15 Fri, 02-04 Thu, 02-07 Sun — all printed weekdays agree.
- TO-FILL: exactly 14 markers, same dates/distribution as core
  (2026-12-24 ×1, 12-25 ×1, 12-26 ×1, 12-29 ×2, 12-30 ×1,
  12-31 ×7, 2027-01-01 ×1); nothing pre-written.
- Leakage scan: 0 hits for 译注 / VOL.9 / 2026-w52 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko in printed text; no
  internal semantics on reader surfaces.
- All 8 cards viewed: no overflow, overlap, truncation, footer intrusion
  or wrong image; 6 printed photos match captions/credits;
  `assets/flu.jpg` copied, not printed (coordinator ruling: keep).
- Promises carried as in core (award nights P1/P3, SBS Gayo Daejeon
  schedule + TO-FILL, three-day break P1/P2, disclosed editor's-example
  letter, real letters to VOL.11).

## Verdict

FINAL — one full independent round, zero problems.
