# Proofread — round 3 (independent) — W51 ko-ru (VOL.8)

Date: 2026-12-08 (UTC). Proofreader: independent round-3 (not the builder, not
round-2). Scope: the whole edition as printed — Korean core text as inherited
+ Russian explanation layer. Core `core-ko` is FINAL; this round is a fresh
full re-proofread per SOP §8, not a re-check of the round-2 fix only.

## SHA verification (all four match the dispatch)

- Text `2026-w51-ko-ru.text.md` (65,236 B):
  `03f9e6628ce07af937342c043d0a12319f93f2c7e53d98590f24f80b99151cfd` ✓
- Print PDF `Lucerna-VOL8.pdf` (53,750,178 B):
  `1be3e8b803037543662448def2a9464caa1760f40938370b5e70fed4d3605281` ✓
- Web PDF `Lucerna-VOL8-web.pdf` (2,349,462 B):
  `9a06b4c36c0e82ce3753f0f21f48c3402c4a22350b43cea66f2ec22f3035cddf` ✓
- `ABSTRACT.txt` (607 B):
  `67f5817b6c1f924462bed40ebd0f5df34f79e5d54c04184237beebf56b932ee6` ✓

Note: the web PDF file is named `Lucerna-VOL8-web.pdf` (hyphen), not
`Lucerna-VOL8.web.pdf` as written in the dispatch; size and SHA-256 confirm
it is the dispatched file. Not a defect.

## Gates re-run (independent, this round)

- **pdftotext print vs web**: byte-identical, 110,412 bytes each (`-layout`).
  `22~28일` present 1× in print text; `23~29일` 0× in both PDFs. ✓
- **freeze.py diff** (core-ko svg vs edition svg, rc=0): P1–P7 net-added CJK
  = 0. P8 net-added CJK = 24 chars, composing exactly `두번째 시그널`,
  `영화 두 편`, `동지`, `FC서울`, `이동경`, `김태군`, `승강 2차전` — every
  term is a Korean quote inside a Russian P8 key note, and every term is
  present in the core's Korean article text. Added Latin 46 = Russian
  translation text + proper names (`Love Is Blind`, `Afterglow`, `SBS`,
  `LG`, `VOL.9`) already in the core. No new target-language text. P2
  added string `22~28` ×1 = the round-2 fix, present in the SVG too. ✓
- **p8.py compare**: CLEAN — core 150 noted, edition 150 noted, missing [],
  extra 0, keydiff [137, 138, 139] only (Russian model answers, by design). ✓
- **occlusion_audit.py** (real run on edition svg/, NOT --selftest; built-in
  synthetic selftest passed first: all 6 planted classes fired, clean
  controls silent): **0 flags**. ✓
- **boxtitle_check.py**: 126 titles, 1291 body lines, **0 DEFECT**,
  0 OBSERVE, 0 marginal. ✓
- **spill_sweep.py**: 56 boxes, 459 candidates, **0 SPILL**, 459 OBSERVE. ✓
- **P8 true last baseline** (PDF span origins, web PDF p.8, footer spans
  excluded): 2518.2 px — footer band starts at 2596 px, clear by ~78 px.
  P8 answer min font **9.975 pt** (≥ 9.75 required). ✓
- **Numbering**: EXERCISE lines 134 + MATCH lines 32 = 150 exercises;
  per-page 10/18/18/18/18/18/12/38; levels A2 50 / B1 73 / B2 27; answers
  1–150 continuous, all parsed; P8 sections A–H all present. ✓
