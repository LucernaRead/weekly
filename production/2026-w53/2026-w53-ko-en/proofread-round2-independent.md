FINAL

# Proofread round 2 — independent proofread, 2026-w53-ko-en (VOL.10)

Independent full round (fresh agent, sceptical pass), 2026-12-21. Object:
fan-out of core-ko (Korean target text frozen, English explanation layer).
Coordinator rulings applied as settled: Q140 EN→KO retained (W52
convention); `assets/flu.jpg` unprinted as in core, not a finding.
No source files changed, no git, no publication. Gate outputs archived in
`hidden_files/w53/scratch-proof-ko-en/`.

## Four SHA — recomputed, all match builder/KIT exactly

- `2026-w53-ko-en.text.md` 40,595 B
  `ca8b2bffc076c6d97882d066f62d8629311953a8a95a76abc5eace17a3171de9` ✓
- `Lucerna-VOL10.pdf` (print) 652,806 B
  `4d006c5c085a872fac736939f713ceaebaa627a51b54f7e8a40a9fcc87d96c2b` ✓
- `Lucerna-VOL10-web.pdf` (web) 1,227,778 B
  `9d8c9e0ea608bfb90670667a05a14fafcdedd17ba4b53fa0ddc1ed3bd2b64bef` ✓
- `ABSTRACT.txt` 496 B
  `a3153e16d89f4e2279ea531b779fee25b426b487fd8fd86044bb8ad001706f0f` ✓

## Checklist (all items verified this round, zero findings)

- [x] **Freeze diff re-run** (`tools/freeze.py diff`, core-ko vs edition
  SVG): added CJK = 5 chars, all on P7, in exactly four added strings —
  `날` ("Do not repeat 날 after the date."), `번` ("Leave a space between
  the number word and 번."), `기` and `전에` ("Pattern: -기 전에, before
  doing something…"). Each is a Korean form quoted inside an English
  clinic/pattern note — legitimate explanation-layer quotation. Removed
  CJK is the Chinese explanation layer; added Latin strings 475, all map
  values / re-wraps / composed answer lines. No Korean article, headline,
  stem or key text altered.
- [x] **Registry freeze** (scratch-copy `dump_reg.py` for core and
  edition, 150 each): n/page/level identical for all 150; keys identical
  for all except the sanctioned translation keys Q137–139 (English) and
  Q150's open-task label; only type names and answer notes differ
  (Chinese → English), each note checked against its core counterpart
  and against the stem/article — all accurate.
- [x] **P8 note-set equality** (`tools/p8.py`): extract noted set
  **150/150**; compare **CLEAN**, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138, 139] exactly.
- [x] **150 exercises re-verified one by one** against stems, articles
  and the P6 chart (P1 1–10, P2 11–28, P3 29–46, P4 47–64, P5 65–82,
  P6 83–100, P7 101–112, P8 113–150): every key correct, including
  chart arithmetic (21−11.5=9.5만; 21+11.5+10.5=43만), wage
  (10,700−10,320=380, 3.7%; 10,700×209=2,236,300), weather 40/40/20,
  flu week 50 (48.6 / 1,580 / 20.1 / 84), crowd period Dec 24–Jan 3 =
  11 days, matching sets, past-tense rewrites Q57–60, word-order
  Q79–82/133–136, translations Q137–140 (Q140 EN→KO per ruling, key
  금요일부터 일요일까지 사흘 연휴예요 correct), model essay 161
  non-space chars inside the printed 150–200 range. Numbering
  continuous 1–150, levels A2 50 / B1 73 / B2 27, pages 10/18/18/18/
  18/18/12/38; level badges present on every exercise.
- [x] **Full visible text read** (text.md 1,143 lines + all 8 cards):
  Korean target layer frozen from the FINAL core; English explanation
  layer (glosses, furniture, And-you prompts, P7 clinic/pattern/letter
  disclosures, 8 quote translations, answer notes) all English, no
  residual Chinese explanation, no mistranslation found. Korean
  exercise instruction glosslines retained as in core/W52.
