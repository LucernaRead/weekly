# FIX log — 2026-w52-ko-nl round-2 independent proofread (NOT FINAL → fixed)

Date: 2026-12-14. Source: `proofread-round2-independent.md` (6 Dutch-layer
groups). Korean core frozen: TO-FILL 7 unchanged, 150 exercises, P8 set
equal, keydiff=[137,138,139], KR face only. No insert/commit/push.

## Fixes (count-verified script `fix_round2.py` in scratch; same-class sweep clean)

1. Q6/Q35 30주년: `30e editie` → `30-jarig jubileum`
   (Q6 `dit jaar 30-jarig jubileum`, content12.py; Q35 content34.py).
2. P7 reader note subject: `het voorbeeld schuift door naar VOL.10` →
   `de rubriek loopt door in VOL.10` (content7.py).
3. P5 next-week gloss: `eindejaarsseizoen` →
   `de eindejaarsprijsuitreikingen` (content56.py ×2, height calc + print).
4. 몰아보기: P7 quote → `… kijken velen thuis series in één keer uit.`;
   Q132 note → `하은 kijkt zondag thuis series in één keer uit.`
5. Q119 tense: `IJsbaan opent op 18 december` →
   `IJsbaan is op 18 december geopend.`
6. P3 당신은?: `Welk podium … zien?` → `Welk optreden … zien?`
   (content34.py ×2; 무대 gloss `podium` kept).

Same-class sweep over content*.py: no other `30e editie` / `voorbeeld
schuift` / `eindejaarsseizoen` / `Welk podium` / `IJsbaan opent` /
bare `thuis series.` remains.

## Rebuild / render

- run.py rc 0, TOTAL 150 (A2 50/B1 73/B2 27; pages 10/18/18/18/18/18/12/38),
  zero FLOW OVERFLOW / HEAD TOO WIDE / warnings; dump_reg + textmd
  (560 items, TO-FILL 7).
- Render lock `/home/hatch/workspace/weekly-git/tools/render.lock.d`:
  0.05s tight poll, MemAvailable ≥500MB gate, claimed
  2026-12-14T22:10:05Z at 882MB, released 22:18:42Z (own lock only).
- Print raw 7,573,630 B → flate_to_jpeg q80 + font_dedup 590,637 B;
  web raw 2,023,586 B → flate_to_jpeg q80 1,180,309 B.
  Raster mean-abs diff raw vs slimmed at 100dpi: print max 0.000083,
  web max 0.000278 (both ≤0.0005; q80 kept, no q85 needed).
- pdftotext print = web byte-identical 53,208 B; raw vs slimmed text
  byte-identical both. 8 pages, 1462.5×2025 pt both.
  pdffonts: Newsreader / Noto Serif·Sans CJK KR / UnifrakturMaguntia only.
- Cards P3/P5/P7/P8 viewed: fixes in place, no overflow/overlap/footer
  intrusion (P5 preview box grew one line cleanly).

## Mechanical gates (all rc 0)

- freeze.py diff: added CJK 90 (P7 15 / P8 75, Hangul quoted in Dutch
  notes, no Han) — adjudicated legitimate, unchanged from round 2.
- p8.py compare: CLEAN 150/150, missing=[] extra=0 keydiff=[137,138,139].
- occlusion_audit: 0 flags (selftest fired), NEW vs core 0.
- boxtitle_check: 102 titles, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 52 boxes, 0 SPILL (368 OBSERVE).
- check_core: gloss fails 0, P7 quotes 8/8 verbatim, orphan 0, dates ok.
- check_gloss: 3 misses (-부터/-까지/-이래 hyphen headwords, false positives).
- kern scan: 5 negative gaps, cross-column artefacts (as before).

## New four SHA

- text 40,851 B `c41861d01fc401b1d4566e531cd7b4d2c7f28da64897d9e459c430f27d4de4ab`
- print 590,637 B `811afadaa2422fa48faea1eca30735b59bde727e2dd5eab1a45acb37d50350e5`
- web 1,180,309 B `79fa96d965f9902d2f66b8a6f32704d6ce8d2433576924cee2e96341b5a8ea73`
- ABSTRACT 536 B `d01588fe9762d76cfe94480bf703415397cb694512aa1ac3119c325aa45841f1` (unchanged)

Next: fresh full independent proofreading round (coordinator dispatches).
Not final; no insert/commit/push.
