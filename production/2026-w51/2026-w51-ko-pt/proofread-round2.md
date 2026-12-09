# Independent proofread round 2 — W51 ko-pt (Portuguese readers)

**Scope:** full independent re-read of `2026-w51-ko-pt.text.md` (1,480 lines,
all 150 exercises + full answers appendix), all 8 rendered cards (P1–P8),
all mechanical gates re-run from scratch in
`scratch-proof-ko-pt-r2-dec08/` (own scripts; no content module was loaded
twice, no registry dumped, no SVG re-saved). Core-ko is round-3 FINAL;
this round judges the fan-out layer and verifies core inheritance.

**Result: 0 findings.** Two core-state observations are flagged below for the
coordinator — both are byte-identical core content, not fan-out defects,
and were not changed.

## SHAs verified (sha256sum, before and after the round — all match the brief)

- print `Lucerna-VOL8.pdf` (53,650,852 B):
  `113e777fd79a173858ff41f73af57ae3e791eec8ca9770c4bb3d879610557d76`
- web `Lucerna-VOL8-web.pdf` (2,253,365 B):
  `5a52cb8543920c2d89bf8df1fc72a4cf9063b0023afa8adfadd6917435680e14`
- `2026-w51-ko-pt.text.md` (56,717 B):
  `bf02f684202b8936cf9c3dce8db8400fc28a3ad4e371a59c182d8b1cfae9594e`
- `ABSTRACT.txt` (428 B):
  `0436fe985d2c7a9a72fba978aeb9a2eff5895df23a2c63fb260fbe6667179e24`

## Full text read (P1–P8 + answers)

- **Numbering:** exercises 1–150 continuous, no gaps/dupes; per page
  10/18/18/18/18/18/12/38; levels A2 50 / B1 73 / B2 27; types match the
  core counts (Completar a frase 48, Escolha múltipla 52, Ligar as palavras
  16, Texto com lacunas 13, Formar frases 8, Transformar 4, Verdadeiro ou
  falso 4, Traduzir 4, Escrever 1). 134 EXERCISE + 32 MATCH lines = 166
  stem lines in text.md.
- **Keys vs stems (all 150 re-checked by hand):** every key is the correct
  answer to its stem. Match letters re-derived from the right-hand lists:
  P2 D b/d/a/c, P3 D b/d/c/a, P4 D b/d/c/a, P8 F b/d/a/c — all correct.
  Past-tense conversions 이겼어요/넣었어요/확정했어요/시작했어요 correct;
  sentence-order keys (Q79–82, Q133–136) follow subject + time/place/object
  + verb; Q137–139 KO→PT model answers correct Portuguese; Q140 PT→KO key
  stays Korean and matches P8 §C Q130.
- **Facts/dates:** all weekdays re-verified with `date -d` (Asia/Seoul):
  Dec 14 Mon, 15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun, 22 Tue, 11 Fri,
  6 Sun, 7 Mon, 2 Wed, 3 Thu, 4 Fri, 5 Sat, 9 Wed, 12 Sat, Nov 25 Wed,
  28 Sat, 29 Sun, 22 Sun, Dec 8 Tue — every weekday claimed in the text
  matches the calendar. All numbers spot-checked against the articles
  (48.2 / 1,356 / 110.4 / 75% / 708 / 12.9 / 6 weeks / Dec 31; Signal eps
  4–5 Dec 14–15; films Dec 16, ~150 min; Jeon Do-yeon Blue Dragon Nov 25,
  3rd overall; Dongji Dec 22 05:50; FC Seoul 74 pts, 22W 8D 8L, MVP Lee
  Dong-gyeong 13G 13A, Yago 17G, coronation 27,477; Kim Tae-gun 3 yrs /
  25B KRW; Jungkook ~6 hrs, Dec 3 release, #1 Dec 6; SBS Gayo Daejeon
  44 teams, 30th, Dec 24–25; Hanyang cheating Nov 29 / warrant Dec 2;
  budget 825 trillion, exports $121.6B, CPI +2.7%; drone appeal 23 yrs,
  1st instance 30 yrs; PBR <0.8).
