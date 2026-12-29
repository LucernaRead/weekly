FINAL

# Independent proofread round 4 — 2027-w01-en-de (VOL.11)

Fresh full round after the core Q115 sync fix (SOP §8.4), 2026-12-28.
Read SOP and proofreader brief in full, KIT, FIX-LOG, trend-en.md,
and the complete .text.md (2,641 lines, P1–P8). Zero findings.

## Q115 fix verified

- Q115 key is now "wears" with German note "wears = dritte Person"
  (text line 2571; P8 card options 115 A. wears B. wear C. wearing),
  consistent with P7 Q110 "crowd steht mit wears" and the cloze
  stem "the crowd (115)___ pink". Old "wear = Plural" absent
  (grep 0 hits); round-2 "das Masters" fix also still correct
  (P4 caption + Q50 note, old plural forms 0 hits).

## Full check, zero findings

- German explanation layer: spelling/gender/number/case clean
  throughout; glossed words occur in the body; no English
  explanation residue (remaining English is the core layer).
  Core-en text re-hashed 22b450cb2ebce7147e8920351ee3bb312ab2d621d8f2c7a4c528c4a9b882ff6e
  — matches dispatch; freeze diff vs fixed core: added Latin 358
  strings (German layer + re-wraps), added CJK 21, all U+3000
  furniture separator, no CJK text.
- All 150 answers re-verified against stems/articles/chart:
  numbering 1–150 continuous; A2 60 / B1 68 / B2 22; 32 ties,
  7-3, 118 runs (346−228), 1,157 honours, 31 days, 18 countries
  all agree; contents, cross-references, page numbers, badges agree.
- Weekdays re-verified with `date -d` (Europe/London):
  2026-12-25 Fri, 26 Sat, 27 Sun, 28 Mon, 30 Wed; 2027-01-03 Sun,
  04 Mon, 05 Tue, 06 Wed, 07 Thu, 08 Fri, 09 Sat, 10 Sun, 11 Mon,
  17 Sun, 25 Mon — every printed weekday/date pair agrees.
  Facts match trend-en.md; no new facts in fan-out; search chart
  labelled practice data in German ("Übungsdaten").
- 8 cards inspected visually: no overflow, overlap, footer
  intrusion or clipping; captions match images; credits present
  (SCG unknown author PD; Edinburgh George Washington Wilson PD;
  Sydney Dinkum CC0; Alexandra Palace Robert-brook CC0; Sky Tower
  August Dominus CC0; Johnson Reynolds PD).
- Promises: VOL.10 honours promise carried as P6 TO-FILL T4 box;
  Readers' Corner example letter disclosed in German, no real
  letters, rolled to VOL.12; VOL.12 preview present.
- TO-FILL: 6 markers (T1×2 P1+P4, T2 P4, T3 P5, T4 P6, T5 P6),
  same as core/KIT; per dispatch they do not block FINAL and no
  answer depends on them.

## Mechanical gates re-run by me

- occlusion_audit.py svg/: selftest OK, 0 flags.
- boxtitle_check.py: 30 titles, 261 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- p8.py compare vs fixed core-en: CLEAN, 76 noted = 76,
  missing=[] extra_count=0 uncertain=[] keydiff=[150].
- freeze.py diff vs fixed core-en: added Latin 358; added CJK 21,
  all U+3000.
- pdftotext print vs web: byte-identical, 49,613 B each (>0).
- pdfinfo: 8 pages both, 1462.5×2025 pt. pdffonts web: all
  embedded (emb=yes throughout).

## Four SHA re-computed — all match dispatch/KIT

- text 61,866 B — cabe5858923c1cb1921923e0c6dc1ea8f3d278c6c553a846ca3b27eb88d6ce1d
- print 740,997 B — 33eee3a8857199aa1f7c7095c82c70a62818c921d44a0d3141363d363436ccb3
- web 347,776 B — 6c3a93973365cb49d3e197c2bcdec11bf21873a59de75fbb1281e1285d766c15
- ABSTRACT 542 B — 8a79e20c4e9db86e11709083547de354018587852adb2a5e3e9d5a2046a8a844
  (German, single line, no ASCII double quotes)

Verdict: FINAL — zero findings in this full independent round
(TO-FILL 6 markers retained per dispatch, not blocking).
