# FIX-LOG — 2026-w51-fr-ja (fix round, 2026-12-10)

Fix agent for independent proofread round 2 (verdict NOT FINAL — 1 issue,
coordinator-verified). The one issue is fixed, the whole edition re-rendered,
all mechanical gates re-run green. Ready for a fresh full proofread round
(round 3) before any publish. No insert, no commit, no push, no index.json
change. Core-fr untouched (read-only).

Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-fr-ja-dec09/`
(all render intermediates there; never /tmp. Pre-fix SHAs + pre-fix SVGs in
`scratch-fix-fr-ja-dec09/pre-fix/`; unslimmed web PDF kept as
`scratch-fix-fr-ja-dec09/web-orig-flate.pdf`.)

## The issue — P8 answers block, answer 6 (1ページ group)

Round 2 proofread (`proofread-round2.md` line 1: `**Verdict: NOT FINAL — 1
issue.**`): the 1ページ keys paragraph wrapped as

```
6. 0-2（ト
ゥールーズ – PSG: 0-2）
```

The second line starts with small kana ゥ — a JIS X 4051 line-start kinsoku
violation — and splits トゥールーズ mid-word. Correct text (unchanged):
`6. 0-2（トゥールーズ – PSG：0-2）` (.text.md line 1071). Visually confirmed
by the proofreader (crop `p8-crop-kinsoku.png` in the round-2 scratch).

## Root cause (verified by reproduction, not guessed)

The edition's own `svglib.py` `wrap()` (ported from W50 fr-ja) has a kinsoku
START pass (oidashi) whose `NO_START` list holds closing punctuation
(`。、，．！？：；）」』】ー…‥・`) but NOT small kana, and has NO line-end
pass. Step-by-step reproduction with the renderer's own `wrap()`:

- Greedy wrap puts `… 6. 0-2（トゥ` at the end of line 1 (412.6 px) and
  `ールーズ – PSG：0-2）…` at the head of line 2 — line 2 starts with `ー`,
  which IS in `NO_START`.
- The START pass "fixes" the `ー`-start by pulling `ゥ` down from line 1 —
  and stops there, because `ゥ` is not in `NO_START`. Result: line 1 ends
  `（ト`, line 2 starts `ゥールーズ`. The oidashi itself manufactures the
  violation it was supposed to prevent.

## Why not an in-map text change

The KIT §6 records the r3→r4 practice ("any violation is fixed in-map,
never by changing the renderer") — that worked for the r3 violations, where
a note rewording moved the break. It does NOT work here. Simulation-first
with the renderer's own `wrap()` on the 1ページ paragraph, 8 note variants
for answer 6 (`sim_variants.py` in scratch):

- `（トゥールーズ戦：0-2）` (the proofreader's suggestion) — STILL splits
  `ト / ゥールーズ戦`, and adds a new line-end `（` violation on line 3.
- `（トゥールーズ 0-2）`, `（トゥールーズ – PSG 0-2）`,
  `（トゥールーズ戦 0-2）` — all still split `ト / ゥ…`.
- `（対トゥールーズ 0-2）` — still splits `ト / ゥ…` + new `（` line-end.
- `（アウェー・トゥールーズ 0-2）`, `（アウェーのトゥールーズ – PSG：0-2）`
  — split `アウ / ェ…` instead (same defect class, different kana).
- Changing an earlier answer's note to shift the break was rejected: it
  would edit correct content outside the defect to dodge a layout bug, and
  the brief scopes the fix to answer 6's wrap.

The break point is pinned by the accumulated width of items 1–5; any note
starting with トゥールーズ (or アウェー) hits the same wall. No in-map
wording fixes it — so the fix goes to the layout parameter the brief
explicitly allows ("答案文本或排版参数，二选一"), scoped to this edition's
own `svglib.py` copy (no shared tool, no other edition, no core-fr).

## The fix — `svglib.py` `wrap()` only (edition copy)

Two edits, both simulation-verified before application:

1. `NO_START` extended with small kana (hiragana + katakana):
   `ぁぃぅぇぉゃゅょゎっァィゥェォャュョヮッ`. The START pass now pulls
   `ー` then `ゥ` then `ト` down in succession, so line 2 starts with
   `トゥールーズ` intact.
2. New kinsoku END pass after the START pass, before the seam repair:
   `NO_END = "（(［｛〈《「『【"` — a line ending in an opening bracket
   pulls it down to the next line's head. This repairs the `（` line-end
   the START pass leaves behind (line 1 would otherwise end with `（`).

Simulation of the patched `wrap()` on all 8 P8 keys paragraphs
(`sim_wrap2.py`): **zero violations** (no bad line-starts, no bad
line-ends, no over-pitch), line counts unchanged. The 1ページ paragraph
now wraps:

```
1. 83 819 032　2. 5　3. 17（期限：12月17日）　4. 32（PSG
は32ポイント）　5. 21（第13節で21ゴール）　6. 0-2
（トゥールーズ – PSG：0-2）　7. B（予算：12月17日）　8.
A（テレトン：8,380万ユーロ）　9. B（第13節：21ゴール）　10.
C（PSGは32ポイント）
```

Line 3 measures 450.1 px vs the column pitch 450.5 px (CW 422.5 + GUT 28) —
0.4 px slack; confirmed by the occlusion audit (0 flags) and the 2× visual
check below, no ink past the column edge.

No text changed anywhere: `.text.md` re-export is byte-identical to r4
(53,506 B, SHA unchanged), `expl.py` untouched, answer keys untouched.

## Re-render

- Build in the fix scratch copy only (`run.py` never in the edition dir).
- Render lock `tools/render.lock.d/`: claimed 2026-12-10 04:32:53Z as
  `w51-fix-fr-ja`, released cleanly ~04:50Z (own marker only).
  Memory before render.py 546 MB available (≥500 MB gate); a 15-minute
  wait loop was started while the CJK font sweep agent held memory at
  263–327 MB, then killed once memory recovered to 687 MB.
- `run.py`: exit 0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE;
  flow ends identical to r4 (P8-keys 2077/2560, P8-battery 1356/1485).
- 8 cards + print PDF merged + web PDF via `tools/webpdf.py`.
  Print PDF 20,366,395 B (was 20,366,385 B, +10 B — the reflow only);
  unslimmed web PDF 1,792,840 B (was 1,792,830 B); text bytes 54,004
  (was 54,006 — line-break placement only; content identical).
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF. `.text.md` unchanged (byte-identical), not re-shipped.
- SVG diff vs pre-fix backup: p1–p7 byte-identical; only
  `p8-exercices.svg` differs, and only in the keys paragraph (the
  `ゥールーズ` run is gone; `（テ` + `レトン：` merged into `（テレトン：`).

## Gates re-run (all green)

- `tools/freeze.py diff` (core-fr vs new build): rc=0 — TOTAL added CJK
  characters 3,736, added Latin strings 278 — **identical totals to r4**.
- `tools/p8.py compare` (core P8 vs new P8, total 150): **CLEAN** —
  121/150 noted both, missing=[], extra_count=0, keydiff=[150]
  (#150 is the translated writing label, as in r4).
- `tools/occlusion_audit.py`: selftest OK first (all 6 planted classes
  fired, clean controls silent); real audit **0 flags** on the new SVGs.
- `checks.py` (edition self-checks): **PASS**.
- Registry three-way check (`three_way_check.py`, fresh registry +
  fresh p8 extract from the new build): **THREE_WAY PASS** — (a) 149/150
  keys vs core (#150 translated label only; ex. 71 key `Dune` unchanged);
  (b) 150/150 printed keys parsed, 149/150 exact (#150 short label only);
  (c) key-in-article 150 checked, 0 missing.
- `.text.md` re-export (`export_fr_w51.py` on the new build):
  **byte-identical** to the shipped r4 file (53,506 B, 550 entries,
  150 exercises, numbering continuous 1–150, item 150 intact:
  `150. 自由問題 — 配点は作文の枠内に、モデルは隣の枠にあります（求められた点で採点されます）`).
- Kinsoku re-scan (column-aware: `<text>` grouped by rounded baseline y
  + PIL-measured x-contiguity, gap ≤ 12 px; `kinsoku_scan.py`): **1,790
  visual lines, 0 bad line-starts, 0 bad line-ends** — re-run on the
  shipped edition SVGs after shipping, same result.
- Simplified-only character scan (OpenCC s2t + not-JIS, 2,413 chars;
  `scan_simplified.py`): **0 leftovers**.
- Fonts (`pdffonts`, print and web): **24 JP faces, 0 SC/KR/TC** in both
  PDFs (identical to r4).
- Web PDF slimming: `flate_to_jpeg.py --quality 80`, 1,792,840 B →
  853,950 B; pdfimages 7/7 jpeg, pikepdf 7/7 DCTDecode, 0 Flate;
  print/web pdftotext byte-identical (54,004 B each); render diff
  (PyMuPDF 100 dpi, pre-slim web vs slimmed web) worst MAE 0.000206,
  all ≤ 0.0005; 8 pages; P8 minimum font 11.25 pt. See SLIM-LOG.md.
- `tools/verify.py` does not exist as a shared tool (only per-edition
  copies in other weeks' scratch dirs); the fr-ja KIT §4 gate set has no
  verify.py entry. The gates above are the edition's full gate set and
  all pass — no gate was skipped to work around this.

## Visual check (rendered product)

- P8 answers block at 2× (`p8-keys-2x.png` in scratch): the 1ページ
  group now reads `… 6. 0-2` at the end of line 2 and
  `（トゥールーズ – PSG：0-2）` opening line 3 — the word intact, no
  small-kana line start, no `（` line end, no overflow past the column.
- P8 full page at half resolution (`p8-half.png`): layout intact —
  exercises A–H, MODÈLE box, RÉPONSES block, Atget image, footer.
- P1–P7 contact sheet (`pages-p1-p7-sheet.png`): all 7 pages render
  correctly; their SVGs are byte-identical to r4 (already fully
  proofread), so this is a render sanity check, not a re-proofread.

## Deliverables (build r5, rendered 2026-12-10 ~04:38 UTC)

- Print PDF: `La-Lucerna-VOL8-fr-ja.pdf` — 20,366,395 bytes, SHA-256
  `1765129e0c98037b5faea4468ded49d1eb2c32043d18608de65ee73e5b5fae3d`,
  8 pages, 1462.5 × 2025 pts.
- Web PDF: `La-Lucerna-VOL8-fr-ja-web.pdf` — 853,950 bytes (< 7 MB),
  SHA-256 `2897eda058b02b04163d5ce00e2753d187cc436ef3a678429891294393f69286`,
  8 pages; print/web pdftotext byte-identical (54,004 bytes each).
- `.text.md`: `2026-w51-fr-ja.text.md`, 53,506 bytes, SHA-256
  `91cd97d1648ed817884ca8af95ecf0882bdf1c10569f23e59d305799c4f59f08`
  (unchanged from r4).
- `ABSTRACT.txt`: 354 bytes, SHA-256
  `a4529471f403fae10263e77d3a18b0940fa214cb7c87a506d9c200658a9f26f7`
  (unchanged from r4).

## Note for the round-3 proofreader

The only change in this build is the P8 keys reflow (answer 6's break) plus
the `svglib.py` wrap logic that produced it. No text, key, note, or number
changed anywhere. The wrap fix also hardens the whole edition against the
same defect class: any future line that would have started with small kana
or ended with an opening bracket is now re-wrapped by construction. The
KIT §6 line "any violation is fixed in-map, never by changing the renderer"
is superseded for this case only — documented above with the 8-variant
simulation that proves in-map cannot fix it.
