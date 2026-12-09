# FIX4-LOG — W51 pt-it, Q98 singular → plural + P4 strip dates (found AFTER round-3 FINAL, 2026-12-09)

Parent decision (run-log 2026-12-09 00:35 UTC): correct IN-MAP per edition,
core-pt NOT touched. Both defects below are wrong in core-pt and in all 11
pt editions; this log fixes the pt-it edition only.

## Defect 1 — Q98 key singular (P6 D)

- Stem (P6 D): "As ___ por covid-19 estão crescendo em dez estados."
  The article itself says "as internações … estão crescendo".
  Key 98 was singular "internação".
- Fix IN-MAP (`content56.py:234` only):
  - key `"internação"` → `"internações"`
  - note `"internação = degenza in ospedale"` → `"internações = degenza in ospedale"`
    (plural key + the edition's own Italian gloss; the gloss keeps its
    mass-noun form, as the pt-fr fix kept "l'hospitalisation").
  - Word-bank box UNTOUCHED (singular citation form): `content56.py:126`
    gloss line and `:231` bridge still read "internação".
  - `text.md:1229` re-exported: `98. [B2] Completa la frase — internações
    (internações = degenza in ospedale)`.
- Deliberate deviation: `p8.py compare` vs core-pt reports
  `keydiff=[98]` (CLEAN, missing=[] extra_count=0). Same pattern as the
  accepted ko-fr R2 keydiff and the pt-fr / pt-zh-tw Q98 fixes.

## Defect 2 — P4 day-strip dates (strip-only; article bodies correct)

- `Benfica 4 × 0 Nacional` was dated "Dom 06.12"; played Sat 5 Dec 2026
  (Primeira Liga matchday 13).
- `Grêmio 1 × 0 Mirassol` was dated "Dom 06.12"; played Wed 2 Dec 2026
  (Brasileirão round 38).
