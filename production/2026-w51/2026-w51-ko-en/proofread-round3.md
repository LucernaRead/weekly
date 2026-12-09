# Proofread round 3 — 2026-w51-ko-en (independent)

**Verdict: FINAL — 0 issues.**

Independent round-3 proofread, done from scratch on 2026-12-08 (~22:24–22:45 UTC).
Per SOP §8 loop rule this is a fresh full round after the round-2 fix
(text.md re-export, D1). No prior round's conclusions were trusted: every
gate below was re-run by this round, and the full 1,129-line text export
was re-read in full.

## SHA verification (all 4 match the task exactly)

| File | SHA-256 | Status |
|---|---|---|
| `2026-w51-ko-en.text.md` | `9e5f09b5fcec2204185bbd657d5f41331a7f927db650804b8c51e06298ea4592` | ✓ matches |
| `Lucerna-VOL8.pdf` (print, slimmed) | `6cd75ac02e7ef80e0694c4027e836bec429221f2a3189652d4da78db99fb0190` | ✓ matches |
| `Lucerna-VOL8-web.pdf` (web, slimmed) | `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837` | ✓ matches |
| `WEEKLY-KIT.md` | `19834ed2c7e5a90e493eaf1fd0ed5a4ea94075ffbfa4f5d864bc1176d016cf83` | ✓ matches |

D1 fix confirmed in place: `text.md:919` reads
`Leave a space before 「中」.`; the same line reads identically in
`content7.py:65`, `svg/p7-mal.svg`, and both PDFs (pdftotext). The P7
render was visually confirmed (error clinic, top-right box).

## Gates run in this round (all independent)

### P8 note-set equality — PASS
- `tools/p8.py compare --core-dir core-ko --edition-dir 2026-w51-ko-en
  --target ko --total 150`: **CLEAN**, core 150 noted = edition 150
  noted, missing=[], extra=0, keydiff=[137, 138, 139] (the three
  sanctioned translation keys, FIX-LOG F1).
- `p8.py extract` on the edition P8 SVG: noted set 150 of 150, numbering
  1–150 continuous.
- Printed keys vs registry (my own comparison): 149/150 match; the one
  difference is Q150, which prints `✓` by design (writing task; model
  text is in section H, 151 characters, verified — see below).

### Token-aware key-in-article (body only, answers section excluded) — PASS
- Registry re-dumped by this round (150 entries; by page 10/18/18/18/18/
  18/12/38; by level A2 50 / B1 73 / B2 27; by type completion 48, MC 52,
  matching 16, cloze 13, building 8, transformation 4, true/false 4,
  translation 4, writing 1; numbering 1–150 continuous).
- Method: whole-key search in the full text.md body, whitespace- and
  comma-normalised (numeric keys NOT skipped: Q42 key `1000` vs article
  `1,000` is the same number, formatting only). Result: **150/150
  verified** — 136 verbatim, 11 token-attested (Q57/60/79/81/82/133–136
  word-order and past-tense keys, Q140, Q150), 3 adjudicated:
  - Q59 `서울이 우승을 확정했어요.` — past-tense transformation of the
    attested stem `확정` (gloss `확정 to confirm`, exercise stem
    `서울이 우승을 확정해요`); the transformation itself is the exercise.
  - Q137 `December 6 is a Sunday.` — Korean source `12월 6일은 일요일이에요`
    attested verbatim (sanctioned translation key, FIX-LOG F1).
  - Q138 `The flu ILI rate is 48.2.` — Korean source
    `독감 의사환자 분율은 48.2명이에요` attested verbatim (same).
- Q39/Q111/Q112 class: not applicable to this edition (ko target). No
  "answer only in the P8 note" case exists among the 150 keys.

### Geometric occlusion audit (real run, not --selftest) — PASS
- `tools/occlusion_audit.py <edition svg> --core <core svg>`: selftest OK
  (all 6 planted classes fired, clean controls silent); **0 flags**,
  core 0 flags, NEW vs core 0.
- `tools/boxtitle_check.py <edition>`: **0 DEFECT**, 0 OBSERVE, 0 marginal
  (109 titles, 1050 body lines).
