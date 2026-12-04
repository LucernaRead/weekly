# WEEKLY-KIT — A Lucerna 포르투갈어 주간지 VOL.7 (2026-W50, pt-ko)

**판:** 2026-W50 — 2026년 12월 7–13일 · **VOL.7**
**목표어:** 포르투갈어(브라질) · **독자 언어:** 한국어 · **수준:** A2–B2
**연습문제:** 150개 (번호 1–150, 답은 8면에 전부 수록)
**구조:** 8면 표준 (P1 표지 · P2 생활 · P3 문화 · P4 스포츠 · P5 젊은이 · P6 심층 분석 · P7 언어 · P8 평가 + 답)
**폴더:** `production/2026-w50/2026-w50-pt-ko/` · **fan-out판** — core-pt(`production/2026-w50/core-pt/`, proofread-round2 무결함 확정판)에서 변환. commit/push/insert 없음 (코디네이터가 입고).

## 1. 사양 (SOP §1/§1.1)

- 면 1950×2700 px; 신문지 `#fbfaf6`; 북그린 `#37402f`; 올리브그린 `#46581f`.
- Masthead: **A Lucerna** (UnifrakturMaguntia).
- 바닥글: `A Lucerna　포르투갈어 주간지 VOL.7　텍스트는 포르투갈어　해설은 한국어` + `제 {n} 면 / 총 8 면`.
- 해설 접두사: `해설 — `.
- P8: 답 구분선 `— 제 {n} 면 —`; 답 글자 13.5 SVG 단위 = **실측 10.125 pt** (PyMuPDF, web PDF 8면; 최소 10.125, 최대 34.5). SOP §1.1 허용 순서: 목표 11.25 pt → 허용 하한 9.75 pt; 10.125 pt는 허용 범위 안 (핵심판과 동일, W47/W48/W49와 같은 기준). `p8_keys_small` 미적용.
- ex.150 모범 글: **85단어** (80–100 범위; 엄격 집계, 단독 대시 제외).
- 글꼴: 한국어 **Noto Serif/Sans CJK KR** (SOP §1.1, 자형별 선택; svglib `_kr_index`, KR 패밀리). 라틴 본문은 Newsreader.
- 이중 외곽선 없음; 국제 정치 없음; 인터랙티브 요소 없음.

## 2. 면별 내용 (핵심은 동결, 해설층만 한국어로)

핵심층(포르투갈어 본문·제목·연습문제 지문·번호·답 키)은 core-pt와 동일. 해설층만 한국어로 새로 씀: 정의·문법 해설·연습문제 지시문·전 답 해설·그림 설명·머리말/바닥글. P7 문법 본문 3단락(a/b/c para)은 핵심 교수 텍스트로 포르투갈어 유지 (W49 선례).

### P1 — 표지 (ex. 1–10)
- 헤드라인 (공백 제외 34자, ≤56): `Grêmio × Palmeiras: a final em jogo único`.
- 부제: `포르투갈어 주간지　VOL.7　A FINAL DA COPA　A LIBERTADORES　A RODADA 38` (32pt).
- 배지: `포르투갈어 본문　한국어 해설 — 한국인 독자를 위한 판`.
- 상단 띠: `TODA SEMANA EM PORTUGUÊS　매주 발행　포르투갈어 본문과 한국어 해설`.
- 내용: 코파 결승 (12월 6일 일요일 16시, 마네 가린샤, 사상 첫 단판 결승; TO-FILL A) · 리베르타도레스 회고 (파우메이라스 1×0 에스투디안테스, 소사 52분 후반 — CONMEBOL/Opta: 52분, 후반 7분; 4회 우승 1999/2020/2021/2026) · 38라운드 (12월 2일 수요일 21시 30분; 플라멩구 우승 81점, 10번째 우승; TO-FILL B) · Fuvest 2차 + Unesp + 이비라푸에라 트리.
- 박스: `A SEMANA EM NÚMEROS` (1–0 / 81 / 57 / 1.741) · `A SEMANA, DIA A DIA` (12월 7–13일) · `NESTA EDIÇÃO　이번 호 내용` · `A PALAVRA DA SEMANA «a taça»` · `A SEMANA EM DOIS TEMPOS` · `EM POUCAS PALAVRAS　단신` · `QUIZ RELÂMPAGO　번개 퀴즈` (7–10).
- 사진: 마네 가린샤 (Luis Dantas, PD) + 한국어 설명·크레딧.
- 용어 해설 `pênalti: 11미터 지점에서 차는 킥` (fix2: `차는 공` → `차는 킥` — 공은 공 자체, pênalti는 차는 동작).

