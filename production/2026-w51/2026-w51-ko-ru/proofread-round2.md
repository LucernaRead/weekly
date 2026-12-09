# Proofread — round 2 (independent) — W51 ko-ru (VOL.8)

Date: 2026-12-08. Proofreader: independent round-2 (not the builder).
Scope: the whole edition as printed — Korean core text as inherited + Russian
explanation layer. Core `core-ko` is FINAL (round 3, 0 issues, 2026-12-07);
this round re-verified the fan-out independently and re-checked core facts
against fresh sources where they are printed in this edition.

## SHA verification (all four match the dispatch)

- Print PDF `Lucerna-VOL8.pdf` (53,750,175 B):
  `038a98e38ac2deca537313ce761096207db107e4d757bde740657f7d3186b952` ✓
- Web PDF `Lucerna-VOL8-web.pdf` (2,349,465 B):
  `4ca69a940888d2781435cbf41b0d1107bfbfc18eb30533009860f4ff1c57bbd6` ✓
- Text `2026-w51-ko-ru.text.md` (65,236 B):
  `8a30755ad2d31b5d79d86d1a324cfc33cd379ecbf7948df130ac82cb31fa9511` ✓
- `ABSTRACT.txt` (607 B):
  `67f5817b6c1f924462bed40ebd0f5df34f79e5d54c04184237beebf56b932ee6` ✓

## Gates re-run (independent, this round)

- **pdftotext print vs web**: byte-identical, 110,412 bytes each (`-layout`). ✓
- **freeze.py diff** (core-ko svg vs edition svg):
  P1–P7 net-added CJK = 0; P8 net-added CJK = 24 chars, all adjudicated —
  they compose exactly the Korean terms quoted in Russian P8 match-key notes
  (Q44 '두번째 시그널', Q45 '영화 두 편', Q46 '동지', Q61 'FC서울',
  Q62 '이동경', Q63 '김태군', Q64 '승강 2차전'), every term present in the
  core's Korean article text. Added Latin 46 = Russian translation text +
  song-title proper names ('Love Is Blind', 'Afterglow', 'SBS', 'LG', 'VOL.9')
  already in the core. No new target-language text. ✓
- **p8.py compare**: CLEAN — core 150 noted, edition 150 noted, missing [],
  extra 0, keydiff [137, 138, 139] only (Russian model answers, by design). ✓
- **occlusion_audit.py** (real run on edition svg/; built-in synthetic
  selftest passed first): **0 flags**. ✓
- **boxtitle_check.py**: 126 titles, 1291 body lines, **0 DEFECT**. ✓
- **spill_sweep.py**: 56 boxes, 459 candidates, **0 SPILL**. ✓
- **P8 true last baseline** (PDF span origins, web PDF p.8, footer spans
  excluded): 2518.2 px — footer band starts at 2596 px, clear by ~78 px.
  P8 answer min font **9.975 pt** (≥ 9.75 required). ✓
- **Numbering**: EXERCISE lines 134 + MATCH lines 32 = 150 exercises;
  per-page 10/18/18/18/18/18/12/38; answers 1–150 continuous, all parsed. ✓