- `tools/spill_sweep.py <edition>`: **0 SPILL**, 413 OBSERVE (same class
  as round 2; the observed lines are the P7 pattern-box English notes
  sitting above their box, not spill).

### Freeze diff (core vs edition SVGs) — PASS (adjudicated)
- Correct invocation (venv Pillow 13; this edition carries
  `_D5_READER = "cjk"`, so the D5 stack applies — the tool's guard
  aborts a system-python3 run and a venv run against wrong paths):
  `tools/freeze.py diff --core-svg core-ko/svg --edition-svg
  2026-w51-ko-en/svg`: P1–P7 added CJK chars **0**; P8 added CJK chars
  24 Hangul, all adjudicated re-wrap fragments of unchanged Korean
  keys/stems (`두번째`, `시그널`, `영화`, `이겼어요`, `시작했어요`,
  `확정했어요` — each attested in the core P8) plus Korean proper nouns
  cited inside English answer notes (`김태군`, `승강 2차전` — the core's
  Chinese notes used `金泰君` / `升降级附加赛次回合`). No new Korean
  content. Added Latin strings 474, all from the translation map or
  re-wraps (unexpected-474 is expected for core-vs-edition; --strict-latin
  never applies here).
- **Limitation:** `freeze.py baseline` was NOT re-run in this round
  (same as round 2: rebuild requires the render lock). Substitute
  cross-check, run by this round: per-page character multisets of the
  current SVGs vs the slimmed print PDF text are **diff 0 on all 8
  pages** (P7 shows 4 svg-only chars `a p m ;` which are the literal
  `&amp;` entity in "William Notman & Son" — my extractor did not
  unescape it; the PDF renders `&`. Not a difference).

### Slimming verification (print 53.6 MB → 575 KB, web 2.2 MB → 1.33 MB) — PASS
- Text layer intact: `pdftotext` print vs web **byte-identical** (52,901 B
  plain; 108,263 B layout). 0 U+FFFD in PDF and text.md. No
  TO-FILL/TODO/FIXME/VOL.7/W50 leakage in either.
- Images: JPEG (DCTDecode) passthrough, 6 images in each PDF (P1, P2, P3,
  P4, P7, P8 one each; P5/P6 have none). Print 575,602 B, web 1,328,401 B.
- All 8 pages rendered from the **slimmed** print PDF (100 dpi) and viewed:
  no overflow, overlap, truncation, orphan, wrong image, tofu, or footer
  intrusion. P8 answers block ends with last body baseline ≈1897.8 pt
  (PyMuPDF span origins), ~70 pt clear of the footer at 1968 pt; P8 min
  font 9.975 pt (floor 9.75 pt), whole-doc min 9.975 pt (P1–P4 11.625,
  P5–P6 12.75, P7 11.625 — matching the KIT).

### Abstract — PASS
- `ABSTRACT.txt` present: single line, English (reader native), 340 B,
  sha256 `9251d8ae5d522c214cd437e17c6f02a55161b2845414de83664ce826bcc16356`
  (matches KIT). Real topics (LG cyberattack, battery plants, flu surge,
  tax preview, Seoul winter festival, two films, FC Seoul title, SBS Gayo
  Daejeon), 150 exercises, A2–B2. No VOL number, no ASCII double quotes.
  (The body abstract section is added by `insert.py` from ABSTRACT.txt, so
  its absence from text.md is by design, as in the core and siblings.)

### Full text read (1,129 lines) — PASS
- All dates/weekdays verified against the calendar with `date -d`
  (Asia/Seoul): Dec 6 Sun, Dec 7 Mon, Dec 11 Fri, Dec 14 Mon, Dec 15 Tue,
  Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue,
  Dec 24 Thu, Dec 25 Fri, Dec 2 Wed, Dec 3 Thu, Dec 4 Fri, Dec 8 Tue,
  Dec 9 Wed, Dec 12 Sat, Dec 31 Thu, Nov 25 Wed, Nov 28 Sat, Nov 29 Sun,
  Nov 22 Sun, Dec 1 Tue, Nov 23 Mon, Oct 28 Wed, Apr 30 2027 Fri,
  Jan 31 2027 Sun. Week 48 = Nov 23–29 (ISO) confirmed.
