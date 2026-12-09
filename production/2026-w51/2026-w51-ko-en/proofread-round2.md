# Proofread round 2 — 2026-w51-ko-en (independent)

**Verdict: NOT FINAL — 1 defect (D1).**

Independent round-2 proofread, done from scratch on 2026-12-08 (~22:00–22:40 UTC).
No prior scratch notes were trusted: every gate below was re-run by this
round, and the full 1,129-line text export was re-read in full. The previous
round-2 agent died in the 22:03 UTC runtime restart before delivering; this
is a fresh, complete round.

## Defect

### D1 — text.md is stale at one line (F5 fix never re-exported)
- **File:line:** `2026-w51-ko-en.text.md:919`
- **Shipped text:** `Leave a space after 「中」.`
- **Correct text (source + PDFs):** `Leave a space before 「中」.`
- **Evidence:**
  - `content7.py:65` reads `Leave a space before 「中」.` (F5 fix, applied
    2026-12-08 19:38 UTC).
  - `svg/p7-mal.svg` reads `Leave a space before` (grep -o confirmed).
  - Both slimmed PDFs read `Leave a space before 「中」.` (pdftotext,
    print and web).
  - My own fresh `textmd.py` re-export (same title line, 555 items,
    pages 1–8) differs from the shipped text.md in exactly this one line.
  - The shipped text.md (mtime 19:37) predates the F5 source fix (19:38)
    and was never re-exported; the KIT's claim "1 CJK-ideograph line only
    ('Leave a space before 「中」.')" describes the intended file, not the
    file on disk. A Han-ideograph scan of the shipped text.md finds exactly
    one such line — 919, with "after".
- **Fix:** re-run `textmd.py` with the same arguments and replace
  `2026-w51-ko-en.text.md` (its SHA-256 will change; re-verify after).
  No re-render needed — both PDFs already carry the correct word. Per SOP
  §8 loop rule, a fresh full proofread round follows any change.

## Observations (not defects — no action in this edition)

- **O1 — 'AAA를 봐요' (P8 section C, Q2 option A).** `content8.py:54`,
  `text.md:1061`. A nonsense distractor, byte-identical to core-ko FINAL
  (same line in `core-ko/content8.py:54` and core text.md:1061). Inherited
  core content; a fan-out cannot change it. Flagged for the coordinator,
  as round 1 did.
