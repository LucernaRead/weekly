# Proofread round 1 — builder self-check (NOT FINAL)

Edition 2026-w53-fr-zh-tw (fr × zh-tw, VOL.10), 2026-12-22.

- Read all 309 explanation pairs against the French core expl.py;
  Traditional Chinese authored natively (Taiwan usage), qualifiers
  kept （考慮參加≠做到、已排定尚未實現、發行商公布日期可能改、
  排定日程可能變動、劃線價過去三十天最低價）.
- French core frozen: content*.py/bslib4/dump_reg/run byte-identical
  to core (cmp); registry 150/150 vs core — only note fields (143)
  and Q150 writing key differ; all answer keys rechecked.
- Dates/weekdays verified TZ='Europe/Paris' date -d (28 Dec Mon …
  3 Jan Sun, 4 Jan Mon, 6 Jan Wed, 15/28 Jan, 1 Feb Mon,
  18 Apr / 2 May 2027 Sun); facts as core KIT, TO-FILL 14 verbatim.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8 + diff
  adjudicated; p8 compare CLEAN 121/121 keydiff=[150]; occlusion 0;
  boxtitle 0/0/0; spill 0; kinsoku 1,435 lines 0; simplified probe
  {}; TC cmap coverage full, pdffonts no SC/JP/KR; pdftotext
  print==web 47,984 B; render diff print 9.22e-05 / web 2.39e-04
  (≤0.0005); P8 min font 11.25 pt.
- 8 cards viewed in full: no overflow/overlap/footer intrusion/tofu;
  badge/footer pairing visible; TC glyph forms correct.
- No defects found in this self-check round. This is not a FINAL
  verdict; awaiting independent proofread.
