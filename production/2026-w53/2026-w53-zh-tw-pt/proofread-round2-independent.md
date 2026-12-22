FINAL

# Independent proofread round 2 — W53 zh-tw-pt (VOL.10, 2026-12-28–2027-01-03)

Independent proofreader, sceptical pass on the rendered product
(8 cards viewed page by page, SVG text layer, print/web PDFs,
.text.md, ABSTRACT). No edition file modified, nothing published.
Zero findings in this round.

## Four SHA recomputed — byte-identical to KIT

- `2026-w53-zh-tw-pt.text.md` 51,132 B
  065a1eb705982649f7c749cfa0aa7ace64668f9d9423b1423cf730ea93cef867
- `Lucerna-VOL10-zh-tw-pt.pdf` 1,201,494 B
  7b362dacde9afa964b6cbd58b4801800028d580cf9ca36d75394c56cf267584d
- `Lucerna-VOL10-zh-tw-pt-web.pdf` 965,700 B
  87d05cffbd5ae2a128fc431f71884981c40c0ed6f2e76c05f4b715f4d820f52e
- `ABSTRACT.txt` 677 B
  11fa88a0a3672b8d6cec3767b1c7b710be371302053723e7ca7cb0fcc60b02c4

Core four SHA also recomputed and match core KIT (text c9fc505a
48,810 B; print ff50ce79 1,193,368 B; web 77853000 957,561 B;
ABSTRACT c087605b 494 B).

## Core freeze — zero drift

- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity
  re-hash unchanged.
- freeze.py diff --strict-cjk: added CJK = 36 chars, all 葡萄牙語
  (P1 ×8 badge + footer, P2–P8 ×4 footer), replacing core 英文講解；
  removed CJK only that furniture plus footer 第/版/共
  (→ Página N de 8). Independent CJK-sequence diff per page confirms
  the same: the only replacements are 英文→葡萄牙語 and the footer
  deletion; no core Traditional Chinese text added, removed or
  altered.
- checks.py PASS: 8 golden quotes exactly 2× each,
  SIMP_ONLY_HITS [], P4 timeline dots and P6 bar widths exact.
  Extended simplified-only scan also empty; no Simplified/Traditional
  mixing (CJK sequence identical to the FINAL core except furniture).
- Font faces: pdffonts print = NotoSerifCJKtc / NotoSansCJKtc +
  Newsreader (+ masthead/DejaVu); web = LucernaNoto*TC subsets +
  LucernaNewsreader. No SC/JP/KR face. SVG audit: 0 CJK glyphs on a
  Latin face (Newsreader 1890 nodes, Noto Serif CJK TC 1336,
  Noto Sans CJK TC 180).

## Portuguese explanation layer

- Read in full against the core English gloss layer (glosses,
  furniture, heads, captions/credits, exercise instructions, all
  150 answer notes, ABSTRACT): all European Portuguese
  (contagem decrescente, pequeno-almoço, bilhetes, equipa, ecrã,
  desporto, basquetebol, prémios, espetáculo, grátis, cronologia;
  tu address: Percebeste? / E tu? / Põe o despertador). No Brazilian
  forms, no residual English beyond proper names (Taipei 101,
  WinterFest, GSAT, Ultimate Song Chart, Mayday, TPBL, P. LEAGUE+,
  HBL, Christmasland, AsiaWorld-Expo), pinyin word labels and
  TO-FILL markers. No repeated words, no truncated gloss.
- Qualifiers preserved, incl. source-line class: cerca de / cerca
  das (Alishan ~7h05, ~2,61 milhões, Taipei sunrise answers),
  23 embarcações no total, oito locais recomendados, números
  oficiais (P6 chart head), Classificação segundo o anúncio oficial
  da liga (P4), resultados após publicação oficial (P4 gloss, rail
  and answer 64), só se forem publicados (Mayday opening figures,
  P5). Nothing pre-written into any TO-FILL slot.
- Three wage terms kept distinct throughout: 本薪 = salário base
  (P6 gloss + Três perguntas rail), 基本工資 (old name) =
  «salário básico», 最低工資 = salário mínimo (gloss, chart head,
  answers 93/94/97/118/125/137/138). No conflation.
