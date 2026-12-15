# FINAL — W52 core-ko independent proofread (round 3)

Date: 2026-12-14. Scope: full re-proofread from scratch — all visible
text read (text.md in full + cards p1–p8 viewed individually), all 150
answers recomputed against stems/prose/chart, facts/dates re-checked
against fresh sources (not KIT self-report), mechanical gates re-run
personally, round-2's 3 findings confirmed fixed one by one. No files
changed except this report; nothing published.

## Round-2 findings — all 3 confirmed fixed

1. **Q76 key = 6.** P5 stem 「'기프트' 7회는 12월 2___일에 나와요」;
   P8 printed key now 「76. 6 — 《礼物》12月26日第7集」 (seen on card
   p8 and in pdftotext of the slim print PDF). Correct.
2. **P6 placeholder meta-text gone.** 「50주 수치는 인쇄 시점에 채워요」
   no longer appears anywhere (grep of text.md and pdftotext: no
   인쇄 시점 / 채워요 / TODO / VOL.8). P6 now reads 「50주 수치는 아직
   발표 전이에요 [TO-FILL 2026-12-18].」 — honest reader-facing
   wording plus the literal marker.
3. **text.md photo credits complete.** All 6 credits present in
   2026-w52-ko-zh-cn.text.md, including the restored P2 line
   「사진: CDC/F. A. Murphy — Public domain (Wikimedia Commons) · 자료
   사진」, identical to print. The other five (Striker9498 CC0,
   lumoplank CC0, Bain News Service PD, William Notman & Son PD,
   Kalatpadai CC0) also present.

## TO-FILL alignment (7 markers, KIT 1–6)

Exactly 7 literal `[TO-FILL <date>]` markers on reader surfaces, in
text.md, print PDF and cards, one-to-one with KIT TO-FILL 1–6:
item 1 P3 rail [2026-12-25]; item 2 P6 [2026-12-18]; item 3 P4
V리그/KBL [2026-12-25]; item 4 P4 ski reopening [2026-12-20];
item 5 P3 KBS 연예대상 MCs [2026-12-26]; item 6 P3 film
[2026-12-25] + P5 OTT [2026-12-25]. Surrounding wording asserts
nothing unconfirmed (확인하세요 / 보도됐어요 / 개봉 예정 / 아직 발표
전이에요; no matchup, broadcast time, reopening date or result
claimed). No other production meta-text on any reader surface.
Markers sit cleanly in flow on cards p3/p4/p5/p6, no overflow.

## Four SHA recomputed personally — all match dispatch/KIT

- text 2026-w52-ko-zh-cn.text.md: 39,888 B,
  cd5d874757e20fedde99efbab9fa42847d0923f518ef88490987cc37b962f1ef
- print Lucerna-VOL9.pdf: 725,160 B,
  13fff154091eda55fbbd9ada58011da399c8a573bb76b862c12d28349d8db958
- web Lucerna-VOL9-web.pdf: 1,494,217 B,
  ac66fdc60cffc3306ece7fa757b86e25b67e755af794c26f333e48b7c02f68e6
- ABSTRACT.txt: 320 B,
  491789d0e15820131185c8e086c2ac6e005faadc0554f2aa454f3810d5565dd1
  (single Chinese line, no ASCII double quotes; facts match issue:
  Friday Christmas 3-day holiday, 가요대전 30th/first two nights/44
  teams, dongji, flu 1,738, A2–B2, 150 questions.)

## Mechanical gates re-run personally

- occlusion_audit svg: selftest OK (all 6 planted classes fired),
  0 flags.
- boxtitle_check: 104 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 52 boxes, 0 SPILL.
- p8.py extract --total 150: noted set 150/150, numbering 1–150
  continuous; contents/cross-refs/page badges consistent (P1 contents
  A2 / A2→B1 / B1 / B1 / B2 / A2→B2 / 全部 match page headers).
- check_core: gloss fails 0, P7 quotes 8/8 verbatim on tagged pages,
  orphan scan 0.
- pdftotext print = web byte-identical (50,578 B, >0); both PDFs
  8 pages. Print <1MB (725,160 B), web 1,494,217 B.

## Answers — all 150 recomputed, all correct

Every key checked against its stem, prose and chart, including match
sets 25–28 / 43–46 / 61–64 / 141–144 pair by pair, Q76 = 6 (above),
Q87 1,738−441 = 1,297, Q88 1,188/1,738 = 68.4%, Q97–100 true/false
(1,738 < 1,956 틀리다; 1,738 > 708×2 맞다; 30-day definition 맞다;
65.6% < 77.3% 틀리다), past-tense rewrites 57–60, word-order 79–82 /
133–136, translations 137–140, model essay 158 chars (recounted,
in stated 150–200).

## Facts and dates — fresh source check (2026-12-14)

- **KDCA week 49** (official page re-fetched today): every printed
  number matches — 1,738 inpatients / 223 sentinel hospitals, most
  since 2020 Jan wk2 1,956, last-season peak 708, 65+ 1,188 = 68.4%,
  ILI 54.1/1,000 rising 7 weeks, 7–12세 125.9 > 13–18세 100.3
  (official ranking confirms Q90 = A), 86 positive-death reports vs
  47, 30-day definition, A(H1N1)pdm09 ≈ vaccine strain, target
  groups, vaccination 77.3% / 65.6% at 12-10 17:00. P6 chart
  42주 441 / 44주 460 / 46주 930 / 48주 1,361 / 49주 1,738 matches
  the official 8-week series exactly; caption truthfully states
  official data, not practice data, with source/date/unit.