- **O2 — Q140 is now an EN→KO exercise** ('On Saturday I go to the Dongji
  event with my family. → ___', key Korean). Deliberate per FIX-LOG F1,
  parallel to es-en Q139/140. Q150 key stays frozen in Chinese
  `(开放题，范文如下)` in the registry only; the PDF prints `150. ✓ …`
  by design, same as the core.
- **O3 — '100.5명' in 3 MCQ distractors** (P1 quiz, P2 A, P8 B). A stale
  value used as a wrong option; sanctioned by core FIX-LOG issue 3.
  Counts match the core exactly (100.5 ×3 lines, 110.4 ×4 lines).
- **O4 — Q39/Q111/Q112 class:** not applicable to this edition (ko target).
  No "answer only in the P8 note" case was found among the 150 keys; every
  key is attested in the article body (see key-in-article below).

## Gates run in this round (all independent)

### P8 note-set equality — PASS
- `tools/p8.py compare --core-dir core-ko --edition-dir 2026-w51-ko-en
  --target ko --total 150`: **CLEAN**, core 150 noted = edition 150 noted,
  missing=[], extra=0, keydiff=[137, 138, 139] (the three sanctioned
  translation keys, FIX-LOG F1).
- `p8.py extract` on the edition P8 SVG: noted set 150 of 150, numbering
  1–150 continuous.
- Printed keys vs registry (my own comparison): 149/150 match; the one
  difference is Q150, which prints `✓` by design (writing task; model text
  is in section H, 151 characters, verified — see below).

### Token-aware key-in-article (body only, answers section excluded) — PASS
- Registry re-dumped by this round (150 entries; by page 10/18/18/18/18/18/
  12/38; by level A2 50 / B1 73 / B2 27; by type completion 48, MC 52,
  matching 16, cloze 13, building 8, transformation 4, true/false 4,
  translation 4, writing 1).
- Method: whole-key search in the pre-answers body, whitespace- and
  comma-normalised (so numeric keys were NOT skipped: Q42 key `1000` vs
  article `1,000` is the same number, formatting only). Result: **150/150
  verified** — 137 verbatim, 10 transformation/sentence-building keys
  token-attested (Q57/59/60 past-tense forms, Q79/81/82, Q133–136 word-order
  keys: every content token attested in the article), Q137/138 sanctioned
  translation keys (Korean source sentences attested: `12월 6일은 일요일이에요`,
  `독감 의사환자 분율은 48.2명이에요`), Q140 token-attested.

### Geometric occlusion audit (real run, not --selftest) — PASS
- `tools/occlusion_audit.py <edition svg> --core <core svg>`: selftest OK
  (all 6 planted classes fired, clean controls silent); **0 flags**,
  core 0 flags, NEW vs core 0.
- `tools/boxtitle_check.py <edition>`: **0 DEFECT**, 0 OBSERVE, 0 marginal
  (109 titles, 1050 body lines).
- `tools/spill_sweep.py <edition>`: **0 SPILL**, 413 OBSERVE (core: 0 SPILL,
  406 OBSERVE — the +7 are English-note lines of the same observed class).

### Freeze diff (core vs edition SVGs) — PASS (adjudicated)
- `tools/freeze.py diff`: P1–P7 added CJK chars **0**; P8 added CJK chars 24
  Hangul, all adjudicated: re-wrap fragments of unchanged Korean keys/stems
  (`두번째 시그널`, `영화`, `이겼어요`, `시작했어요`, `확정했어요` … — every
  word is present in the core P8) plus Korean proper nouns cited inside
  English answer notes (`김태군` in "63. c — 김태군 = signed with KIA…",
  `승강 2차전` in "64. a — 승강 2차전 = December 12…"), where the core's
  Chinese notes used `金泰君` / `升降级附加赛次回合` (both in the removed
  list). No new Korean content. Added Latin strings 474, all from the
  translation map or re-wraps.
- **Limitation:** `freeze.py baseline` was NOT re-run in this round. The
  render lock queue is ~10 drivers deep (holder `fanout-zh-cn-pt-dec08`
  since 22:16 UTC; the ko-pt driver alone had already waited 933×5 s).
  The diff above was run against the shipped core SVGs (core-ko is round-3
  FINAL). As an independent cross-check, per-page character multisets of
  the current SVGs vs the slimmed print PDF text are **diff 0 on all 8
  pages**, so the SVG-based gates are valid for the shipped PDFs.

### Slimming verification (print 53.6 MB → 575 KB, web 2.2 MB → 1.33 MB) — PASS
- Text layer intact: `pdftotext` print vs web **byte-identical** (52,901 B
  plain; 108,263 B layout). Every character in text.md is present in the
  PDF text (only markdown syntax `# * _ \`` absent). 0 U+FFFD in PDF and
  text.md. No TO-FILL/TODO/FIXME/VOL.7/W50 leakage in either.
- Images: JPEG (DCTDecode) passthrough, 6 images in each PDF. Effective
  resolution at A4 print size ≥150 PPI on every image (P1 150 PPI, P7
  ~199 PPI; web PDF slightly higher). Sizes: print 575,602 B, web
  1,328,401 B.
- All 8 pages rendered from the **slimmed** print PDF (100 dpi) and viewed:
  no overflow, overlap, truncation, orphan, wrong image, tofu, or footer
  intrusion. P8 answers block ends with last body baseline ≈2534 px
  (SVG coords), ~62 px clear of the footer rule at 2596 px; P8 min font
  9.975 pt (floor 9.75 pt), whole-doc min 9.975 pt (PyMuPDF; P1–P4 11.625,
  P5–P6 12.75, P7 11.625 — matching the KIT).

### Abstract — PASS
- `ABSTRACT.txt` present: single line, English (reader native), 340 B,
  sha256 `9251d8ae5d522c214cd437e17c6f02a55161b2845414de83664ce826bcc16356`
  (matches KIT). Real topics (LG cyberattack, battery plants, flu surge,
  tax preview, Seoul winter festival, two films, FC Seoul title, SBS Gayo
  Daejeon), 150 exercises, A2–B2. No VOL number, no ASCII double quotes.
  (The body abstract section is added by `insert.py` from ABSTRACT.txt, so
  its absence from text.md is by design, as in the core and siblings.)

### Full text read (1,129 lines) — PASS except D1
- All dates/weekdays verified against the calendar: Dec 6 Sun, Dec 7 Mon,
  Dec 11 Fri, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun, Dec 22 Tue, Dec 24 Thu, Dec 25 Fri, Dec 2 Wed, Dec 3 Thu,
  Dec 4 Fri, Dec 8 Tue, Dec 9 Wed, Dec 12 Sat, Dec 31 Thu, Nov 25 Wed,
  Nov 28 Sat, Nov 29 Sun, Nov 22 Sun, Dec 1 Tue, Nov 23 Mon.
- Numbers cross-checked against the articles: 15/7/8 sites, 48.2/12.9/3.7×/
  110.4/1,356/708/65%/75%, 74 pts / 22W 8D 8L / 27,477 / 13G 13A / 17G,
  825조 / 1,216억 달러 / 2.7% / PBR 0.8 / 23 vs 30 yrs, 52 days (Dec 11–31
  + Jan 1–31), ~150 min, 300 participants, 1,000원, 44 teams, 30주년,
  week 48 = Nov 23–29 (ISO). No inconsistency found.
- Gloss occurrence on the **edition** SVGs (my own run; the edition's
  check_core.py still points at core-ko, so its gloss section tests the
  core): **0 fails**; every `Note —` headword attested in same-page prose.
- P7 quotes **8/8 verbatim** (check_core run); orphan scan 0; dates all
  correct (check_core run).
- D2 boundaries verified in the PDF text: `DDP, 보신각`, `'Afterglow',
  김지웅의`, `DAY6 스페셜`, `DAY6 콘서트는` — all with proper spacing,
  0 abutments.
- Model text (section H): 151 characters excluding spaces, inside the
  150–200 task range; the printed "151-character example" and "151
  characters" note are correct.
- TO-FILL placeholder intact (`승강 플레이오프 결과는 인쇄 시점에 채워요`,
  P4 box + P4 feature); no playoff result stated anywhere.
- Core-ko typo watch: `content56.py:144` in this edition reads
  `유예 deferral` — the core's `猝期` typo does **not** reproduce here.
  No `猝期` anywhere in the edition (py/md/text.md/PDF).

## Verified SHAs (files as they stand now)

- `2026-w51-ko-en.text.md` — `15ebf4bc99693c008c154dc604c5d3f6df9868aec011d9c0af0cbac94e55d3f0` (**STALE** — see D1; will change on re-export)
- `Lucerna-VOL8.pdf` (print, slimmed) — `6cd75ac02e7ef80e0694c4027e836bec429221f2a3189652d4da78db99fb0190`
- `Lucerna-VOL8-web.pdf` (web, slimmed) — `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837`
- `WEEKLY-KIT.md` — `19834ed2c7e5a90e493eaf1fd0ed5a4ea94075ffbfa4f5d864bc1176d016cf83`

## Verdict line

**NOT FINAL — 1 defect: D1 (text.md:919 stale "after" → "before"; re-export text.md, then a fresh full proofread round).**
