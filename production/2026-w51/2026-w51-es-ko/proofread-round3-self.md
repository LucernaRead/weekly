# Self-Proofread — Round 3 — 2026-w51-es-ko (build 6)

**Edition:** 2026-w51-es-ko — Spanish target, Korean reader-native
**Build:** 6 (Fix 6: round-2 grammar notes 45 and 135 corrected)
**Proofreader:** builder self-check (round 2 was the independent round)
**Date:** 2026-12-08
**Scope:** build-6 self-check from scratch, SOP §8, on build 6 as rendered.
Read first: `proofread-round2-independent.md` (build 5, NOT FINAL — 3 issues),
`FIX-LOG.md` (Fix 6 section), `WEEKLY-KIT.md` §9. All claims below were
re-measured by this round, not taken from the builder's notes.

## What changed build 5 → build 6 (only this)

- content34.py:106 — note 45 hint `주어 + 동사 + 목적어 + 시간` →
  `주어 + 동사 + 보어 + 시간`.
- content8.py:65 — note 135 hint `주어 + 동사 + 목적어` →
  `시간 부사어 + 동사 + 주어`.
- No other source touched. No Spanish target text, date, note, or page
  changed. The `.text.md` header block (round-2 Issue 3) was NOT changed,
  per coordinator adjudication: it is the shared `export_text_fanout.py`
  template, byte-identical in every sibling fan-out and in all 53 published
  W51 editions — a systemic template observation, not a defect of this
  edition. Note 14 (La Navideña square) is not an issue for es-ko: this
  edition names no square; nothing added or changed about it.

## SHA / size verification — all match KIT §9

