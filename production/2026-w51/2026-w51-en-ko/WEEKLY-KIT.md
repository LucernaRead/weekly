# WEEKLY-KIT — 2026-w51-en-ko

Edition: English target × Korean reader, VOL.8, week 14–20 December 2026.
Slug `2026-w51-en-ko`.

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-en/`
  (FINAL, independent round 3, 0 issues). Core print PDF 16,610,773 B, sha256
  `70037e1d4d51f89da240c097c807522fb81c5b7eef8dfaaf0856db6181773783`;
  core web PDF 1,837,288 B, sha256
  `9884573bce1250382ffc38ef54c402bde00baeb7f467689131d74ab34e9f7b9c`.
  150 exercises A2 58 / B1 68 / B2 24; model text 99 words.
  Lead: "THREE FINALS, TWELVE DAYS". 6 TO-FILL.
- Reference: W50 en-ko fan-out (Korean furniture conventions: footer forms,
  gloss prefix `해설 — `, P8 separator `— 제 N 면 —`, type names) and the W51
  en-zh-cn fan-out (map/applier design, gate scripts).
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-en-ko-dec07/` (map.json, manual.json,
  tm-w50.json, apply_map.py, build*.log, render4.log, registry.json,
  export_text_fanout.py, three_way_check.py, three_way_b3.py,
  check_text_edits.py, check_target_identity.py, fix_target_content.py,
  p8-extract4.json, p8-compare4.json, occlusion4.txt, freeze1, print.txt,
  web.txt, junctions2.json, measure_junctions2.py, apply_d2.py, apply_d2b.py).

## Build

- Copied the core's build sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, dump_reg.py, assets/) then applied a
  164-entry whole-literal translation map (scratch `map.json`, applied by
  `apply_map.py` with per-entry count verification; aborts without writing
  on any count mismatch; U+FFFD check; compile check). Map sources: a
  translation memory line-aligned from W50 core-en vs W50 en-ko
  (`tm-w50.json`, 189 entries, 0 conflicts; 46 direct hits) plus fresh
  manual Korean translations (`manual.json`) and 2 extra entries.
  Changed-line footprint vs core-en is identical to the zh-cn fan-out's
  per file (content12 53, content34 60, content56 60, content7 34,
  content8 46, bslib4 3, render.py 1, dump_reg.py 1) — only
  explanation-layer lines changed, except the two article paragraphs
  fixed in round 1 (see Fixes).
- Korean furniture (W50 precedent): footer left
  `The Lucerna　영어 주간지 VOL.8　본문은 영어　해설은 한국어`; footer right
  `제 {n} 면 / 총 {total} 면`; gloss prefix `해설 — `; P8 separator
  `— 제 {n} 면 —`; masthead line
  `WEEKLY IN ENGLISH　매주 한 번　영어권에서 지금 화제가 되는 일 읽기`;
  learners' line `영어 본문　한국어 해설 — 한국 독자를 위한 판`; kicker
  `영어 주간지　VOL.8　CITY　SPOTY　THE JUNGLE` (spacing 19.2).
  Type names: 문장 완성 / 객관식 / 다시 쓰기 / 단어 연결하기 / 차트 읽기 /
  금문장 빈칸 채우기 / 조건문 / 수동태 / 틀린 곳 고치기 / 빈칸 채우기 /
  바꿔 말하기 / 대화 / 글쓰기. Word-of-week gloss prepends the Korean
  headword (e.g. `판결. A verdict ends …`). Note prefix is `참고: `.
- run.py (build 5, cascade of core-en build 7): rc=0, zero warnings, TOTAL 150 exercises, MODEL 99 words.
  Flow ends: P1-headline 1756/1828; P1-countries 2264/2300; P1-quiz 2487/2560;
  P2-feature 358/1540; P2-ex 2231/2560; P3-main 1665/2560; P3-col3 1594/2560;
  P4-main 1345/2560; P4-col3 1535/2560; P5-main 1375/2560; P5-col3 1656/2560;
  P6-main 2287/2560; P6-col3 1229/2560; P7-main 1758/2560; P7-col3 1944/2560;
  P8-battery 1269/1555; P8-keys 2552/2560 (inside the 2560 guide).
