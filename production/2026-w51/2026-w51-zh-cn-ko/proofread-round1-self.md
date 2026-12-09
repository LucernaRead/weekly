# Self-proofread, round 1 — 2026-w51-zh-cn-ko (NOT FINAL)

Date: 2026-12-08. Reader: fan-out builder (self). Independent proofread
still required — this report is NOT a FINAL certification.

## Method

- Full read of all 407 Korean strings in the edition sources
  (extracted programmatically; `korean-strings.txt` in scratch).
- Digit-by-digit comparison of all 150 registry notes vs the core:
  76 differ, all of them unit/format conversions (1.25 million m² →
  125만 제곱미터; 3.47 million → 347만; Dec 16 → 12월 16일; $3M →
  300만 달러; 190,500 → 19만 500명; 21:06 → 21시 06분; 四 → 네).
  Every conversion re-checked arithmetically; no value changed.
- Three-way key check: registry vs core registry 150/150; printed keys
  in the PDF answers block 150/150; key-in-article 68/69 (see §2).
- Text-level identity: all 784 pure-Chinese core sentences checked
  against the edition `.text.md`; 11 absent, all explained (1 badge
  furniture + 10 fragments of the four translated P7 mixed paras, whose
  Chinese terms survive inline in the Korean text).
- All 8 cards viewed (build 1); P6 + P8 re-viewed after build 2.

## Findings — fixed (build 2)

Four Korean-layer errors, all fixed and re-gated (see FIX-LOG.md):

1. P6 chart title unit: `(백만 명)` → `(만 명)` (474 = 474만, not
   474 million).
2. Q74 note: `업무 과목 (I)` → `전공 과목 (I)`.
3. Q76 note: `업무 과목 (II)` → `전공 과목 (II)`.
4. Q18 note: `표준권 328위안` → `표준 티켓 328위안`.

## Observations — NOT fixed (core properties, for the coordinator)

1. **Q112 key not derivable from the printed issue.** The key is
   `中式DNA觉醒` (“The tenth buzzword: the awakening of Chinese
   DNA”). The string occurs 0× in the core's own `.text.md` and in
   the core sources outside the exercise itself (content7.py:57).
   The P7 articles name 9 of the 10 buzzwords; the tenth is named
   nowhere in the issue — a reader must know the external
   《咬文嚼字》 list. Pre-existing core property (core round 3 FINAL);
   not changed by this fan-out.
2. **Core P6 chart-title English gloss “(millions)” is wrong.**
   The chart values are in 万人 units (474 = 474만). The Chinese
   （万人） is correct; the core's English gloss would read 474 as
   474 million. This edition's Korean title uses the correct unit
   (만 명). The core gloss itself needs a core-side decision.
3. P2 “说说你自己” tail `편지 환영, 진짜 편지를 싣는다` is terse
   but grammatical and idiomatic enough (“독자 편지 환영” is in use);
   left as-is for the independent proofreader to judge.

## Conclusion

After the 4 build-2 fixes: no remaining issues found in the Korean
layer by this read. All gates green on build 2 (see WEEKLY-KIT.md).
TO-FILL items (3) and the Harbin opening date remain open, as in the
core. **Not FINAL** — independent proofread required.