- Independent web verification BEFORE changing (this agent, 2026-12-09):
  - Benfica–Nacional Sat 5 Dec 2026: Sporting Life live commentary
    (2026-12-05T15:30:00Z, FT Nacional 0–4 Benfica), LiveScore
    ("Sat Dec 05 2026"), PitchLab ("Saturday 5 December 2026"),
    SportMetrics ("Kick-off Saturday 5 December 2026, 15:30 UTC ·
    matchday 13"). Calendar check: 2026-12-05 is a Saturday;
    2026-12-06 is a Sunday.
  - Grêmio–Mirassol Wed 2 Dec 2026: Sportradar ("Matchday 38 on
    Wednesday, 2 December 2026 … Winner: Gremio 1-0"), OneFootball
    ("beat Mirassol 1-0 on Wednesday", round 38, published 2026-12-03),
    FIFA match centre ("Regular Season · 02 Dec 2026 · Grêmio 1 · 0
    Mirassol"), Flashscore ("02.12.2026 19:30"). Calendar check:
    2026-12-02 is a Wednesday.
- Fix IN-MAP (`content34.py` strip `rows`, same "list separately" pattern
  the pt-fr fix agent used — rows stay 7, layout unchanged):
  - `("Dom 06.12", "Portugal", "Benfica 4 × 0 Nacional")` →
    `("Sáb 05.12", "Portugal", "Benfica 4 × 0 Nacional")`
  - `("Dom 06.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — …")` →
    `("Qua 02.12", "Brasileirão", "Grêmio 1 × 0 Mirassol — o Grêmio se
    salva; Botafogo e Inter caem")`
  - Rows re-ordered chronologically (Qua 02.12 pair, then Sáb 05.12
    pair, then Dom 06.12 Copa final). The other 5 strip rows were
    verified correct by pt-fr R4 and NOT changed. The strip note
    ("…os jogos de novembro e de 2 de dezembro já tinham acontecido…")
    already agrees with 2 Dec and is unchanged.
- Re-rendered P4 SVG + both PDFs. Rendered strip confirmed in the
  actual PDFs (pdftotext p.4, print AND web) and by eye on the P4 card
  crop (`scratch-fix-pt-it-final-dec08/p4-strip.png`): Qua 02.12 Grêmio
  1 × 0 Mirassol; Sáb 05.12 Benfica 4 × 0 Nacional; Dom 06.12 now only
  the Copa do Brasil final.

## Changes (exact diff)

- `content56.py:234`: 1 line — key + note pluralised (see Defect 1).
- `content34.py:154-158`: strip rows — 2 rows re-dated + re-ordered
  (Grêmio row moved to Qua 02.12, Benfica row to Sáb 05.12).
- `2026-w51-pt-it.text.md` (re-exported with the FIX3 `export_text_fanout.py`,
  stub run — no SVG touched by the export): diff vs pre-fix is exactly
  the strip re-order/re-date + line 1229 Q98. No other line changed.
- No other source file touched. Core-pt untouched. No git, no index.json.

## Verification (all gates re-run after the fix)

- SHAs verified on disk BEFORE starting (brief table, 2026-12-09 00:30 UTC):
  text `bc224ea3…`, print `c2f6643c…`, web `7d81f36b…`, ABSTRACT `b7cc0193…`
  — all matched.
- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
  (run.py executed WITHOUT the render lock per the fix brief; the
  render lock was claimed only for `render.py` + `webpdf.py`, and
  released after verifying owner.txt was still self. Lock waited through
  pt-ja (00:33:37Z), pt-ko (00:39:00Z) and pt-fr (00:48:58Z) holders;
  claimed 00:59:56Z after the pt-fr holder's pid was verified dead and
  its release left an empty lock dir with no owner.txt; released
  ~01:03Z. Memory available at claim: 1174 MB, above the 500 MB gate.)
- SVG checks: P4 strip `Dom 06.12` ×1 (Copa only), `Qua 02.12` ×2,
  `Sáb 05.12` ×2; P6 `internações` ×1, word-bank singular `internação` ×1
  retained; P8 `internações` ×1; P8 Q150 `150. ✓ Testo modello sotto
  (100 parole)` intact.
- `p8.py compare` vs core-pt P8: **CLEAN**, missing=[] extra_count=0,
  **keydiff=[98]** (deliberate, see Defect 1).
- `freeze.py diff` core-pt vs edition: per-page multiset diff is the
  expected fan-out translation volume; on the touched pages exactly the
  intended strings — p4 added `Qua 02.12` ×1 / `Sáb 05.12` ×1, removed
  `Dom 06.12` ×2; p6 "internação" hits are only the translated
  word-bank gloss/bridge (core "ficar no hospital" → "restare in
  ospedale"), singular citation form retained.
- `occlusion_audit.py` (real run, selftest OK): **0 flags**.
- `pdftotext` print vs web: **byte-identical** (48,327 bytes).
- Q150 NOT regressed: `text.md:1333` still
  `150. ✓ Testo modello sotto (100 parole)`; P8 SVG still renders
  `150. ✓ Testo modello sotto (100 parole)`.

## Note — `gates_core.py` (NOT a regression)

Running the edition dir's `gates_core.py` reports 4 FAILURES:
`P1 VOL.8 + week dates`, `footer+page line 8/8`,
`P1 top-strip gap >= 40px`, `readers corner disclosure`. This script is
the CORE-pt self-check copied into the fan-out dir; its failing checks
expect Portuguese-reader furniture (e.g. `14 A 20 DE DEZEMBRO DE 2026`,
PT disclosure verbatim) while this edition is Italian-reader (P1 reads
`14–20 DICEMBRE 2026`, footers `Pagina N di 8`). None of the four
touches P4, P6, Q98 or any string changed by this fix (P1/P7 sources
untouched; footers come from unchanged furniture). Pre-existing by
design, not caused by this fix; the brief's required gates above are
all green.

## SHAs after the fix

- `2026-w51-pt-it.text.md`: `5d6bdf8d820eb4774281a98b35d9e587ee889fadd2adde9932e11cd4fbc8897e`, 51,002 bytes (was 50,999; +3)
- `Lucerna-VOL8.pdf` (print): `53794860bb99dab15341f70c3cafd45056515210399150491ca4319b436b1931`, 9,426,714 bytes
- `Lucerna-VOL8.web.pdf`: `8eeb1ae4309606db9fde22691ba39d03f80c3ea156771592aa2aae2d337a7fd3`, 934,254 bytes (was 934,257; −3)
- `ABSTRACT.txt`: `b7cc01931b22880da7c29920037baeef818683f4472ea09fbb7a2d8738bd3dac`, 332 bytes — UNCHANGED

Pre-fix copies + SHAs in
`hidden_files/w51/scratch-fix-pt-it-final-dec08/` (`*.before`,
`text-before-fix.md`, `sha-before.txt`, `sha-after.txt`, `export-run.log`,
`run-after-fix.log`, `render-after-fix.log`, `webpdf-after-fix.log`,
`p8-compare.log/.json`, `freeze-diff.log/.json`, `occlusion.log/.json`,
`p4-strip.png`, `print.txt`, `web.txt`).

## Status

- Fix complete. Edition NOT re-published by this fix (no git, no publish,
  no weekly-direct touched). A fresh full proofreading round (SOP §8.4,
  round R4) is still required before this edition may publish.
