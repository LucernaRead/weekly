結論：定稿 (FINAL)

# W50 en-ko Round 2 校對報告 (VOL.7, 2026-W50, 12월 7–13일)

- 校對者: Round 2 독립 교정자 (round 1과 무관하게 처음부터 전량 재검증)
- 校對日: 2026년 12월 6일
- 校對 대상: **2026년 12월 5일 sync 산출물** (en core fix6 Q126 재동기화본). Round 1(12월 1일) 산출물이 아님.
- **定稿範圍: 填數前 버전. T1–T4 TO-FILL 填數 및 재렌더링 후, 반드시 완전한 전량 재교정(라운드 3)을 다시 한다.**

## 1. 제품 SHA-256 검증 (작업 시작 시 직접 확인, 전부 일치)

| 파일 | SHA-256 | 크기 |
|---|---|---|
| print `The-Lucerna-VOL7-en-ko.pdf` | `68fd072ffd61ef670734fd0ded188da7ea8e1261ccf1b823c4eccd3477075a76` | 18,487,301 B |
| web `The-Lucerna-VOL7-en-ko.web.pdf` | `829f90d997d3ed8ab9ec03f2f24a7a34a22e885ab35eca6087748f460cd03ba6` | 1,922,473 B |
| `2026-w50-en-ko.text.md` | `0d0674f00fda18e0964caf1b7acf33927618311c15139d44338c54d8ce627931` | 54,368 B |

## 2. TO-FILL 확인 (4/4 intact, 결과 미리 기입 없음)

- `.text.md` 내 TO-FILL 마커 4/4 (T1 SPOTY, T2 Strictly 준결승 명단, T3 정글 결승 날짜·우승자, T4 Matchweek 15 결과)
- print PDF 텍스트 레이어 내 "TO BE FILLED IN" 박스 4개, 결과 미리 기입 없음
- T1–T4 결과는 2026년 12월 6일 오전 기준 아직 존재하지 않음 (SPOTY 12월 13일, Strictly 준결승 12월 12일, 정글 결승 12월 7일, Matchweek 15 12월 12–14일) — PRE-FILL 정당한 상태

## 3. 연습문제 150문 전량 재검증

- `.text.md` 전문(1,333행) 통독 + 답안 150개 전수 재도출: 전부 정답과 일치
- 레지스트리 독립 교차검증: `content*.py` + `bslib4.py` + `svglib.py`를 scratch에 복사해 덤프 → 레지스트리 150문, 페이지별 10/17/18/18/18/18/12/39, 레벨별 A2:59 / B1:67 / B2:24. `.text.md` 답안 150행과 대조 → **150/150 일치, 차이 0**
- Q126 fix6 확인: 새 지문 "요금이 443파운드 오릅니다 … A. 26% · B. £443 · C. £100"이 `content8.py`, `svg/p8-test.svg`, print P8 텍스트 레이어에 모두 존재. 구 지문 없음. 정답 B(£443) 정확: £2,166 − £1,723 = £443. Q83(구 지문) untouched.
- 8개 golden sentence가 P1–P6 본문과 단어까지 일치, 페이지 표기(P1, P2, P3, P4, P5, P6, P6, P3) 전부 정확
- 모델 텍스트: 빌드 자체 카운트 97단어 (80–100 요건 충족)
- 연산 재검증: £1,723→£2,166 = +£443 = +25.7% ≈ 26% ✓; 연습 청구서 £80+£63=£143/월, ×12=£1,716/년, +26% ≈ +£37 → £180/월 ✓

## 4. 사실 검증 (브라우저 검색으로 직접 재확인)

전부 확인, 불일치 없음:

- **SPOTY**: Harry Kane 2026 Ballon d'Or (10월 27일, 런던, 25년 만의 잉글랜드인) ✓; Josh Kerr 마일 세계기록 3:42.66 (7월 18일 런던, World Athletics 공인) ✓; Amy Hunt 버밍엄 2026 유럽선수권 4관왕(100m, 200m, 4×100m, 혼성 4×100m, 단일 대회 4관왕 최초) ✓; Matt Weston 밀라노 코르티나 2026 더블 올림픽 챔피언(남자 스켈레톤 + 혼성 단체, Tabitha Stoecker) ✓; Rory McIlroy 마스터스 2026 2연패(12언더 276, 셰플러 1타 차) ✓
- **SPOTY 쇼**: 12월 13일 일요일 17:45–19:15, Salford(MediaCity), BBC One + iPlayer; 9개 상 중 5개 공개 투표; 진행 Clare Balding, Gabby Logan, Alex Scott; 쇼트리스트 미발표, 12월 7일 월요일 발표 예정 ✓; BBC Men's Footballer of the Year 5명(Bellingham, Kane, Mbappé, Rodri, Yamal), 투표 11월 27일 금요일 9시 마감 ✓
- **Strictly 시리즈 24**: 진행 Emma Willis, Josh Widdicombe, Johannes Radebe; Blackpool week 9 (11월 21일 토요일, Tower Ballroom, 8커플, 공동 1위 39/40 — Cach/Maddie "Mambo No. 5" Jive, John Nellis/Katya Jones Viennese Waltz, Tabby Stoecker/Mark Karmalita Charleston) ✓; Musicals Week 준준결승 12월 5일 토요일 19:05, 결과 12월 6일 일요일 19:15 ✓; **준결승 12월 12일 토요일 18:30 "a night of double dancing", 결과 12월 13일 일요일 19:15** ✓; 결승 12월 19일 토요일 ✓; 북메이커 우승 후보 Lacey Turner(4/7), 2위 Tabby Stoecker(3/1) ✓
- **Bake Off**: Moyin Odeniran(22세, Loughton, Essex) 시리즈 17 우승, 결승 11월 24일 화요일, Tom Whittaker·Mo Mahir 제침; King's College London 정치경제학, 촬영 중 first 취득; 결승 과제 시트러스 셀러브레이션 케이크, 크렘 브륄레 도넛 9개, 영국 명승지 쇼스토퍼 ✓
- **영화**: "Zootropolis 2" 3일 전 세계 $497.2m (11월 28–30일, Comscore/Screen Daily), 5일 추수감사절 $556.4m; 영국 £6m(618개관), 1편 £3.6m 대비 +67%; 1편 >$1bn + 아카데미 장편 애니메이션상 ✓. "Wicked: For Good" 2주차 £7.7m, 영국-아일랜드 누적 £32.1m ✓
- **Christmas No.1**: 75번째 Official Christmas Number One; 집계 주 12월 18일 금요일–12월 24일 목요일 23:59; 결과 크리스마스 당일 12월 25일 금요일 BBC Radio 1 Official Chart(Jack Saunders, 13:00–15:00) 발표, **2020년 이후 첫 크리스마스 당일 발표** ✓; Wham! "Last Christmas" 2023·2024 1위, 북메이커 최다선호 ✓; Kylie Minogue "XMAS" 2025년 우승 ✓; Elton John & CMAT "Step Into Christmas"(Amazon Music Original, 1973년 녹음에 CMAT 신규 보컬) ✓; James Blunt "Another Year" 11월 27일 발매 ✓; Hawkstone Farmers Choir BGT 2026 우승(합창단 최초) ✓; Jamie Miller 커버 경주 참여 ✓; Olivia Rodrigo "take me home (4 christmas)" 첫 크리스마스 싱글, 11월 6일 발매(영국 기준), No.8 데뷔, 13번째 UK Top 10 ✓
- **John Lewis 광고 2026** "Gloria and Pickles"(20번째 캠페인, Kristin Scott Thomas = Gloria, Paul Whitehouse = Pickles 목소리), 사운드트랙 Sam Fender의 Rolling Stones "You Can't Always Get What You Want" 커버 ✓
- **철도(DfT 11월 30일 발표)**: 새 시간표 12월 13일 일요일부터; 주 700,000석+·2,000편+ 증편; Southeastern 주 1,100편+; Northern 주 ~70편+(주로 일요일), 맨체스터/리버풀/셰필드 노선 16,000석+; 시간표 연 2회 변경(5월·12월) ✓; "Chiltern 주 약 60,000석" = DfT 표 59,481석·141편과 일치 ✓
- **다트**: Littler, 2026 결승에서 Gian van Veen 7–1 격파(147 체아웃으로 마무리), Alexandra Palace, 2연패, 4번째 타이틀 방어 성공 선수 ✓; 2025 결승 7–3 vs Michael van Gerwen ✓; "Phil Taylor 2004–2006 이후 첫 3연패 도전" ✓; 128명, 총상금 £5m, 우승 £1m ✓; 추첨 11월 30일 월요일, 1라운드 vs Christian Kist ✓; Great Hall, 회당 5,000명+ ✓; 12월 24/25/26/31 휴식 ✓
- Round 1이 문서화한 검증 항목 재확인(별도 재검색 없이, round 1 기록 + 본문 대조): Ofgem 가격상한(11월 25일 수요일 발표; 2027년 1월 1일–3월 31일; £1,723→£2,166 +26%; SVT 약 2,000만 가구; 2023년 봄 이후 최고 분기 상한), £100 Household Energy Payment(Budget 10월 28일; 잉글랜드 밴드 A–D, 카운슬 경유 2027년 1월부터; £2.6bn), Nesta £274 중간값 상승, 커리큘럼/독서 계획(11월 30일 월요일; Year 8 독서 체크; 2035년까지 80% 목표, 2026년 75%에서; 81% vs 63%; £650,000 National Reading Movement; oracy; 2029년부터 직업 GCSE), Poundland 관리(11월 25일 수요일; AlixPartners; ~600개 매장; 10,000개 이상 일자리 위험), Nations Championship 결승 주말 스코어(이탈리아 23–21 피지; 아일랜드 38–14 호주; 웨일스 40–10 일본; 잉글랜드 8–26 뉴질랜드; 아르헨티나 34–26 스코틀랜드; 프랑스 40–34 남아공, Twickenham, Attissogbe 85분 트라이, 전반 20–3, 프랑스 세계 1위), FIFA 2035 여자 월드컵(11월 23일 월요일; 유일 입찰; 만장일치; 48팀; 4.3/5; "All Together"; 16개 도시 19–22개 경기장), Royal Mail 마감일(12월 18/21/23일; 12월 25–28일 수거·배달 없음), 학교 방학(잉글랜드·웨일스 12월 18일 금요일 방학–1월 4일 월요일 개학; 북아일랜드 12월 21일–1월 1일; 스코틀랜드 글래스고 1월 5일 화요일, 에든버러 1월 6일 수요일), Matchweek 15 일정, I'm a Celebrity 결승 일정(12월 7일 월요일 21시 ITV1, ITV 미확정)
- Readers' Corner 연속성: W49 en-ko 직접 grep 확인 — VOL.6 본문에 "VOL.5 promised real letters from VOL.6… Real letters … will appear here from VOL.7" 및 "Write three sentences in English for VOL.7" 존재. VOL.7 본문의 "VOL.6에서 VOL.7부터 실제 독자 편지를 싣겠다고 약속… 마감 때까지 도착한 편지가 없습니다… VOL.8부터 실립니다"와 체인 일치. "AN EXAMPLE LETTER"는 편집부 작성 데모로 명시됨 ✓

