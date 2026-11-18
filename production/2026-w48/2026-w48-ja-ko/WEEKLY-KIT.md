# WEEKLY-KIT — 2026-W48 ja-ko (Korean explanations)

## 1. Identity

- Slug: `2026-w48-ja-ko` — Japanese target text, Korean explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Korean. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).
- Korean style: polite 해요체 (W47 map-ko precedent); values use `.` and `:`,
  never 。/： (W47 map-ko contains zero 。/：). Gloss prefix `해설 — `.
  Footer `Lucerna　일본어 주간지 VOL.5　텍스트는 일본어　해설은 한국어`;
  page line `제 {n} 면 / 총 {total} 면`. svglib `_D5_READER = "cjk"`
  (W47 ja-ko precedent). Korean name for Labour Thanksgiving Day
  (W47 precedent): `근로감사의 날`.

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-ko.json`
  (222 keys: 89 reused from W47 map-ko, 133 fresh) + `gates_ja.py` (11 gates).
- All 82 v1-overlap + 6 ADD reuse values verified clean side-by-side vs. en
  (`/tmp/ko-reuse.txt`); `第5面` was absent from W47 map-ko, translated
  fresh as `5면`. P8 answers header + `ノミネート 후보 지명` came via
  W47 reuse (both verified correct). `判断对错` → `참/거짓` (W47 reuse).
  Disclosure written fresh WITHOUT W47's added invitation sentence
  (`일본어로 편지를 보내 주세요!` not carried to W48).
- OVERRIDE_KO (1): E key 139 pre-shortened to `유행어 후보: 11월 5일.`
  (reuse is a full sentence). E key 140 stays a full sentence at 2 lines,
  no collision. Fixed-box strings measured with `svglib.wrap` before
  applying: P1 word-box gloss and all four P2 strip glosses 1 line;
  no true P8 note wraps to 2 lines (the 5 two-line values found are all
  auto-height gloss/`あなたは？` boxes).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150,
  P8-keys ends y=2366 (first build).
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Two renders (second
  after the P7 clinic fix). Available memory at render start:
  626 MB / 405 MB.
- Reproduction: copy `core-ja` whole, run `apply48.py ko`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- Gate fix during this build: `gates_ja.py` freeze_diff_cjk counted Hangul
  syllables (U+AC00–U+D7AF) as unexplained added CJK, so the first ko
  gates run failed 10/11. Fixed the gate to treat Hangul as the expected
  reader-language addition for ko (same rule class as the zh-tw
  simplified-only branch); the gate still requires every added non-Hangul
  CJK char to be U+3000 or already present in the core's Japanese text.
  The fix also applies to the zh-tw edition's gate run (Hangul exclusion
  is ko-only; zh-tw keeps its own branch).

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Korean disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. P7 error-clinic note 2 wrapped its final period onto its own line:
   `「ました」 뒤에는 「です」를 붙이지 마세요.` measured 2 lines at
   sans 19.5 / 378.5px (line 2 = `.` alone). Shortened by dropping `는`
   → `「ました」 뒤에 「です」를 붙이지 마세요.` (1 line, verified with
   `svglib.wrap` before applying, re-verified on the P7 clinic crop
   `/tmp/ko-p7-clinic.png`). No other findings — first build was otherwise
   clean: no overflow, no P8 shortening round needed, P2 strip clean
   from the start.

## 5. Gates (final run, ko-gates-final2.log) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 3500
  (7× U+3000 footer-separator artifact + Hangul reader-language text),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 2448/2448 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 815, CJK per-word runs).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md.
- Visual: all 8 cards viewed from the print PDF; only finding was item 1
  above, fixed and re-verified (P7 clinic crop). P1 word box 1 line;
  P2 strip all four glosses 1 line inside their boxes
  (`일하는 사람들에게 고마움 전하기`; `토요일, 일요일, 공휴일`;
  `미국의 11월 명절`; `추수감사절 다음 날 세일`); P7 B1 word list
  `ノミネート 후보 지명`; P8 header in Korean; E keys 137–140 Korean;
  150 ✓ model text.
- Self-read: full `2026-w48-ja-ko.text.md` (5836 lines, CJK per-word
  <text> runs) read; zero remaining findings. All 150 answers present,
  keys 113–150 re-verified via p8 compare CLEAN.
- Residual Chinese sweep: 0 simplified-only markers in text.md and in all
  content files (OpenCC-derived gate set); plus 0 occurrences of 提名.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-KO.pdf`: 24,243,581 bytes,
  SHA-256 `02525731f075b009deefeb3b02404f678c9299a82a2246ee829561f64bacfa2d`.
- Web PDF `Lucerna-VOL5-JA-KO-web.pdf`: 3,357,462 bytes,
  SHA-256 `8ae4e348c2213f1bc732a6b66a1a9d0b95bda733b336823b46c8e0ccbd638f9c`.
- Text `2026-w48-ja-ko.text.md`: 53,303 bytes,
  SHA-256 `b2e44f12ec290c6e61ad4eed37e85a475a9107061671abf48e1494229b34f575`.
- ABSTRACT.txt (Korean, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fix 1 above.
- Independent proofread: pending coordinator assignment.
