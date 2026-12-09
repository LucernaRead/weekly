# Self-proofread report — 2026-w51-ko-en (round 1, builder self-check)

**NOT a FINAL certification.** An independent proofreader comes later.
Builder self-read of the full exported text (1,129 lines, 555 items) +
all 8 rendered cards + all gates. Edition built from core-ko (round-3
FINAL, 2026-12-07).

## What was checked

- Full read of `2026-w51-ko-en.text.md` (P1–P8, all exercises, all notes).
- Registry vs core registry; P8 printed keys vs registry (three-way).
- Gates: freeze baseline + diff (adjudicated), p8 extract/compare,
  occlusion audit, boxtitle, spill sweep, adapted check_core/check_gloss,
  orphan scan, date arithmetic.
- Visual: all 8 cards (overflow, overlap, truncation, orphan, wrong
  image, footer intrusion); D2 boundary crops at 3×.
- PDF layer: pdftotext print vs web byte-identical (52,901 B plain,
  108,263 B layout); raw vs slimmed byte-identical; P8 last baseline
  2530.35; P8 answer min font 9.975pt.
- Three-way: (a) registry keys vs core 147/150, diff=[137,138,139];
  (b) printed keys in PDF answers block 149/149; (c) key-in-article 149
  checked, 1 false positive (Q42 key '1000' vs article '1,000' —
  thousands-comma formatting, same number).
- Freeze diff adjudicated: added CJK ideographs = 1 fragment only
  ('「中」', the character under discussion); added Hangul strings are
  all re-wrap fragments of unchanged Korean text; added Latin 476, all
  from the translation map or re-wraps.
- D2 re-test: 4/4 boundaries verified visually at 3× (P3 `DDP, 보신각`,
  P5 `'Afterglow', 김지웅의`, P5 `DAY6 스페셜`, P8 Q81 `DAY6 콘서트는`)
  and by pdftotext (0 Latin/Hangul abutments).

## Findings fixed during this round

1. **F4 layout** (gate run 1): 2 SPILL (P2 date strip), 4 boxtitle
   DEFECT, 6 occlusion flags — all from English strings longer than the
   Chinese they replaced. Fixed by shortening (see FIX-LOG.md F4);
   gates re-run green.
2. **F5 note error** (self-read): P7 error-clinic note 'Leave a space
   after 「中」.' — wrong side; the space goes BEFORE 중. Fixed to
   'Leave a space before 「中」.' (see FIX-LOG.md F5).
3. **F6 render race**: first render straddled the F5 rebuild (print said
   'after', web said 'before'). Re-rendered from final SVGs; print vs
   web now byte-identical (see FIX-LOG.md F6).

## Findings NOT changed (inherited from core, for the independent reader)

- **'AAA를 봐요'** (P8 section C, Q2 option A: '토요일에 하은이는 무엇을
  해요? A. AAA를 봐요 · B. 운현궁 동지 행사에 가요 · C. 시험을 봐요'):
  byte-identical to core (content8.py:54, core text.md line 1061).
  A nonsense distractor in the core's FINAL text; not mine to change.
- **'100.5명' in 3 MCQ distractors** (P1 quiz, P2 A, P8 B): sanctioned
  by the core FIX-LOG (issue 3) — a stale value as a wrong option is
  acceptable. 110.4 appears ×6 in the PDF (P1, P2, numbers box ×2,
  P8 key Q18 ×2) and ×4 lines in the text export.
- **Q140 is now an EN→KO exercise** ('On Saturday I go to the Dongji
  event with my family. → ___', key Korean '토요일에는 가족과 동지 행사에
  가요.'): parallel to es-en Q139/140; flagged for the coordinator.
- **Q150 key frozen in Chinese** '(开放题，范文如下）': invisible in the
  PDF (Writing items print only the note); note translated to English.
- **P7 '「中」' character** in the error-clinic note is the character
  under discussion; the only CJK ideograph left in the text export.
- **P8 keys flow ends y=2531/2540** (core 2351): the English notes fill
  the answers block nearly to its bottom; last baseline 2530.35, footer
  rule 2596 — 65.65px clear. Verified visually, no intrusion.

## Text-read notes (no action)

- All dates/weekdays verified: Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 18 Fri, Dec 19 Sat, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 6 Sun,
  Dec 7 Mon, Dec 9 Wed, Dec 12 Sat, Dec 31 Thu.
- TO-FILL placeholder intact (Korean): '승강 플레이오프 결과는 인쇄
  시점에 채워요' (P4 box + P4 feature); no result stated anywhere.
- No U+FFFD anywhere; no 'TO-FILL'/'TODO'/'FIXME'/'VOL.7'/'W50' strings
  in the SVG text, print/web extracted text, or the export (leakage scan
  0 hits).
- English notes are consistent: 'Note — ' prefix on all glosses;
  instruction headers all English; box titles all English-glossed.
- P7 quotes: 8/8 verbatim Korean sentences with English translations;
  attribution lines ('1면' … '6면') intact.
- Reader-letter disclosure translated; editor's example letter kept in
  Korean with the English disclosure line.

## Conclusion

CLEAN after F1–F6. No remaining issues found by the builder. The edition
is ready for the independent proofreading round; it is NOT certified
FINAL by this report.
