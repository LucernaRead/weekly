# NOT FINAL — W52 core-ko independent proofread (round 2)

Date: 2026-12-14. Scope: full read of all visible text (text.md + cards
p1–p8 viewed individually + print-PDF renders p1/p6/p8), all 150 answers
recomputed against stems/prose/chart, facts/dates re-checked against
sources (not KIT self-report), mechanical gates re-run personally.
Builder round 1 (proofread-round1.md) read after forming findings.

## Findings (3)

1. **P5 Q76 answer key wrong (hard error).** Stem: 「'기프트' 7회는
   12월 2___일에 나와요」 — the blank is the units digit of 26일, so the
   answer is **6**. P8 answer list prints 「76. 7 — 《礼物》12月26日第7集」:
   it answers the episode number, not the blank. Source:
   content56.py registers answer "7" for this stem. Fix answer to 6
   (note can stay). All other 149 answers recomputed correct, incl.
   match sets 25–28 / 43–46 / 61–64 / 141–144 pair by pair, Q87
   1,738−441=1,297, Q97–100 true/false, translations 137–140,
   past-tense rewrites 57–60, model essay 158 chars in stated 150–200.

2. **P6 reader-facing production placeholder.** Prose prints
   「50주 수치는 인쇄 시점에 채워요」 ("week-50 figures will be filled
   in at print time") — this is the print edition, so the sentence is
   unfinished meta-text on a reader surface (KIT TO-FILL 2 admits it).
   The other five TO-FILL items are honestly worded for readers
   (확인하세요 / 보도됐어요 / 개봉 예정) and match KIT; this one is not.
   Week 50 (12-6~12-12) KDCA figures should exist before the 12-21
   issue date: fill the whole set (week/period/inpatients/ILI, chart)
   or rewrite as next-issue reporting. Do not let fan-out copy it.

3. **text.md drops the P2 flu-photo credit.** Print P2 caption ends
   「사진: CDC/F. A. Murphy — Public domain (Wikimedia Commons) · 자료
   사진」; 2026-w52-ko-zh-cn.text.md has the caption but no credit line
   (the other five photo credits are present in text.md). Site body
   would publish the photo without its credit. Fix export/source so
   text.md carries it. (Answers section ending at the header line in
   text.md matches the W51 published export; not a finding.)

## Verified clean

- **Four SHA recomputed personally, all match dispatch/KIT:**
  text 71971f56…d0d0a7 (39,660 B); print a01f38a2…bda7f (724,239 B);
  web b7d25ac8…0aec (1,493,491 B); ABSTRACT 491789d0…65dd1 (320 B,
  single Chinese line, no ASCII double quotes, facts match issue).
- **Mechanical gates re-run:** occlusion_audit svg → selftest OK,
  0 flags; boxtitle_check core-ko → 104 titles, 0 DEFECT/OBSERVE;
  spill_sweep → 0 SPILL; p8.py extract → noted set 150/150;
  check_core → gloss 0 fails, P7 quotes 8/8 verbatim on tagged pages,
  orphan 0; pdftotext print = web byte-identical (50,422 B, >0);
  no TO-FILL/TODO/VOL.8 literals on reader surfaces; numbering 1–150
  continuous, contents/cross-refs/page badges consistent.
- **check_gloss 11 "false positives" adjudicated one by one — builder
  is right on all 11:** 8 are Korean exercise instructions passed via
  glossline (빈칸에 알맞은 말을 넣으세요 ×5, 문장을 과거형으로
  바꾸세요, 말을 바른 순서로 놓아 문장을 만드세요, 문장이 맞으면
  맞다…), not gloss headwords, and each is printed on its page;
  3 are P7 grammar forms -부터/-까지/-이래, which occur in P7 prose in
  attached form (24일부터, 25일까지, 2020년 이래) — the checker only
  fails the hyphen-prefixed citation form. No gloss headword is
  absent from its page (check_core hand list 0 fails confirms).
- **CJK layering:** pdffonts print = Noto Serif/Sans CJK **kr** +
  Noto Sans CJK **sc** (Regular+Bold) + Newsreader +
  UnifrakturMaguntia; web same families (Lucerna-renamed). No JP/TC
  faces. Visually: Korean prose KR glyphs, Chinese glosses/answers SC
  glyphs (译注/韩语周报/连休), no wrong-glyph mixing spotted on
  p1–p8. D2 boundary spaces intact in print render (SBS 가요대전,
  KBS 연예대상, VOL.9, tvN '기프트'); A(H1N1)pdm09예요 is standard
  virus notation + particle. Kinsoku: no line-start orphan
  punctuation seen; orphan scan 0.
- **KDCA week-49 (official page re-fetched 2026-12-14):** every
  printed number matches — 1,738 inpatients / 223 sentinel hospitals,
  most since 2020 Jan wk2 1,956, last-season peak 708, 65+ 1,188 =
  68.4%, ILI 54.1/1,000 rising 7 weeks, 7–12세 125.9 / 13–18세 100.3
  (official full ranking confirms Q90 answer A), 86 positive-death
  reports vs 47, 30-day definition, A(H1N1)pdm09 ≈ vaccine strain,
  vaccination 77.3% / 65.6% at 12-10 17:00, target groups.
  P6 bar chart 42주 441 / 44주 460 / 46주 930 / 48주 1,361 / 49주
  1,738 matches the official 8-week series exactly (43/45/47주
  omitted, bars labelled by week); caption 「연습 데이터가 아니에요」
  is truthful — official data, source + date + unit printed.
- **Other facts re-checked:** SBS 가요대전 30th, first two nights
  12-24~25 일산 킨텍스, 44 teams, MCs 연준·안유진·성찬 / 지수·운학·
  신유 (all ex-인기가요 MCs, 안유진 5th year, 지수 first year-end MC),
  day lineups as printed (보아·유노윤호·나연·NCT 127·아이브·엔하이픈·
  라이즈 / 샤이니·CL·티아라·지수·스트레이 키즈·있지·베이비몬스터);
  동지 12-22 Tue 05:50, lunar 11-14 중동지, 팥죽 year; 광화문 마켓
  12-11~1-10 hours, 빛초롱 12-11~1-31 18:00–23:00, 한강 마켓
  12-24~27, 윈터페스티벌 52 days, 서울광장 스케이트장 12-18 open,
  1,000원/h incl. equipment, Fri/Sat 00:30, 12-24·31 01:00;
  KBS 연예대상 12-26 Sat 21:20 KBS홀, MC 신동엽·성시경·나연
  (prose correctly says 보도됐어요); 광주FC 승강 PO 1-1 (12-9),
  2-1 a.e.t. (12-12 광주월드컵경기장), agg 3-2, 아이데일 winner
  연장 전반 3분, 서울 이랜드 승격 실패 (서진석/민성준 are real
  match figures used only as Q48 distractors — acceptable);
  ski closures 무주덕유산 12-6 / 비발디파크 12-8, 알펜시아 night
  from 12-19; OTT 천천히 강렬하게 파트3 16–22회 + 크로스 2 on
  12-25, 에밀리 시즌6 (final) 12-24, tvN 기프트 Sat/Sun 21:10,
  7회 12-26 / 8회 12-27; KTX 2-month booking, 12-25 train opened
  10-25, waitlist deadline 12-23. Dates/weekdays verified with
  `date -d` (Asia/Seoul): 12-21 Mon … 12-25 Fri, 12-26 Sat,
  12-27 Sun, 12-31 Thu, 2027-01-01 Fri; 12-9 Wed, 12-12 Sat,
  12-18 Fri. Headline 28 chars stripped; first sentence short.
- **Images (6):** captions match pictures, old photos year-labelled
  자료 사진, credits printed under each in print. Licences:
  christmas.jpg CC0 Striker9498 verified via Commons API
  (File:20161204 여의도순복음교회.jpg, CC0, 2016-12-04);
  ddp.jpg CC0 lumoplank (DDP2376) and ski.jpg CC0 Kalatpadai
  2013-03-10 corroborated in independent reuse credits;
  flu.jpg CDC/F. A. Murphy 1976 PD, soccer.jpg Bain PD,
  rink1893.jpg Notman 1893 PD — all consistent with CREDITS.md,
  no artist portraits, P5 photo-less, P6 chart instead. No
  CC BY/BY-SA/KOGL image used.
- **Print slimming:** rendered slim print p1/p6/p8 personally —
  text sharp, no visible degradation vs cards, chart bars/numbers
  crisp, P8 answers legible, footer clear. Builder's raster-diff
  claim (0.0043–0.0058) is consistent with what is visible: none.
- **TO-FILL 6 vs KIT:** items 1,3,4,5,6 prose placeholders match KIT
  and assert nothing unconfirmed (no V리그/KBL matchup or time, no
  broadcast time, no reopening date, film/OTT 예정·보도 wording);
  item 2 is finding 2 above. Avoided topics (weather, dongji events,
  cake prices, chart reversals) indeed absent.
- **W51 promises (ko, 4):** Christmas covered P1/P2/P3/P5 ✓;
  Dongji 12-22 P1/P2/P8 ✓; reader letter — P7 new editorial example
  (민준) + Korean/Chinese disclosure, carried to VOL.10 ✓ by F-MAIL
  rule; SBS results — schedule/MC/lineup covered, results TO-FILL 1
  (show is after production date) ✓ as far as possible. W51 internal
  승강 PO result reported P4 ✓. P7 VOL.10 teaser present.
- Korean spelling/particles/spacing and Chinese glosses read through
  in full; intentional errors confined to P7 실수 병원. Explanation
  layer is Simplified Chinese throughout, no residual other-language
  explanation. P4/P5 lower-page whitespace is layout, not a defect.

## Verdict

NOT FINAL — 3 findings above (1 hard answer-key error, 1 reader-facing
placeholder sentence, 1 text.md credit omission). No files changed.
