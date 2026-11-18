# WEEKLY-KIT — 2026-W48 ja-nl (Dutch explanations)

## 1. Identity

- Slug: `2026-w48-ja-nl` — Japanese target text, Dutch explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Dutch. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-nl.json`
  (222 keys: 90 reused from W47 map-nl, 132 fresh) + `gates_ja.py` (11 gates).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Available memory at
  render start: 462 MB.
- Reproduction: copy `core-ja` whole, run `apply48.py nl`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Dutch disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

None — first build clean: run.py zero warnings (P8-keys ends y=2487),
11/11 gates on first render, all 8 cards clean, full self-read zero
findings. Pre-shortening worked: E key 139 pre-shortened via OVERRIDE_NL
(`Nominaties: 5 november.`); P1 word-box gloss and P2 strip gloss written
short from the start (`Dag van Dank voor het Werk = 23 november.`,
`de uitverkoop na Thanksgiving`, both 1 line). The 提名 key
(`ノミネート nominatie`) came via W47 reuse — the shared defect found
during pt is already fixed in the mechanism (`build_map.py` MISSES), so
nl never shipped it untranslated.

## 5. Gates (final run, nl-gates-final.log) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 13
  (8× U+3000 footer-separator artifact + ノミネート quoted in a note),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 3796/3796 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 272).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md; `grep -c 提名`
  on final text.md = 0.
- Visual: all 8 cards viewed from the print PDF; P2 strip all four
  glosses 1 line inside their boxes; P7 clinic + P8 header + E keys
  137–140 in Dutch; 150 ✓ model text. Zero findings.
- Self-read: full `2026-w48-ja-nl.text.md` (3591 lines) read; zero remaining
  findings. All 150 answers present, keys 113–150 re-verified via p8
  compare CLEAN.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-NL.pdf`: 21,911,371 bytes,
  SHA-256 `1ee5aeef9f83afffc37ca435840cdbb754e51c7b3111cb52fe26e51d8305d01a`.
- Web PDF `Lucerna-VOL5-JA-NL-web.pdf`: 3,194,179 bytes,
  SHA-256 `a628bb0a8ef7fa7bdeb287755389adf6fd71549eb56433843eabaa8332b01d3d`.
- Text `2026-w48-ja-nl.text.md`: 49,148 bytes,
  SHA-256 `71290f0bedc0dad2ed53108e22ea95630c4af176fe1f31bb427c329a7f82adb7`.
- ABSTRACT.txt (Dutch, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings, no fixes needed.
- Independent proofread: pending coordinator assignment.
