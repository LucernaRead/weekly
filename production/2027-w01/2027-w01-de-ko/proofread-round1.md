# Proofread round 1 (builder self-check) — 2027-w01-de-ko

Not FINAL. Independent proofreading round still required (SOP §8.4).

Scope: full Korean explanation layer read against the German core
(glosses, bridges, instructions, notes, furniture, ABSTRACT); registry
keys/notes vs core; dates/weekdays via `date -d` (2027-01-04 Mon …
2027-01-10 Sun, Europe/Berlin); TO-FILL census; mechanical gates;
8 cards viewed.

Findings (all fixed, rebuilt, gates re-run):
1. Notes 87 (`3 Länder`) and 127 (`weniger Stress`) still German —
   missed in first map pass; now `3개 주` / `스트레스 줄이기`.
2. P7 Fehlerklinik 4 explanation said the first part stands at the
   sentence end — corrected to 분리된 부분은 문장 끝에 와요.
3. `der Segen` gloss awkward (신의 좋은 소원, 축복) → 신이 내리는 축복.
4. Match note 더 쌈 → 더 저렴함 (register).

Checked, no change:
- Core German byte-untouched outside explanation lines (source diff
  line counts match de-en/de-ja; freeze baseline 8/8, diff added CJK
  2,184 = Korean layer, added Latin 216 all run fragments split at
  Hangul boundaries — headwords/keys/digits, no new German text).
- Keys identical to core except 150 (열린 문제); notes 99/150 changed,
  rest are proper names/dates/German grammar examples by design.
- P8 note set 150/150, compare CLEAN, keydiff=[150].
- TO-FILL 18 markers / 12 items verbatim; Han 0, kana 0.
- Seam scan 401 junctions, min gap 0.84 pt ≥ 0.5 pt gate.
- Masthead pairing badge + footer pairing on all 8 pages.

Residual for independent proofreader: Korean naturalness of glosses
(e.g. 동방박사의 날 for Heilige Drei Könige, 나인 다터), P8 answer
baseline, card-level visual check.
