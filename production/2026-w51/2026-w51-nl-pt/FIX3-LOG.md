# FIX3-LOG — W51 nl-pt, Q48/Q124 key A→B + note 0–1→1–0 (parent-ordered)

- Agent: `fix-nl-pt-q48-dec08`
- Time: 2026-12-09 ~06:15–06:30 UTC
- Scope: TWO answers, one genuine error. The Dutch article (text.md line 469,
  content34.py:121) says Feyenoord "verloor verrassend met 1–0 bij
  hekkensluiter Willem II" — lost 1–0 AT Willem II, home-first score
  (Willem II 1, Feyenoord 0). Both Q48 (P4 exercise) and Q124 (P8 test)
  printed key A with the note "O Feyenoord perdeu 0–1 fora com o Willem II",
  i.e. the away-first reading — wrong. Correct key is B, correct note uses
  1–0. Fix IN-MAP in this edition only; core-nl untouched. Precedent:
  nl-zh-tw FIX3 did exactly this (key B, note 1–0) and passed R3 FINAL.
- Scratch:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-nl-pt-q48-dec08/`
  (`run-fix3.log`, `export-text-fix3.log`, `render-fix3.log`,
  `render_driver_fix3.sh`, `gates-fix3.log`, `slim.log`,
  `slim-verify-pre.txt`, `slim-verify.txt`, `render-diff-fix3.log`,
  `freeze-baseline-fix3/`, `freeze-diff-fix3.json`,
  `freeze-diff-vs-fix2.txt`, `p8-measure-fix3.py`, `d2_fix3.py`,
  `threeway_fix3.py`, `dump_registry_fix3.py`, `registry-ed/core-fix3.json`,
  `print.txt`/`web.txt` (+ `-layout`), `web-unslimmed.txt`,
  `Lucerna-VOL8.web.unslimmed.pdf`, `sha-final.txt`).
  Nothing written to the edition dir except the fix itself, the re-exported
  text.md, the re-rendered PDFs/cards/SVGs, and this log.

## Pre-fix verification (state matched the brief exactly)

- Pre-fix SHAs (identical to FIX2-LOG final SHAs):

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,869 | `90906ab3abe4dd2052c701b30cb88c3afd0eb9610fd68b94b5cce9052128f0a5` |
| `Lucerna-VOL8.pdf` (print) | 20,279,831 | `cc8b5d1dd0a5ffa7fe05057068a12957ac6fbac048c1f3cb465370d352cbe096` |
| `Lucerna-VOL8.web.pdf` (slimmed) | 439,820 | `73a3d820265a924e1770022d0b7a447c6f1e0bd597142736287a56da3cb9610a` |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` |

- Q48: content34.py:161 key `"A"`, note `"O Feyenoord perdeu 0–1 fora com o
  Willem II"`; text.md line 1151 answer `A (… 0–1 …)`.
- Q124: content8.py:39 key `"A"`, same note; text.md line 1303 answer
  `A (… 0–1 …)`.
- Article source confirmed: text.md line 469 "Feyenoord verloor verrassend
  met 1–0 bij hekkensluiter Willem II" (brief said "~line 435"; actual line
  is 469 — the only deviation from the brief's expectations).
- Marquês/Marques: Marquês 0x / Marques 1x in content34.py, text.md, p4 SVG
  and both PDF text layers — already fixed in FIX2, nothing to do here.
- R3: `proofread-round3-independent.md` verdict FINAL — 0 issues (line 325).
  This round is a parent-ordered key correction, not a new proofread round.
- Q47 stays B (content34.py:159, key `"B"`, PSV 1–2). Q62 untouched per
  brief: content34.py:195 note "Falso: o Feyenoord perdeu 0–1, não ganhou"
  is a subject-first reading (Feyenoord 0, Willem II 1) and is not wrong.

## The fix (exact lines changed)

- `content34.py:161` (Q48):
  `e.ex("B1", "Escolha múltipla", "A", "O Feyenoord perdeu 0–1 fora com o Willem II",`
  → `e.ex("B1", "Escolha múltipla", "B", "O Feyenoord perdeu 1–0 fora com o Willem II",`
  (stem line 162 unchanged: options `A. 0–1 · B. 1–0 · C. 1–1` already
  correct — only the key and the note were wrong).
- `content8.py:39` (Q124): same change, `"A"` → `"B"`, `0–1` → `1–0` in
  the note only (stem line 40 unchanged).
