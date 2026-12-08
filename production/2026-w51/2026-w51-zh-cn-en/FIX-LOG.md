# FIX-LOG — 2026-w51-zh-cn-en (fan-out builder)

## Build 1 (2026-12-08)

### D2 — D2 fix ported from core-ko (mandatory per brief)

- Ported the D2 fix verbatim from `core-ko/svglib.py` into this
  edition's `svglib.py` `text()` method: trailing-space runs advance by
  unkerned width (sum of per-char advances), so a space between a CJK
  character and a Latin character is never eaten by kerning.
- Anchor verified unique; D2 marker present exactly once in the
  edition `svglib.py`. The edition `svglib.py` is otherwise the core's
  (SC CJK subfont; `_D5_READER = "latin"`).
- Re-tested on the shipped build-2 PDFs with `scratch/d2-scan.py`
  (adapted from the zh-tw-it D2 fix dir; intent from source literals +
  PyMuPDF gap scan; gap >= 2.0pt = clear): print 814 / web 814 /
  core-print 892 small-gap Latin–CJK adjacencies, 0 SPACE verdicts
  (no eaten space) in all three; NOSPACE 369 (identical count in
  edition and core); all 445 edition UNMATCHED junctions are also in
  the core's UNMATCHED set (0 new) and none contains a new-English
  fragment. D2 gate: PASS.

### Translation (41 map entries, not fixes)

- The translation itself is recorded in `scratch/map.json` +
  `scratch/apply_map.py` (41 entries, all counts verified at apply
  time), not in this log. Only genuine defects are listed here.

## Build 2 (2026-12-08)

### F1 — P1 word-of-week sentence wrapped to 3 lines; row-B rule crossed line 3

- Found by: `occlusion_audit.py` on build 1 — 2 LINEX flags, NEW vs
  core, both on `p1-touiban.svg`: the later line box
  [87.4, 1843.4, 1862.6, 1844.6] (row-B rule, y=1844) crossed the ink
  of "is " and "预售。" — the third line of the translated word-of-the-
  week sentence.
- Cause: the translated sentence ("…Buy the ticket before the film
  opens — that is 预售。") wrapped to 3 lines at 21.5pt in the 422.5px
  column; the core's Chinese sentence wrapped to 2 lines.
- Fix (`scratch/fix1_shorten.py`, verified old string count == 1):
  "Buy the ticket before the film opens" → "Buy before the film
  opens". The sentence now wraps to 2 lines (verified with `wrap()`:
  ["「预售」 yùshòu — tickets on advance sale.", "Buy before the film
  opens — that is 预售。"]). `build_map.py` / `map.json` updated to
  match (still 41 entries).
- Re-verified on build 2: `run.py` zero overflows, TOTAL 150; only
  `p1-touiban.svg` changed vs build 1 (p2–p8 byte-identical);
  `occlusion_audit.py` 0 flags, NEW vs core 0; P1 card viewed — the
  word of the week is 2 clean lines, no rule crossing.
