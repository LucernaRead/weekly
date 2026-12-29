# FIX-LOG — 2027-w01-fr-de round-2 fix (2026-12-28)

Source: proofread-round2-independent.md — NOT FINAL, 3 defects + 1 ambiguity, all German explanation layer. Core untouched (only expl.py edited; scratch SVG diff vs before.sha: only p2-vie.svg + p6-politique.svg changed, other 6 byte-identical).

Fixes (predecessor edits in expl.py, verified + completed by continuation agent after restart drain):
1. P2 ex. A instruction: "(Achtung auf Wochentag und Zahl)" -> "(Achten Sie auf Wochentag und Zahl)".
2. P2 HINWEIS: "comparer : zwei Preise ansehen vor dem Kauf" -> "comparer : sich zwei Preise vor dem Kauf ansehen".
3. P2 HINWEIS: "un défi : eine schwere Aufgabe zum Schaffen." -> "un défi : eine Herausforderung, die man schaffen muss."
4. Ambiguity adjudicated fixed, P6 HINWEIS: "le Conseil constitutionnel : er prüft die Verfassung" -> "prüft Gesetze an der Verfassung" (strict reading adopted over core-mirroring); to fit the box (variant 1 overflowed P6-deep), same gloss shortened: "en vigueur : gilt, wird angewendet" -> "wird angewendet", headwords "barème/sondage" -> "un barème/un sondage". Explanation layer only.

Rebuild: scratch run_build.py --steps run (TOTAL 150, A2 50/B1 76/B2 24, pages 10/15/18/18/17/18/12/42, zero FLOW OVERFLOW/HEAD TOO WIDE), svg p2/p6 installed, text.md re-exported. Render under render.lock.d (available 2088 MB >= 500): render.py + webpdf.py + flate_to_jpeg --quality 80 both PDFs.

Gates: occlusion_audit selftest OK, 0 flags, NEW vs core 0; boxtitle 38 titles/298 lines 0 DEFECT/0 OBSERVE/0 marginal; spill 33 boxes/112 candidates 0 SPILL; p8 compare CLEAN core 121 = edition 121, missing=[] extra=0 keydiff=[150] (121/150 PRINT_NOTES design, not a defect); freeze diff added CJK 19, all U+3000 separators. pdftotext print vs web byte-identical 49 827 B; both 8 pages 1462.5x2025 pt; fonts embedded+subset+ToUnicode. 8/8 cards viewed: no overflow/overlap/footer intrusion; fixes visible P2/P6. TO-FILL 9 retained.

## Four SHA256 (after fix)
- 2027-w01-fr-de.text.md — 49 238 B — 05a1741328700ac6c2a016db1c0634e78bbe18a1c201b81132869e8876674fe1
- La-Lucerna-VOL11-fr-de.pdf — 649 740 B — 4142add4cb42f1a77f2df7a91c6269af1c9e8dfe7580432c95e9a1c84f44f136
- La-Lucerna-VOL11-fr-de.web.pdf — 340 668 B — 6a4aa86d91799825d555396a389786dce8623529cc7434c1315ea5a81c37f0d4
- ABSTRACT.txt — 517 B — 752648d2748cf8476f1adc1840f1f203d9a84dbc70471df079fc17404f3f0075 (unchanged)

Scratch: /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w01/scratch-fix-fr-de-r2/ (before.sha, variant1/2.log, run2.log, gate logs, render.log). Ready for independent round 3. Not published; no git operation.