### P2 — 생활 (ex. 11–28)
- 제목: `A segunda parcela do 13º: o dinheiro de dezembro`.
- 밴드 부제: `NÍVEL A2 · A segunda parcela do 13º　12월 급여 두 번째 지급`.
- `E VOCÊ?　자기 얘기를 해 봐요` 박스: 포르투갈어 질문 유지 + 한국어 질문행 추가 (`두 번째 지급으로 뭘 할 거예요? 두 문장을 써서 보내 주세요.`).
- 해설 박스: `해설 — parcela: 월급의 일부 · desconto: 월급에서 빼는 돈 · feriado: 일하지 않는 날 · recesso: 학교 방학 · verão: 가장 더운 계절.` (fix1: `납부액의 일부` → `월급의 일부`; P8 답 25도 함께 바뀜).
- `PARA NÃO ERRAR　실수하지 않는 법` 박스 (fix1: 부제 `외우는 법` → `실수하지 않는 법`; 23pt 실측 403.9pt, 박스 한계 404.5pt — 여유 0.6pt, 재렌더 후 목검으로 박스 안에 한 줄로 들어감 확인).

### P3 — 문화 (ex. 29–46)
- 제목: `A árvore do Ibirapuera acendeu`.
- 밴드 부제: `A2 → B1 · A árvore do Ibirapuera acendeu　이비라푸에라 트리 점등`.
- 사진: 제라르 판 혼트호르스트 «아기 예배» (1619–1620) + 한국어 설명·크레딧.
- `E VOCÊ?` 박스 + 한국어 질문행 (`12월의 빛은 뭐예요? 두 문장을 써서 보내 주세요.`).
- 해설: `해설 — árvore: 크리스마스 장식 나무 · vela: 대림절의 빛 · acender: 빛을 켜다 · estreia: 영화 첫 상영 · inventa: 새로운 것을 만들다.`

### P4 — 스포츠 (ex. 47–64)
- 제목: `Quarta, 2: dez jogos, uma taça e duas vagas no Z-4`.
- 밴드 부제: `NÍVEL B1 · A rodada 38 e a Fórmula 1　38라운드와 포뮬러 1`.
- `A SEMANA DO FUTEBOL　축구 일주일` 일정표 (TO-FILL B/C 포함, 일정 4행).
- `E VOCÊ?` 박스 + 한국어 질문행 (`누가 세리이 B로 떨어질까요? 두 문장을 써서 보내 주세요.`).
- 해설: `해설 — cair: 세리이 B로 떨어지다 · rebaixamento: 세리이 B로 떨어지는 것 · rodada: 리그 한 주간의 경기들 · piloto: 포뮬러 1 자동차를 모는 사람 · taça: 우승 트로피.`

### P5 — 젊은이 (ex. 65–82)
- 제목: `Fuvest: a segunda fase é no domingo e na segunda`.
- 밴드 부제: `NÍVEL B1 · A Fuvest e a CCXP　Fuvest와 CCXP`.
- 사진: 도서관의 학생들 (Gary Todd, CC0) + 한국어 설명·크레딧.
- `OS JOVENS EM NÚMEROS` 숫자 박스 두 문장은 포르투갈어 원문 유지 (`A Fuvest tem cerca de 31,7 mil convocados para a 2ª fase.` / `A Unesp tem 65.706 candidatos para 5.850 vagas.` — fix1 복원; 연습 67/68의 답 해설만 한국어).
- `E VOCÊ?` 박스 + 한국어 질문행 (`일요일에 Fuvest를 봐요, 아니면 CCXP에 가요? 두 문장을 써서 보내 주세요.`).
- 해설: `해설 — vestibular: 대학 입학시험 · redação: 논술 글 · convocado: 다음 단계로 부름받은 수험생 · vaga: 대학 자리 · chamada: 합격자 명단.`

