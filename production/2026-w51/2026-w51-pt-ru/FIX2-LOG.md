# FIX2-LOG — 2026-w51-pt-ru (2026-12-09)

Parent decision (2026-12-09 00:35 UTC, recorded in run-log + brief
`brief-fix-pt-final8-strip-q98-dec08.md`): correct IN-MAP, per edition;
core-pt NOT touched. Both defects below are wrong in core-pt and in all
11 pt editions; this log fixes only the pt-ru edition. The edition is
FINAL but UNPUBLISHED (no pt edition under weekly-direct/issues/2026-w51/),
so this is a pre-push fix, not a correction commit.

Pre-fix SHAs verified on disk before starting (all 4 matched the brief table):
- text.md `51c17e101d4fea8db41076cda164cf7be2f2d4f06763ad869923325ee31005cc`
- print `54f1714f0cc93c3d1160c6b6ac5e7f182af6088580102f29a13df5481ff39061`
- web `b8276ad269bc02d338b19a3db18bfb391fb465d155aa94308c551f3ff760a780`
- ABSTRACT.txt `55bee87061c35ad636c2b8cd78ec522fe40053dc25cabefeb3702bdf112bfb25`

## F1 — Q98 key singular → plural (deliberate keydiff=[98])

- Stem (P6 D): "As ___ por covid-19 estão crescendo em dez estados."
  The article itself says "as internações … estão crescendo"; the key was
  singular "internação".
- Fix in `content56.py:234`: key `"internação"` → `"internações"`,
  note `"internação = лечение в больнице"` → `"internações = лечение в
  больнице"` (plural key + the edition's own Russian gloss, mass-noun
  form kept).
- Word-bank box UNCHANGED (singular citation form, as briefed):
  `content56.py:126` gloss and `:231` bridge still read "internação".
- `text.md:1229` now reads:
  `98. [B2] Дополнить предложение — internações (internações = лечение в больнице)`
- Map sync (edition convention: a rebuild from the map reproduces the fix):
  `gen_map.py` RU_NOTES[98] → plural; new PAIRS entries for the Q98 key
  (qualified by the following note, so only the Q98 `e.ex` call is hit)
  and the strip rows block; `map.json` updated to 209 entries. Verified by
  simulating the whole updated map over the live core-pt sources:
  `content34.py` and `content56.py` reproduce the live edition files
  byte-identically.
- Expected deliberate deviation: p8 compare keydiff=[98] (same pattern as
  ko-fr R2's accepted keydiff=[137,138,139]).

## F2 — P4 strip dates (verified independently via the web BEFORE changing)

- Benfica 4 × 0 Nacional was dated "Dom 06.12"; played **Sat 5 Dec 2026**
  (Primeira Liga matchday 13, kick-off 15:30 UTC). Sources checked:
  Sky Sports live commentary 05.12.2026 (Nacional 0–4 Benfica),
  sportmetrics.org ("Kick-off Saturday 5 December 2026, 15:30 UTC"),
  stadiro ("Saturday 5 December 2026, 15:30 Portuguese time").
- Grêmio 1 × 0 Mirassol was dated "Dom 06.12"; played **Wed 2 Dec 2026**
  (Brasileirão round 38, kick-off 02/12/2026 19:30 local). Sources checked:
  Sportradar (Matchday 38, Wednesday 2 December 2026, Grêmio 1–0),
  OneFootball ("beat Mirassol 1-0 on Wednesday", 38th round),
  FIFA match centre (Regular Season, 02 Dec 2026, Grêmio 1–0 Mirassol).
- Fix in `content34.py` strip rows (listed separately, per the brief's
  allowed option), restoring chronological day-by-day order:
  - `("Dom 06.12", "Portugal", "Benfica 4 × 0 Nacional")` →
    `("Sáb 05.12", "Portugal", "Benfica 4 × 0 Nacional")`
  - `("Dom 06.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — …")` →
    `("Qua 02.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — …")`
  - Rows reordered chronologically: Sáb 21.11, Qua 02.12 ×2, Sáb 05.12 ×2,
    Dom 06.12 (Copa final, unchanged — correctly Sun 6th), Dom 24.01.
- The other 5 strip rows were verified correct and NOT changed. Article
  bodies were already correct (strip-only defect); the P4 body paragraph
  ("Na jornada do fim de semana de 5 e 6 de dezembro…") is untouched.
- P4 SVG + both PDFs re-rendered. Rendered strip visually confirmed
  (crop in scratch `p4-strip-fix2.png`): Qua 02.12 Grêmio row and
  Sáb 05.12 Benfica row in place, no overflow/overlap.

## Rebuild

- `run.py` exit 0, TOTAL 150, 0 warnings. Only `svg/p4-esporte.svg` and
  `svg/p8-avaliacao.svg` changed (sha256 check vs pre-fix).
- `render.py` + `webpdf.py` under the render lock (agent
  `fix-pt-ru-final-dec08`, waiter protocol, lock released after).
  Web PDF: 1,181,604 bytes, 55,767 text bytes.
- `text.md` re-exported via `export_text_fanout.py` (59,589 bytes, 150
  exercises); registry keydiff vs core: **[98]**.

## Gates (re-run after the fix)

- freeze diff (core-rebuild/svg vs edition svg): p1–p3, p5–p8 identical to
  build 4; p4 +75/−33 (was +73/−31 — exactly the +2/−2 from the two
  corrected dates); TOTAL added CJK 1 (pre-existing U+3000), added Latin
  284 (was 282).
- p8 compare: **CLEAN**, 150 = 150, missing=[] extra_count=0,
  keydiff=**[98]** — the deliberate deviation only.
- occlusion audit (real run, selftest OK): **0 flags**, core 0 flags,
  NEW vs core 0.
- pdftotext print vs web: **byte-identical**.
- Q150 NOT regressed: `text.md:1333` still
  `150. ✓ Текст-образец ниже (100 слов)`; print-PDF P8 also shows
  `150. ✓ Текст-образец ниже (100 слов)`; `content8.py:139` untouched.
  Print-PDF P8 line 98 reads `98. internações — internações = лечение в больнице`.

## Post-fix SHAs

- text.md `bf4f645c97a7a6da3ad496ba9571e96404b99bc2e62686f99a2eb5be4e5f1968`
- print `Lucerna-VOL8.pdf` `18b136891af1eb8c6969f155f54689671ef3c4c11c94da5ccfc2f4a69857986d`
- web `Lucerna-VOL8.web.pdf` `4eb2b64983c3b868369a75c4fdeffb91b801123c9a951c7dacdbd91ad7032bec`
- ABSTRACT.txt `55bee87061c35ad636c2b8cd78ec522fe40053dc25cabefeb3702bdf112bfb25` (unchanged)

## Notes for the next proofread round (R3)

- The deliberate keydiff=[98] is expected; anything else in p8 compare is
  a regression.
- Both defects remain wrong in core-pt and in the other 10 pt editions;
  they are out of scope for this edition's fix (sibling fix agents cover
  the other 7 FINAL editions; core-pt itself is untouched by design).
- Scratch: `hidden_files/w51/scratch-fix-pt-ru-final-dec08/` (render driver,
  run/export logs, gate outputs, map-sync script, P4 strip crop).
