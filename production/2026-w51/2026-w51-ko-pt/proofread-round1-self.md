# Self-proofread round 1 — W51 ko-pt (fan-out, Portuguese readers)

**Scope:** full read of `2026-w51-ko-pt.text.md` (1,479 lines, all 150 exercises +
answers appendix), all 8 rendered cards (P1–P8, 2026-12-08 22:20–22:22Z), all
gate outputs. **Not final** — independent proofread follows (per brief; this
round does not certify FINAL).

**Result: 0 findings in the fan-out layer.** Every Portuguese string was read
against the Korean article it explains; all 150 keys/notes were checked
against the articles; all dates, numbers and facts are core-identical
(core-ko round-3 FINAL). Two core-state observations are flagged below for the
coordinator — both are byte-identical core content, not fan-out defects, and
were not changed.

## What was checked

- **Text read (full):** P1–P8 prose, boxes, gloss lines, all exercise stems and
  options, all 150 answer keys + notes in the appendix. Spot-verified facts:
  LG 15/7/8; flu 48.2 / 1,356 / 110.4 / 75% / 708 / 12.9 / 6 weeks / Dec 31;
  Signal eps 4–5 Dec 14–15; films Dec 16, ~150 min; Jeon Do-yeon Blue Dragon
  Nov 25, 3rd overall; Dongji Dec 22 05:50; FC Seoul 74 pts, 22W 8D 8L, MVP
  Lee Dong-gyeong 13G 13A, Yago 17G, coronation 27,477; Kim Tae-gun 3 yrs /
  25B KRW; Jungkook ~6 hrs standing, Dec 3 release, #1 Dec 6; SBS Gayo
  Daejeon 44 teams, 30th, Dec 24–25; Hanyang cheating Nov 29 / warrant Dec 2;
  budget 825 trillion, exports $121.6B, CPI +2.7%; drone appeal 23 yrs (1st
  instance 30 yrs); PBR <0.8. All match the articles.
- **Keys vs stems:** all 150 keys are the correct answer to their stem (MC
  options, completion numbers, match letters b/d/a/c ×4, past-tense forms
  이겼어요/넣었어요/확정했어요/시작했어요, sentence order, translation
  directions Q137–139 KO→PT / Q140 PT→KO). Q137–139 model answers are
  correct Portuguese renderings of the Korean stems; Q140's key is Korean,
  matching the PT→KO stem.
- **Portuguese language:** European Portuguese throughout (por mil, biliões,
  2.ª mão, «…», —, 1 356 with space thousands separator). No English, no
  Chinese, no Spanish leaks in the explanation layer (checked: 1 CJK char in
  the whole text.md — the deliberate 「中」 in the clinic note, see below;
  9,381 Hangul chars are the Korean core layer). Number formats consistent
  (48,2 / 121,6 mil milhões / 825 biliões).
- **Cards (visual, all 8):** no overflow, no overlap, no truncation, no
  orphan, no footer intrusion. P1 drop cap "1" is the "1" of "12월 6일" (lead
  para starts "12월 6일 일요일 새벽에…") — verified by crop. P2 date-strip
  labels fit one line each. P3 D2 spot "DDP, 보신각" shows its space. P4
  fixtures diagram + TO-FILL placeholder line render. P5 D2 spots
  ("'Afterglow', 김지웅의", "DAY6 스페셜", "SBS 가요대전은", "KSPO 돔에서")
  show spaces. P6 table + D-section instruction render. P7 clinic lines wrap
  cleanly ("usa-se" ends the line, "「열리다」." starts the next); photo is
  tight to the B1/B2 columns with 35px clearance (occlusion 0 flags). P8
  answers flow ends at Q150 baseline y=2455.2, clear of the footer rule at
  2580; model text + ski photo render; "150. ✓ Ver o modelo na secção H
  desta página (151 caracteres)" prints.
- **Gates (all green, see KIT):** run.py 0 overflows; freeze baseline 8/8;
  freeze diff adjudicated; p8 extract 150/150, compare CLEAN; occlusion 0;
  boxtitle 0; spill 0; pdftotext print vs web byte-identical; D2 CLEAN;
  three-way (a) 146/150 with only the 4 expected diffs, (b) 149/149, (c) 48/48.

## Core-state observations (flagged, not fixed — core is read-only)

1. **P8 Q130 option A reads "AAA를 봐요"** (core `content8.py:54`). A nonsense
   distractor ("AAA" as a viewing option) carried byte-identical into this
   edition. The key (B) is correct and the item works; the distractor is
   core content from a round-3 FINAL core, so it was left untouched.
   Coordinator's call whether the core should ever change it.
2. **P7 clinic note references 「中」** ("Deixe um espaço antes de 「中」.").
   This is a faithful translation of the core's note `content7.py:65`
   ("「中」要留空格。") — the core's Chinese gloss uses the character 中 for
   the Korean syllable 중 in the example 「15곳중에 7곳」. Same rendering as
   the ko-en fan-out precedent. Left as-is; the D2 gap before 「中」 measures
   4.74 SVG units (normal).

## TO-FILL carried over (unchanged from core)

- Relegation playoff result (Dec 9 / Dec 12) — P4 honest placeholder line
  「승강 플레이오프 결과는 인쇄 시점에 채워요」.
- VOL.9 carry-overs: SBS Gayo Daejeon results, Christmas, Dongji Dec 22,
  genuine reader letters / best P8 writing.
