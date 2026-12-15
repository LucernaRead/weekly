# SYNC-LOG — 2026-w52-ja-it

- 2026-12-14: core-ja four SHA verified on disk against dispatch
  (text 2350bdcd…, print 26867896…, web 74f12d2b…, ABSTRACT
  6552c768…); core FINAL round 4, Kōhaku 21+21=42, Q31 A, TO-FILL 5.
- Takeover: first builder (drained) had copied core, applied the
  Italian map (scratch-fanout-ja-it/map.json, 250 entries), built
  8 SVGs, text.md and ABSTRACT, and logged occlusion 0 / boxtitle
  0 DEFECT (after shortening `Schema settimanale` → `Schema tipo`)
  / spill 0 / freeze baseline 8/8. No cards, PDFs, KIT or proofread
  existed; render had not completed.
- Takeover self-proofread fixes (fix_takeover.py, 29 count-verified
  replacements, no hand-edited .py): Q88 note left in Japanese
  `「嵐」45,473票` → Italian; Q126 glued `M-1Premio` → `Premio M-1`;
  note 96 `fino a tutto aprile` → `entro aprile 2027` (までに scope);
  band titles スポーツ体育/若者・エンタメ青年 → Sport/Giovani;
  Q58 selection priority wording; Rikuryu coppia di pattinaggio
  (Q68/Q77/Q128); Q80/Q81/Q102/Q104/Q108/Q110 grammar; 家計
  bilancio familiare; Q147 non arriva per Capodanno; gruppi not
  artisti (Q2/Q31/Q36); sentence-building notes Q39/Q133/Q134/Q136
  corrected (Tema は + nome/data + です, luogo); gloss articles.
- Rebuilt run.py TOTAL 150 zero warnings, re-exported text.md
  (497 items), re-ran all gates (see WEEKLY-KIT.md).
- Rendered under the shared render lock (tight poll, claimed
  2026-12-14T19:26:12Z, MemAvailable 1450 MB); print 701,230 B,
  web q80 1,344,217 B, 8 cards; lock released by owner only.
  Large scratch intermediates (raw/jpg PDFs, crops) deleted;
  maps, scripts and gate logs kept in scratch-fanout-ja-it.
- TO-FILL 5 preserved verbatim; no facts invented.
- No insert/commit/push performed; weekly-direct untouched.
