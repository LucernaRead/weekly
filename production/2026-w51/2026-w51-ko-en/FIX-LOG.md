# FIX-LOG — 2026-w51-ko-en (fan-out from core-ko)

All changes are to the explanation layer (English) only. Korean target
content (articles, headlines, stems, keys, facts, captions, model text) is
byte-identical to core-ko except the three sanctioned translation keys
Q137–139 and the Q140 stem direction change (see below).

## F1 — Map application (2026-12-08, apply_map.py)
- 232 CJK literals translated to English (map.json in
  scratch-fanout-ko-en-dec08/). Two-phase apply: counts verified in order
  first, abort without writing on mismatch; then repointed content*.py
  OUT paths and render.py BASE to the edition dir; then no-U+FFFD +
  compile checks. Fixes during map building: '首尔积分74分' count 1→2;
  duplicate '电池是电动车的心脏。' entry removed (prologue + P7 section
  listed twice).
- Type names → English (Sentence completion / Multiple choice /
  Vocabulary matching / Cloze choice / Sentence building / Sentence
  transformation / True or false / Translation / Writing); instructions
  填空→Fill in the blank, 改写→Rewrite, 把词和说明配对→Match the word
  to its description, 把词和释义配对→Match the word to its definition.
- Gloss prefix '译注｜' → 'Note — '; foot line → 'Lucerna　KOREAN WEEKLY
  VOL.8　Korean text　English explanations'; page line → 'Page {n} of
  {total}'.
- Legitimate translation keys: Q137–139 Chinese model answers → English
  ('December 6 is a Sunday.', 'The flu ILI rate is 48.2.', 'The two films
  open on the same day.'); Q140 stem Chinese → English ('On Saturday I go
  to the Dongji event with my family. → ___'), key stays Korean — Q140 is
  now an EN→KO exercise (parallel to es-en Q139/140). Q150 key stays
  frozen in Chinese; only its note translated.

## F2 — Note-head fixes (2026-12-08, fix_notes.py)
- 7 match-set note heads in content34.py: P3/P4 notes had Chinese heads for
  Korean terms; heads now the Korean terms ('《第二个信号》' → "'두번째
  시그널'", '两部电影' → '영화 두 편', '冬至' → '동지', 'FC首尔' →
  'FC서울', '李东炅' → '이동경', '金泰君' → '김태군', '升降级附加赛次回合'
  → '승강 2차전').

## F3 — Instruction headers (2026-12-08, fix_instructions.py)
- The exercise-section instruction headers (e.glossline calls) are written
  in Korean in the core, so the CJK extractor never saw them — but they are
  instructions (brief: 题干说明), the same class es-en translated from
  Chinese. 15 literal translations (count-verified), e.g. '2면의 글을 읽고
  맞는 답을 고르세요.' → 'Read the page 2 article and choose the correct
  answer.', '빈칸에 알맞은 말을 넣으세요.' → 'Fill in the blank with a
  suitable word.' (×5), '문장을 과거형으로 바꾸세요. …' → 'Change the
  sentences to the past tense. …', content8 writing-task glossline →
  'This is a writing task (there is no single correct answer). Below is a
  151-character example.'

## F4 — Layout fixes after first gate run (2026-12-08, fix_layout.py)
- P2 date-strip labels wrapped to a 2nd line and spilled 8.76px below the
  150px strip box, overlapping the memorise sentence (2 SPILL + 2 TEXTX):
  'December 18: the year-end tax preview ends' → 'December 18: tax
  preview ends'; 'December 19: Dongji event at Unhyeongung' →
  'December 19: Dongji at Unhyeongung' (both now 1 line at 19pt/378.5px).
- Four box titles overhung their 422.5px box (boxtitle DEFECT +26.9 /
  +66.8 / +71.8 / +148.9px; P5 also TEXTX, P6 also COVER 35%): 'This week
  in figures' → 'Figures'; 'December culture calendar' → 'Culture
  calendar'; 'Youth figures for December' → 'Youth figures'; "This week's
  economy in figures" → 'Economy figures' (measured with text_w at 23pt
  bold sans; new overhangs ≤ −9.4px).
- P8 F match_set instr (19.5pt, starts x+196 in a 422.5px column) spilled
  ~60px into the next column (2 TEXTX): 'Match the word to its
  definition' → 'Match word to definition' (text_w 225.2 ≤ 226.5 budget).
- After the fixes: boxtitle 0 DEFECT, occlusion 0 flags (NEW vs core 0),
  spill 0 SPILL (413 OBSERVE vs core 406).

## F5 — Self-proofread fix (2026-12-08, fix_note.py)
- P7 error-clinic note for '15곳중에 7곳': 'Leave a space after 「中」.'
  → 'Leave a space before 「中」.' The space goes BEFORE 중 ('15곳' +
  ' ' + '중에'); the core's Chinese note '「中」要留空格。' names no side,
  and 'after' over-specified the wrong side. Source + map.json updated.

## F6 — Re-render (2026-12-08)
- The first render (build 3 SVGs) raced with the F5 rebuild: render.py
  read the P7 SVG before the fix and webpdf.py after it, so the print PDF
  said 'after' and the web PDF 'before' (pdftotext differed by exactly 1
  byte). Re-rendered both PDFs from the final build-4 SVGs; print vs web
  text layers now byte-identical. Lesson recorded in the KIT: never run
  run.py while a render driver holds the lock.