- **SBS 가요대전**: 30th, first two nights 12-24~25 일산 킨텍스,
  44 teams, MCs 연준·안유진·성찬 / 지수·운학·신유 (ex-인기가요 MCs,
  안유진 5th year, 지수 first year-end MC), day lineups as printed
  (24일 보아·유노윤호·나연·NCT 127·아이브·엔하이픈·라이즈; 25일
  샤이니·CL·티아라·지수·스트레이 키즈·있지·베이비몬스터).
- **동지** 12-22 Tue 05:50, lunar 11-14 중동지, 팥죽 year (KASI
  calendar data via multiple corroborations).
- **Seoul** (city official page re-fetched today, updated
  2026-12-14): 광화문 마켓 12-11~1-10 Sun–Thu 17:30–22:00, Fri/Sat
  –22:30; 빛초롱 12-11~1-31 18:00–23:00; 윈터페스티벌 52 days
  (recounted 12-11~1-31 inclusive = 52); 서울광장 스케이트장 12-18
  open, 1,000원/h incl. equipment, Fri/Sat 00:30, 12-24·31 01:00;
  한강 마켓 12-24~27 (hours: see ambiguity note).
- **KBS**: 가요대축제 12-18; 연예대상 12-26 Sat 21:20 KBS홀, MC
  신동엽·성시경·나연 (prose correctly says 보도됐어요 + TO-FILL).
- **광주FC 승강 PO**: 1-1 (12-9), 2-1 a.e.t. (12-12 광주월드컵경기장),
  agg 3-2, 아이데일 winner 연장 전반 3분, 서울 이랜드 promotion
  failed. Fulfils W51 internal TO-FILL.
- **Ski**: 무주덕유산 closed from 12-6, 비발디파크 from 12-8,
  알펜시아 night skiing from 12-19 — all corroborated; reopening
  dates not asserted (TO-FILL 4).
- **OTT/film**: 천천히 강렬하게 파트3 16–22회 + 크로스 2 on 12-25,
  에밀리, 파리에 가다 S6 (final) 12-24, tvN 기프트 Sat/Sun 21:10,
  7회 12-26 / 8회 12-27 — corroborated, TO-FILL 6 retained.
- **KTX**: 2-month booking from 07:00, 12-25 train opened 10-25,
  waitlist deadline 12-23 (2 days before) — as printed.
- Dates/weekdays verified with `date -d` (Asia/Seoul): 12-21 Mon …
  12-25 Fri, 12-26 Sat, 12-27 Sun, 12-31 Thu, 2027-01-01 Fri;
  12-9 Wed, 12-12 Sat, 12-18 Fri, 12-20 Sun, 12-23 Wed. Headline
  28 chars stripped (recounted); first sentence short for excerpt.

## Images and layout (cards p1–p8 viewed individually)

6 photos, captions match pictures, old photos year-labelled 자료
사진, credit printed under each in print and now in text.md.
Licences per assets/CREDITS.md (christmas CC0 Striker9498 2016,
flu PD CDC 1976, ddp CC0 lumoplank, soccer PD Bain, rink1893 PD
Notman 1893, ski CC0 Kalatpadai 2013); no artist portraits, P5
photo-less, P6 official-data chart. No overflow, overlap, footer
intrusion or truncated text on any page; P8 answers legible and
clear of the footer; lower-page whitespace on P4/P5 is layout, not
a defect.

## CJK layering (KR + SC)

pdffonts print = Noto Serif/Sans CJK **kr** + Noto Sans CJK **sc**
(Regular+Bold) + Newsreader + UnifrakturMaguntia; web same families
Lucerna-renamed (KR + SC). No JP/TC faces. Visually Korean prose in
KR glyphs, Chinese glosses/answers in SC glyphs (译注 / 韩语周报 /
连休 / 歌谣大战), no wrong-glyph mixing spotted p1–p8. D2 boundary
spaces intact (SBS 가요대전, KBS 연예대상, VOL.9, tvN '기프트');
A(H1N1)pdm09예요 is standard virus notation + particle. No
line-start orphan punctuation; orphan scan 0. Explanation layer is
Simplified Chinese throughout, no residual other-language
explanation; intentional errors confined to P7 실수 병원.

## W51 promises (ko, 4)

Christmas covered P1/P2/P3/P5 ✓; Dongji 12-22 P1/P2/P8 ✓; reader
letter — P7 editorial example (민준) + Korean/Chinese disclosure,
carried to VOL.10 ✓ by F-MAIL rule; SBS results — schedule/MCs/
lineups covered, results TO-FILL 1 (show is 12-24~25, after the
2026-12-14 production date) ✓ as far as possible. P7 VOL.10 teaser
present (year-end final nights, 1-1 Friday 3-day holiday, letters).

## Ambiguity note (not a finding; for the fill round)

로맨틱 한강 크리스마스 마켓 opening hour: paper prints 오후 1시부터
(P2, P3), matching the Seoul city official page body text
(13:00~21:00, re-fetched today). The same page's poster image alt
and the organizer's poster say 14:00~21:00, and secondary roundups
flag the conflict. Paper follows one official listing, so no error
is proven; coordinator may wish to recheck the organizer notice
before the issue week and align if 14:00 is confirmed.

## Verdict

FINAL — full round, zero findings. Round-2's 3 findings all fixed
and confirmed; 7 TO-FILL markers aligned with KIT 1–6; four SHA
match; all gates green. TO-FILL fills remain due per KIT dates
before publication/fan-out copies are finalized.
