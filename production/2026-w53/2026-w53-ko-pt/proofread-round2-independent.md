FINAL

# Proofread round 2 (independent, full) — 2026-w53-ko-pt (VOL.10)

Independent proofreader, sceptical pass on the rendered product.
Zero problems found in a full round. No edition files changed, nothing
published. Gate logs in
hidden_files/w53/scratch-proof-ko-pt-ind/ (qc/ unused — cards viewed
directly, no crops needed).

## Four SHA recomputed — verbatim match with KIT
- text 2026-w53-ko-pt.text.md — eaf0e228e430a8aeb884da5e7dd099d8ae84cc7bdc382b19b88dc3194166fda2 / 41,026 B
- print Lucerna-VOL10.pdf — 2f3bdeb6a2cd87778109c2c7599346daa777654db969a4a6bbbf9ddef00e03ef / 661,139 B
- web Lucerna-VOL10-web.pdf — 8671c4d404a689f141aad96bd93fd5fdc8e6664e3cbbe73c78918f83bd7fa96d / 1,236,180 B
- ABSTRACT.txt — 3a9ff18b36f2c3fc6d61e0612f9f4d3b29d9785ed4e60e44dc0784b6a2385118 / 570 B

## Korean core freeze — zero drift
- freeze.py diff (core-ko/svg vs edition/svg) rc=0: added CJK = 5
  total, all on P7, exactly 날/에/기/번/전 ×1 — each verified in situ
  in the Portuguese clinic/structure notes ("Não repitas 날 depois da
  data.", "Deixa um espaço entre o numeral e 번.", "Estrutura:
  -기 전에, antes de fazer algo"); legitimate quotation, no new
  Korean prose. Added Latin 475 explanation strings, Han 0.
- Removed-Hangul strings are only gloss-headword separator forms
  (｜제야 etc.), the P6 chart gloss tail, and P7/P8 quote fragments —
  no core sentence removed. text.md diff vs core: every differing
  line is explanation layer; all Korean lines byte-identical.
- Scratch-copy rebuild (run.py in scratch, never in edition dir):
  TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE warnings, all 8 SVGs
  sha256-identical to shipped. Levels A2 50/B1 73/B2 27, pages
  10/18/18/18/18/18/12/38, model 161 chars.

## Portuguese explanation layer — full read
- All 475 added strings + full text.md diff + 150 P8 notes read
  against core/ko-en scope. European Portuguese throughout
  (perspetiva, espetáculo, ecrã, registo, secção, estância de esqui,
  tu-forms Lê/Envia-nos/procura/assinala, gostavas, visionamento);
  no Brazilian forms found. Furniture matches de-pt/W52 ko-pt
  precedent (SEMANÁRIO COREANO VOL.10, TEXTO EM COREANO, EXPLICAÇÕES
  EM PORTUGUÊS, Página {n} de 8, Nota — prefix).
- Qualifiers kept at every site: P6 chart "Multidões esperadas
  (estimativa oficial)" with the Korean source line intact below
  (자료: 행정안전부 2026년 12월 17일 발표 — 순간 최대 예상 인파,
  단위 만 명. 연습 데이터가 아니에요); esperados in P8 83–85/99;
  "Alpha Sheep é a perspetiva dos autores" (69) plus the frozen
  Korean "이것은 저자들의 전망이에요. 통계 사실이 아니에요";
  "A estimativa e a realidade podem diferir" (P7 quote) and
  "Multidões esperadas e reais podem diferir" (99); P3 disclosure
  "nada é escrito antes" (no pre-writing); P7 editor's-example
  disclosure complete ("não de um leitor real" + no real letters /
  best page-8 writing by deadline, carried to VOL.11). No
  source-line qualifier half-sentence dropped (ja-pt class checked
  explicitly).
- No residual core explanation language: Han text nodes in edition
  SVG = 0; English only proper names, TO-FILL, and frozen photo
  credits (Public domain/CC0, Wikimedia Commons).
- Glosses: check_core gloss fails 0, check_gloss fails 0, P7 quotes
  8/8 verbatim, orphan 0. Portuguese number formats in pt layer
  (10.700, 48,6, 20h50, 59.000, 210.000); Korean core numbers
  unchanged (10,700 etc. in keys/core).

## Answers — three-way 150/150
- Registry (scratch dump): 150 continuous, note-set = 1–150.
- p8.py extract: noted 150/150. p8.py compare vs core: CLEAN,
  missing=[], extra=0, uncertain=[], keydiff=[137,138,139] only
  (Portuguese translation keys, expected); Q140 Portuguese prompt
  with Korean key. Arithmetic spot-verified (210+115+105=430;
  210−115=95; wage +380; 33/37/44 counts; flu 48,6/20,1/1.580).

## Mechanical gates (self-run)
- occlusion_audit: selftest fired, 0 flags.
- boxtitle_check: 77 titles, 1010 body lines, 0 DEFECT/0 OBSERVE/
  0 marginal.
- spill_sweep: 53 boxes, 0 SPILL (386 OBSERVE, adjudicated
  neighbours/titles).
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- style_check: 8 pages, P8 min font 9.98 pt, paper #fbfaf6, badges
  138 (A2 44/B1 70/B2 24) zero mismatches, badge text Latin-only;
  out-of-palette fills are chart colours, fill set identical to core.
- pdftotext print = web byte-identical 52,285 B; both 8 pages
  1462.5×2025 pt.
- pdffonts print+web: Hangul on Noto Serif/Sans CJK KR faces only,
  Latin Newsreader, masthead UnifrakturMaguntia; no SC face.

## Text layer / TO-FILL / excerpt / dates
- .text.md internal-semantics grep all 0 (saved,, wrap literal,
  serif/sans lines, colour codes, font names, exercises so far/
  TOTAL/flow, SOP/proofread/lint/scratch as terms); adjacent
  duplicate lines 0; Han chars 0.
- TO-FILL 14, sequence identical to core, none pre-written
  (winners/results/start times/seats/promulgation/flu week 51 all
  still marked with core dates).
- Excerpt verbatim vs published donor ko-en/ko-it frontmatter:
  "12월 31일 목요일 밤, 보신각 종이 울려요. 자정에 서른세 번
  울려요. 1월 1일 금요일 아침에는 첫 해가 떠요."; exercises=150
  in both donors.
- ABSTRACT: single line, no ASCII quotes, facts match issue
  (33 strikes Thu night, Ganjeolgot first sun Fri, three-day pause,
  galas, basketball, Stray Kids Gocheok, 10.700 won, A2–B2, 150).
- Dates/weekdays date -d (Asia/Seoul): 2026-12-24 Thu, 12-25 Fri,
  12-26 Sat, 12-28 Mon, 12-29 Tue, 12-30 Wed, 12-31 Thu,
  2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-09 Sat, 01-10 Sun,
  01-15 Fri, 01-19 Tue, 02-04 Thu, 02-07 Sun — all as printed.

## Cards
8/8 viewed: no overflow, overlap, footer intrusion, or caption/photo
mismatch (sunrise P1, DDP P2, concert crowd P3, basketball arena P4,
chart P6, 1893 rink P7, ski slope P8 all match captions/credits).

Verdict: FINAL — full independent round, zero problems.
