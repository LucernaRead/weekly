# WEEKLY-KIT — 2026-W48 ja-pt (Portuguese explanations)

## 1. Identity

- Slug: `2026-w48-ja-pt` — Japanese target text, Portuguese explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Portuguese. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-pt.json`
  (222 keys: 89 reused from W47 map-pt, 133 fresh) + `gates_ja.py` (11 gates).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Three renders (second
  after the P2-strip fix, third after the 提名 fix). Renders started with
  763 MB / 1008 MB / 702 MB available.
- Reproduction: copy `core-ja` whole, run `apply48.py pt`, run `run.py`,
  render under the lock, export `export_textmd48.py`.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Portuguese disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. P2 words-strip box 4 overflow: gloss `as promoções a seguir ao Dia de
   Ação de Graças` wrapped to 2 lines and `Graças` escaped the fixed 150px
   box (same defect class as en/fr/es); shortened to
   `promoções pós-Ação de Graças` (1 line at 380–440px, verified with
   `svglib.wrap`, re-verified on a 2× crop of the card).
2. One leftover Chinese gloss (found in full self-read of text.md):
   P7 B1 word list `b.bridge("ノミネート 提名")` shipped untranslated.
   Root cause: 提/名 are script-neutral (identical in simplified and
   traditional Chinese), so neither the OpenCC-derived marker set nor the
   `leftover_zh` gate can catch them. Differential check of all 628
   literals (map keys + structural keys subtracted) proved this was the
   ONLY such miss in the whole edition — and the same single line was
   untranslated in all six finished editions (en/de/fr/es/it/pt). Fixed
   to `ノミネート nomeação`; the key was added to `build_map.py` MISSES
   so every remaining language (nl/ru/ko/zh-tw) translates it from the
   start. Re-rendered, re-gated, re-verified visually (P7 B1 crop).
   Note: the map grew 221 → 222 keys with this fix.
3. Build typo (caught by build_map, before any render): fresh key written
   as `必要的 必要的` instead of `必要な 必要的` (Japanese な in 必要な);
   fixed in `fresh_pt.py`.

## 5. Gates (final run, pt-gates-final3.log) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 12
  (7× U+3000 footer-separator artifact + ノミネート quoted in a note),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 4060/4060 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 272).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md; `grep -c 提名`
  on final text.md = 0.
- Visual: all 8 cards viewed from the print PDF; only findings were
  items 1–2 above, all fixed and re-verified (P2 strip 2× crop, P7 B1 crop).
- Self-read: full `2026-w48-ja-pt.text.md` (3598 lines) read; zero remaining
  findings.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-PT.pdf`: 21,921,689 bytes,
  SHA-256 `e03da241c10b643335b5da8f22eed152c23bca9855d984aef391151e2969dc3c`.
- Web PDF `Lucerna-VOL5-JA-PT-web.pdf`: 3,204,658 bytes,
  SHA-256 `7844cb9e46cf8b0428be799d9e6ddf18da1013ea3343c2bafdcedfef263a71ab`.
- Text `2026-w48-ja-pt.text.md`: 50,461 bytes,
  SHA-256 `af70523dc86dec947e4aadf626b0b3a4445e5ad852a8c85bad4424a9a76ba5cc`.
- ABSTRACT.txt (Portuguese, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fixes 1–3 above.
- Independent proofread: pending coordinator assignment.
