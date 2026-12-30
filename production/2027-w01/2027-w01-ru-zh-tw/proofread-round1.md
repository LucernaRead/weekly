# Proofread round 1 (builder self-check) — 2027-w01 ru-zh-tw

Not independent, not FINAL. Independent proofreader decides.

- Read the full Traditional Chinese explanation layer against the Russian
  core: masthead badge, bylines, gloss boxes (every headword occurs in
  the issue; check_core gloss fails 0), word boxes (all entries carry
  Traditional Chinese definitions), exercise instructions/type labels,
  captions/credits, furniture/footers, P7 clinic/word/golden-phrase
  notes, disclosure, and all 150 P8 answer notes (p8.py CLEAN 150=150,
  registry keys identical to core except Q150 label).
- Taiwan usage checked （週報/本週/練習/配對/組句/換句話說/戲院/溜冰場/
  書包/後背包/盧布）; simplified-character probe clean on reader layer;
  zh-cn edition not consulted.
- Dates/weekdays re-verified `date -d` Europe/Moscow: 2027-01-04 Mon,
  01-07 Thu, 01-10 Sun, 01-11 Mon, 01-14 Thu. No new facts added;
  TO-FILL 6 carried verbatim, no answer depends on them.
- Golden sentences 8, each exactly ×2 (check_core BAD 0).
- All 8 cards viewed full-page: no overflow/overlap/footer intrusion,
  badge visible P1 + footer every page, TC glyphs, no tofu.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8 + diff
  adjudicated; occlusion 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  pdftotext print=web byte-identical; pdffonts TC only, no SC.
- Findings fixed during build: closing-punctuation run-heads in credit
  lines/clinic note rephrased (orphan line-starts now []).
- Remaining: independent proofread round; TO-FILL fill before print.