## 5. 기계 게이트 (전부 PASS — 직접 실행, `scratch-en-ko-round2/gates_r2.py`, 로그 `gates_r2.log`, JSON `gates/gates-ko-r2.json`)

- run_log_clean: HEAD=0 FLOW=0 BOXTITLE=0, 연습문제 총 150 (sync 빌드 로그 `scratch-en-sync-C/build-ko-rerun.log` 기준)
- p8_extract: noted=85/150; p8_compare: **EXTRA_ONLY**, missing=[], extra=[1,4,6,9,19,41,71,73,90,95,100], keydiff=[150] (Q150 답안 번역, 정당)
- freeze_repro: rc=0, **8/8 SVG 바이트 동일** (재현본은 scratch에만 생성)
- freeze_diff core→edition: rc=0; 추가 CJK 1,972; 추가 Latin 문자열 160 — 전부 한국어 해설층
- print/web 텍스트(PyMuPDF): 8/8 페이지, posdiff=0, msdiff=0 (P1 805/805, P2 877/877, P3 1016/1016, P4 836/836, P5 932/932, P6 1052/1052, P7 843/843, P8 1689/1689); pdftotext print=web=49,485 B 동일
- p8_fontsize: 답안 구역 최소 11.25pt, 중앙값 11.25pt, span 380개 (≥9.75pt 하한 충족)
- p8_chips: core=edition {A2:6, B1:12, B2:4}
- §1.1 SVG 감사: off-palette={}, gold=False, stroked_rects=0, VOL.7=11 (core 11), paper_fills=8, footer_dot=0
- occlusion_audit: selftest OK (심은 6개 클래스 전부 발화, 대조군 무음), **0 flags**; core 0; NEW vs core 0
- boxtitle_check: 제목 20개, 본문 354행, **0 DEFECT, 0 OBSERVE, 0 marginal**
- spill_sweep: 박스 34개, 후보 173개, **1 SPILL, 172 OBSERVE** — 아래 §7 참조

