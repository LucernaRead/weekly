# SYNC-LOG — W53 es-ko fan-out (VOL.10)

- Core: production/2026-w53/core-es, FINAL proofread-round6-independent
  (full round, zero findings). Core four SHA-256 verified before starting:
  text d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f (51,241 B);
  print 27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361 (2,087,228 B);
  web aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd (675,636 B);
  ABSTRACT 14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac (270 B).
  All four matched on re-hash; core untouched.
- Method: copied core sources/assets to this dir; svglib taken verbatim
  from W52 es-ko (KR face only, _kr_index, _D5_READER="cjk", D2 trailing-
  space advance, D2c per-glyph rounded advance, D2d Hangul junction
  guard, eojeol wrap); explanation layer only rewritten in Korean
  (해요체) via scratch map.json (279 entries, 505 replacements,
  two-phase count-verified apply_map.py; build sources edited only via
  exec Python scripts). Spanish core layer byte-identical except:
  translation keys 137/138 (Chinese model answers -> Korean), the two
  reverse-translation stems 139/140 (Chinese prompt -> Korean, Spanish
  keys unchanged), Q150 registry key (Chinese -> Korean; printed note
  only), and the known correction below.
- Known correction carried in: P8 note 148 core gloss
  «¿dónde está la plaza? 广场在哪» -> «¿dónde está la Puerta del Sol?
  태양의 문은 어디예요» (explanation-layer in-map fix; frozen Spanish
  stem «— ¿Dónde está la ___ del Sol? (A. Puerta · B. Liga)» unchanged;
  same precedent as es-de/it/nl/ru/ja).
- Korean furniture from W52 es-ko (VOL.9 -> VOL.10): top strip
  매주 한 번　스페인 사람들이 읽는 스페인어; masthead 스페인어 주간지
  VOL.10 (spacing 11.5 -> 10.2 as W52); badge 본문은 스페인어　해설은
  한국어 — 한국어 독자를 위한 판; footer La Lucerna　스페인어 주간지
  VOL.10　텍스트는 스페인어　해설은 한국어 + 제 {n} 면 / 총 {total} 면;
  gloss prefix 해설 — ; type labels 문장 완성 / 객관식 / 단어 짝짓기 /
  문장 바꾸기 / 옳고 그름 판단 / 빈칸 채우기 / 문장 만들기 / 번역 / 쓰기;
  instr labels 빈칸 채우기 / 단어와 뜻 짝짓기 / 바꿔 쓰기 / 판단 /
  문장 만들기 / 번역 / 쓰기; answers pointer 정답은 8면　수준이 섞여
  있으니 번호로 찾으세요; P8 RESPUESTAS　정답 — 면별로 정리했으니 번호를
  찾으세요, 문제마다 한 줄 해설　✓ 표시는 모범 답안 문제, — 제 {pg} 면 —;
  writing form 쓰기 문제(정답 하나 아님); 모범 답안은 아래에.
- Layout fix after first build: P1 CINCO CLAVES caption shortened
  (boxtitle DEFECT +16.8px cleared; 0 DEFECT after).
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x2, P4x6, P6x2;
  core KIT groups P4 as five, the printed count on P4 is six).
- No insert, no commit, no push, index.json untouched.
