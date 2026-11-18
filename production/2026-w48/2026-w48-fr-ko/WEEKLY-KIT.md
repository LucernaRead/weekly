# WEEKLY-KIT — 2026-W48 fr-ko（프랑스어 × 한국어 독자）

## 一、판차

- 목표어：프랑스어（fr）；독자 모국어：한국어（ko）。VOL.5，간기 2026-11-23（월）~ 2026-11-29（일）。
- 디렉토리：`~/workspace/weekly-git/production/2026-w48/2026-w48-fr-ko/`
- 인쇄 PDF：`La-Lucerna-VOL5-fr-ko.pdf`，20,677,862 B，SHA-256 `cca2df9693205a4f941864eefd46f287c23bfb9ad33616cb7e0c2010391a84b1`
- 웹 PDF：`La-Lucerna-VOL5-fr-ko-web.pdf`，1,977,842 B，SHA-256 `7f80e391a2033c8b512861c09a7455e7afbb212e537f2f0a9c9051c91c96ec12`（실제 텍스트 레이어 49,227 B）
- 텍스트 내보내기：`2026-w48-fr-ko.text.md`，48,954 B，SHA-256 `bba83709e928e4f43be03dbe6d67513a410beb62839d81fae7136cfa1e62a396`，41,532 문자，549 항목，150개 연습.
- 연습：150개（P1 10 · P2 15 · P3 18 · P4 18 · P5 17 · P6 18 · P7 12 · P8 42）；A2 53 / B1 75 / B2 22；134개 등급 배지.
- 렌더 메모리：run2 잠금 시 가용 673MB（`fanout-fr-ko pid=7375 2026-11-17T03:34:00Z avail=673MB`），≥500MB 문 통과；render.py rc=0，webpdf.py rc=0。
- 빌드：run1 통과 후 P7 고아 마침표 1건 수정 → run2 재빌드·재렌더·재검증 완료（아래 §六）。

## 二、내용

- 프랑스어 본문、문제、정답 키、숫자、사실、날짜 일절 수정 없음（core-fr와 일치，keys_check 150/150 대조 통과）。
- 해설층 전부 한국어 원어민식 재작성：어휘 상자 역주（「해설 —」）、Notes（「문법 |」「샤오모의 해설 |」）、P7 언어란、연습 설명、P8 정답 주석、간두 짝 배지 및 각주 표기.
- 간두：`프랑스어 주간지　VOL.5　블루 군단과 블랙프라이데이 주간`；각주：`Le Lucerna　프랑스어 주간지 VOL.5　텍스트는 프랑스어　해설은 한국어`。
- 글꼴：`_D5_READER = "cjk"`；한국어 깨짐 없음，한글 렌더링 완전.
- F-MAIL：핵심판 편집부 예시 편지 + 연기 공지를 한국어로 번역；새 편지 날조 없음，메일 확인 안 함.
- ABSTRACT.txt（一行、한국어，ASCII 쌍따옴표 없음，168자）：
  > 블루 군단이 네이션스리그 8강에 진출하고, 토리노 결승은 11월 22일 일요일에 끝나고, 블랙프라이데이는 11월 27일, 스트라스부르 크리스마스 마켓이 개장하고, 상원이 사회보장 예산을 표결한다: 한국어 독자를 위한 프랑스어 주간지——연습 문제 150개, A2~B2, 2026년 11월 23일~29일.

## 三、W47 약속 이행

- W47 fr-ko 번역 197건 재사용（core expl과 키별 대조，한 자도 안 바꿈）；132건 새로 번역（116 변경 + 16 신규），fresh_ko.py 검증 완료（누락 0、초과 0）。
- 재사용 값 VOL 함정：전수 검사 완료，W47 잔류 VOL 번호/날짜 없음；`chart_note` 한국어판은 VOL 번호 없음，안전 재사용；`n_cloze3`은 변경 키，새 번역은 VOL.6을 가리킴.
- P8 정답 주석：24건 재사용 주석을 W48 길이에 맞게 다시 씀（OVERRIDE_KO 24건，n_* 주석 단축）。

## 四、빌드와 재현

