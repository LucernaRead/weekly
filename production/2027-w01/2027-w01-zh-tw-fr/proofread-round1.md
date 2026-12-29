# Builder self-proofread round 1 — 2027-w01-zh-tw-fr (not FINAL)

2026-12-28. Full self-check after build; independent proofread pending.
Not self-certified FINAL.

## Findings fixed during build, then full round re-run
- P4 FLOW OVERFLOW and P6 FLOW OVERFLOW from longer French glosses:
  P4 three glosses and P6 three glosses shortened (map.json updated);
  re-ran scratch build: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.

## Full round, zero remaining findings
- All 8 cards viewed page by page: no overflow, overlap, footer
  intrusion or line-start punctuation; photos captioned 資料照片 with
  not-the-named-venue disclaimers and CC0/PD credits as core; P4
  timeline dots Jan 5/9/10 and P6 bars 7/10/11/21 exact (checks.py).
- Full visible text read (cards + text.md): Traditional Chinese core
  unchanged (freeze --strict-cjk added CJK 0, SIMP_ONLY_HITS []),
  French explanation layer throughout — glosses, furniture, instr
  (Complète/Associe), captions credits, answer notes; no English
  explanation residue; pairing badge on masthead and footers.
- All 150 answers checked against articles/chart and registry vs
  printed P8 keys (p8.py CLEAN 150/150, keydiff=[]): continuous
  1–150, by page 10/18/18/18/18/18/12/38, A2 44/B1 74/B2 32,
  MCQ A27 B29 C23. Arithmetic rechecked: break 7, transport 10
  (10−7=3), eastern bookable 11 (Feb 1–11), western 10, school
  break 21 (21−11=10), Jan 4→10 six days, Jan 4→22 = 18 days,
  小寒 Jan 5→大寒 Jan 20 = 15 days, Dihua Jan 23–Feb 4 = 13 days,
  lights 18:00–23:00 = 5 h, doors 15:00→show 18:00 = 3 h.
  Writing model 126 characters (120–180).
- Dates/weekdays verified date -d Asia/Taipei: Jan 4 Mon – Jan 10
  Sun; GSAT Jan 22 Fri–24 Sun, lookup Jan 5 Tue 09:00, viewing
  Jan 21 Thu; 尾牙 Jan 23 Sat; 送神 Jan 31 Sun; break Feb 4 Thu–
  Feb 10 Wed; HK Marathon Jan 17 Sun. All as printed.
- Mechanical gates: freeze baseline 8/8 + diff added CJK 0;
  occlusion 0 flags (selftest fired); boxtitle 46 titles 0 DEFECT;
  spill 0 SPILL (158 OBSERVE, core class); pdftotext print=web
  byte-identical 107,360 B; flate q80 render diff ≤0.0005 both
  chains; pdffonts TC only, no SC face; print PDF 1,102,211 B
  (>1 MB CJK subsets, core precedent accepted, in KIT).
- TO-FILL 31 markers preserved verbatim in source and text
  (2026-12-27 x4, 2027-01-01 x6, 2027-01-03 x9, 2027-01-05 x2,
  2027-01-10 x10); no answer depends on them; none invented.
- ABSTRACT.txt French single line, no ASCII double quote, real
  topics, 150 A2–B2.

Scratch evidence: hidden_files/w01/scratch-fanout-zh-tw-fr/
(map.json, run.log, checks.log, registry.json, freeze-*.log,
p8.log, occlusion.log, boxtitle.log, spill.log, render.log,
print.txt/web.txt, diff72/).
No publish, no git.