## 6. 시각 검사 (8/8 페이지, 카드 PNG 직접 열람)

- P1 front: 마스트헤드, TO-FILL T1/T3 박스, TRY IT NOW, SEARCHES, IN THIS ISSUE, WORD OF THE WEEK, SPOTY 트로피 사진(캡션·출처 포함), ONE WEEK THREE FINALS, IN BRIEF, LIGHTNING QUIZ — 오버플로·겹침 없음. IN BRIEF 박스 하단 "Palace. (p. 5)"는 §7의 알려진 항목으로, 육안으로 온전히 읽히고 잘리거나 겹치지 않음.
- P2 life: Flying Scotsman 사진(캡션·출처 포함), THE CALENDAR, DID YOU KNOW?, AND YOU?, SAY IT 박스, 연습문제 11–27 — 이상 없음.
- P3 culture: 크리스마스 트리 케이크 사진(캡션·출처 포함), COMING SOON, THE CAKE, FIVE SENTENCES, 연습문제 28–45 — 이상 없음.
- P4 sport: 1923 FA Cup 결승("White Horse Final") 사진(캡션·출처 포함), MATCHWEEK 15 박스, TO-FILL T4 박스, 연습문제 46–63 — 이상 없음.
- P5 youth: Alexandra Palace 사진(캡션·출처 포함), TO-FILL T2 박스, THE DARTS IN NUMBERS, SPEAK UP, THE TREBLE, AFTER THE DARTS, 연습문제 64–81 — 이상 없음.
- P6 deep: A PRACTICE BILL, THREE WINTER NUMBERS, A BILL IS A NUMBER, WHAT IS A PRICE CAP?, READ THE CHART, 연습문제 82–99 — 이상 없음.
- P7 lang: Samuel Johnson 초상(캡션·출처 포함), WORDS/GRAMMAR/GOLDEN SENTENCES/THE DRILLS, ERROR CLINIC, THE TOOLBOX, READERS' CORNER, AN EXAMPLE LETTER, NEXT WEEK VOL.8, 연습문제 100–111 — 이상 없음.
- P8 test: CLOZE 112–119, MULTIPLE CHOICE 120–132, SENTENCES 133–136, PARAPHRASE 137–140, WORDS 141–144, DIALOGUE 145–149, WRITING 150, MODEL(97단어), ANSWERS 전 150개 — 이상 없음. 답안 구역 확대 확인: 122. C(48팀), 123. B(11월 28일 토요일), 124. A(12월 18일 금요일), 125. B(12월 24일 종료), **126. B(요금 443파운드 상승 — fix6 신 지문)**, 127. D(11월 25일), 128. A(12월 12일 토요일) 전부 정확.

## 7. 알려진 상속 항목 (본판 결함 아님 — round 1 및 sync와 동일 판정)

- P1 spill +10.4px: `Palace. (p. 5)`가 IN BRIEF 박스 하단보다 10.4px 아래에 있음 (box [1439.5, 1874.0, 422.5, 416.0], y=2300.4). **core-en에서 상속된 것**으로, round 1과 Dec 5 sync 모두 동일하게 기록한 알려진 항목. 육안상 온전히 읽히고, 잘림·겹침·푸터 침범 없음. 본판(fan-out) 차원에서 고칠 수 있는 것이 아니며(고치려면 core 레이아웃 변경 필요), 본판의 결함이 아니므로 FINAL을 막지 않음.

## 8. 이슈 목록

**0건.** 내용 결함, 사실 오류, 답안 오류, 렌더링 결함 없음.

## 9. 정정 이력 (이번 라운드에서 수정한 것 없음)

본 보고서는 교정만 수행. 제품 파일 일절 수정하지 않음. 재렌더링 없음. 커밋·푸시 없음.