- 빌더：`scratch-fanout-fr/build_expl.py ko`（tools/venv/bin/python）：W47 core expl、W48 core expl、W47 fr-ko expl、fresh_ko.py 로드；전수 커버리지 단언；한국어 간체자 잔류 검사；core `*.py` + `assets/` 복사；W48 키 순서로 expl.py 작성；`_D5_READER = "cjk"` 패치와 render.py 패치；ABSTRACT.txt 작성；py-compile。
- 번역 파일：`scratch-fanout-fr/fresh_ko.py`（FRESH_KO 132、ABSTRACT_KO、HEADER_KO、OVERRIDE_KO 24、PATCHES_KO 0）。
- 내보내기：`scratch-fanout-fr/export_lang.py`（W48_BUILD_DIR / W48_OUT_MD / W48_LANG=ko），P7 Doré 삽화 stub-insert 수정 포함.
- 문턱：`scratch-fanout-fr/gates.py ko`。
- expl.py：329 키；197 재사용 + 132 새로 번역；U+3000 외 CJK 문자 전수 한국어（한글 2579자 + U+3000 15자 등）；U+3000 15개.
- fix-xmlspace：본 판 빌드 시 자동 적용（build_expl.py가 svglib.py 혼합 서체 `<text>`에 `xml:space="preserve"` 추가；템플릿급 결함，core-fr 자체 129곳，라틴 6판 각 ~25곳은 조정자 재건 순서 결정 대기；본 판과 ru/ja와 같이 수정 포함）。

## 五、실측 문턱 출력（gates.py ko，2026-11-17，run2 기준，全 PASS）

- head_check：ko-run2.log PASS（exit 0，FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE 0건）。
- P8：extract 121 주석 how=joined；compare CLEAN，keydiff=[150]。
- occlusion_audit：0 flags（실제 감사，--selftest 아님）。
- freeze baseline：8/8（Pillow 13.0.0 / FreeType 2.14.3）。
- freeze diff：신규 CJK 2602자（한국어 해설층 자체，예상；한글 2579자 + U+3000 15자 등）；gates.py freeze_diff_cjk 검사는 독자어별 분기 적용（ja 판에서 도입，§六 참조）。
- check_mcq：PASS（45개 문제체、1495 렌더링 행，결함 0、미위치 0）。
- boxtitle：47 titles，557 body lines，0 DEFECT，0 OBSERVE，0 marginal。
- spill：33 boxes，132 candidates，0 SPILL，132 OBSERVE。
- census_quotes：PASS。
- orphan_punct：PASS，orphans=[]（신규 검사，§六 참조）。
- 텍스트 레이어：print/web 기본 49,227/49,227 B、레이아웃 104,522/104,522 B，단어 멀티셋 완전 동일.
- P8 최소 글자 크기：11.62pt（n=886）≥ 9.75pt。
- pdf_edge_scan：PASS；§1.1：paper / no-gold / no-middot / VOL.5 전부 PASS。
- keys_150：PASS（150문제 핵심판과 대조）。
- SVG 해시（freeze json，앞 12자리）：p1 `d9bc174ac186`，p2 `96cc8d06a519`，p3 `9465136644b1`，p4 `cebb77beb4d1`，p5 `d5e5d109d7bb`，p6 `f98d41cb8819`，p7 `8419177ca34f`，p8 `06d9190ae74d`。
- run2 로그：P2 col3 1389.75；P7 B1 flow 851.49（Doré 슬롯 867.49）；P8 battery flow 1484.52；P8 keys flow 2065.85（Hiroshige 그림 배치됨）。

## 六、빌드 과정 수정 기록

