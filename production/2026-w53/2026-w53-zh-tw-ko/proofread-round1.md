# Proofread round 1 (builder self-proofread) — 2026-w53-zh-tw-ko

Not FINAL. Independent proofreading still required.

Scope checked page by page on cards p1–p8 plus P8 answer-note crop
(scratch `qc/p8-notes-crop.png`, notes 1–150 all printed):

- Korean explanation layer: 해요체 glosses, furniture, captions,
  footers (제N면 / 총 8면, 繁體中文正文　한국어 해설 badge every page),
  P7 expl/clinic/frame/readers' notes, golden-quote translations,
  P8 heads + all 150 answer notes against stems/keys.
- Numbers/dates/times against core (360초, 15분, 13분 14초, 42시간,
  30,900/205 대만달러, 4.745퍼센트, 261만 명, 162회/106분,
  1월 22–24일 GSAT); weekdays verified with `date -d` Asia/Taipei
  (2026-12-31 Thursday, 2027-01-01 Friday).
- No English explanation residue (one missed note, "Causeway Bay
  closes Jan 3.", found by grep and fixed before final build).
- Fixes made in this round: restored Chinese half of band titles
  (生活　생활 … 測驗與答案　시험과 정답) and P1 heads
  (快速測驗　빠른 퀴즈, 標題填空　제목 빈칸 채우기); shortened P7 B2
  expl to remove a lone-period widow line. Rebuilt and re-rendered
  after fixes; all gates re-run.
- Seam check: bidirectional junction scan (1,873 CJK↔Latin/digit/
  punct junctions, SVG coordinates + PIL widths); no advance overlap
  below −1 unit. Korean word spaces render narrow (Newsreader space
  4.4 px at 18 px, Hangul advance 0.92 em) — same as published
  W52 zh-tw-ko, adjudicated as font design, not collapsed spaces;
  space nodes are present in SVG/PDF text.
- TO-FILL 24 markers identical to core by page/date; none pre-filled.
- Residual risk for independent proofreader: Korean naturalness of
  transliterations (신베이, 가오슝, 코즈웨이베이, 얼티밋 송 차트,
  메이데이), gloss brevity, P6 wage terminology (기본급/기본임금/
  최저임금).
