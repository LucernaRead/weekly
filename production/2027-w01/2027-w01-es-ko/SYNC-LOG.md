# SYNC-LOG — 2027-w01 es-ko fan-out (VOL.11)

- Core: production/2027-w01/core-es, FINAL
  proofread-round3-independent (full round, zero findings). Core four
  SHA-256 verified before starting:
  text be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976 (51,131 B);
  print 7d568f062ac854a046e6f0ce35e160c4200fa408951fe53d80b711de6c41b89c (2,474,576 B);
  web ae987e3ee205de049491b3068f9194dc4b92853603321b744eade2a43e8639d7 (702,615 B);
  ABSTRACT e0fb7a23968bf71b0fec0801b5ee0614e6a7089e4d9b0f52843b6093cd8a2783 (244 B).
  All four matched on re-hash; core untouched.
- Method: copied core sources/assets to this dir; svglib taken verbatim
  from W53 es-ko (KR face only, _kr_index, _D5_READER="cjk", D2 trailing-
  space advance, D2c per-glyph rounded advance, D2d Hangul junction
  guard, eojeol wrap); explanation layer only rewritten in Korean
  (해요체) via scratch map.json (275 entries, 505 replacements,
  two-phase count-verified apply_map.py; build sources edited only via
  exec Python scripts). Spanish core layer byte-identical except:
  translation keys 137/138 (Chinese model answers -> Korean), the two
  reverse-translation stems 139/140 (Chinese prompt -> Korean, Spanish
  keys unchanged), and Q150 registry key (Chinese -> Korean; printed
  note only). P8 note 148 core gloss «¿dónde está la plaza? 广场在哪»
  matches this week's stem «— ¿Dónde está la ___ de Cibeles?
  (A. plaza · B. Liga)», printed «¿dónde está la plaza? 광장은
  어디예요» (no correction needed, unlike W53).
- Korean furniture from W53 es-ko (VOL.10 -> VOL.11): top strip
  매주 한 번　스페인 사람들이 읽는 스페인어; masthead 스페인어 주간지
  VOL.11 (spacing 11.5 -> 10.2 as W53); badge 본문은 스페인어　해설은
  한국어 — 한국어 독자를 위한 판; footer La Lucerna　스페인어 주간지
  VOL.11　텍스트는 스페인어　해설은 한국어 + 제 {n} 면 / 총 {total} 면;
  gloss prefix 해설 — ; type labels 문장 완성 / 객관식 / 단어 짝짓기 /
  문장 바꾸기 / 옳고 그름 판단 / 빈칸 채우기 / 문장 만들기 / 번역 / 쓰기;
  instr labels 빈칸 채우기 / 단어와 뜻 짝짓기 / 바꿔 쓰기 / 판단 /
  문장 만들기 / 번역 / 쓰기; answers pointer 정답은 8면　수준이 섞여
  있으니 번호로 찾으세요; P8 RESPUESTAS　정답 — 면별로 정리했으니 번호를
  찾으세요, 문제마다 한 줄 해설　✓ 표시는 모범 답안 문제, — 제 {pg} 면 —;
  writing form 쓰기 문제(정답 하나 아님); 모범 답안은 아래에.
- Layout fixes after first build (scratch fix1.py, count-verified):
  P1 box title LA SEMANA EN CIFRAS　숫자로 보는 한 주 -> 숫자 and
  P3 box title LA TRILOGÍA DE ALCOY　알코이의 3부작 -> 3부작 (titles
  overran their columns into the next box: occlusion COVER/TEXTX +
  boxtitle DEFECT, all cleared); P4 D bridge lengthened to wrap two
  lines as in the core so Q64 flows to column 4 and the PARA SEGUIR
  box stays on-page (first build: box below the footer, 4 EDGE flags;
  cleared).
- TO-FILL: 11 slots carried over verbatim (P1x1, P3x1, P4x6, P6x3).
- No insert, no commit, no push, index.json untouched.
