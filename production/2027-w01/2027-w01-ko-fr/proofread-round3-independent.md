FINAL — 2027-w01-ko-fr (VOL.11) independent proofread round 3, zero problems

Scope: full round, no sampling. Read SOP, proofreader brief, WEEKLY-KIT,
FIX-LOG, SYNC-LOG, round1/round2 reports, trend-ko, w53-promises (ko entry),
full text.md (1143 lines), all 150 registry keys/notes against stems
(registry dumped from a scratch copy, edition dir untouched), 8/8 cards
visually, ABSTRACT, assets/CREDITS. No files changed except this report;
four SHA re-verified unchanged after all gates.

## Round-2 fixes verified
1. « En hiver, le sport en salle a la cote. » — P7 quote translation and
   Q139 key both now « a la cote » (avoir la cote); « à la cote » occurs
   0 times in text.md.
2. P2 Et-vous box now « Et vous ? Glace ou lumières ? Écrivez-nous deux
   phrases en coréen. » — card p2 wraps clean, no orphan letter, space
   before « ? » kept.

## Verified clean
- Four SHA recomputed, all match dispatch/KIT exactly: text 40,436 B
  `6146455dc829650d305e21a3d9348a412e11516abf6db639b8b2887ddc0ea77d`;
  print 664,390 B `243473cd54da77be9f345629d3d8089d41f27b3e960b4f5b0a3dc481d9403efe`;
  web 1,210,687 B `6e370066695285d57a25af7e55dc2427896ccca859acce051d537185a82e7241`;
  ABSTRACT 560 B `622ab6b9038d0366f990718426b224000cc77960707d17fec42905d7c905a377`.
  Core text `18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`
  recomputed, matches.
- 150 answers rechecked against stems/text/chart: numbering 1–150
  continuous (P1 10, P2–P6 18 each, P7 12, P8 38; A2 50/B1 73/B2 27),
  all keys correct. Q137–139 KO→FR French keys and Q140 FR→KO stem as
  adjudicated. Arithmetic: 22=11×2, 40+40+20=100, 5%×334/365=4.58%
  (Mar 3.77, Jun 2.5, Sep 1.25), 519,740−495,950=23,790, 4.58−3.77=0.81,
  model text 154 chars.
- Dates/weekdays `date -d` Asia/Seoul: Jan 3 Sun, 4 Mon, 5 Tue, 6 Wed,
  7 Thu, 8 Fri, 9 Sat, 10 Sun, 15 Fri, 16 Sat, 19 Tue, 20 Wed, 24 Sun,
  31 Sun, Feb 1 Mon, 5 Fri, 6 Sat, 7 Sun, 9 Tue — all match print.
  Facts re-checked against fresh sources: 41st Golden Disc Jan 9–10 Hanoi
  VEC outdoor stage, 20:00 KST/18:00 Hanoi, Sung Si-kyung + Moon Ga-young,
  22 acts/11 per night, first time in Vietnam, no Korean broadcaster
  announced; Sohan Jan 5 23:10, Daehan Jan 20 16:30 (KASI calendar data).
  Rest consistent with trend-ko.
- Gates re-run by me: occlusion 0 flags, NEW vs core 0 (selftest OK);
  boxtitle 97 titles, 0 DEFECT/OBSERVE/marginal; p8 compare CLEAN
  150/150, missing=[], extra=0, keydiff=[137,138,139]; freeze diff
  added CJK = 2 (날/팀 in French P7 clinic notes, adjudicated legitimate),
  added Latin 475; check_core gloss fails 0, P7 quotes 8/8 verbatim,
  orphan 0; check_gloss fails 0.
- pdftotext print = web byte-identical (98,213 B with -layout). 8 pages
  both PDFs. pdffonts: Newsreader + Noto Serif/Sans CJK **KR** +
  UnifrakturMaguntia only, no SC face, Han ideographs 0, leakage 0
  (译注/VOL.10/TODO/SOP/core-ko all 0), no replacement characters,
  no repeated-word or à/a misuse in the French layer.
- Visual 8/8: no overflow/overlap/footer intrusion/truncation/word-break;
  pairing badge + Page n sur 8 on every page; 6 images match
  captions/credits (PD/CC0 per CREDITS.md); P6 chart bars labelled
  4.58/3.77/2.5/1.25%.
- TO-FILL exactly 11 markers / 10 items, same dates as KIT (design,
  non-blocking per dispatch). Promise: reader letter / P8 best-work
  deferral disclosed P3+P7, carried to VOL.12 — as core.
- French explanation layer clean: glosses all occur in body text, no
  residual other-language explanation, ABSTRACT single-line French,
  no ASCII double quotes, facts match issue.
