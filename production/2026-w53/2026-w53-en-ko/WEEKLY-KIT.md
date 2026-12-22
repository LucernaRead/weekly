# WEEKLY KIT — The Lucerna English Weekly, VOL.10 (2026-W53, 28 Dec 2026–3 Jan 2027)

Fan-out edition (target=en, reader=ko). 8 pages, 150 exercises, levels A2–B2.
Built 2026-12-22 by the W53 en-ko builder. No insert, no commit, no push,
index.json untouched. English body text, numbers, facts and answer keys are
frozen from the core — only the explanation layer was written in Korean
(glosses, notes, furniture, answer notes, section instructions, captions).
TO-FILL markers kept verbatim (8 boxes, T1–T8).

Insert seed (frontmatter, not done by builder): exercises=150, excerpt
verbatim from donor 2026-w53-en-de frontmatter: "On Thursday, December 31,
four cities count down to midnight. Auckland goes first: lights on the Sky
Tower from 9 p.m., then fireworks at midnight, in summer."

## Spec
- Masthead badge visible: "본문은 영어　해설은 한국어 — 한국인 독자를 위한 판";
  kicker "영어 주간지　VOL.10　NEW YEAR　FOUR MIDNIGHTS"; top strip
  "WEEKLY IN ENGLISH　매주 한 번"; footer "The Lucerna　영어 주간지 VOL.10
  본문은 영어　해설은 한국어", page line "제 {n} 면 / 총 {total} 면";
  gloss prefix "해설 — " (W53 de-ko Korean-column precedent + W52 en-ko
  furniture, target word swapped to English).
- Exercises: 150; by page 10/17/18/18/18/18/12/39; by level A2 60/B1 68/B2 22;
  by type: 문장 완성 33, 객관식 45, 다시 쓰기 16, 단어 연결하기 20,
  차트 읽기 6, 금문장 빈칸 채우기 8, 틀린 곳 고치기 4, 빈칸 채우기 8,
  바꿔 말하기 4, 대화 5, 글쓰기 1. MODEL 94 words.
- Reader language Korean, 해요체 throughout (합니다/입니다 count 0 in build
  sources); abstract Korean single line, no ASCII double quotes, de-ko
  ABSTRACT frame with English topics.
- P8 answers minimum font 11.25pt; last non-footer baseline y=1919.09pt of
  2025pt page height, clear of the footer (same as core).

## Contents / TO-FILL
Same as core-en (frozen). TO-FILL 8 boxes verbatim, same order, nothing
pre-written: T1/T2 (P1), T7 (P1), T2 (P3), T1 (P4), T6/T7 (P4), T3/T4 (P4),
T5 (P5), T8 (P6). Counted 8 each in text.md, print text layer, web text
layer. No exercise answer depends on a TO-FILL result. Press-time line on
P6 kept (Monday, December 21, 2026). Reader letters: none; P7 editor's
example letter with Korean disclosure, promise rolled to VOL.11.

## Target identity (fan-out proof)
- Core FINAL (independent round 6). Core four SHA recomputed, match core
  KIT: text b3017ca033cb22ccaeb0e59f5b992ed4a7b33e01677950deab3a9e3f8852bb7a
  (52,945 B); print eeff342733a754232d8f0cfebf7b26e3a52a5b651ffc0d3813238982a5a1d4f5
  (805,937 B); web b35354524bed46964e15b531fb5b1aca67c1bf5b4774795b21cba756af4d4432
  (355,971 B); ABSTRACT 9b8e281abf634a431165a3a0992ea775e7d008ba4f4da4d39189f23fec7f3b45 (467 B).
- freeze.py baseline: 8/8 core SVGs byte-identical, core integrity clean.
  freeze.py diff: added CJK 3,019 chars = Korean explanation layer
  (adjudicated per SOP for ko reader); added Latin 165 strings, all
  run/rewrap fragments at Hangul boundaries (English headwords in glosses,
  quoted examples, VOL.10, punctuation) — no new English core text;
  removed strings inspected page by page (scratch freeze-removed.txt):
  English explanation layer, furniture, notes and P8 key rewrap fragments
  only; no article, headline, stem, option or key removed. English body
  freeze diff zero.
- p8.py compare: CLEAN, noted 73/150 = core 73, missing=[], extra_count=0,
  uncertain=[], keydiff=[] (printed keys identical, incl. Q150 English key;
  its note is Korean). Note print-status flips: none (Korean prose notes
  all >12 chars where core notes were >12; short arrow/match notes kept
  verbatim).
- Registry 150, page/level counts as core; types Korean only.