- Number style in the Portuguese layer is European (30.900 NT$,
  4,745 por cento, 2,61 milhões, 1,3 km, 20h27); frozen core key
  strings (30,900 / 1,400 / 1.3) keep core form with the Portuguese
  note giving the European form — same as W52 zh-tw-pt precedent.
- ABSTRACT: single line, no ASCII double quote, European
  Portuguese, VOL.10, dates, A2–B2, 150 exercícios, topics true to
  the issue (360 s / 15 min, three-day break, ten days with bridge,
  metro, sunrise, Ultimate Song Chart, Mayday film, GSAT countdown,
  minimum wage above 30.000 NT$).

## Answers — three-way 150/150

- Registry (dumped in a scratch copy, edition dir untouched):
  150 continuous 1–150; by page 10/18/18/18/18/18/12/38; by level
  A2 44 / B1 74 / B2 32; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1; MCQ balance A 27 / B 29 / C 23. Keys
  identical to core registry on all 150 (only #150's open-task label
  translated: tarefa aberta, modelo abaixo; print note modelo
  acima, 136 caracteres, model printed above the keys).
- p8.py compare: CLEAN — noted 150/150 both sides, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (P8 note-set equality
  with core). p8 extract: noted set 150 of 150.
- Arithmetic re-derived: 999−360=639; 13 min 14 s=794 s;
  30.900−29.500=1.400; 30.900−20.008=10.892; 106 min=1 h 46 min;
  10−3=7; 28 dez.→22 jan.=25 dias; 30 dez.→3 jan.=4;
  31 dez.→3 jan.=3. Writing model 136 chars (120–180).

## TO-FILL, dates, excerpt

- TO-FILL: 24 markers, sequence identical to core in SVG order and
  in .text.md (whitespace-normalised): 2027-01-01 ×8,
  2027-01-03 ×10, 2026-12-27 ×6; distribution P1×2 P2×2 P3×1
  P4×13 P5×6 as core KIT. pdftotext print/web 24 each. No marker
  pre-filled or invented.
- Weekdays re-verified with `date -d` (Asia/Taipei): 25 dez. Fri,
  28 dez. Mon, 30 dez. Wed, 31 dez. Thu (quinta-feira countdown
  night as printed), 1 jan. Fri, 2 jan. Sat, 3 jan. Sun, 4 jan.
  Mon, 5 jan. Tue, 21 jan. Thu, 22 jan. Fri, 24 jan. Sun, 4 fev.
  Thu, 10 fev. Wed, 25 fev. Thu, 27 mar. Sat — all as printed.
- Excerpt in KIT/SYNC-LOG verbatim identical to published donor
  frontmatter zh-tw-de and zh-tw-it; donor exercises=150, vol=10,
  pages=8.

## Mechanical gates re-run by proofreader

- occlusion_audit: 0 flags (positive control fired, 6 classes).
- boxtitle_check: 46 titles, 547 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep: 0 SPILL, 157 OBSERVE (adjacent-column/box
  neighbours, same class as core/zh-tw-de; adjudicated non-spill
  on the cards).
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR (min ink distance
  ≥53.6 pt to every edge).
- style_check: 8 pages, P8 min font 9.75 pt, badges 138 with no
  level/fill mismatch; palette extras are the core chart/moth set,
  byte-identical class to core.
- PDFs: 8 pages, 1462.5×2025 pts; pdftotext -layout print = web
  byte-identical, 107,369 B each, text layer present both.
- .text.md internal-semantics grep: 0 hits across all classes
  (standalone serif/sans lines, colour codes, font names, saved,,
  exercises so far / TOTAL exercises / MODEL words, wrap literal,
  SOP/proofread/lint/scratch, FLOW OVERFLOW, week slug, zh-tw,
  cover, geometry terms, residual English furniture); no duplicate
  consecutive lines.
- 8 cards viewed page by page: no overflow, overlap, footer
  intrusion or truncated Portuguese; images and credits match the
  core (P2 sunrise file photo, P3 harbour archive c.1920, P4 1907
  basketball, P5/P8 notes, P7 books), captions state file/archive
  status where applicable.

## Verdict

FINAL — one full independent round, zero findings. Ready for
insert with the donor excerpt above (exercises 150); insert itself
is the coordinator's step, not done here.
