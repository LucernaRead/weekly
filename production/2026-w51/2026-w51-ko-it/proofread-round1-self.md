# Self-proofread round 1 — 2026-w51-ko-it

**Reader:** builder (self-proofread, NOT independent proofread).
**Scope:** full read of `2026-w51-ko-it.text.md` (build 4, 1475 lines, 150 exercises)
+ visual check of all 8 cards (build-2 cards for P1/P2/P5/P6/P8, unchanged
in build 4; P3/P4/P7 re-viewed on build-4 cards) + print-PDF text scan
(build 4, byte-identical print vs web).
**Verdict:** CLEAN after the 2 fixes below. This report does NOT certify FINAL;
independent proofread is the coordinator's call.

## Method
- Read the whole .text.md in order (P1–P8 + answers 1–150), checking every
  Italian gloss, box title, instruction, et-vous line, P7 clinic/frame/
  letters/disclosure, golden sentences, P8 keys/notes against the Korean
  source and the core's Chinese notes.
- Scanned all Latin-script words in the text (593 distinct) for English
  leaking into Italian glosses.
- D2 scan on build-3 SVGs (0 raw boundary hits) and on the print-PDF text
  (0 eaten-space hits; known spots verified with correct spacing).
- Viewed all 8 cards: overflow, overlap, truncation, orphan, wrong image,
  footer intrusion.

## Issues found and fixed (build 4)
1. **P4 gloss — wrong word.** `배출하다 esprimere` (core Chinese 涌现、产生).
   "esprimere" (to express) is wrong for "베스트11에 7명을 배출했어요"
   (fielded 7 players in the Best 11). Fixed to `배출하다 schierare`.
2. **P3 gloss — English, not Italian.** `합류 new entry` (core Chinese 加入).
   Fixed to `합류 unirsi`.
   Both fixed in `content34.py` via `fix_glosses.py` (count-verified),
   rebuilt (build 4, TOTAL 150, no warnings), re-exported; both words
   confirmed in the build-4 text.md and on the build-4 cards (re-viewed).

## Issues found and fixed earlier (build 3)
3. **P7 box title overflow (boxtitle_check DEFECT, +54px).**
   `이번 주의 틀　La struttura della settimana` shortened to
   `이번 주의 틀　La struttura` (fix_boxtitle_p7.py). Build-3 boxtitle:
   0 DEFECT. P7 card re-view pending after re-render.

## Checked and passed (no change)
- **Numbers/dates:** all 150 exercise answers spot-checked against articles
  (48.2 / 110.4 / 1,356 / 75% / 825조 → "825 bilioni di won" ✓ / 1,216억 달러
  → "121,6 mld di dollari" ✓ / 25억 원 → "2,5 mld di won" ✓ / 27,477 /
  74점 / 13골 13도움 / 44팀 / 30주년 / 52일 / 150분 / 300명 / 1,000원).
  Q57–60 past forms (이기다→이겼어요, 넣다→넣었어요, 확정하다→확정했어요,
  시작하다→시작했어요) correct; Q133–136 word-order notes correct.
- **Translation keys Q137–139** correct Italian; Q150 printed key "✓" same
  as core (registry label is the open-question note).
- **P7 clinic:** «중» spacing note, «을»/«은» final-consonant notes,
  «열리다» note — all correct Italian, all quote the right Korean forms.
- **P7 letters/disclosure:** editor's example + "Lettera d'esempio della
  redazione, non vera." + Italian VOL.9 carry-over note — matches the
  core's Korean/Chinese disclosure; no invented reader letter.
- **Golden sentences (P7 teaser):** 8/8 correct Italian translations with
  right page refs.
- **Loanwords kept deliberately:** "featuring" (standard Italian music term),
  "stop preventivo", "top 11", "record", "shortlist", "over 65", "dongzhi",
  "Gayo Daejeon" — all standard Italian usage or proper nouns.
- **Cards P1–P6, P8 (build 2):** no overflow, overlap, truncation or orphan;
  photos correct (battery, flu virus, Christmas lights, 1900s US football
  team, 1893 Montreal hockey, Yongpyong ski slope); footers "Pagina N di 8"
  on all pages; P8 keys end well above the footer; P8 model text 151 chars
  as labelled.
- **P7 card (build 4, re-rendered):** re-viewed after the re-render — the
  shortened title `이번 주의 틀　La struttura` now fits comfortably inside
  its box; all other P7 content unchanged and clean.
- **P3/P4 cards (build 4, re-rendered):** re-viewed — fixed glosses render
  correctly (`합류 unirsi`, `배출하다 schierare`); no other change.
- **Misread, not a defect:** P6 "윤석열 전 대통령과 김용현 전 국방부 장관"
  verified byte-identical in core and edition text exports.

## TO-FILL (inherited from core, unchanged)
- **#1 — Relegation playoff result (Dec 9/12).** Core prints the placeholder
  line "승강 플레이오프 결과는 인쇄 시점에 채워요" on P4; result not yet
  known at build time. Coordinator decision needed on fill timing.

## Files
- This report: `proofread-round1-self.md` (edition dir).
- Fixes logged in `FIX-LOG.md`.