## Translation scope
Map: scratch map.json 189 entries, 358 count-verified two-phase literal
replacements, plus 3 bridge fixes by exec Python replace with count
assertions (past-simple ×2, present-continuous ×1, found in card QC).
Build sources edited only via exec Python scripts. Translated: furniture,
badge/footer/kicker, glosses, bridges, captions, type/instruction names,
answer notes, P7 teaching paragraphs (English examples quoted verbatim),
Readers' Corner promise + disclosure, writing prompt (incl. "정답은 하나가
아니에요. 모범 글은 아래에 있어요."), CHECK YOURSELF, answers header.
Kept English (en-de/en-ja/W52 en-ko precedent): section heads, band
subtitles, bylines, contents, example letter text, model text, TO-FILL
boxes, chart labels, match right-hand definitions, credit lines, arrow/
match answer notes, Q150 key.

## Fonts
svglib.py taken verbatim from W53 de-ko: KR face only (_kr_index=1,
Noto Serif/Sans CJK KR, never SC/TC/JP), _D5_READER="cjk", CJK kern-off
measurement, D2 trailing-space fix, D2d Hangul↔Latin junction guard.
pdffonts print: NotoSansCJKkr/NotoSerifCJKkr Regular+Bold only (plus
Newsreader/UnifrakturMaguntia); web: LucernaNotoSansCJKKR/
LucernaNotoSerifCJKKR only. Every font emb/sub/uni = yes/yes/yes on both
PDFs; no SC/TC/JP face anywhere.
Seam scan (scratch checks.py, bidirectional, whole book): 413
Hangul↔Latin/digit/punctuation junctions from SVG run coordinates with
true-ink bearings; minimum ink gap 1.12 SVG units (0.84pt), none below
the 0.5pt gate.

## Build / repro
Python /home/hatch/workspace/weekly-git/tools/venv/bin/python.
run.py (TOTAL 150, MODEL 94, zero FLOW OVERFLOW / HEAD TOO WIDE /
BOX TITLE TOO WIDE; P8-keys ends 2552/2560) -> dump_reg.py ->
scratch export_text.py -> render under render.lock.d (atomic mkdir +
owner.txt, MemAvailable ≥500MB, own lock only) render.py + tools/webpdf.py
svg/ -> tools/flate_to_jpeg.py --quality 80 both PDFs +
tools/font_dedup.py on print after q80.
Gates: tools/freeze.py, tools/p8.py, tools/occlusion_audit.py,
tools/boxtitle_check.py, tools/spill_sweep.py, tools/pdf_edge_scan.py,
pdftotext/pdfinfo/pdffonts, scratch checks.py.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-en-ko/

## Measurements (final build)
- occlusion_audit: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check: 29 titles, 470 body lines, 0 DEFECT/0 OBSERVE/0 marginal.
- spill_sweep: 45 boxes, 261 candidates, 0 SPILL, 261 OBSERVE.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical, 53,680 B each, also identical to
  print raw; TO-FILL 8 each. Both PDFs 8 pages, 1462.5×2025pt.
- Render diff raw vs final (PyMuPDF 100dpi mean-abs): print worst
  0.000102, web worst 0.000293 (≤0.0005 at q80).
- Print raw 8,073,611 B -> q80 -> font_dedup 827,873 B.
  Web raw 1,601,846 B -> q80 699,321 B.
- Golden sentences: all 8 occur exactly twice in text export.
- Dates/weekdays verified date -d Europe/London: Dec 21 Mon, Dec 25 Fri,
  Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31 Thu, Jan 1 Fri,
  Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue.
- .text.md internal-semantics grep (standalone serif/sans, colour codes,
  font names, flow tags, file names, SOP/proofread/lint/scratch/registry
  terms, EXERCISE:/MATCH:, build-log saved/exercises so far/TOTAL
  exercises): 0 hits.
- All 8 cards visually inspected; P8 answers full-coverage crop viewed
  (scratch qc/ans-crop.png): notes 1–150 as printed set, no footer
  intrusion; badge/footer pairing visible; images correct and credited.
- Render lock: first render claimed after 563×2s polling, MemAvailable
  1,950,808 kB; fix re-render claimed after 90×2s, MemAvailable
  1,599,400 kB; owner verified before render and release; own lock only.

## Final files (SHA-256 / bytes)
- 2026-w53-en-ko.text.md — 85f7967fd61bfa68540d2ff0873d6e3045005e856b583bcd5e40af702d2f48c7 — 66,828 B
- The-Lucerna-VOL10-en-ko.pdf — cbbfedb487dc1730a69603353e2d5a1032905297d48c7c18852b43b4e8239560 — 827,873 B
- The-Lucerna-VOL10-en-ko.web.pdf — 1f5f76cae2f1ec1194b382409d7ae4a7961878af447820bd7b26982f90c32f17 — 699,321 B
- ABSTRACT.txt — 58316f4150df19c48c039157d82850087318548188581e20715ed35abbd6fc40 — 495 B

## Proofread
proofread-round1.md: builder self-check (not FINAL).
proofread-round2-independent.md: NOT FINAL, 2 defects; both fixed,
whole edition re-rendered, all gates re-run — FIX-LOG.md (fixer
self-check, not FINAL). Independent re-proofreading still required
before FINAL (SOP §8.4).
No insert/commit/push; index.json and weekly-direct untouched.