- **Portuguese layer:** European Portuguese throughout (por mil, biliões,
  mil milhões, 2.ª mão, «…», 1 356 with space separator, até ao). No
  English/Chinese/Spanish leaks in the explanation layer: exactly 1 CJK
  ideograph in the whole text.md — the deliberate 「中」 in the P7 clinic
  note (see below). 9,381 Hangul chars are the Korean core layer. Number
  formats consistent (48,2 / 121,6 mil milhões / 825 biliões).
- **Glosses:** every gloss line checked against its article; each glossed
  word genuinely occurs in the article it explains.
- **P7 quotes (8, with page refs):** 7/8 are verbatim full sentences from
  the cited pages; #3 is a contiguous substring (see observation 2 below).
  All 8 Portuguese translations are accurate.
- **TO-FILL:** relegation playoff result placeholder line carried over
  unchanged from the core (honest Korean line, no literal TO-FILL marker);
  VOL.9 carry-overs (SBS Gayo Daejeon results, Christmas, Dongji Dec 22,
  real reader letters / best P8 writing) carried over. No TO-FILL / TODO /
  FIXME / ko-zh-cn / ko-en / 2026-w50 strings in text.md or extracted PDF
  text.

## Core-ko content56.py:144 猝期 gloss — NOT reproduced in this edition

Core `content56.py:144` glosses 유예 as 「猝期、暂缓」 — the Chinese 猝期 is
a typo for 延期. This edition's P6 gloss (content56.py:144, text.md:791)
reads: `통과 aprovação · 유예 adiamento · 전년 동월 mesmo mês do ano
passado.` — **adiamento is the correct Portuguese for 유예 (deferral)**.
The core's Chinese typo did not propagate into the Portuguese layer, exactly
as in ko-en ("deferral"). No action needed in this edition; the typo lives
only in the core's Chinese gloss.

## Gates re-run (all green, this round)

- `tools/freeze.py diff` rc=0 — per-page added/removed strings identical to
  the builder's run (p1 +34/−35 … p8 +211/−783); added CJK chars 24, all
  Hangul, p8 only. Adjudicated independently: the 24 chars are repeats of
  Korean words already present on the core's P8 — note head terms
  (김태군, 서울, 승강, 차전, 편, 동지, 두번째, 시그널, 영화, 이동경) and
  past-tense pairs (넣다/넣었어요, 이기다/이겼어요, 시작하다/시작했어요,
  확정하다/확정했어요, 「에」) whose Chinese connectives became Portuguese;
  no new Korean article text. P7 added CJK = 0 (the 「中」 is inherited
  from the core). Added Latin 470 strings = the translation, expected.
- `tools/p8.py compare` rc=0 — core 150 noted, edition 150 noted,
  **CLEAN**, missing=[] extra_count=0, keydiff=[137, 138, 139] only
  (Q150 excluded by design — the ✓ line).
- `tools/occlusion_audit.py` rc=0 — selftest OK (all 6 planted classes
  fired), **0 flags** on the real run.
- `tools/boxtitle_check.py` rc=0 — 109 titles, 1,049 body lines,
  **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `tools/spill_sweep.py` rc=0 — 56 boxes, 408 candidates,
  **0 SPILL, 408 OBSERVE** (the two ABOVE −24.48px observes on P7 are the
  pre-existing core state: frame-title fragments 「~아야/해요」 above the
  box at (1439.5,1284.8,422.5,547.0); box layout core-identical).
- `pdftotext` print vs web — **byte-identical**, 53,526 bytes plain
  (106,093 bytes with `-layout`), text layer present.
- P8 true last line (PyMuPDF span origins, print PDF): lowest
  answer-block baseline 2533.6 SVG units (Q113, col 2), **46.4 units clear
  of the 2580 footer rule**; Q150 baseline 2455.2 SVG units; P8 min font
  9.975pt (floor 9.75pt); whole-doc min font 9.975pt.
