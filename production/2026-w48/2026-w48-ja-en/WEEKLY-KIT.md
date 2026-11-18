# WEEKLY-KIT — 2026-W48 ja-en (English explanations)

## 1. Identity

- Slug: `2026-w48-ja-en` — Japanese target text, English explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in English. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-en.json`
  (222 keys: 85 reused from W47 map-en, 137 fresh) + `gates_ja.py` (11 gates).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Available memory at
  render start: 849 MB (first final render; the 提名 re-render's
  pre-start value was not recorded).
- Reproduction: copy `core-ja` whole, run `apply48.py en`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged English disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. P8-keys FLOW OVERFLOW (y=2569 > 2540): 8 English notes shortened
   (W47 apply-p8short precedent, notes only except E key 139 whose shorter
   form is an equally correct translation); P8-keys now ends y=2426.
2. P2 words-strip box 2 overflow: gloss `a three-day break: Saturday,
   Sunday and a holiday` wrapped to 2 lines and escaped the fixed 150px
   box; shortened to `Saturday, Sunday and a holiday` (1 line, re-verified
   on the card).
3. Two leftover Chinese strings (found in full self-read of text.md):
   P7 error-clinic note 2 `「ました」后面不要再加「です」。` and the P8
   answers header `答え　参考答案 — 按版面分页排列，找到题号即可`.
   Root cause: the hand-built ZH marker set lacked 后/页/题/号, so
   classify48 called them FROZEN. Fixed by deriving a complete marker set
   with OpenCC s2t (141 chars, `markers48.txt`), rescanning all 628
   literals (exactly these 2 misses), and adding a `leftover_zh` gate
   (140-char gate set `markers48-gate.txt`, minus 内 which is Japanese
   shinjitai in 内容). Both fixed and re-verified visually.
   The re-classification also confirmed the 7 keys whose only old marker
   was 周/是 are genuinely Chinese and already translated (kept via the
   v1 219-key base).
4. One leftover Chinese gloss found later, during the pt self-read
   (2026-11-16): P7 B1 word list `b.bridge("ノミネート 提名")` shipped
   untranslated in this edition too. Root cause: 提/名 are script-neutral
   (identical in simplified/traditional), so neither the OpenCC marker set
   nor the `leftover_zh` gate catches them; differential check of all 628
   literals proved it the ONLY such miss. Fixed to
   `ノミネート nomination` (W47 reuse value, verified correct); the key
   was added to `build_map.py` MISSES (map 221 → 222 keys). Re-rendered,
   re-gated, re-verified visually (P7 B1 crop); `grep -c 提名` on the
   final text.md = 0.

## 5. Gates (final run, en-gates-final3.log) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 12
  (7× U+3000 footer-separator artifact + ノミネート quoted in a note),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 3899/3899 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 271).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md.
- Visual: all 8 cards viewed from the print PDF; only findings were
  items 1–3 above, all fixed and re-verified (P2 strip, P7 clinic, P8 header).
- Self-read: full `2026-w48-ja-en.text.md` read; zero remaining findings.
- Residual Chinese sweep: 0 simplified-only markers in text.md and in all
  content files (OpenCC-derived gate set); plus 0 occurrences of 提名.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-EN.pdf`: 21,912,294 bytes,
  SHA-256 `55f1706cb4c8ae0500517b439246ca65ef31164c2ac2bc70398afc6fc7bb1aae`.
- Web PDF `Lucerna-VOL5-JA-EN-web.pdf`: 3,195,270 bytes,
  SHA-256 `92d962f38734ead3a9a00738346f55cb33af7383b93bb70fc7f7f4c0cc46b20b`.
- Text `2026-w48-ja-en.text.md`: 49,421 bytes,
  SHA-256 `8abe767fd49e45bdbfd81c4976121acfc9e301ff9696a9e1b098b17011676ad7`.
- ABSTRACT.txt (English, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fixes 1–4 above.
- Independent proofread: pending coordinator assignment.
