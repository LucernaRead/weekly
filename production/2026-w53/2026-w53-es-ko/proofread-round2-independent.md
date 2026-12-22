FINAL

# Proofread round 2 (independent) — 2026-w53-es-ko, VOL.10

Independent full round, suspicion-first, on the rendered product
(8 cards viewed in full, P8 top-right + answers/note-148 crops in
scratch `qc/` with non-f-prefixed names). Zero findings.

Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-es-ko/`
(gate logs, freeze-diff.json, occlusion.json, print/web pdftotext,
ko-p1..p8 extracts, registry TSVs from scratch copies, qc/ crops).
No edition file modified, nothing published; `run.py`/`dump_reg.py`
run only in scratch copies.

## Four SHA-256 recomputed — all match the dispatch/KIT exactly
- text `2026-w53-es-ko.text.md` 54,601 B
  `3e080e37638d02e9dd892c7324be1b812916d2afec1b5f1578f980ee119436f9`
- print `La-Lucerna-VOL10-es-ko.pdf` 603,818 B
  `53495a88d86e1febe0665c7020f15389c553487b0581dde9de5c78e136ca5299`
- web `La-Lucerna-VOL10-es-ko-web.pdf` 612,757 B
  `e9f029e19bddc547ffc60419aed1949349ea46b54b5fc33b5fe68fe3e5417b34`
- ABSTRACT `ABSTRACT.txt` 333 B
  `c6d6fb1e6205ecc58cd6c3c60b94e7609bb97c57783f26caa62ea7128745996c`

## Spanish freeze
- `freeze.py diff` core-es → edition rc=0: added CJK 3,227 chars
  (Korean explanation layer, adjudicated for ko reader per SOP);
  added Latin 131 strings, all run fragments split at Hangul
  boundaries (gloss headwords, digits, quoted phrases, parentheses)
  plus note-148 «Puerta del Sol» — no new Spanish core text.
- Source-level diff (content12/34/56/7/8 + bslib4 vs core): every
  changed line contains Hangul except two bare `])` closers in
  content12 from re-wrapped box lists. Spanish core lines untouched.
- P8 note 148 prints «148. A — ¿dónde está la Puerta del Sol?
  태양의 문은 어디예요» (verified on answers crop, visible space
  before 태양); «la plaza?» grep = 0 in text.md, pdftotext and SVG
  (checks.py); frozen stem «— ¿Dónde está la ___ del Sol?
  (A. Puerta · B. Liga)» unchanged.

## Korean layer P1–P8, page by page
- Native 해요체 throughout (glosses, bridges, ¿Y TÚ? prompts,
  PARA SEGUIR, P7 clinic/phrase translations, P8 notes); instruction
  labels in -세요 form; no 반말/합니다체 mixing, no Chinese residue.
- All six 해설 gloss lines read item by item; every Spanish headword
  occurs in that page's body (campanada/cuartos/preuvas/brindar;
  inocentada/monigote/uva/pepita/atasco; Año Santo/Puerta Santa/
  peregrino/credencial/sello; oleada/dorsal/acreditar/derbi/jornada;
  propósito/rebajas/cuesta de enero/tique; salario mínimo/pensión/
  cotizar/jubilación/convalidar).
- Qualifiers preserved: preuvas 예행연습; rebajas 예년 관례 (not
  announcement, notes 66/68/80); pensiones 비준 대기 (note 91,
  gloss convalidar 비준해 효력이 생겨요); IPC 속보치 vs 확정치
  (notes 93–96, 140, P7 phrase); Aledo 12월 20일 가격 (note 87);
  산지 가격 농민 개인의 말 (note 88); 대중 그룹 40,000 상한 /
  엘리트 여성 19:55·나머지 19:56 (notes 48/49); 성년 이유
  2027-07-25 일요일 (note 30).
- Han ideographs 0, kana 0 (text.md + SVG checks.py); Hangul present
  on all 8 pages.
- ABSTRACT: Korean single line, no ASCII double quotes, frame
  「…을 소재로 한 연습 150문제, A2–B2 수준으로 스페인어 읽기를
  배우는 한국어 독자를 위한 판」, topics/dates/VOL.10 correct.

## Fonts / seams / geometry (self-run)
- pdffonts print + web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **KR only** (web Lucerna*KR subsets); every font
  emb/sub/uni = yes/yes/yes; no SC/TC/JP face anywhere.
- Seam scan bidirectional (SVG run coordinates, true-ink bearings,
  builder script re-run from scratch): 393 Hangul↔Latin/digit/
  punctuation junctions, minimum ink gap 1.11 px = 0.83 pt, none
  below the 0.5 pt gate, none negative. P8 note-148 crop confirms
  the junction visually.
- occlusion_audit self-run: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0. boxtitle_check: 75 titles, 656 body lines, 0 DEFECT.
  spill_sweep: 38 boxes, 0 SPILL. style_check: 8 pages, paper
  #fbfaf6, badges 141 (A2 40 / B1 76 / B2 25) mismatch 0, font minima
  P1/P3/P5/P7 11.62 pt, P2/P4/P6 12.75 pt, P8 10.12 pt.
  pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- 8 cards viewed in full: no overflow, overlap, footer intrusion or
  wrong glyph forms; badge/footer pairing visible every page;
  images credited as core (P1 Paret 1773 PD, P3 August Dominus CC0
  closed Holy Door matching caption, P5 editorial line drawing
  labelled not-a-photograph, P7/P8 PD).

## Text layer / internal semantics
- pdftotext print vs web byte-identical, 55,139 B; both PDFs 8 pages,
  1462.5×2025 pt; TO-FILL 11 in text.md / print / web.
- .text.md internal-semantics grep (body, excluding the
  `# 2026-w53-es-ko` title line): serif/sans/colour-code/font names
  (Newsreader/Noto/Unifraktur)/SOP/proofread/lint/scratch/cover/W53/
  occlusion/freeze/placeholder all 0; standalone serif/sans lines 0.
  (Bare `TODO` substring hits are Spanish «todos» only; checks.py
  SVG-level TODO = 0.)

