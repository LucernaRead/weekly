# FIX-LOG — W52 ja-en VOL.9 (round2 fixes, takeover completion)

Date: 2026-12-14. Fixes for the 2 English-layer defects in
PROOFREAD-round2.md. Predecessor fixer applied the two source edits,
regenerated SVG and ran SVG gates, then was killed by a restart drain
before re-rendering; this takeover verified that state against the
pre-fix SHA, kept the edits, re-rendered and re-ran all gates.
Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fix-ja-en-r3/

## Fixes (English layer only; Japanese core frozen)

1. P1 trend-box footer (content12.py): `Sources in each article; not
   exact.` -> `Sources and dates in each article; figures not exact.`
   (p.text -> p.para wrap, width gw-44; wraps to 2 lines inside the
   cream box, baselines y=1254 / 1279.65, box bottom 1290.)
2. P8 answer note 96 (content56.py): `4,144 known by April 2027` ->
   `4,144 rises known through April 2027` (までに bounds the rises,
   not the knowing).

Same-class scan (modal/range weakening, example mistranslation,
deadline semantics, first-time vs order, same-string mapping):
English literals with by/through/until/before/after/first/only/must/
should/may/about/over/each checked against the Japanese/Chinese
layer — clean (note 19 `Post cards by 27 December`, P7 `please do …
by …`, `Roppongi lights until 25 Dec`, `over 30 million`, `about
570,000 lights`, `7 first-time acts`, `first in line for 2027
Worlds`, editor's-example line all correct). Map pairs: no
same-source divergent mapping. No further defects found.

TO-FILL 5 verbatim unchanged. Core-ja untouched (four SHA re-verified
identical to dispatch at start and end).

## Re-render

Render lock /home/hatch/workspace/weekly-git/tools/render.lock.d
acquired atomically 17:32:31 UTC (owner.txt w52-ja-en-fix-takeover,
MemAvailable 1,149 MB; 2,014 MB before webpdf), released 17:50:12 UTC,
only own lock removed. render.py (8 cards 1950x2700 + raw print) ->
tools/webpdf.py -> print: tools/jpeg_passthrough.py +
tools/font_dedup.py; web: tools/flate_to_jpeg.py --quality 80.

## Gates (all re-run on the fixed build)

- run.py TOTAL 150 (10/18/18/18/18/18/12/38), zero warnings
  (predecessor run on the same source; SVG p2-p7 byte-identical to
  pre-fix, only p1/p8 changed).
- p8.py compare: CLEAN, 150/150 noted both sides, keydiff
  [137, 138, 139, 140] (English translation keys, expected).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 35 titles, 442 body lines, 0 DEFECT.
- spill_sweep: 0 SPILL (122 OBSERVE).
- freeze diff vs core-ja: added CJK 14 (quoted core vocabulary +
  furniture spaces, as adjudicated in WEEKLY-KIT), added Latin 401.
- ja-core-checks: PHRASE=1 each, kinsoku [], TO-FILL=5, VOL.9=10,
  VOL.8=0.
- pdftotext print = web byte-identical, 51,355 B each (pre-fix
  51,326 B); text diff vs pre-fix is exactly the 2 fixed strings.
  Text export 2026-w52-ja-en.text.md byte-identical to pre-fix
  (neither string is in the export).
- Web q80 render diff vs web-raw (72 dpi mean abs): 0.000069
  <= 0.0005, q80 kept (no q85 needed). Final vs pre-fix render diff:
  print and web both mean 0.000027, only P1/P8 differ, P2-P7 0.
- pdffonts print + web: Noto Sans/Serif CJK JP + Newsreader +
  UnifrakturMaguntia only, no SC face. 8 pages both.
- All 8 cards viewed full-size: P1 footer wraps inside its box, P8
  note 96 reads `4,144 rises known through April 2027`; no overflow,
  overlap, or residual defect on any page.

## Deliverables SHA-256 (post-fix)

- `2026-w52-ja-en.text.md` 38,468 B (unchanged)
  `0d469708bbf3c8b82709473032b711dc15667ee51727d51206fd8a82c95f3acd`
- `Lucerna-VOL9-JA-EN.pdf` 702,898 B
  `68ee8c9c1747be1f9e0b284e1e4306bdf99313d3bd258273b01ec1cba6eae8a1`
- `Lucerna-VOL9-JA-EN-web.pdf` 1,347,028 B
  `47cceb6186e2f20852de721604b63ee951ea7ca573f7262e84ac0667873e0cd1`
- `ABSTRACT.txt` 307 B (unchanged)
  `881f7fe4fed0c0f7b3859fba28516bfebff7f96a7e9b2c56bfc8ac8a56a9d44a`

Pre-fix print `5ed6ec2f…caf075` 702,866 B / web `367f1c4e…48708`
1,346,994 B superseded. No insert/commit/push by this fixer;
independent re-proofread of P1/P8 + gates still required for FINAL.
