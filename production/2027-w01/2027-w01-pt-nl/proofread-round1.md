# Proofread round 1 (builder self-check, NOT FINAL) — 2027-w01-pt-nl

Scope: all 8 cards viewed one by one; full text.md read; 150 answer
notes checked against registry/questions; furniture/badge/footer on
every page; gloss headwords occur in body; captions match images and
credits; weekdays rechecked with `date -d` (4 Mon … 10 Sun, 11 Mon,
18 Mon, 1 Feb Mon); arithmetic 51,79+48,21=100,00, difference 3,58.

Findings during build (fixed, re-rendered, gates re-run):
1. P4-main FLOW OVERFLOW (Dutch gloss too long) — gloss shortened;
   ends y=1099/1105.
2. P8-keys FLOW OVERFLOW (2589/2560) — 17 answer notes shortened,
   presens terminology; ends y=2491/2560.

Final pass: no overflow/overlap/footer intrusion/clipped caption on
any card; pairing badge visible on P1, footer pairing ×8; Dutch
explanation layer throughout, Portuguese core unchanged (freeze diff
adjudicated: only explanation strings + 1× U+3000); English-residue
grep 0; TO-FILL 14 verbatim, no exercise depends on them.

Conclusion: builder self-check clean. NOT FINAL — independent
proofreading round required before any publication.