| Artifact | Size | SHA-256 | KIT §9 |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ko.pdf` (print, slim) | 358,454 B | `007b0dc4b21ea4bc1a6088212d5124fa206f24f13b0f51767f0db312d30c0ada` | ✓ |
| `La-Lucerna-VOL8-es-ko-web.pdf` (web, slim) | 573,966 B | `b945e39a5c64fb0344393014c0c06e941450a7d0d42fc0acf0c12aa9d6379b65` | ✓ |
| `2026-w51-es-ko.text.md` | 53,809 B, 1,383 lines | `9bc6bde29e62cd66127ae1dbfd800a86170e5c4f3e7df595f3baf520a99e558c` | ✓ |
| `ABSTRACT.txt` | 286 B, single line | `64bf12e4b82966bc8f8ea874209e27b84f0d06d7d6a3ae5ec72fdbf190f290ae` | ✓ (unchanged) |

Only the p8 SVG changed build 5→6 (`1dc6741e…`, was `ddb12535…`); p1–p7
byte-identical. SVG hashes verified UNCHANGED after the render.

## Gate results — all green (re-run from scratch on build 6)

| Gate | Result |
|---|---|
| `run.py` | rc=0, TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; MODELO 99 words. Flow ends identical to build 5 (P7 col3 1934.89, P8-keys 2486/2560). Log `build6.log`. |
| Freeze baseline (core sources in scratch) | 8/8 byte-identical. Log `freeze-baseline-b6.log`. |
| Freeze diff | Added CJK 3,417 (was 3,416), 0 Han ideographs (338 distinct added CJK chars, all Hangul + U+3000); added Latin 144 (unchanged). Diff vs the build-5 final JSON is exactly the two corrected notes on P8: `목적어` ×2 removed; `보어` ×1, `부사어` ×1, `시간` +1 added. No Spanish target content added or lost. Log `freeze-diff-b6.log`, JSON `freeze-diff-b6.json`. |
| p8 extract | 150/150 noted. |
| p8 compare | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (the two A2 번역 items with legitimately Korean keys). |
| Occlusion audit (`--core`, selftest) | 0 flags; selftest OK; core 0 flags, NEW vs core 0. |
| Boxtitle | 0 DEFECT, 2 OBSERVE (P2 +80.0 px vs core +112.0; P5 +34.7 px vs core +17.7 — inherited, overhang into empty space). 48 titles, 612 body lines. |
| Spill sweep | 0 SPILL, 138 OBSERVE, 30 boxes. |
| style_check.py (shipped slimmed print PDF) | rc=0; P8 min font 10.12 pt (floor 9.75); badges 138 (A2 42 / B1 71 / B2 25), no mismatches; CJK chars in visible text 337 (Hangul). |
| pdf_edge_scan.py (edition dir) | 8 pages, 0 TOUCH, 0 NEAR; min distances identical to build 5 (top 54–57.6 pt, bottom 55.8, left 65.9, right 64.1–66.2). |
| three_way_check.py | (a) registry vs core 147/150, diffs only 137, 138, 150; (b) printed keys from P8 SVG 150/150, registry vs printed 150/150; Q150 prints `✓ 모범 답안은 이 면 H 부분에 있어요(99단어)`; (c) key-in-article 150 checked, 0 missing. |
| D2 junction scan (`measure_junctions.py`, build-6 cards) | 129 junctions, 0 at ≤1 px, none unmeasured; min gap 4 px (distribution 4–19 px). |
| Text layers | PyMuPDF extraction of all four PDFs (slim print, slim web, fat print, fat web) byte-identical, 41,266 bytes each. Print vs web identical; fat vs slim identical at each step. With per-page `\n` joins (round-2 method): 49,856 bytes — build 5 was 49,853; the +3 bytes are exactly the two corrected notes (note 45 −3, note 135 +6 in extracted text). |

**checks.py: there is NO edition-local checks.py for es-ko and none in
`tools/`.** Verified by find/grep in round 2 and unchanged since. No
checks.py PASS is claimed. The checks run are exactly the tools listed
in the table above.

## P8 last baseline — measured from PDF span origins (never a flow cursor)

Shipped slim print PDF page 8. Last non-footer span origin:
**1911.91 pt = SVG y 2549.22** (the `— 제 8 면 —` separator). Footer hline
at SVG y 2596 → **46.78 px clear**. Last answer baseline SVG y 2470.24
(Q150 note). Identical to build 5. Log `p8baseline-b6.log`.

## Text diff build 5 → build 6 — exactly two lines

`diff text-b5.md 2026-w51-es-ko.text.md` shows only:
- L1173: note 45 `(주어 + 동사 + 목적어 + 시간)` → `(주어 + 동사 + 보어 + 시간)`
- L1353: note 135 `(주어 + 동사 + 목적어)` → `(시간 부사어 + 동사 + 주어)`

Header block lines 1–7 byte-identical (adjudicated, untouched). Line
count still 1,383.

## The two fixes — re-checked correct

- **Note 45** (`Granada será Capital Europea de la Cultura en 2031.`):
  `será` is copular; `Capital Europea de la Cultura` is the predicative
  complement (보어), not a direct object; `en 2031` is time.
  New hint `(주어 + 동사 + 보어 + 시간)` is correct.
- **Note 135** (`El sábado es la gala de los Forqué.`): `es` is copular,
  so there is no direct object. `El sábado` is a time adverbial placed
  first (시간 부사어); `la gala de los Forqué` is the subject (주어).
  New hint `(시간 부사어 + 동사 + 주어)` is correct. It follows the same
  `A + B + C` formula style as the correct notes 43/44
  (`주어 + 동사 + 시간`) and matches the exercise's given word order
  (`el sábado / es / la gala de los Forqué`).

## Sweep — `목적어` nowhere; all 7 문장 만들기 notes correct

- `grep 목적어 2026-w51-es-ko.text.md`: no match. `grep` over all
  `content*.py` / `render.py` / `run.py` / `svglib.py` / `bslib4.py`:
  no match. Shipped print PDF text: no match.
- All 7 notes (registry + text.md + P8 SVG):
  - 43. `주어 + 동사 + 시간` ✓ (Las nominaciones se anuncian el martes 15)
  - 44. `주어 + 동사 + 시간` ✓ («Dune: Parte tres» llega el viernes 18)
  - 45. `주어 + 동사 + 보어 + 시간` ✓ (fixed)
  - 133. `시간이 먼저, 동사가 그다음` ✓ (El martes se sortea El Gordo)
  - 134. `시간이 먼저` ✓ (El jueves suenan las canciones)
  - 135. `시간 부사어 + 동사 + 주어` ✓ (fixed)
  - 136. `의문사는 문장 맨 앞에` ✓ (¿A qué hora empieza el sorteo?)

## Rendered cards viewed — all 8 in full

Viewed all 8 build-6 cards (`cards/`, downscaled views `view-*.png` in
scratch) plus full-resolution crops of P8 notes 45/135
(`crop-p8-note45.png`, `crop-p8-note135.png`):
- P8 crop 45 shows `45. Granada será Capital Europea de la Cultura
  en 2031. — 주어 + 동사 + 보어 + 시간`, fitting its column, no overflow.
- P8 crop 135 shows `135. El sábado es la gala de los Forqué. —
  시간 부사어 + 동사 + 주어`, fitting its column, no overflow.
  Neighbours 134/136 also correct.
- All 8 pages: no overflow, overlap, truncation, or footer intrusion.
  P8 answers end above the footer. P3 exercise 45 shows only the
  scrambled stem (the note lives only in the P8 answers, by design).

## Round-2 observations carried over

O1–O8 accepted as before (round 2); nothing in this build touches them.
Round-2 Issues 1–2 are fixed and verified above. Round-2 Issue 3 is
adjudicated non-blocking by the coordinator (see top) and is not a
finding of this round.

## Scratch / logs

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-ko-b6-dec08/`
(prefix `b6` / `build6` / `*-b6.*`).

**Build 6 self-check: 0 open findings.**