- 150 exercises; by page 10/17/18/18/18/18/12/39; A2 58 / B1 68 / B2 24.
  Types (translated names): 문장 완성 33, 객관식 45, 다시 쓰기 16,
  단어 연결하기 20, 차트 읽기 6, 금문장 빈칸 채우기 6, 조건문 1, 수동태 1,
  틀린 곳 고치기 4, 빈칸 채우기 8, 바꿔 말하기 4, 대화 5, 글쓰기 1.
- Print PDF: `The-Lucerna-VOL8-en-ko.pdf` — 17,629,810 B, sha256
  `7932edee6af9364c2ff544918b890334fcd6665ab34c1e31d88fc20432dd2d49`.
- Web PDF: `The-Lucerna-VOL8-en-ko.web.pdf` — 1,996,798 B, sha256
  `b672460accf6b7e03167dba3db244f3f0f5033b08af031d578aab4e678bb5cf0`
  (via `tools/webpdf.py svg/ …`).
- Text export: `2026-w51-en-ko.text.md`, 52,597 B, sha256
  `d4beb164eb34dfc8b5411533e3d1a34d7b13e228ae437152ebf0de4d80307c7d`
  (exported from the build sources, not from the PDF).
- ABSTRACT.txt: Korean, 388 B, sha256
  `ee640a67159b3c525597649c996382db6534ce94fa3902f23f99e3cdad1a1fcd`
  (practice framing, no masthead name; topics: Man City 114 charges,
  Ashes 3rd Test, two blockbusters, Strictly final, Australia under-16
  ban 1st anniversary, Woolworths breach; 150 exercises, A2–B2, Korean notes).

## Gates (final render, build 5 / render 5, 2026-12-07 19:53 UTC)

- run.py: zero warnings.
- Freeze baseline: 8/8 SVGs byte-identical (build-5 self-reproduction).
- p8 extract: noted set 82/150. p8 compare vs core: EXTRA_ONLY,
  missing=[], extra 8 ([3, 4, 13, 14, 19, 21, 38, 41] — legitimate Korean
  translations of core notes, keys identical), keydiff=[150] (translated
  writing-task label, legitimate).
- Geometric occlusion audit: 0 flags (selftest OK, all 6 planted classes fired).
- Registry: 150; by page/level/type as above.
- Three-way key check: (a) registry vs core 149/150 (only Q150 translated
  label); (b) registry vs keys printed in the print PDF: 79 multi-char keys
  checked — 78 present contiguously, Q45 present in two halves across the
  `—제1면—` separator in pdftotext order, Q150 present space-stripped
  (pdftotext CJK word-split artefact `모 범`); 71 single-letter keys covered
  by the p8 SVG compare (missing=[]); (c) key-in-article 150 checked,
  0 missing.
- pdftotext print vs web: byte-identical, 47,715 bytes (raw),
  101,905 bytes (-layout).
- Target-content identity (text level, `.text.md` vs core build 7):
  only the two legitimate header lines differ (title form; reader
  language `Korean (ko)`). All articles, exercise stems, keys and
  model text byte-identical to core. Ex. 71 key `accounts` unchanged.
- D2 junctions (Korean/Latin, measured on the final render cards):
  34 measured, 0 at ≤1 px (min 7 px; re-measured on build-5 cards).
  P8 last key-block baseline measured on the rendered card (not the
  flow cursor): y=2558.78, inside the 2560 line (descender ink at
  2561; footer at 2609–2625).
- Proofread round 1: full visual read of all 8 cards — see
  `proofread-round1.md`. **Verdict: FINAL — 0 issues.**

## Fixes

