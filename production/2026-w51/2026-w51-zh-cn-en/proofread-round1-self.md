# Proofread round 1 — self-pass (builder), 2026-12-08

Edition `2026-w51-zh-cn-en` (target=zh-cn, reader=en), build 2 (final).
This is a SELF-pass by the builder. It is NOT a FINAL certification.
An independent proofread follows; publish is HELD until it lands FINAL.

## Method

- Full read of the exported text `2026-w51-zh-cn-en.text.md` (1,417 lines,
  47,261 bytes), P1–P8 in order, against the core's content: every
  headline, article paragraph, box, exercise stem, key and note.
- Visual check of all 8 rendered cards (`cards/*.png`, build-2 render):
  overflow, overlap, truncation, orphans, wrong image, footer intrusion,
  P7 attribution lines inside columns, tight to quotes.
- Automated gates (all green — see WEEKLY-KIT.md Measurements):
  freeze baseline 8/8, freeze diff added CJK 0, p8 extract 150/150,
  p8 compare CLEAN keydiff=[], occlusion 0 flags, boxtitle 0 DEFECT,
  spill 0 SPILL, checks.py PASS, three-way (a) 150/150 (b) 149/149
  (c) 150 checked missing=[], D2 scan 0 SPACE verdicts, edge scan
  0 TOUCH 0 NEAR, style_check rc=0.

## What was checked in the read

- P1: masthead/kicker/badge/tagline/date in English; band sub English;
  lead article, notes box, numbers box, coming-soon list, try-it-now
  (Q1–6), calendar, contents, word of the week (2 lines after fix F1),
  briefs, quick quiz (Q7–10) — all present, article text byte-identical
  to the core.
- P2: notes box, AI-phones article, practice example, "Did you know?",
  "And you?" (Chinese call + English translation), word cards with
  English glosses, golden sentence 「去之前，先看公告。」, exercises
  A–D (Q11–28) — all present.
- P3: UNESCO article, Star Awards article, culture dates, TO-FILL box
  (Chinese notice + English "TO-FILL: Star Awards results, to be filled
  before press time. Do not invent."), "And you?", exercises Q29–46.
- P4: luge + CBA + esports articles, fixtures table with English note,
  sports dates, TO-FILL box (PMGC/PGC champions), match-words box,
  "And you?", exercises Q47–64.
- P5: exam article, word boxes with English glosses (headwords kept,
  golden sentence 「先考这一轮」 inline), checklist with English glosses,
  exam dates, TO-FILL box (post-exam reactions), "And you?", exercises
  Q65–82.
- P6: deep-read article, chart note fully English, key points,
  three questions, "And you?", exercises Q83–100.
- P7: A2/B1/B2 columns (English teaching sentences, headwords kept),
  error clinic (4 items, English notes), sentence frame, readers'
  corner (example letter in Chinese + deferral disclosure + English
  editor's note), golden phrases ×8 with English glosses, teaser in
  Chinese (VOL.9), exercises Q101–112.
- P8: test sections A–F with English type names, writing prompt,
  132-character model answer, keys 1–150 with English notes, Q150 key
  frozen in Chinese "（开放题，范文如下）".
- Golden sentences: all 8 occur exactly 2× (article text + P7 phrases
  list), verified by checks.py.
- TO-FILL: 3 boxes, all present with Chinese notice + English line.
- No leftover Chinese furniture; no "2026-w51"/"W51"/"TODO" strings;
  footer "Page N of 8" ×1 per page; badge present.

## Visual check (all 8 cards)

- P1: clean. Word of the week now 2 lines, no rule crossing (fix F1
  verified on the card). Masthead, kicker, badge, quiz row, image and
  captions all clean.
- P2: clean. Notes box, word cards, exercises A–D, footer all clean.
- P3: clean. TO-FILL box, culture dates, "And you?" all clean.
- P4: clean. Fixtures table, TO-FILL box, match-words box all clean.
  OBSERVATION (not a defect): the luge photo's right edge crops the
  banner text ("var…") — that is the core's own image frame, unchanged
  by translation; the core round-3 FINAL passed it.
- P5: clean. Word boxes, checklist, TO-FILL box, exercises all clean.
- P6: clean. Chart bars + English note, key points, three questions
  all clean.
- P7: clean. Three columns, error clinic, sentence frame, readers'
  corner, golden phrases, teaser all clean; attribution lines inside
  columns, tight to quotes.
- P8: clean. Test sections, keys 1–150, model answer, footer all
  clean; entry 150 clear above the footer rule.

## Verdict

CLEAN — 0 issues found in the full read + visual check of build 2.
The one defect found during the build (P1 LINEX, fix F1) was fixed and
re-verified: occlusion 0 flags on build 2, word of the week 2 lines on
the P1 card.

Self-pass only. Independent proofread to verify.
