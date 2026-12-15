# SYNC-LOG — 2026-w52-zh-cn-ru

- Core: production/2026-w52/core-zh-cn (independent proofread round 4 FINAL,
  zero findings). Core four SHA verified against core WEEKLY-KIT.md:
  text 61f6a388d6ebc04b072796e3debc39538646e8abb6cc327f7bcdaa8227f74bf7
  (44,888 B), print b2a6fdb311df028abe65560546b6dc33addb3f9d3057f5f730d41cf71bbe902a
  (889,824 B), web df7ebce1f328cc133e9ebff5cdd64cb79406c1bba047a0770865eeb100fd319d
  (739,621 B), ABSTRACT a911424af79983f7823a471d2efd5f31f0b54bc874b00eeea0d7aca454dabd1a
  (307 B).
- Edition directory was newly created (no residue). Core copied wholesale;
  core PDFs/text/proof reports removed from the edition copy (not deleted
  from core); assets byte-identical to core.
- Translation: map.json 290 entries / 432 replacements (scratch
  scratch-fanout-zh-cn-ru: build_map.py -> map.json -> apply_map.py
  two-phase count-verified). Only the explanation layer was translated
  (English -> Russian, native rewrite); Simplified Chinese core text,
  exercise stems/options, model essay, chart labels, keys and TO-FILL-1..9
  markers are frozen verbatim. Photo credit lines kept as in core
  (W51 zh-cn-ru / W52 zh-cn-de precedent).
- svglib.py: _D5_READER="ru" (Latin+Cyrillic sans layer -> Noto Sans
  Medium/Bold) plus serif-layer Cyrillic routed to Noto Serif
  (Medium/Bold measurement parity with fontconfig weight=100 resolution),
  so Cyrillic inter-word spaces do not collapse; D1/D2 run fixes inherited
  from core. Core layer stays Noto Serif/Sans CJK SC face.
- Furniture: masthead badge 简体中文正文　俄语讲解 — ТЕКСТ НА
  УПРОЩЁННОМ КИТАЙСКОМ　ПОЯСНЕНИЯ НА РУССКОМ; footer pairing
  Lucerna　简体中文周报 VOL.9　简体中文正文　俄语讲解 +
  Страница N из 8; gloss prefix Пояснения｜.
- Fixes during build (all in-map, map stays source of truth): shortened
  exercise heads (Читай, выбери / Читай расписание / Дополни /
  Читай, ответь), P1 gloss + numbers-box rows (FLOW OVERFLOW), P7
  error-clinic/letter notes (teaser strip vs footer), box titles
  (Пример тренировки / Дополнить позже) and P1 press-time line
  (calendar-box spill).
- No insert/commit/push; weekly-direct untouched.
- Takeover (2026-12-15): predecessor killed by restart drain after
  source fixes + gates but before re-render (PDF/cards one round
  stale). Verified core FINAL + four SHA, Russian layer proofread
  (289 Cyrillic strings), fixed 2 gendered past-tense prompts
  (катался->катаешься, сделал->мастеришь; map/build_map synced),
  re-ran run.py TOTAL 150 zero warnings + dump_reg + all gates
  (freeze 89-char furniture adjudication, p8 CLEAN, occlusion 0,
  boxtitle 0, spill 0), held render lock (avail 736MB) full
  re-render, q80 compress, pdftotext print=web 52,896 B identical,
  web diff mean 0.000470, 8 cards eyeballed. WEEKLY-KIT.md +
  proofread-round1.md written. No insert/commit/push.