## Answers three-way 150/150
- Registry from scratch copies (edition vs fresh core): n/page/level
  diffs 0; key diffs exactly [137, 138, 150], all reader-language
  (137 종 한 번에 포도 한 알. / 138 목요일에 성문이 열려요. /
  150 열린 문제, 모범 답안 아래) — adjudicated correct; notes
  changed 141/150, 9 formula notes unchanged.
- p8 extract 150/150; p8 compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] — printed note set equals core.
- All 150 printed answers read against stems/body/charts; numbering
  continuous, page/level badges match registry (P1 10, P2–P6 18 each,
  P7 12, P8 38; A2 43 / B1 79 / B2 28). Arithmetic rechecked:
  1.286−1.221=65, 65/1.221=5,3%; 1.286×14=18.004;
  1,29/0,045=28,67 €/kg. Model text 83 words (80–100 required).

## Furniture / seed / TO-FILL / phrases / letter / model
- Korean furniture matches W52 es-ko verbatim with VOL.9→VOL.10
  (top strip, badge 본문은 스페인어　해설은 한국어 — 한국어 독자를
  위한 판, footer + 제 n 면 / 총 8 면 ×8, answers pointer ×5,
  쓰기 문제(정답 하나 아님); 모범 답안은 아래에) and the de-ko
  Korean-column register precedent.
- Insert seed: exercises=150; excerpt verbatim against published
  donor 2026-w53-es-en frontmatter: «El jueves 31 de diciembre,
  España come doce uvas a medianoche. Una uva por cada campanada,
  un deseo por cada mes.» — character-identical, present in P1 body.
- TO-FILL 11 markers: extracted list identical to core in wording
  and order (P1×1, P3×2, P4×6, P6×2), nothing pre-written.
- 8 golden sentences verbatim ×2 each (body + P7, checks.py) with
  Korean translations and correct page refs; reader letter is the
  disclosed editorial example (Marta, ejemplo escrito por la
  redacción + Korean defer line, promise to VOL.11), consistent
  P7/P8; model text identical in registry/KIT/print.
- Dates/weekdays `TZ='Europe/Madrid' date -d`: 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu, 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu, 2027-07-25 Sun,
  2027-12-31 Fri — all match print.

Verdict: FINAL — one full independent round, zero findings.
