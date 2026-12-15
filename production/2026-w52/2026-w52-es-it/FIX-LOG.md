# FIX-LOG — 2026-W52 es-it (VOL.9), round-2 independent proofread fixes

Fixer pass after `proofread-round2-independent.md` (NOT FINAL, 6 findings).
Spanish core frozen, untouched; only the Italian explanation layer changed.
No insert/commit/push; `weekly-direct` not touched. TO-FILL 10 verbatim, unfilled.

## Pre-fix identity (recomputed, matched assignment)

- text `ef8398c245a45ff696074753ed5e22805918ba7939a3608828151a0ed4d82725` 53,735 B
- print `1aa38249d13e49f37aa7424fd18684cc520f5ba8f326727bf79fefe08306cb5f` 461,082 B
- web `fab909e9a8296f0d59f73c2cee226526feb65108383547efb10e69745145cacd` 277,941 B
- ABSTRACT `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110` 239 B
- Core four SHA re-verified against the frozen values in WEEKLY-KIT.md.

## Mandatory fixes (6 findings, 8 printed sites)

1. Note 29: `Prima dello spot: 6 novembre` → `Debutto dello spot: 6 novembre`.
2. P7 golden-sentence gloss: `Per presiedere al primo voto servono 176 voti…`
   → `Per presiedere al primo scrutinio servono 176 voti…` (matches P6 box).
3. Note 79: `56% pensa all'usato, contro 54% nel 2025`
   → `56% pensa di regalare usato, contro 54% nel 2025` (object `regalare` restored).
4. Note 82 + P5 box: `va ancora in negozio` → `va ancora in negozio fisico`
   (physical-vs-online contrast restored, both sites).
5. Note 92: `Gruppi parlamentari entro cinque giorni`
   → `Gruppi parlamentari entro cinque giorni dalla costituzione` (anchor restored).
6. P1 gloss + note 145: `el décimo, biglietto` → `el décimo, decimo del biglietto intero`;
   `un décimo = un biglietto della lotteria` → `un décimo = un decimo del biglietto intero`.

## Same-class sweep (shortened gloss dropping a qualifier, whole layer)

Full core↔edition text diff re-read; all `prima/primo` strings checked
(`prima pagina`, `prima uscita`, `primo scrutinio` ×2, `IN PRIMO PIANO`,
`Il tempo prima` ×2 — all correct, unchanged). Additional fixes:

- `biglietto` used for `décimo` (term qualifier): P1 prizes box
  `(400.000 euro a biglietto)` → `(per décimo)`; P1 figures box
  `(20 euro a biglietto)` → `(a décimo)`; note 146 `20 euro a biglietto` → `20 euro a décimo`.
  (Box shortenings also reclaim the line the longer P1 décimo gloss added;
  an intermediate build overflowed P1-headline, final flow 1715/1828, zero warnings.)
- P5 boxes (round-2 observations, fixed): `idee dai social` → `18–24 anni, idee dai social`;
  `IA in qualche fase` → `IA in qualche fase dell'acquisto`;
  `budget medio` → `budget medio dei giovani`;
  `abiti e accessori` → `regalerà abiti o accessori`.
- P2 sample box: `(campione di sette città, fine novembre)`
  → `(campione di sette città, fine novembre, non nazionale)`.
- Note 13 dropped subject: `Per la maggior parte, ultimo giorno martedì 22`
  → `La maggior parte delle scuole chiude martedì 22`.
- P4 gloss term: `la jornada, la giornata` → `la jornada, la giornata di campionato`.

All edits applied by count-verified two-phase scripts (18 + 3 replacements,
each old string counted exactly 1 in its file before any write).

## Rebuild / render / gates

- `run.py`: TOTAL 150, MODELO 89 words, 0 FLOW OVERFLOW / HEAD TOO WIDE.
  Flows: P1-headline 1715/1828, P1-quiz 2491/2560, P2-feature 1484/1540,
  P3-main 1524/1560, P4-main 1039/1080, P5-main 1293/1560, P6-main 1395/1540,
  P7 a2 1414 / b1 1477 / b2 1605 (bottom 1850), P8-ex 1054/1252, P8-keys 2518/2560.
- Text re-exported from SVG visible text in source order (exporter verified
  byte-identical against the pre-fix text before use).
- Render under `/home/hatch/workspace/weekly-git/tools/render.lock.d`
  (atomic mkdir claim, owner.txt, foreground tight polling, only own lock
  released; available 675 MB ≥ 500 MB at claim). 8 cards re-rendered;
  print raw 1,038,151 B → q80 461,262 B; web raw 415,392 B → q80 278,121 B.
  Image streams swapped 3 + 3, already-JPEG 0, skipped 0.
  q85 was pre-authorized if needed; not needed: q80 page-area-weighted render
  difference print max 0.000218 (P1), web max 0.000429 (P1, includes
  downscale-filter mismatch) — both ≤ 0.0005.
- `checks.py` PASS: 8 SVGs, badge ×1, footer ×8, TO-FILL 10, CJK ideographs 0.
- `occlusion_audit.py`: selftest OK, 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 47 titles, 329 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 38 boxes, 164 candidates, 0 SPILL, 164 OBSERVE.
- `p8.py compare` vs core: CLEAN, 150/150 noted, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] (designed Italian translation keys).
- `freeze.py diff` core vs edition: added CJK 14 (all U+3000), added Latin 472.
- PDFs: print and web both 8 pages, 1462.5×2025 pts; `pdftotext` print vs web
  byte-identical (54,773 B each), `-layout` also byte-identical.
- TO-FILL 10 present verbatim; 29-N wording verbatim, no party seats as official.
- All 8 cards visually inspected after re-render: fixes visible on P1/P2/P4/P5/P7/P8
  (notes 13/29/79/82/92/145/146), no overlap, clipping, or footer intrusion.

## Post-fix artifacts (SHA-256 / bytes)

- `2026-w52-es-it.text.md`
  `a32f37b6d727ce31f3d3f72eeb28da176297eedfdc2f938982bb3d3d60caf3e5` 53,859 B
- `La-Lucerna-VOL9-es-it.pdf` (print)
  `240a1eb1499bc9055dc97f08d5d0a51eedd930d17738c52fcae172ff12ba3a8a` 461,262 B
- `La-Lucerna-VOL9-es-it-web.pdf` (web)
  `cf32af22a964888a16c1886e6ab843fbce94d3bfa772b190b4b33c36402fe09a` 278,121 B
- `ABSTRACT.txt` (unchanged)
  `a17a541ffe1f6494189c6624c13568425bc673a5fd6e290886c5859e8754c110` 239 B

Status: fixed + self-checked; NOT self-certified FINAL — a fresh full
independent proofread round is still required.