- D2 gap check (en-pt method, re-run on the print PDF): **CLEAN** —
  19 junctions measured, all gaps 3.18–6.12 SVG units (normal space ~5 at
  20.5pt; P8 keys ~3.25 at smaller size). The script's "DEFECTS: 2" is its
  counter for the 2 NOT FOUND junctions, both explained: P7 "usa-se
  「열리다」" is a line-wrap point ("usa-se" ends the line, "「열리다」."
  starts the next — correct typesetting); P2 "독감이 빠르게" — Hangul word
  spaces render as advances (measured gaps 6.15/8.58). P7 "de 「中」"
  measures 4.74 SVG units (normal).
- Three-way key check (own script `three_way_r2.py`, reads text.md + core
  registry + print PDF text only): (a) text.md answers vs core registry
  **146/150**, diffs exactly [137, 138, 139, 150] (3 translated model
  answers + translated Q150 label); (b) printed P8 keys vs text.md answers
  **149/149**, Q150 prints "150. ✓ Ver o modelo na secção H desta página
  (151 caracteres)"; (c) key-in-article **48/48** — every Completar-a-frase
  key's first token (numeric keys included, commas normalised: Q42 "1000"
  matches article "1,000") occurs in its page's article body, answers
  section excluded.
- ABSTRACT.txt: 428 bytes, single line, no ASCII double quotes, Portuguese;
  contains masthead, target language, A2–B2, 150 exercises, real topics
  (LG cyberattack, flu 48.2, Signal eps 4–5, two films Dec 16, FC Seoul
  title, relegation playoff). VOL.8 in masthead/title; VOL.9 only in the
  next-week preview.
- Builder's `freeze.py baseline` log (scratch-fanout-ko-pt-dec08) re-read:
  8/8 byte-identical, core SVGs unchanged by the run.
- Stray-file check: coordinator's cleanup confirmed — no core
  proofread-round1/2/3.md and no `2026-w51-ko-zh-cn.text.md` in the
  edition dir; only the fan-out's own `proofread-round1-self.md` remains.

## Cards (visual, all 8 — read in full)

- **P1:** clean; drop cap "1" is the "1" of "12월 6일"; calendar, figures,
  quiz Q7–10 all fit; footer clear.
- **P2:** clean; date-strip labels one line each; "독감이 빠르게" spacing
  normal; exercises end well above the footer.
- **P3:** clean; "DDP, 보신각" shows its space; photo + caption + credit
  fit; match list aligned.
- **P4:** clean; fixtures diagram + TO-FILL placeholder line render;
  standings box, photo, K-league calendar all fit.
- **P5:** clean; D2 spots ("'Afterglow', 김지웅의", "DAY6 스페셜",
  "SBS 가요대전은", "KSPO 돔에서") show spaces; preview box fits.
- **P6:** clean; LG status table renders correctly; gloss "유예 adiamento"
  visible; "사이버 뉴스 읽는 법" + date boxes fit.
- **P7:** clean; clinic lines wrap cleanly ("usa-se" ends the line,
  "「열리다」." starts the next); space before 「中」 visible; frame box
  tight to the B1/B2 columns with clearance; rink photo + 8 quotes +
  next-week preview all in place.
- **P8:** clean; test sections A–H + model text + ski photo render;
  answers flow ends at Q150 baseline y=2455.2, clear of the footer rule;
  "150. ✓ Ver o modelo na secção H desta página (151 caracteres)" prints.

## Core-state observations (flagged, not fixed — core is read-only, round-3 FINAL)

1. **P8 Q130 option A reads "AAA를 봐요"** (core `content8.py:54`). A
   nonsense distractor carried byte-identical into this edition. The key
   (B) is correct and the item works. Coordinator's call whether the core
   should ever change it.
2. **P7 quote #3 drops its subject modifier:** the quote reads
   「미리보기 서비스는 12월 18일에 끝나요」 while the P2 sentence is
   「연말정산 미리보기 서비스는 12월 18일에 끝나요」 — the quote is a
   contiguous substring, not the full sentence. The other 7 quotes are
   verbatim full sentences. Core content, accepted in core round-3 FINAL;
   coordinator's call whether the core should ever restore 「연말정산」.

## Q39/Q111/Q112

Not applicable to this edition (ko target — no such items exist here).

**Verdict: FINAL — 0 issues.**
