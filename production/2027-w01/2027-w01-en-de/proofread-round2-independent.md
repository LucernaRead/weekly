NOT FINAL

# Independent proofread round 2 — 2027-w01-en-de (VOL.11)

Independent proofreader, 2026-12-28. Read SOP in full, proofreader
brief, edition KIT + builder round 1, trend-en.md, W53 promises
(en entry). Core-en FINAL text re-hashed:
d0be91a1877c145b50a1af28c7b248ebcaee46c74a5a05c2741fe4ed0318b2d5
— matches dispatch. No files changed except this report; no
publish, no git.

## Finding (1 defect class, 2 locations)

German gender/number: the snooker tournament is singular neuter
in German — "das Masters" (e.g. German Wikipedia "Masters 2026":
"Das Johnstone's Paint Masters 2026 war ein Einladungsturnier";
German snooker reporting: "das Masters im Alexandra Palace",
"beim Masters"). The edition treats it as plural twice:

1. P4 caption (printed, svg/p4-sport.svg + text export line 1077):
   "Die Masters im Snooker öffnen hier am Sonntag, 10. Januar."
   Should be e.g. "Das Masters im Snooker öffnet hier am
   Sonntag, 10. Januar."
2. Q50 answer note (text export lines 919 and 2441):
   "die Masters laden sechzehn ein"
   Should be e.g. "das Masters lädt sechzehn ein".

Fix in source, re-render, then a fresh full independent round is
required (SOP §8.4). Note the Q50 note is not printed on P8
(filtered there, same as core); it is visible in the .text.md
answer list, so it still counts.

## Everything else checked, zero further findings

- Full visible text read P1–P8 via core-vs-edition diff (all 359
  added German strings against the removed English): German
  spelling/grammar otherwise clean; glossed words occur in the
  body; no English explanation furniture remains (Note:/Answers
  on page/Fill in/Match the words/Correct it scans: 0 hits;
  remaining English is core layer, untouched). Core paragraphs
  unchanged (freeze diff removed strings are explanation/
  furniture/captions only).
- All 150 answers re-verified against stems/articles/chart:
  numbering 1–150 continuous; A2 60 / B1 68 / B2 22; dates,
  32 ties, 7-3, 118 runs (346−228), 1,157 honours, 31 days,
  18 countries all agree; model text 92 words. Q150 German
  writing note accepted per W53 precedent (p8 keydiff=[150]).
- Weekdays re-verified with `date -d` (Europe/London):
  2026-12-25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed; 2027-01-03
  Sun, 04 Mon, 05 Tue, 06 Wed, 07 Thu, 08 Fri, 09 Sat, 10 Sun,
  11 Mon, 17 Sun, 25 Mon — every printed weekday/date pair
  agrees, incl. German furniture. Facts match trend-en.md
  sources; no new facts in fan-out. Search chart labelled
  practice data in German.
- 8 cards inspected visually: no overflow, overlap, footer
  intrusion or clipping; captions match images; credits present
  (SCG unknown author PD; Edinburgh George Washington Wilson PD;
  Sydney Dinkum CC0; Alexandra Palace Robert-brook CC0; Sky
  Tower August Dominus CC0; Johnson Reynolds PD).
- Promises: VOL.10 honours promise carried as P6 TO-FILL T4 box;
  Readers' Corner example letter disclosed in German, no real
  letters, rolled to VOL.12; VOL.12 preview present.
- TO-FILL: 6 markers (T1×2 P1+P4, T2 P4, T3 P5, T4 P6, T5 P6),
  same as core/KIT; per dispatch they do not block FINAL and no
  answer depends on them.

## Mechanical gates re-run by me

- occlusion_audit.py svg/: selftest OK, 0 flags.
- boxtitle_check.py (edition dir): 30 titles, 261 body lines,
  0 DEFECT / 0 OBSERVE / 0 marginal.
- p8.py compare vs core-en: CLEAN, 76 noted = 76,
  missing=[] extra_count=0 uncertain=[] keydiff=[150].
- freeze.py diff vs core-en: added Latin 359; added CJK 23, all
  U+3000 furniture separator, no CJK text.
- pdftotext print vs web: byte-identical, 49,604 B each (>0).
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (emb=yes throughout).

## Four SHA re-computed — all match dispatch/KIT

- text 61,848 B — 2041139810a82658c8c3aa9bb6ab82e184f9149ca79b841cfdb999c88a2df8f9
- print — 559aab76526a17ea58f91a47c0fd9681122245e5cc5f74d31534075384b4e9fd
- web — 0e76d9133868225563b8306cedf4374894362c76bc0d862d2fc3e0d877dc9a0e
- ABSTRACT 542 B — 8a79e20c4e9db86e11709083547de354018587852adb2a5e3e9d5a2046a8a844
  (German, single line, no ASCII double quotes; VOL.11, dates,
  150 exercises, A2–B2 present)

Verdict: NOT FINAL — one German gender/number defect class
("die Masters … öffnen/laden" for singular "das Masters") at
P4 caption + Q50 note. Fix + re-render + fresh full round.