### P6 — 심층 분석 (ex. 83–100)
- 제목: `O mínimo de 2027: de R$ 1.621 a R$ 1.741`.
- 밴드 부제: `NÍVEL B2 · O mínimo de 2027, em números　2027년 최저임금, 숫자로`.
- 차트: 2026 R$ 1.621 / 2027 R$ 1.741 막대 그래프 (라벨 가림 0%).
- 해설: `해설 — mínimo: 법이 정한 가장 낮은 월급 · previsão: 아직 공식이 아닌 예상 숫자 · decreto: 정부의 공식 명령 · reajuste: 월급 인상 · inflação: 물가가 전반적으로 오르는 것.`

### P7 — 언어 (ex. 101–112)
- 제목: `Três níveis, três ferramentas　세 가지 수준, 세 가지 도구`.
- 3단 문법: A2 `O 13º E AS DATAS` · B1 `O PRETÉRITO PERFEITO` · B2 `O FUTURO DO SUBJUNTIVO` — 본문 포르투갈어 유지, 다리 문장·연습문제 지시문만 한국어. B2 다리 문장의 crase 표현은 `크라제(à의 축약)는` (fix1: `악센트 부호는` → `크라제(à의 축약)는`).
- `ERROS COMUNS　흔한 실수`, `A PALAVRA　이번 주 단어`, `FRASES DA SEMANA　이번 주 문장(이번 호 기사에서 가져왔어요)` — 인용문 8개, 각각 한국어 해설 + `(Página n)` 표기.
- `CARTAS DOS LEITORES`: 포르투갈어 예시 + 포르투갈어 공지 원문 유지; 예시 라벨·독자 공지 한국어 추가 (`편집부 예시예요. 실제 편지가 아니에요. 여러분의 편지를 편집부로 보내 주세요. 다음 호에서 만나요!` / `편집부 알림: VOL.6에서 약속한 실제 편지와 최고의 작문은 마감 때까지 오지 않았어요. 이번 호에는 예시를 싣고, 약속은 VOL.8로 이어져요.`).

### P8 — 평가 + 답 (ex. 113–150)
- 밴드 부제: `A grande prova da semana + todas as respostas　이번 주 큰 시험과 모든 정답`.
- 연습 113–150 (A–H 섹션) + `RESPOSTAS　정답 — 페이지별로 정리돼 있어요. 번호를 찾으세요` — 답 구분선 `— 제 {n} 면 —`, 전 답에 한국어 간략 해설 (✓ 표시는 열린 문제). fix2: ex.20/36/40/41/43/74/76/95의 답 해설 8개가 포르투갈어 원문으로 남아 있던 것을 한국어로 번역 (`cair, 현재형(ele): cai` 등; SEG 누락 7키 보충).
- ex.150 작문 + 모범 글 85단어 (`Texto modelo: ` 접두사·본문 포르투갈어 유지).
- 사진: 상파울루 3월 25일 거리, 안토니오 페리뉴 그림 (1894년) + 한국어 설명·크레딧.

## 3. 실측 (2026-11-30)