- **Key-in-article** (article only, Answers section excluded; my own script
  `scratch-proof-ko-ru-r3-dec08/r3_checks.py`, stricter than round-2's):
  14 apparent misses, ALL adjudicated — Q57/Q59/Q60 past-tense transforms
  of article stems (the exercise's point is the past-tense rewrite);
  Q79/Q81/Q82 word-order assemblies (all components in the article);
  Q133–Q136 sentence-building from the P8 section-C word banks;
  Q137/Q138 Russian translation keys (cannot be substrings of Korean
  article by design); Q140 Korean translation of a Russian sentence;
  Q150 open question with no key. 0 real misses. ✓
- **Gloss check**: 22 gloss lines, every Korean headword present in the
  article text. Russian glosses spot-checked correct
  (e.g. 퍼지다 распространяться, 정점 пик, 출품작 фильм-претендент,
  항소심 апелляционный суд, -는 바람에 из-за … (неожиданно)). ✓
- **P7 phrases of the week**: 8/8 present verbatim in the cited pages
  (1, 2, 2, 3, 3, 4, 5, 6); Russian translations correct. (Note: quote 3
  `미리보기 서비스는 12월 18일에 끝나요` is a contiguous substring of the
  P2 sentence `연말정산 미리보기 서비스는 12월 18일에 끝나요` — no words
  altered, no new fact; recorded as an observation, not a defect.) ✓
- **Model text (Q150/H)**: 151 chars excluding spaces, as printed. ✓
- **ABSTRACT.txt**: single line, Russian, no ASCII double quotes; names
  Lucerna, VOL.8, Korean weekly, LG attack, 7/15, flu 48.2, Second Signal
  ep. 4–5, Avengers/Dune, FC Seoul title, concerts, 150 tasks A2–B2. ✓
- **Dates/weekdays**: all verified with `date -d` (Asia/Seoul) — Dec 14 Mon,
  15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun, 22 Tue; Dec 6 Sun, Dec 7 Mon,
  Dec 2 Wed, Dec 4 Fri, Dec 11 Fri, Dec 9 Wed, Dec 12 Sat, Dec 5 Sat,
  Dec 3 Thu, Dec 8 Tue, Nov 29 Sun, Nov 22 Sun, Nov 25 Wed, Nov 28 Sat,
  Dec 1 Tue, Dec 24 Thu, Dec 25 Fri, Dec 31 Thu. ✓

## Round-2 fix verified (independent)

- P2 flu sentence now reads `48주(11월 22~28일)` in `content12.py:172`,
  `2026-w51-ko-ru.text.md:197`, the SVG, and both PDFs (pdftotext).
  `23~29일` occurs 0× in all edition build sources (`.py`/`.txt`), 0× in
  both PDFs. The core still carries `23~29일` — untouched, as required;
  the fix is fan-out-only per dispatch.
- Flu figures independently re-checked against fresh sources (KDCA week-48
  bulletin, 2026-12-03/04; secondary reports citing dportal.kdca.go.kr,
  as of 2026-11-28): week 48 = **11월 22~28일** (Sun–Sat); 48.2 per 1,000;
  6 weeks rising (47주 41.1 → 48주 48.2); 3.7× the 12.9 threshold
  (48.2/12.9 = 3.74); 1,356 hospitalisations, 5 weeks rising; last-season
  peak 708 (≈2×, paper says "2배에 가까워요"); dominant subtype
  A(H1N1)pdm09. All correct. ✓
- Arithmetic re-checked: 48.2/12.9 ≈ 3.7 ✓; 1,356/708 ≈ 1.92 ("close to
  double") ✓; FC Seoul 22W 8D 8L = 74 pts, 38 games ✓; Seoul Winter
  Festival Dec 11–Jan 31 = 52 days inclusive ✓; 7 + 8 = 15 LG sites ✓.

## D2 junction retest (CJK↔Latin space eating)

- pdftotext scan for Hangul↔Cyrillic/Latin adjacency: all 52 hits are
  legitimate mixed-script proper nouns (LG에너지솔루션, FC서울, K리그,
  tvN, KIA, 비FA, 베스트11, 파이널A/B, 광주FC, 대구FC, AI, LG CNS, MVP,
  K리그2). No eaten space.
- **P5 Q79 `Составьтепредложение` re-measured, not taken on trust**: the
  four D-section instruction lines (Q79–Q82) share identical SVG geometry
  (`Составьте` x=1131.0, `предложение` x=1233.4, fs 19.5). Pixel analysis
  of the rendered card shows the ink gap between the two words is 6 blank
  columns (x 1229→1236) — the widest gap on the line, a normal word space
  (space advance ≈ 5.1 px at this size); all four lines are pixel-identical
  in that band. pdftotext: `Составьте предложение` 8×, joined form 0×.
  The joined look in the downscaled full-page view is a zoom artifact.
  Round-2's adjudication confirmed independently. NOT a defect. ✓

## Standing rulings respected (not re-argued)

- **P8 Q130 option A "AAA를 봐요"**: NOT a defect per coordinator ruling —
  deliberate distractor (AAA = Asia Artist Awards, W50 P5 topic). Left
  untouched, not listed as an issue, no core change requested.
- **Core-ko "猝期" typo**: `猝` occurs 0 times in all edition `.py` files
  (content56.py included) and in the text; the edition is clean. Core
  untouched.

## 8 cards viewed (p1–p8, full page)

No overflow, overlap, truncation, or footer intrusion on any page. P1
masthead/lead/photo/quiz clean; P2 flu box, date boxes, exercises clean;
P3 photo caption, calendars, match block clean; P4 standings box, football
calendar, photo clean; P5 gloss boxes, D-section clean (see D2 retest);
P6 table (15/7/8) renders correctly, exercises clean; P7 three grammar
columns, error clinic, reader letter, phrases of the week, next-week box
clean; P8 test sections A–H, photo, and the full answers block end well
above the footer, `150. ✓` prints as designed.

## Observations (checked, NOT defects)

- P7 quote 3 is a substring of its P2 sentence (drops `연말정산`); no words
  changed, still verbatim from the article.
- P5 gloss `매진 sold out`: an English loanword inside the Russian gloss
  layer; widely understood, not a factual or typographic error.
- Q150 key stays frozen Chinese `(开放题，范文如下）` and P8 header
  `带 ✓ 的为范文题` stays Chinese — by design, as in the core.
- P4 relegation-playoff result placeholder (`승강 플레이오프 결과는 인쇄
  시점에 채워요`) — the core's honest TO-FILL; no result stated as fact
  anywhere; exercises do not depend on it.
- P7 reader letter is the editor's example with disclosure — core decision,
  carried to VOL.9.
- Q136 key note `(Время действия — с «э»)` is terse but correct.

## Findings

None. 0 issues.

**Verdict: FINAL — 0 issues.**