- **Key-in-article** (article only, answers section excluded; my own script
  `scratch-proof-ko-ru-r2-dec08/key_in_article.py`): 150/150 after
  adjudicating two apparent misses — Q42 key `1000` vs article `1,000원`
  (same number, thousands-separator formatting only; printed key identical
  to core per p8 compare) and Q59 key `확정했어요` (past-tense transform of
  the stem `확정해요`; the exercise's whole point is the past-tense rewrite).
  Match pairings P2/P3/P4/P8-F verified letter-by-letter against the listed
  definition order (25=b, 26=d, 27=a, 28=c; 43=b, 44=d, 45=c, 46=a;
  61=b, 62=d, 63=c, 64=a; 141=b, 142=d, 143=a, 144=c). ✓
- **Gloss check**: 29 gloss lines, every headword present in the article. ✓
- **P7 phrases of the week**: 8/8 verbatim against the cited pages
  (1, 2, 2, 3, 3, 4, 5, 6), Russian translations correct. ✓
- **Model text (Q150/H)**: 151 chars excluding spaces, as printed. ✓
- **ABSTRACT.txt**: single line, Russian, no ASCII double quotes; names
  Lucerna, VOL.8, Korean weekly, LG attack, 7/15, flu 48.2, Second Signal
  ep. 4–5, Avengers/Dune, FC Seoul title, concerts, 150 tasks A2–B2. ✓
- **Dates/weekdays**: all verified with `date -d` (Asia/Seoul) — Dec 14 Mon,
  15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun, 22 Tue; Dec 6 Sun, Dec 7 Mon,
  Dec 2 Wed, Dec 4 Fri, Dec 11 Fri, Dec 9 Wed, Dec 12 Sat, Dec 5 Sat,
  Dec 3 Thu, Dec 8 Tue, Nov 29 Sun, Nov 22 Sun, Dec 1 Tue, Nov 25 Wed,
  Nov 28 Sat, Dec 24 Thu, Dec 25 Fri, Dec 31 Thu. ✓
- **Facts re-checked against fresh sources (2026-12-08)**:
  LG cyberattack Dec 6 ~04:30, all plants halted, 7/15 resumed by 3 p.m.
  Dec 7, LG CNS cloud intrusion suspicion (MoneyToday / IndustryWeek /
  BleepingComputer) ✓; flu week 48: 48.2 per 1,000, 6 weeks rising, 3.7×
  the 12.9 threshold, 1,356 hospitalisations, 5 weeks rising, last-season
  peak 708, A(H1N1)pdm09 (KDCA week-48 bulletin via dportal.kdca.go.kr) ✓;
  Nov exports $121.6 bn, monthly record (MOTIR, 2026-12-01) ✓; 2027 budget
  ₩825 tn, passed Dec 2, +₩4.1 tn vs draft (Korea.kr / Yonhap) ✓; Dongji
  Dec 22 Tue 05:50 KST, lunar 11/14, 중동지 (KASI calendar) ✓; Jeon Do-yeon
  Blue Dragon Best Actress Nov 25 (3rd career win), NYFCC Dec 1 (first
  Asian actor), '가능한 사랑' Korea's 99th Academy submission, shortlist
  Dec 15 ✓; Seoul E-Land lost 2–0 to Daegu Dec 5 and therefore meets
  last-place Gwangju in the relegation playoff Dec 9/12 (multiple outlets)
  — the paper's account is correct, not contradictory ✓; Seoul Winter
  Festival Dec 11–Jan 31 = 52 days inclusive ✓; FC Seoul 22W 8D 8L = 74 pts,
  38 games ✓.
- **猝期 check**: `猝` occurs 0 times in text.md; content56.py gloss is
  Russian `유예 отсрочка` (line ~144). ✓
- **Q39/Q111/Q112**: not applicable to the ko edition, per dispatch. Skipped.
- **8 cards viewed** (p1–p8, full page): no overflow, overlap, truncation or
  footer intrusion. P1 footer, P3 box title `12월 문화 달력　Календарь`,
  P8 F header + H example line re-checked at full page (D2 junctions clean;
  the apparent joined `Составьтепредложение` on the P5 Q79 crop is a zoom
  artifact — the SVG draws `Составьте` (x=1131.0) and `предложение`
  (x=1233.4) as separate nodes with a real gap, and pdftotext shows
  `Составьте предложение` 8×, joined form 0×). P8 answers block ends well
  above the footer; `150. ✓` prints as designed.

## Findings (2)

### 1. P8 Q130 option A is an unfilled placeholder: "AAA를 봐요"

- Location: `2026-w51-ko-ru.text.md:1105` —
  `EXERCISE: 토요일에 하은이는 무엇을 해요? A. AAA를 봐요 · B. 운현궁 동지 행사에 가요 · C. 시험을 봐요`
  Printed on PDF p. 8 and card `p8-siheom.png` (Q130, column 2).
- The option is not a Korean distractor; it is a stand-in that was never
  replaced. Every other distractor in the paper is a real Korean phrase
  (cf. Q129 `김장을 해요` / `스키를 타요`, Q131 `단풍을 봐요` /
  `김치를 담가요`). A reader sitting the test sees "AAA를 봐요".
- Origin: inherited from the frozen core — `core-ko/2026-w51-ko-zh-cn.text.md:1061`
  is byte-identical here. Core round 3 (FINAL, 0 issues) does not mention
  it; it was missed, not accepted (round 3's P8 note only spot-checked Q18
  and Q81).
- Fix: replace the option in the **core** with a real distractor (e.g.
  `김장을 해요`), then rebuild the core and re-fan-out the ko family (or at
  minimum this edition). A fan-out must not unilaterally change Korean
  text, so this is a coordinator/core decision, not a fan-out edit.

### 2. P2 flu-week date range is off by one day: "48주(11월 23~29일)"

- Location: `2026-w51-ko-ru.text.md:197` —
  `질병관리청 표본감시 기준 48주(11월 23~29일) 독감 의사환자 분율은 …`
- The KDCA surveillance week 48 is **11월 22~28일** (Sun–Sat), not
  11월 23~29일: Busan Metropolitan City Institute's weekly bulletin
  states `2026년 48주차(2026.11.22. ~ 2026.11.28.)`; the KDCA week-48
  bulletin was registered 2026-12-03 and secondary reports cite the data
  "2026-11-28 기준". The paper's figures for the week (48.2, 6 weeks
  rising, 3.7×, 1,356, 708) are all correct — only the parenthetical date
  range is shifted by one day (ISO Mon–Sun weeks were used instead of the
  KDCA Sun–Sat week).
- Origin: inherited from the frozen core (same sentence in core-ko).
- Fix: change to `48주(11월 22~28일)` in the **core**, then rebuild and
  re-fan-out. One-day parenthetical error; no exercise depends on it
  (Q23 asks only for the 6-week count).

## Not defects (recorded so they are not re-raised)

- Print PDF 53,750,175 B (CairoSVG FlateDecode) — not committed, per
  file-set rule; web PDF is the deliverable. Same as core.
- Q150 key stays frozen Chinese `(开放题，范文如下）` and P8 header
  `带 ✓ 的为范文题` stays Chinese — by design, as in the core.
- P4 relegation-playoff result placeholder (`승강 플레이오프 결과는 인쇄
  시점에 채워요`) — the core's honest TO-FILL; no result is stated as
  fact anywhere; exercises do not depend on it.
- P7 reader letter is the editor's example with disclosure — core decision,
  carried to VOL.9.
- Q136 key note `(Время действия — с «э»)` is terse but correct.
- Freeze-diff P8 net-added 24 CJK chars — adjudicated above, all
  legitimate Korean quotes in Russian key notes.

**Verdict: NOT FINAL — 2 issues.**