- `run.py`: TOTAL **150** (A2 48 / B1 71 / B2 31; 면별 10/18/18/18/18/18/12/38). FLOW OVERFLOW 0, HEAD TOO WIDE 0. P8 연습 끝 y=889.1 (3열), P8 그림 끝 ~1248.7, P8 답 끝 y=2519 (하단 2560). 모범 글 85단어.
- print PDF `A-Lucerna-VOL7.pdf`: **15,901,304 B**, SHA-256 `3f173a68aaf8bb6292cb51af07bc9f1524bdbe82abc7bc134d91fc22b6d848f9`, 2026-11-30 23:29 UTC (fix2 재렌더). web PDF `2026-w50-pt-ko.web.pdf`: **1,349,106 B**, SHA-256 `8636e6c1da2ae117d174797a270276ffd38a2ca0c4e4dad890f4ca1764765b72`, 2026-11-30 23:30 UTC (fix2 재렌더). 8면씩.
- 8 cards PNG (1950×2700): 2026-11-30 23:28–23:29 UTC (fix2 재렌더; P2–P7 바이트 동일, P1/P8만 변경).
- `.text.md`: 1047행, 42,016 B (37,359자), SHA-256 `db4f3f5fe06b9457de70e5a0b2c44e298d6ea385cdbd4487561bb37fbd72b3e2` — fix2에서 `export_text50_ko.py`의 match_set 버그 수정 후 재내보냄 (ex.52–55/141–142의 글자-뜻 짝 맞춤; P1 pênalti `차는 킥` 반영; Answers 부록 150개, 그림 설명 5/5, 미시 태그 변동 없음).
- print/web 단어 수 (면별): 860/832/751/871/904/825/718/**1682** — 양쪽 동일, 전체 multiset 동일. (fix2 후 P8 1704→1682 — 한국어 간략 해설이 포르투갈어 원문보다 단어 수가 적기 때문; P1–P7 불변.)
- TO-FILL 표기: print·web PDF 텍스트에 각 **12개** (원본 12개와 일치).
- P8 최소 글자: **10.125 pt** (PyMuPDF, 8면; 4966자. 핵심판과 동일).

## 4. 문 (2026-11-30 실행)

- `gates.py` (핵심 gates를 ko 가구로 적용: 바닥글 `A Lucerna　포르투갈어 주간지 VOL.7…` + `제 {n} 면 / 총 8 면`, 상단 띠 표지 `포르투갈어`, P7 인용 표지 KO, 독자 코너에 PT 예시·PT 공지 원문 + 독자 라벨·독자 공지 검사 추가): **17/17 PASS** (P1 상단 띠 간격 PIL 446.7px; 동일 베이스라인 충돌 0; 페이지 틀 침범 0; P6 차트 라벨 가림 0%; 용어 25개 전원 렌더 생존; P7 인용 8개 2회씩 + 페이지 태그 + KO 해설; 독자 코너 5/5; 이미지+크레딧 5/5).
- `p8.py compare` (핵심판 대비): **CLEAN**, 150/150 noted, missing=[] extra=0 uncertain=[]; keydiff=[46] — ex.46 답 키가 번역 해설 (`O Natal é na sexta, 25 de dezembro.` → `크리스마스는 12월 25일 금요일이에요.`), 정보성 차이 (번역 항목은 독자 언어를 향하는 것이 정상).
- `occlusion_audit.py`: **0 flags**.
- `freeze.py baseline` (핵심 무결성): **8/8** (재빌드 SHA-256 일치, 핵심 SVG 변경 없음).
- `freeze.py diff` (핵심판 대비, adjudicate_freeze.py로 판정): 면별 추가 문자열 +161/+158/+188/+158/+159/+123/+309/+1589; 추가 CJK 문자 3457개 전부 표/가구/핵심 범위 내; 제거·추가 렌더 문자열 전부 원본 해설 목록으로 설명됨. **PASS** (fix2 재실행).
- `check_edition.py` (원본 AST 리터럴 차이): 제거 465개·추가 485개 리터럴 전부 해설 목록 내; 모든 CJK 문자 표/가구/핵심 범위 내; 한국어판 신규 한자 0개. **PASS** (fix2 재실행).
- `check_final50.py`: 8면씩, 면별 단어 수 동일, multiset 동일, TO-FILL 12/12, P8 최소 10.125 pt. **PASS** (fix2 재렌더 후 2026-11-30 23:30 UTC 재실행; P8 단어 수 1682).
- `check_p8_korean.py` (fix2 신규, round2 제안 — P8 답 해설 한글 포함률 하드 검사; freeze/p8이 못 보는 SEG 누락을 잡음): P8 답 줄 139개 전수 한글 포함, **0건 누락**. **PASS**.
- 栏头出框扫查 `sweep-pt-ko.py` (right>1890 또는 y>2690): **0 flags**.
- **제2차 수정 (fix2, SOP §8.4 — 교정 보고 `proofread-round2.md`: 중간 2 / 경미 1):** R2-M1 P8 답 해설 8개 누락 번역 — `tables_ko.py` SEG에 7키 보충 (`cair no presente (ele): cai` 등; 이웃 동사 해설 패턴과 동일 형식) + transform 등가 검증 (全新 core 복사본 재실행 vs 수정판 diff = 의도한 9행만 변경: 8개 문자열·9개 위치); R2-M2 `.text.md` 짝 맞추기 6행 오기 — `export_text50_ko.py`의 `match_set`을 `rights[i]` → `rights[ord(k)-ord('a')]`로 수정 후 재내보냄 (ex.52–55/141–142; 렌더 PDF는 원래 올바랐음); R2-n1 P1 용어 `pênalti: 11미터 지점에서 차는 킥` (SEG 값 + content12.py, transform 경유). m2(연습 148 티켓 798)는 코디네이터 기지 경미 한계로 미수정: 증거 확인済 — core-pt에서 798은 Q148 본문(`content8.py:94–95`)에만 있고 P5 본문에는 가격 없음(`ingressos esgotados`만 있음); A.798/B.100 중 798이 유일하게 합리적인 상한. fix1 항목 무회귀 (P5 숫자 박스 포르투갈어 원문·P2 부제·`parcela`·P7 다리 문장 전부 재확인). 문: `run.py` TOTAL **150**; `gates.py` **17/17**; `p8.py compare` **CLEAN** 150/150 keydiff=[46]; `occlusion_audit.py` **0 flags**; freeze 판정 **PASS**; `check_edition.py` **PASS**; `check_final50.py` **PASS**; `check_p8_korean.py` **PASS**; sweep **0 flags**. 재렌더 후 P1/P8 목검 통과 (P1 용어 줄 정상; P8 답 20/36/40/41/43/74/76/95 전부 한국어 해설, 답 141/142 키 b/a 유지).
- **제1차 수정 (fix1, SOP §8.4 — 교정 보고 `scratch-pt-ko-proof1/PROOF-REPORT.md`: 중대 1 / 중간 3 / 경미 1):** M1 P5 숫자 박스 두 문장 포르투갈어 원문 복원 + `tables_ko.py` NOTE_ONLY 위치화 교체 (연습 67/68 답 해설만 한국어 유지); m1 P2 부제 `실수하지 않는 법`; m2 `parcela` → `월급의 일부` (P8 답 25 포함); n1 P7 B2 다리 문장 `크라제(à의 축약)는`; m3 `.text.md` 재내보냄 (Answers 150 + 그림 설명 5/5 + 미시 태그). 문: `run.py` TOTAL **150**; `gates.py` **17/17**; `check_edition.py` **PASS**; transform 등가 검증 (core 복사본 재실행 vs 수정판 diff 무차이); freeze 위치화 판정 **PASS** (360개 private-fragment 검사, dual-use 2개 무회귀, 양성 대조 검출 확인); `p8.py compare` **CLEAN** 150/150 keydiff=[46]; `occlusion_audit.py` **0 flags**; `check_final50.py` **PASS** (위 참조). 재렌더 후 P2/P5/P8 목검 통과 (P2 제목 한 줄로 박스 안에 들어감; P5 숫자 박스 포르투갈어 원문; P8 답 25 `월급의 일부`, 답 46 번역 키, 답 67/68 한국어 해설).
- 위험한 3개 SEG 키 검증 (렌더 텍스트 joined 검사): `O Natal é na sexta…` — P3 본문 유지, P8 키만 번역; `Beatriz mora em Belo Horizonte.` — P8 이야기 단락 유지, 키만 번역; `As aulas voltam em 11 de fevereiro de 2027.` — P2 본문(소문자 `as aulas…`) 유지, P8 키만 번역.
- 간체/번체 독립: 해당 없음 (한국어판). 한자 0개로 검증됨.

## 5. 출처

- 핵심판 `production/2026-w50/core-pt/` (proofread-round2 무결함; 사실·숫자·날짜는 핵심 KIT §5 참조).
- 해설층: 한국어 원어민 독자용으로 새로 작성 (번역 테이블 `scratch-pt-fanout-C/tables_ko.py`: SEG 198키 (+ NOTE_ONLY 2), TYP/INSTR, EVOUS_EXTRA, DISC_READER; 가구 `furniture.py`). W49 pt-ko판을 구조 선례로 참조했으나, W50 핵심 해설층이 포르투갈어라 W49 중국어→한국어 변환은 재사용하지 않고 포르투갈어에서 직접 새로 씀.
- 그림 5장: 핵심판과 동일 (PD/CC0; 크레딧은 Wikimedia Commons Artist 필드).

## 6. 재현

```bash
# 변환 (core-pt 복사본에 적용; 스크립트 위치 scratch-pt-fanout-C/)
tools/venv/bin/python transform50.py production/2026-w50/2026-w50-pt-ko ko
tools/venv/bin/python make_gates50.py production/2026-w50/2026-w50-pt-ko ko
tools/venv/bin/python check_edition.py production/2026-w50/2026-w50-pt-ko ko
# 빌드 (판별 디렉토리에서)
tools/venv/bin/python run.py            # TOTAL 150
tools/venv/bin/python gates.py          # 17/17
# p8 / occlusion / freeze (repo 루트에서)
tools/venv/bin/python tools/p8.py compare --core-p8 production/2026-w50/core-pt/svg/p8-avaliacao.svg --edition-p8 production/2026-w50/2026-w50-pt-ko/svg/p8-avaliacao.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w50/2026-w50-pt-ko/svg
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w50/core-pt/svg --edition-svg production/2026-w50/2026-w50-pt-ko/svg
tools/venv/bin/python tools/freeze.py baseline --build production/2026-w50/core-pt --core-svg production/2026-w50/core-pt/svg --out <scratch>
# 렌더 (공유 잠금 hidden_files/w50/render.lock.d; 메모리 ≥500 MB 확인 후)
#   render_one.sh 2026-w50-pt-ko  — noclobber로 잠금 획득, render.py + webpdf.py, 검증 후 해제
tools/venv/bin/python check_final50.py production/2026-w50/2026-w50-pt-ko 2026-w50-pt-ko
# .text.md (export_text50.py — fix1에서 ko 지원 확장; 원본 core-ko/textmd.py는 답 부록·그림 설명·미시 태그를 빼먹어 폐기)
tools/venv/bin/python scratch-pt-ko-fix2/export_text50_ko.py production/2026-w50/2026-w50-pt-ko ko
#   (fix2 수정본 위치: hidden_files/w50/scratch-pt-ko-fix2/export_text50_ko.py — fix1본 대비 match_set만 수정:
#    rights[i] → rights[ord(k)-ord('a')]; usage: export_text50.py <edition-dir> <lang>)
# P8 답 해설 한글 포함률 하드 검사 (fix2 신규; round2 R2-M1 제안)
tools/venv/bin/python scratch-pt-ko-fix2/check_p8_korean.py production/2026-w50/2026-w50-pt-ko
# 栏头出框扫查 (fix2 재실행)
tools/venv/bin/python scratch-pt-ko-fix2/sweep-pt-ko.py
```

## 7. 교정 기록 (제작자 자가 점검, SOP §8.1)

- 변환 스크립트 `transform50.py`로 193개 SEG 키 전부 적용 확인 (미발견 0개). TYP/INSTR은 위치 기반 적용 (`Complete`가 typ와 instr에 모두 쓰여 전역 치환 금지).
- 원본 AST 리터럴 차이·CJK 문자·한자 0개·위험 3문장 검증 (위 §4 참조).
- 8 cards를 한 장씩 직접 봄 (P1–P8): 겹침·넘침·고아 제목 없음; 한국어 해설·그림 설명·바닥글 정상 렌더; P7 독자 코너 (PT 예시 + PT 공지 + 한국어 라벨·공지) 정상; P8 답 구분선·한국어 해설·모범 글 정상.
- **교정자 판단 요청 사항 (다음 독립 교정 라운드용):** (1) 그림 설명 5장을 한국어로 번역함 — brief에 그림 설명이 해설층에 명시돼 있어 번역했으나, W49 선례는 그림 설명을 포르투갈어로 유지했음. (2) P7 문법 본문 3단락은 포르투갈어로 유지함 (W49 선례).
- **잠금 프로토콜 수정 (2026-11-30 15:54 UTC):** 구 `render_one.sh`의 EXIT trap이 무조건 `rm -f owner.txt`를 실행해, 폴링 중 SIGTERM을 받으면 타인(it-fix3, 15:46:44Z 획득)의 잠금을 삭제할 수 있었음. 즉시 사용 중단하고 현행판으로 교체: noclobber 원자 획득 + 즉시 읽어 확인, 10초 폴링 최대 20분, stale은 30분 초과 + `ps aux`에 렌더 프로세스 없음 + 소유자 불변을 모두 만족할 때만 삭제, 해제는 소유자 내용을 읽어 내 표지와 일치할 때만. 교체 후 재검증 (구문 + noclobber 차단 + 타인 내용 해제 거부 테스트 통과). 참고: 교체 직전 구 스크립트 종료 시 it-fix3 잠금이 사라진 것이 관측됨 (15:54:07 존재 → 15:54:09 소실). 당시 it-fix3 렌더 프로세스는 없었고 잠금은 빈 채로 남아 있었음. 코디네이터에 보고済.
- **디스크 할당량 (2026-11-30 15:57 UTC):** 첫 webpdf 시도에서 `Errno 122 Disk quota exceeded`로 실패 (디스크 107G 사용, 할당량 ~105G선). 내 scratch는 28M에 불과해 원인이 아니었음. freeze-baseline 복사본(27M)과 webpdf 잔여 파일 정리 후 쓰기 테스트 통과 (일시적 피크, AGENTS.md 2026-11-18 기록과 동일 패턴). 재시도 성공 (web PDF 16:17 UTC).
- **독립 교정 (SOP §8.4)은 아직** — 코디네이터 배정 사항, 본 제작자가 선언하지 않음.
- **제1차 수정 fix1 (2026-11-30, 교정 보고 PROOF-REPORT.md: 중대 1 / 중간 3 / 경미 1 — 전 항목 수정 완료):** 상세는 위 §4 참조. 재렌더 후 P2/P5/P8 목검 통과; 렌더 잠금은 공유 `render_one.sh`로 230초 대기 후 획득, 해제 확인済 (해제 직후 pt-de-fix1이 잠금을 이어받음).
- **제2차 수정 fix2 (2026-11-30 23:00–23:35 UTC, 교정 보고 proofread-round2.md: 중간 2 / 경미 1 — 전 항목 수정 완료):** 상세는 위 §4 참조 + 작업 로그 `hidden_files/w50/scratch-pt-ko-fix2/FIX2-LOG.md`. 재렌더 후 P1/P8 목검 통과; 렌더 잠금 즉시 획득, 해제 확인済. **독립 교정 (SOP §8.4)은 아직** — round3은 코디네이터 배정 사항, 본 수정자가 선언하지 않음.

## 8. TO-FILL — 미결 항목 (7개, 핵심판과 동일)

| # | 항목 | 채울 출처 | 위치 |
|---|---|---|---|
| A | 코파 결승 결과 (스코어 + 득점자) | ge.globo.com / CBF, 12월 6일 일요일 | P1 §2; P1 퀴즈 8 (답); P4 표; P8 120 |
| B | 38라운드 결과 + 우승컵 + 마지막 2개 강등팀 | ge.globo.com, 12월 2일 수요일 21시 30분 | P1 §4; P4 본문 + 표; P8 47 |
| C | 아부다비 GP 우승자 + Bortoleto/Câmara 순위 + 7위 Haas×Audi | F1 공식, 12월 6일 일요일 10시 | P4 본문 + 표 |
| D | Fuvest 2차 작문 주제 | Fuvest, 12월 6일 일요일 18시 발표 | P5 본문 |
| E | Unesp 1차 결과 + 2차 시험장 | Unesp, 12월 7일 월요일 | P1 달력; P5 본문 |
| F | Spotify Wrapped 2026 날짜, **Spotify가 발표할 경우에만** | Spotify 공식 (언론은 12월 2일 수요일 예상 — 예상일 뿐) | P5 본문; P8 69/125 |
| G | CCXP26 폐막 하이라이트 | CCXP26 공식, 12월 6일 일요일 | P5 본문 |

**스코어 사전 작성 없음.** 채움 라운드에서 출처로 채우고 `run.py` + 문을 다시 실행.