- run1：rc=0，오버플로 0건，TOTAL 150，P8 keys flow 2065.85，문턱 전부 통과. 단，目视 P7에서 신규 결함 1건 발견：문법 주석 gp4「문법 | se terminer en beauté: 아름답게 마무리하다.」의 마침표가 단독으로 다음 행에 떨어짐（SVG에서 x=538.5 y=1543.33 단독 "." 요소로 확인）. boxtitle/spill/occlusion 모두 못 잡는 맹점.
- gates.py 도구 수정（2026-11-17，본 판이 촉발）：고아 구두점 검사 `orphan_punct` 추가 — 8개 SVG 전수 스캔，동일 컬럼·동일 행에 혼자 있는 ".", "。", "!", "?", ",", ":", ";", "»", ")" 를 실패 처리. "—"는 제외（P8 정답 빈칸이 "→" 다음 행에 "—"를 두는 것은 의도된 레이아웃）. 컬럼 판정：|x| < 450. ja 판 재스캔 결과 0건（ja는 무결），ko run1은 해당 1건만 검출 — 검사 유효성 확인됨.
- run2 수정：fresh_ko.py의 gp4를「아름답게 마무리하다」→「아름답게 마치다」로 단축（2음절 단축，마침표 행 내로 복귀）. P8 정답 주석 n_gp4는「아름답게 마무리하다」 fuller 형태 유지（동의어 변형，결함 아님）. 재빌드·run2·SVG 문턱·재내보내기·재렌더·전량 문턱·P7 재目视 완료，orphan_punct PASS，orphans=[]。
- 렌더 대기：run1 렌더는 proof-fanout-zh-cn2 → ko-fanout-proof2（9판 freeze 재현）→ fanout-en-zh-tw 순으로 잠금 대기 후 03:14:50 UTC 획득（가용 1312MB）；run2 렌더는 ru-fanout-continuation（ru-ko）대기 후 03:34:00 UTC 획득（가용 673MB）. 중간에 LOCK-FAILED 1회（형제가 수 초 먼저 획득），전경 2분 폴링 유지. run1 PDF（20,677,920 B，SHA d91ea794…）는 run2 PDF로 대체됨.

## 七、目视（8장 전수，무결）

- P1：부제목 페이지 내，읽기줄 머리말과 겹침 없음；「해설 – un quart de finale 8강전　brader 싸게 팔아치우다…」 띄어쓰기 정상；Atget 사진 + 설명 있음.
- P2：날짜표「11월 23일 월요일: 블랙위크 시작」 띄어쓰기 정상；「해설 – la Black Week…」 띄어쓰기 정상；Bruegel 그림 있음.
- P3：「LES MOTS DE NOËL　크리스마스」 fits；「un sapin — 전나무, 크리스마스트리」 fits；「해설 – un vin chaud 뱅쇼…」 띄어쓰기 정상；대성당 그림 있음.
- P4：해설자 상자「« Allez ! » – 힘내!　« Quelle action ! » – 멋진 플레이!」 띄어쓰기 정상；「À SUIVRE　계속」 fits；「LES PHRASES DU COMMENTATEUR」 오버플로 없음.
- P5：「해설 – une remise 할인…」 띄어쓰기 정상；Méliès 그림 있음；「새것을 살까, 오래된 것을 고칠까? 블랙프라이데이 할인은 정말 쌀까?」 fits。
- P6：「examiner → examine, voter → vote, changer → change」 화살표 뒤 띄어쓰기 회복됨（fix-xmlspace 한국어판에도 적용）；「참고 | prévu 예정　réaliser 실행하다.」 띄어쓰기 정상；시간표「LE CALENDRIER　달력(수요일 표결)」 fits。
- P7（run2 재확인）：「문법 | se terminer en beauté: 아름답게 마치다.」 마침표 행 내 복귀，고아 없음；「BOÎTE À OUTILS　도구 상자」 fits；「réduire → a réduit」 띄어쓰기 정상；오류 클리닉「CLINIQUE DES ERREURS　오류」 fits；공개 단락 상자 내；Doré 그림 있음；「LA SEMAINE PROCHAINE　다음 주　VOL.6」 fits.
- P8：머리말「EXERCICES & RÉPONSES　연습 문제와 정답」과「Le Lucerna」 간격 명확；Hiroshige 그림 있음；정답란 완전（「108. Le Black Friday a lieu vendredi 27 novembre.（사실: 블랙프라이데이는 27일, 26일이 아니다）」 띄어쓰기 정상）。
- 동결 사실 무결：P1 읽기줄 "Dimanche, la finale de Turin."；P7 A2 예문 "Vendredi, nous allons visiter le marché de Strasbourg"；Q16 "Jeudi, nous (visiter) Strasbourg" 원문 유지.

## 八、전문 자독（2026-w48-fr-ko.text.md 전문，무결）

- 한국어 자연스럽고 정확，간체자 잔류 없음，타 모국어 해설 잔류 없음；프랑스어 본문 핵심과 일치.
- P8 정답 주석 꼬리 문자（예 "22. a（remise=할인 a）"）는 기정 매칭 문제 표기법，핵심과 일치.
- F-MAIL은 편집부 예시 + 공지의 한국어판，날조 편지 없음.