- Only the score digits flipped; wording and the en-dash style kept.
- Re-exported `2026-w51-nl-pt.text.md` from source (export_text_fix3.py,
  adapted from FIX2's script): Q48/Q124 now read
  `B (O Feyenoord perdeu 1–0 fora com o Willem II)` (text.md lines 1151,
  1303); Q62 line 1179 unchanged.

## Post-fix SHAs

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-nl-pt.text.md` | 56,869 | `9b3ff5a545a0db9d880bc4ac901ca8f704ef07ceef65e74264c0f09330ea211c` |
| `Lucerna-VOL8.pdf` (print) | 20,279,852 | `77b357816c6c4f6c37582abfebae48ba03f24abc5598bebeb1b41a4e493df710` |
| `Lucerna-VOL8.web.pdf` (slimmed) | 439,853 | `628981d361684e25be1d6305c1e356172042874b6bab4f253819afe132b68fa4` |
| `ABSTRACT.txt` | 582 | `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841` (unchanged) |

- text.md byte size unchanged (56,869) as expected: `A`→`B` and `0–1`→`1–0`
  are byte-length-preserving.
- Unslimmed web PDF (before slim): 1,566,434 B,
  `653c82ea580c28aac18e174c45b6e509b2fa8d74848e8083245f9b00bd694377`
  (kept in scratch as `Lucerna-VOL8.web.unslimmed.pdf`).

## Render

- Lock: `tools/render.lock.d` was free; claimed 2026-12-09 06:20:52Z,
  released 06:23:52Z by deleting ONLY `owner.txt` (lock dir untouched).
- `render.py` rc=0, `webpdf.py` rc=0 (render-fix3.log).

## Gates (all from scratch, gates-fix3.log)

- `run.py`: TOTAL 150, 0 overflow warnings; P8 photo placed.
- freeze baseline: 8/8 SVGs byte-identical, rc=0; core integrity unchanged.
- freeze diff: rc=1, STRICT-CJK FAIL — expected for a pt edition vs the nl
  core (same as FIX2: added CJK 9 = ideographic spaces, added Latin 461).
  JSON diff vs FIX2 (`freeze-diff-vs-fix2.txt`): the ONLY content changes
  are the two answer strings, Q48 and Q124 `A … 0–1` → `B … 1–0`
  (per-page counts and totals identical to FIX2).
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[] extra_count=0
  uncertain=[], keydiff=[48, 124, 137, 138] (48/124 = this fix;
  137/138 inherited). rc=0.
- occlusion: selftest rc=0 (all 6 planted classes fired), real run
  0 flags, rc=0.
- boxtitle: 25 titles, 237 body lines, 0 DEFECT, 1 OBSERVE (P4 +40.5px
  inherited from core, 'SPEELRONDE 16: NOG ONBEKEND'), rc=0.
- spill: 26 boxes, 74 candidates, 1 SPILL (P2 +7.77px inherited,
  'lijnnummers IC, ICD en S.'), 73 OBSERVE, rc=1 (expected).
- style_check: rc=0 (P8 min font 10.12pt, badges 144, no mismatches,
  CJK 0, VOL.4/5 counts 0).
- edge scan: 8 pages, 0 TOUCH, 0 NEAR, rc=0.
- pdftotext print vs web: BYTE-IDENTICAL, plain and layout.
- D2 eaten-space: 9/9 junctions ok, 0 eaten.
- threeway: (a) registry keydiff vs core [48, 124, 137, 138, 150]
  (150 registry-only, per FIX2); (b) printed keys 1..149 in answers block
  149/149, missing=[]; (c) key-in-article 60/64, missing
  [(45, '34', 3), (46, '1981', 3), (59, 'scoorde', 4), (85, '70', 6)] —
  identical to FIX2.
- Full 150-key check: registry 150 (A2 47 / B1 71 / B2 32); text.md answers
  Q48/Q124 B with 1–0; Q47 B; Q62 unchanged.
- Marquês/Marques post-render: Marquês 0 / Marques 1 in both PDFs.
- Print text layer: `124. B — O Feyenoord perdeu 1–0 fora com o Willem II`,
  `48. B — O Feyenoord perdeu 1–0 fora com o Willem II`,
  `62. Niet waar — Falso: o Feyenoord perdeu 0–1, não ganhou`.

## Web PDF slim status

- Fresh `webpdf.py` output was unslimmed (8x FlateDecode, 1,566,434 B), so
  re-slimmed per brief: `tools/flate_to_jpeg.py --quality 80` to a temp
  file, then moved into place (tool refuses in-place overwrite).
- Slim: swapped 8, output 439,853 B (28.1% of input).
- Verification: text byte-identical unslimmed vs slimmed (plain + layout);
  render diff (150 dpi, PyMuPDF) worst page 0.000337 ≤ 0.0005 gate.
- Final filter check: 8 images, 8x DCTDecode, 0x Flate
  (`slim-verify.txt`).

## Cards viewed (all 8)

- P1–P8 viewed as rendered PNGs. All clean; no overflow, overlap or
  truncation seen. P4: Q48 stem unchanged (`A. 0–1 · B. 1–0 · C. 1–1`),
  article reads "Feyenoord verloor verrassend met 1–0 bij hekkensluiter
  Willem II", darts paragraph reads "José Marques" (no circumflex). P8:
  answers block shows `48. B — O Feyenoord perdeu 1–0 fora com o Willem
  II`, `124. B — O Feyenoord perdeu 1–0 fora com o Willem II`,
  `47. B — O PSV ganhou 2–1 fora ao AZ`, `62. Niet waar — Falso: o
  Feyenoord perdeu 0–1, não ganhou` (untouched).

## Inherited adjudications — confirmed, NOT touched

- P2 SPILL +7.77 px, P4 boxtitle OBSERVE +40.5 px (core design).
- keydiff=[137, 138] (+Q150 registry-only), three-way (c) exceptions
  Q45/Q46/Q59/Q85, Q105 ASCII colon.
- 5 TO-FILL inherited from core (KIT §8, VOL.9) — not filled.
- P1 moth-title ideographs — non-rendered `<title>`, byte-identical
  to core.

Nothing published, committed, or pushed. No git operations, no lint
--write, no index.json edits, no core-nl changes, no other editions touched.
