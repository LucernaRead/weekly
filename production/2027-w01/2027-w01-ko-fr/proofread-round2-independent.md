NOT FINAL — 2027-w01-ko-fr (VOL.11) independent proofread round 2, 2 problems

Scope: full round, no sampling. Read SOP, brief, WEEKLY-KIT, round1,
SYNC-LOG, trend-ko, w53-promises (ko entry), full text.md (1143 lines),
all 150 registry keys/notes against stems, 8/8 cards visually, ABSTRACT,
assets/CREDITS. No files changed except this report (dump_reg.py rewrote
svg/ mtimes while dumping the registry; the four SHA below were re-verified
unchanged afterwards and p8/freeze re-run with identical results).

## Problems

1. **French grammar — « à la cote » for « a la cote » (2 locations).**
   - P7 quote translation (text.md:1001, card p7) and Q139 answer key
     (P8 answers, content8.py:72): « En hiver, le sport en salle à la cote. »
   - Should be: « En hiver, le sport en salle a la cote. » The idiom is
     *avoir la cote* (= être populaire, matching 겨울에는 실내 스포츠가
     인기예요); *a* is the verb (3rd person of avoir). With *à* the
     sentence has no verb. This was introduced by the builder's round-1
     "fix" (« a la cote » → « à la cote », proofread-round1.md:14) — the
     original was correct.
   - Fix both occurrences (content7.py quote + content8.py Q139 key),
     rebuild, full re-proofread.

2. **P2 word broken across lines — « lumière / s? ».**
   - P2 Et-vous box (card p2, crop-verified): « Et vous ? Festival de
     glace ou de lumière » then next line « s? Écrivez-nous deux phrases
     en coréen. » The word *lumières* is split with its final *s* alone
     on the next line, no hyphen, and the space before « ? » is lost in
     the break.
   - Source string (content12.py:212,218) is correct; the wrap breaks it.
     Shorten/rephrase (e.g. « Festival de glace ou de lumière ? » or
     « Glace ou lumières ? ») or force the break elsewhere, rebuild,
     re-check the card.

## Verified clean

- Four SHA recomputed, all match dispatch/KIT exactly: text 40,452 B
  `0f39f79c…e772`; print 664,402 B `5b864e79…d1ec`; web 1,210,710 B
  `e934f98f…83a5`; ABSTRACT 560 B `622ab6b9…a377`. Core text
  `18286ecc…362b` recomputed, matches.
- 150 answers rechecked against stems/text/chart: numbering 1–150
  continuous (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50/B1 73/B2 27),
  all keys correct except problem 1 (Q139). Q137–139 KO→FR keys and
  Q140 FR→KO stem as adjudicated. Arithmetic: 22=11×2, 40+40+20=100,
  5%×334/365=4.58%, 519,740−495,950=23,790, 4.58−3.77=0.81.
- Dates/weekdays `date -d` Asia/Seoul: Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed,
  7 Thu, 8 Fri, 9 Sat, 10 Sun, 15 Fri, 16 Sat, 20 Wed, 31 Sun, Feb 1 Mon,
  5 Fri, 6 Sat, 7 Sun, 9 Tue — all match print. Facts spot-checked
  against fresh sources: 41st Golden Disc Jan 9–10 Hanoi VEC, 20:00 KST/
  18:00 Hanoi, Sung Si-kyung + Moon Ga-young, 22 acts/11 per night, vote
  closed Jan 3 23:30; Sohan Jan 5 23:10, Daehan Jan 20 (KASI calendar
  data). Rest consistent with trend-ko.
- Gates re-run by me: occlusion 0 flags, NEW vs core 0 (selftest OK);
  boxtitle 97 titles, 0 DEFECT/OBSERVE/marginal; p8 compare CLEAN
  150/150, missing=[], extra=0, keydiff=[137,138,139]; freeze diff
  added CJK = 2 (날/팀 in French P7 clinic notes, adjudicated),
  added Latin 475; check_core gloss fails 0, P7 quotes 8/8 verbatim,
  orphan 0; check_gloss fails 0.
- pdftotext print = web byte-identical (98,230 B with -layout). 8 pages
  both PDFs. pdffonts: Newsreader + Noto Serif/Sans CJK **KR** +
  UnifrakturMaguntia only, no SC face, Han ideographs 0, leakage 0.
- Visual 8/8: no overflow/overlap/footer intrusion/truncation other
  than problem 2; pairing badge + Page n sur 8 on every page; 6 images
  match captions/credits (PD/CC0 per CREDITS.md).
- TO-FILL exactly 11 markers / 10 items, same dates as KIT (design,
  non-blocking per dispatch). Promise: reader letter / P8 best-work
  deferral disclosed P3+P7, carried to VOL.12 — as core.
- French explanation layer otherwise clean: glosses all occur in body
  text, no residual other-language explanation, ABSTRACT single-line
  French, no ASCII double quotes, facts match issue.
