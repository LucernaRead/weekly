FINAL

# Proofread round 2 — independent (2026-w53-fr-ko, VOL.10)

Independent full-round proofread on the rendered edition (8 cards viewed
in full + P8 notes crop), suspicion-first, zero issues found. No edition
file modified, nothing published. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-fr-ko/`
(qc/p8-notes-crop.png, gate logs, checks_proof.py, seam_proof.py).

## Four SHA recomputed — all match the assignment/KIT

- 2026-w53-fr-ko.text.md — 49,170 B — ccf7430417146abe1000d6303f8a681a28724c360265229d1afa4c38074d46f0
- La-Lucerna-VOL10-fr-ko.pdf — 609,971 B — 6e95d149c2bfa78146944197808b868369415ce1e04d391cae702a12202dc387
- La-Lucerna-VOL10-fr-ko.web.pdf — 639,873 B — a99bd665216c51c84e95f8b2ac5a71bd83978daf7e50986d5096b044e35ebd62
- ABSTRACT.txt — 373 B — 078151ad04f941371e8e20f4cb7b6c2bd5ae58625f4f9bd00cff27376599424b

## French core freeze — zero drift

- content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py cmp-identical
  to core-fr; only expl.py (309 keys, same key set), svglib.py (KR face,
  _D5_READER="cjk", D2 junction guard) and render.py output name differ.
- freeze.py baseline (scratch copy): 8/8 core SVGs byte-identical, core
  integrity re-hash unchanged. freeze.py diff rc=0: added CJK 2,844
  (Hangul explanation layer + U+3000 separators, 0 Hanja); added Latin
  278 strings adjudicated as run fragments split at Hangul boundaries
  (French gloss headwords, VOL.10, quoted phrases, punctuation) — no new
  French core text; removed strings are the French explanation layer only.

## Korean explanation layer P1–P8, read in full

- 해요체 throughout the sentence layer (bridges, notes, captions,
  courrier comment/disclosure); headings/furniture are noun-phrase
  furniture per W52 fr-ko / W53 de-ko precedent (incl. head_sortir
  이번 주 어디로 나갈까, verbatim W52; head_zoom «ZOOM　LA FÈVE» retained).
- Grammar terms correct: 현재형/단순미래/근접미래/조건법/직설법/반과거/
  복합과거/과거분사/부정사/비교급. P8 note 104 reads 반과거: était
  (imparfait, not conditional); note 113 현재형 propose, 상영해요;
  gp8 조건법 — si... était, ... commenceraient; gp7 직설법 after
  « il est prévu que » — commenceront.
- Qualifiers preserved: 46 % envisagent rendered 생각해요 (note 30:
  아직 하지 않았어요), prévu = 예정된 일정, 아직 실현되지 않았어요,
  announced dates = 발표된 날짜 with 바뀔 수 있어요, budget
  promulgation left as TO-FILL with conditional intact in French.
- Gloss headwords g1–g6: 36/36 present in the French body; vocab-box
  headwords (mots_fetes/tennis/photo) all present in body. Hanja 0
  (Hangul 2,846 in text.md). No digit-space-digit thousands class
  (1,605명 with comma). No residual French explanation layer; French
  matching definitions/captions/section heads are frozen core layer.

## Fonts, seams, geometry

- pdffonts print: NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only among
  CJK faces (+ Newsreader/UnifrakturMaguntia/DejaVu Sans); web:
  LucernaNotoSansCJKKR/LucernaNotoSerifCJKKR subsets only. Every font
  emb/sub/uni = yes/yes/yes on both PDFs; no SC/TC/JP face anywhere.
  Both PDFs 8 pages, 1462.5×2025 pt; pdftotext print vs web
  byte-identical (49,213 B each).
- Seam scan re-run independently (bidirectional, whole book, SVG run
  coordinates + true-ink bearings): 523 junctions (263 Latin→Hangul,
  260 Hangul→Latin/digit/punctuation), minimum ink gap 0.72 units =
  0.54 pt (P5 gloss 시장, comma), 0 below the 0.5 pt gate.
- occlusion_audit re-run: selftest 6 classes fired, 0 flags, NEW vs
  core 0. boxtitle_check: 57 titles, 630 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal. spill_sweep: 33 boxes, 139 candidates,
  0 SPILL / 139 OBSERVE.
- P8 notes crop (qc/p8-notes-crop.png) + full card: all printed notes
  legible, no overstrike, no footer intrusion; P8 min font 11.25 pt
  print and web (PyMuPDF), last non-footer bbox bottom 1920.6 pt.

## Text layer, answers, consistency

- .text.md internal-semantics grep, all classes 0: week codes, cover,
  TODO, SOP, proofread, geometry, freeze, scratch, occlusion, lint,
  font names, colour codes, registry, slug. (Printed VOL.10/VOL.11 and
  TO-FILL markers are legitimate print content.)
- Answers three-way 150/150: registry (scratch-copy dump_reg) n/page/
  level/type identical to core (pages 10/15/18/18/17/18/12/42; levels
  A2 51 / B1 76 / B2 23; numbering continuous), key diff only #150
  (translated writing label 자유 작문 — 모범 답안은 옆 상자에 있어요),
  note diffs 142 (Korean notes). p8.py compare CLEAN: noted 121/150
  both, missing=[], extra_count=0, uncertain=[], keydiff=[150].
  All 150 keys re-derived against stems/articles while reading P1–P8.
- Golden sentences: 8/8 verbatim, counts identical to core
  [4,2,2,3,3,3,4,4]. Reader letter (disclosed editorial example) and
  writing model identical to core; model 86 words (prompt 80–100).
- Furniture: badge 프랑스어 본문　한국어 해설 — 한국어 독자를 위한 판
  ×1 on P1; footer 본문은 프랑스어　해설은 한국어 ×8; page lines
  제 n 면 / 총 8 면 ×8; gloss prefix 해설 — ; VOL.10 throughout
  (VOL.11 only as next-week preview), per W52 fr-ko + W53 de-ko
  Korean-column precedent.
- Insert seed verified against the 7 published fr siblings in
  weekly-direct: exercises=150 (7/7); excerpt verbatim incl. the space
  before the colon in «férié : le»: «Cette année, la Saint-Sylvestre
  tombe un jeudi. Le lendemain, vendredi 1er janvier, est un jour
  férié : le week-end dure donc trois jours, jusqu'au dimanche
  3 janvier.» — also verbatim in this edition's P1.
- TO-FILL: 14 literal markers, same sequence/dates as core
  (2026-12-31, 12-30, 12-27, 12-30, 12-28, 2027-01-04, 01-03, 01-03,
  01-08, 2026-12-31, 2027-01-03, 2026-12-27, 12-31, 2027-01-03);
  counted 14 in text.md, print pdftotext and web pdftotext. None
  filled, nothing pre-written, no answer depends on them.
- Dates/weekdays re-verified `TZ='Europe/Paris' date -d`: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 6 Wed,
  9 Sat, 10 Sun, 15 Fri, 28 Thu, 1 Feb Mon, 2 Feb Tue, 18 Apr Sun,
  2 May Sun — all match print.
- ABSTRACT.txt: Korean single line, no ASCII double quotes, 373 B,
  exercise-frame phrasing (소재로 한 연습 150문제, A2–B2), facts
  (목요일 새해 전날, 술 없는 한 달, 주현절 전 갈레트, 1월 2–3일
  리그 1·톱 14 재개, 1월 게임, 1월 1일 변경) all in this issue.
- 8 cards viewed in full: no overflow/overlap/footer intrusion, KR
  glyph forms correct, images match captions with core credits
  (Arc de Triomphe CC0, Serre Chevalier public domain, galette CC0,
  Lens–PSG archive Sept 2020 CC0).

## Verdict

FINAL — one whole independent round, zero issues.