- **D2 + D2b (render path, edition's `svglib.py` copy only).** The shared
  template carries the D2 defect (Latin/CJK space eaten at render); core-en's
  svglib.py has only the D1 fix. D2 fix ported verbatim from core-ko's
  svglib.py (trailing-space runs advance by unkerned per-char width sum).
  Deeper diagnosis: CairoSVG/Pango rounds each glyph advance to whole
  pixels while PIL measures fractional advances, so the error accumulates
  over long runs (45-glyph P8 run: fractional 317.91 vs drawn ≈324). D2b:
  in the D2 branch, `w = sum(round(_f.getlength(ch)) for ch in t)`
  (per-glyph rounded sum over the full run incl. trailing space), scoped
  to trailing-space runs only. Source strings never edited. Evidence:
  build-3 re-measurement 34/34 junctions 7–20 px, 0 ≤1 px; the previously
  0 px junction `(were/was + 과거분사` visually confirmed with a clear space
  at 8×. No-space abutments (e.g. `will이`) are legitimate and untouched.
- **Target-content restoration (round 1).** The build had inherited two
  article edits (also present in the en-zh-cn fan-out): P3 `open three days
  apart` and P4 `Josh Tongue comes in, and Mark Wood is out with a knee
  injury.` Both reverted to the FINAL core wording in `content34.py`
  (`fix_target_content.py`: `two days apart`; `comes in for Gus Atkinson.
  Mark Wood is out of the rest of the series with a knee injury.`), then
  rebuild (build 4) + re-render (render 4) + full re-gate. The text-level
  identity check (`check_text_edits.py`) now reports only the 2 legitimate
  header lines.
- **Three-way (b) parser.** The first parser split on ` · `, which also
  occurs inside MCQ stems, and missed footer/separator forms as pdftotext
  renders them (`—제N면—`, `제N면/총8면`, footer fragments split across
  entries). Final version (`three_way_b3.py`) checks each registry key as
  a substring of the answers region (space-stripped for Q150); Q45's key is
  split across a page separator in pdftotext order — verified present in
  both halves.
- **Cascade of core-en build 7 (build 5, 2026-12-07, see FIX-LOG.md).**
  Seven remainder items: E1 "three days"→"two days" ×4 (content34.py:17
  closing sentence, content7.py:52 golden sentence, content7.py:69 Q102
  stem, ABSTRACT.txt "사흘 간격"→"이틀 간격"); E2 "already" added
  (content34.py:106, "Mark Wood is already out…"); E3 daylight/red-ball
  (content34.py:117 WHY ADELAIDE? box); E4 "more than double"
  (content56.py:17). Lede was already core build-7 wording (verified,
  untouched); svglib.py D2/D2b patches kept (core svglib.py never
  overlaid). Registry 150, 0 entries differ vs build 4; Q102 key
  "films" unchanged. Only p3/p4/p5/p7 SVGs changed; all gates re-run
  green (freeze 8/8, occlusion 0, boxtitle 0 DEFECT, spill 0,
  print/web pdftotext byte-identical, D2 34/34 min 7 px, 8 cards
  viewed). Print 17,629,810 B sha256 `7932edee…`; web 1,996,798 B
  sha256 `b672460a…`; text.md 52,597 B sha256 `d4beb164…`.

## TO-FILL (6, verbatim from the core)

- T1 I'm a Celebrity winner (P1 jungle box); T2 SPOTY winner (P1);
  T3 Strictly winner (P3); T4 Ashes 3rd Test result (P4);
  T5 PL Matchweek 16 results (P4); T6 Bank of England decision (P6).
  P2 weather box: core's TO-FILL carried over verbatim; no temperatures
  invented. F-MAIL: editor's example letter + disclosure carried over;
  no reader letter invented.

## Contents

- P1 City guilty on 114 charges (lead) + searches + word of the week
  `verdict` + lightning quiz 7–10. P2 Schools break up (Life) 11–27.
  P3 Two films, one final (Culture) 28–45. P4 England must win in Adelaide
  (Sport) 46–63. P5 A year without social media (Youth) 64–81. P6 Fourteen
  million names (Deep Read) 82–99. P7 Words of the week (Language) 100–111.
  P8 Exercises & answers (Cloze 112–119, MCQ 120–128, Reading 129–132,
  Sentences 133–136, Paraphrase 137–140, Words 141–144, Dialogue 145–149,
  Writing 150 + model text 99 words).