- Numbers cross-checked against the articles: 15/7/8 sites, 48.2/12.9/3.7×/
  110.4/1,356/708/65%/75%, 74 pts / 22W 8D 8L / 27,477 / 13G 13A / 17G,
  825조 / 1,216억 달러 / 2.7% / PBR 0.8 / 23 vs 30 yrs, 52 days (Dec 11–31
  + Jan 1–31), ~150 min, 300 participants, 1,000원, 44 teams, 30주년.
  No inconsistency found.
- Gloss occurrence on the edition text (my own run): **0 fails**; every
  `Note —` headword attested in same-page prose (dictionary-form
  headwords `퍼지다`, `배출하다` attested as conjugated `퍼지고`,
  `배출했어요`; the two other script flags were `자료:` credit lines,
  not glosses).
- P7 quotes **8/8 verbatim** against the P1–P6 body, with correct page
  refs (1면, 2면, 2면, 3면, 3면, 4면, 5면, 6면).
- D2 boundaries verified in the PDF text: `DDP, 보신각`,
  `'Afterglow', 김지웅의`, `DAY6 스페셜`, `DAY6 콘서트는` — all with
  proper spacing, 0 abutments.
- Model text (section H): 151 characters excluding spaces, inside the
  150–200 task range; the printed "151-character example" and "151
  characters" note are correct.
- TO-FILL placeholder intact (`승강 플레이오프 결과는 인쇄 시점에 채워요`,
  P4 box + P4 feature); no playoff result stated anywhere.
- Core-ko typo watch: `content56.py:144` in this edition reads
  `유예 deferral` — the core's `猝期` typo does **not** reproduce here.
  No `猝期` anywhere in the edition (py/md/text.md/PDF).
- Exercise numbering continuous across pages: P1 7–10, P2 11–28,
  P3 29–46, P4 47–64, P5 65–82, P6 83–100, P7 101–112, P8 113–150
  (verified in the renders).

## Observations (not defects — no action in this edition)

- **O1 — 'AAA를 봐요' (P8 section C, Q2 option A).** `content8.py:54`,
  `text.md:1061`. A nonsense distractor, byte-identical to core-ko FINAL
  (same line in `core-ko/content8.py:54` and core text.md:1061). Inherited
  core content; a fan-out cannot change it. Flagged for the coordinator,
  as rounds 1 and 2 did.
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
  key is attested in the article body (see key-in-article above).

## Process note (transparency, not a defect)

While re-dumping the registry, this round ran the edition's own
`dump_reg.py` (venv python), which re-executes the content files and
re-saved the 8 SVGs (mtimes 22:25–22:27 UTC). No source, PDF, text.md or
KIT file was touched (all 4 SHAs above re-verified after the run, still
matching). The re-saved SVGs were verified content-identical to the
shipped PDFs by the per-page character-multiset diff (0 on all 8 pages,
see freeze section), and the freeze diff run after the re-save reproduces
round 2's numbers exactly (24 CJK / 474 Latin). The gates in this report
that ran before the re-save (p8 compare, occlusion, boxtitle, spill)
used the original SVGs; the gates that ran after (freeze diff, SVG-vs-PDF
multiset check) used the re-saved SVGs and agree. No content changed.

## Verified SHAs (files as they stand now)

- `2026-w51-ko-en.text.md` — `9e5f09b5fcec2204185bbd657d5f41331a7f927db650804b8c51e06298ea4592`
- `Lucerna-VOL8.pdf` (print, slimmed) — `6cd75ac02e7ef80e0694c4027e836bec429221f2a3189652d4da78db99fb0190`
- `Lucerna-VOL8-web.pdf` (web, slimmed) — `686d5e190b0032c58ca4cf9c759a0c1722d67bde86b465e1c38122e97e1f7837`
- `WEEKLY-KIT.md` — `19834ed2c7e5a90e493eaf1fd0ed5a4ea94075ffbfa4f5d864bc1176d016cf83`

## Verdict line

**Verdict: FINAL — 0 issues.**
