# Fix round 3 — 2026-w53-es-it

Date: 2026-12-21. Fixer round after independent proofread round 2
(proofread-round2-independent.md, NOT FINAL, 2 findings), per
coordinator ruling. No git, no publish, index.json untouched, no
other edition or core touched. Not self-certified FINAL; a fresh
full independent proofread round is required (SOP §8.4).

## Pre-check

Four SHA re-computed before any change, all matched the dispatch
exactly: text 51,891 B 9d66e7a4…, print 544,595 B cd7f2f39…,
web 296,839 B 48eca7f8…, ABSTRACT 314 B 60377f5a….

## Changes (exactly two, explanation layer only)

1. P8 answer note 88 (content56.py): "detto di un agricoltore" ->
   "detto da un agricoltore". Full note: "Prezzo all'origine: detto
   da un agricoltore, non media ufficiale".
2. P8 answer note 148 (content8.py): "¿dónde está la plaza? =
   dov'è la piazza?" -> "¿dónde está la Puerta del Sol? = dov'è la
   Puerta del Sol (la piazza)?" (matches stem/key A; core-es
   untouched, in-map fix).

Applied via exec Python replace script with count assertions
(each old string count=1 before, 0 after; each new string 1 after).
No other content changed: registry diff vs the round2 registry is
exactly the two note lines; P1–P7 SVG are byte-identical to the
round2 build, only P8 SVG changed
(141cdf7316d04f9c182b8faee954e6b854e28535e80abb30666eff1697be1100).
Spanish core layer frozen, untouched.

## Rebuild / re-render

run.py TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE (P8-keys flow
ended y=2533, bottom 2560; note 148 wraps to two lines) ->
dump_reg.py (TOTAL 150) -> checks.py PASS -> export text ->
render under render lock (atomic mkdir, owner
"es-it fix-round3 pid=43170 2026-12-21T17:40:56Z", available
1,656 MB, rc=0, own lock released; no other holder's lock touched):
cards PNG, print PDF raw 2,367,661 B, webpdf web PDF raw 700,263 B,
flate_to_jpeg q80 on both in place (4 images swapped each).
Flate verification in scratch under a second own lock
(avail 1,337 MB, released): pdftotext raw vs flated byte-identical
for both PDFs (52,969 B); max mean-abs render diff at 72 dpi
print 0.000138, web 0.000142 (gate ≤0.0005).

## Gates (all re-run)

- freeze.py diff core-es vs edition: added CJK 8, all U+3000
  (1 per page); added Latin strings 457 (Italian explanation layer
  + re-wrapped fragments; +1 vs round2 from note 148's extra line).
- p8.py extract 150/150; compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138].
- occlusion_audit: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0.
- boxtitle_check: 48 titles, 303 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep: 38 boxes, 152 candidates, 0 SPILL, 152 OBSERVE
  (adjacent-column/head texts, as in core).
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 mismatch 0,
  CJK visible 0; font minima P1/P3/P5/P7 11.62pt, P2/P4/P6 12.75pt,
  P8 10.12pt. pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web byte-identical plain (52,969 B each) and
  -layout (118,149 B each). Both PDFs 8 pages, 1462.5x2025 pt.
- pdffonts: print Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK SC subsets, all embedded/subset/unicode; web Lucerna*
  renamed subsets, same coverage.
- 8 cards inspected visually one by one: no overflow, overlap,
  footer intrusion or caption/image mismatch; P8 notes 88 and 148
  read correctly in place; lowest answer baseline y=2535.6,
  footer rule y=2596.

Scratch (logs/JSON):
/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-es-it/
(*-round3.log, freeze-diff-round3.json, registry-round3.tsv,
qc/ flate-check files).

## New four SHA

- text 2026-w53-es-it.text.md: 51,920 B, sha256
  b35287df147fdfb3b5913a0eb7a10a75948da8c0865968daee871745717fcafd
- print La-Lucerna-VOL10-es-it.pdf: 544,612 B, sha256
  7c27e4360b19fc890aa60264cebbe3a00931870a12f6989664f247ce91a1e34c
- web La-Lucerna-VOL10-es-it-web.pdf: 296,868 B, sha256
  6a968303dd61445ef065c380c3051c4281a0e04ae6a1c9b7634cc409564f9352
- ABSTRACT.txt: 314 B, sha256
  60377f5aa411c853f0ac02ceecb9fba14344276befdbdf834ac265f3049e87e4
  (unchanged)
