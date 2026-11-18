# WEEKLY-KIT — 2026-W48 ja-de (German explanations)

## 1. Identity

- Slug: `2026-w48-ja-de` — Japanese target text, German explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in German. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-de.json`
  (222 keys: 89 reused from W47 map-de, 133 fresh) + `gates_ja.py` (11 gates).
  Map built with the generic `build_map.py` (supersedes `build_map_en.py`);
  `fresh_de.py` holds the 132 fresh translations + META_DE + INSTR_DE +
  OVERRIDE_DE (3 P8-short overrides).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock (lock waited ~65 min across core-ru and ko-en holders,
  acquired 19:22:23 UTC, released 19:23:40 UTC); lock released immediately
  after. Render started with only 734 MB available (below the 1.2 GB rule)
  but completed rc=0 with no OOM; PDFs verified by the full 11-gate run
  afterwards.
- Reproduction: copy `core-ja` whole, run `apply48.py de`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged German disclosure, VOL.6 promise). P8 test +
  answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

1. P8-keys FLOW OVERFLOW (first build y=2569 > 2540, 11 warnings): 37 German
   notes wrapped to 2 lines. 22 notes shortened (W47 apply-p8short
   precedent; verified 1 line each with `svglib.wrap` before applying):
   3 OVERRIDE_DE entries (reused W47 values) + 19 FRESH_DE edits. Notes
   only, except E key 139 `Schlagwort-Nominierungen: 5. November.` whose
   shorter form is an equally correct translation. E key 140 kept as a full
   sentence (still 2 lines, no collision). #150 was already 1 line (the
   P8 writing line prints `✓ {note}`, not the key). P8-keys now ends
   y=2411, zero warnings.
2. Classifier-miss keys (shared with en, found 2026-11-16): the P7 clinic
   note `「ました」后面不要再加「です」。` → `Nach 「ました」 kommt kein
   「です」 mehr.` and the P8 answers header → `答え　Antworten — nach
   Seiten geordnet; einfach die Nummer suchen`. Both present in map-de
   from the start (clinic note fresh, P8 header reused from W47 map-de);
   re-verified visually on the P7 and P8 cards.
3. One key typo caught by `build_map.py`: fresh key written as
   `必要な 必要的` (both 的) instead of `必要な 必要的` (Japanese な);
   fixed in `fresh_de.py` before applying. `build_map.py` now carries a
   MISSES list so the two classifier-miss keys are required in every
   language's map.
4. One leftover Chinese gloss found later, during the pt self-read
   (2026-11-16): P7 B1 word list `b.bridge("ノミネート 提名")` shipped
   untranslated in this edition too. Root cause: 提/名 are script-neutral
   (identical in simplified/traditional), so neither the OpenCC marker set
   nor the `leftover_zh` gate catches them; differential check of all 628
   literals proved it the ONLY such miss. Fixed to
   `ノミネート Nominierung` (W47 reuse value, verified correct); the key
   was added to `build_map.py` MISSES (map 221 → 222 keys). Re-rendered,
   re-gated, re-verified visually (P7 B1 crop); `grep -c 提名` on the
   final text.md = 0.

## 5. Gates (final run, de-gates-final2.log) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 15
  (8× U+3000 footer-separator artifact + 労/謝 from 勤労感謝 quoted in a
  note + ノミネート quoted in a note), unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 3770/3770 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 268).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md.
- Visual: all 8 cards viewed from the print PDF; P2 words-strip all four
  glosses on 1 line inside their boxes; P7 clinic + P8 header re-verified.
  Zero findings.
- Self-read: full `2026-w48-ja-de.text.md` (3592 lines) read; zero
  remaining findings. All 150 answers present, keys 113–150 re-verified
  against the registry via p8 compare CLEAN.
- Residual Chinese sweep: 0 simplified-only markers in text.md and in all
  content files (OpenCC-derived gate set).

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-DE.pdf`: 21,919,575 bytes,
  SHA-256 `3e1b0c7675c44b9414d5ff9df70a91c838b9d94cf62f6595596f366f19a0ed3c`.
- Web PDF `Lucerna-VOL5-JA-DE-web.pdf`: 3,202,326 bytes,
  SHA-256 `e20babe2ab3fb97592d0d6e5a3200fefd4e99ba474b676683cafe2e8de24bac7`.
- Text `2026-w48-ja-de.text.md`: 49,967 bytes,
  SHA-256 `71b42914faef2ec2ae808e4e70cba0101bb6da80d757039cfe393756afbfca27`.
- ABSTRACT.txt (German, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings after fixes 1–4 above.
- Independent proofread: pending coordinator assignment.