- [x] **Glosses article-level**: every gloss headword occurs in the
  article it annotates (P5 공연/극장/예매/자리 box serves the two
  공연 articles of the feature flow; 예매 occurs as 예매처 in the first);
  `check_core.py` gloss fails 0, P7 quotes 8/8 verbatim, orphan 0;
  `check_gloss.py` gloss fails 0.
- [x] **Badge / furniture**: foot line on all 8 pages reads
  `Lucerna　KOREAN WEEKLY VOL.10　Korean text　English explanations`;
  `Page {n} of 8`; masthead top line `Every week`. Pairing visible.
- [x] **ABSTRACT.txt**: English, single line, no ASCII double quotes,
  carries VOL.10, Korean, A2–B2, 150 exercises and this issue's real
  topics (bell 33, Ganjeolgot 7:31, three-day break, 37 acts, wage
  10,700, pension 10%); weekdays in it correct.
- [x] **Dates/weekdays** (`TZ='Asia/Seoul' date -d`): 2026-12-28 Mon,
  29 Tue, 30 Wed, 31 Thu, 2027-01-01 Fri, 02 Sat, 03 Sun, 01-09 Sat,
  01-10 Sun, 01-15 Fri, 02-04 Thu, 02-07 Sun — every printed weekday
  agrees, incl. calendar, contents and cross-page references
  (2면/3면/4면/5면/6면 pointers all land correctly).
- [x] **Geometry** (`tools/occlusion_audit.py`, selftest fired):
  **0 flags**, NEW vs core 0. `boxtitle_check.py`: 77 titles, 0 DEFECT /
  0 OBSERVE / 0 marginal (body lines counted 1005 this run vs 1006 in
  KIT — count only, no defect). `spill_sweep.py`: 53 boxes, 0 SPILL
  (389 OBSERVE, adjudicated non-spill).
- [x] **8 pages viewed as cards**: no overflow, overlap, truncation,
  footer intrusion or wrong image. **P5 feature** (builder's repair)
  ends cleanly above the exercise band; the shortened 띠 gloss sits in
  its box, column flow intact. Images match captions/credits (P1
  sunrise CC0, P2 DDP CC0, P3 concert crowd CC0, P4 Siena arena PD,
  P7 1893 rink PD, P8 Yongpyong ski CC0), all labelled 자료 사진;
  `flu.jpg` not printed (per ruling).
- [x] **Fonts / CJK**: pdffonts print + web = Newsreader + Noto Serif/
  Sans CJK **KR** + UnifrakturMaguntia only; **no SC face**; Han
  ideographs on reader surfaces **0**; U+FFFD 0; CJK↔Latin boundaries
  intact on cards ((DDP)의, CGV와, BTS 월드, ROI 같은 — spaces present).
- [x] **PDFs**: both 8 pages, 1462.5×2025 pt; pdftotext print = web
  byte-identical, 51,565 B (>0, real text layer).
- [x] **TO-FILL**: exactly **14** markers printed, dates identical to
  core (2026-12-24 ×1, 12-25 ×1, 12-26 ×1, 12-29 ×2, 12-30 ×1,
  12-31 ×7, 2027-01-01 ×1), wording frozen from core, no result
  pre-written anywhere (award winners, stage order, match result,
  flu week 51 etc. all explicitly pending).
- [x] **No internal semantics on reader surfaces**: leakage scan of
  printed text 0 hits for 译注 / VOL.9 / 2026-w52 / ko-zh-cn / TODO /
  FIXME / SOP / proofread / occlusion / core-ko; the single "cover"
  hit is the gloss "보도 coverage". Reader-letter disclosure honest
  (editor's example, carried to VOL.11); W52 promises covered as in
  core (award nights P1/P3, SBS Gayo Daejeon schedule + TO-FILL,
  three-day break main thread, letters carried).
- [x] **Facts** unchanged from the FINAL core (freeze-proven); no new
  fact introduced by the English layer — spot-checked every number in
  glosses, notes, furniture and ABSTRACT against the Korean text.

## Findings

None. One whole independent round, zero problems.

## Verdict

FINAL — 2026-w53-ko-en passes the SOP §8 factory gate (full independent
proofread zero findings + geometry audit zero flags). Ready for insert
by the coordinator; this agent made no source change, no git action and
no publication.
