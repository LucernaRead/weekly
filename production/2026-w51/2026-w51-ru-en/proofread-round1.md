# Self-proofread round 1 — 2026-w51-ru-en

Builder: ru-en fan-out, 2026-12-07. Method: full read of the exported
`2026-w51-ru-en.text.md` (878 lines, 150 exercises) + visual check of all
8 rendered cards (p1–p8 PNGs). Core target text verified byte-identical
by freeze baseline 8/8 + freeze diff adjudication (bad_removed=0,
bad_added=0); the checks below cover the English explanation layer only.

## Read-through findings

- F1 (fixed): ex. 15 note left untranslated. The registry note was
  `11 дней` (core) and the edition printed it unchanged on P8 and in the
  text export, while every sibling quantity note was translated
  (`34 площадки` → `34 venues`, `16 медалей` → `16 medals`,
  `44,66 секунды` → `44.66 seconds`). Fix: `content12.py` ex. 15 note
  `11 дней` → `11 days` (scoped to the `e.ex` line; the article's
  `11 дней` on line 164 is target text and is untouched). Recorded in
  `FIX-LOG.md`; map.json gained a scoped entry. All affected gates
  re-run green after the fix (see WEEKLY-KIT.md).
- Verified correct, no action:
  - `Стр. 8 Тест и все ответы все` — the trailing `все` is the level
    field of the core's issue-list tuple (`content12.py:92`), not a typo.
  - P2 words-box glosses are faithful to the core notes
    (`бесплатная открытка на Манежной` → `a free postcard on Manezhnaya
    Square`; `поезд Деда Мороза` → `Father Frost's train`;
    `каникулы с 31 декабря` → `holidays from 31 December`;
    `сугробы во дворе` → `snowdrifts in the yard`).
  - P7 phrases box: all 8 quotes verbatim from their articles, page
    tags correct (1, 1, 2, 3, 4, 4, 5, 6).
  - F-MAIL: editor's example letters + disclosure carried over; no
    reader letter invented.
  - TO-FILL ×10 carried over verbatim, boxed, unfilled; no temperatures
    or results invented.
  - 14 Dec 2026 is a Monday (verified with `date -d`); P8 ex. 113 note
    `Monday 14 December` is correct.
  - ex. 71 key `трилогия` unchanged; only its note translated.
  - No `Note — ` gloss-prefix leftovers; all verb-form notes use the
    `X → Y` form; all definition notes use `X = English`.

## Card visual check (all 8 PNGs)

- P1: masthead, headline, lead, numbers box, TRY IT NOW, IN THE NEWS
  rail, THIS ISSUE, THE WORD, weather TO-FILL box, IN BRIEF, QUICK QUIZ,
  footer — clean, no overlaps.
- P2: feature, dates rail, OVER TO YOU, rink photo + caption, WORDS OF
  THE WEEK box, exercises A–D — clean.
- P3: feature, GLOSS notes, short-list rails, exercises A–D — clean.
- P4: feature, KORNEV / OVECHKIN rails, First Channel Cup + KHL tables
  with TO-FILL scores, closing para, exercises A–D — clean.
- P5: feature, film rails, exercises A–D — clean.
- P6: feature, week calendar, FOR & AGAINST, day-by-day strip, practice
  chart with bilingual disclaimer, exercises A–C — clean.
- P7: three language columns A2/B1/B2, Pushkin portrait + caption,
  ERROR CLINIC, WORD OF THE WEEK, readers' letters + disclosure,
  SENTENCES OF THE WEEK, NEXT ISSUE band — clean.
- P8: test sections A–H (113–150), model text, ANSWER KEY by page,
  Morozko illustration + caption, footer — clean. Last baseline
  y=2547.3 (`120. B — 10 January`), footer hline 2596, 48.7 px clear.

## Verdict

Round 1 complete. One defect found (F1) and fixed; all gates re-run green
after the fix. Ready for independent proofread.
