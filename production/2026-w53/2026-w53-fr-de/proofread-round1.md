# Proofread round 1 — builder self-check, 2026-w53-fr-de (not FINAL)

Scope: full visible text read page by page on the 8 cards + text.md; German
explanation layer checked against the frozen French core; all 150 keys checked
against stems via registry diff vs core (only 138 note fields + #150 writing key
differ, every answer key identical); gloss head terms checked against body text;
dates/weekdays verified with TZ='Europe/Paris' date -d; TO-FILL counted (14 in
text.md, 14 in print pdftotext); images/credits as core.

Findings during build, all fixed and re-rendered/re-gated:
1. HEAD TOO WIDE ×2 (head_comp6, head_outils) — shortened; run.py then zero warnings.
2. boxtitle DEFECT ×2 (P4 head_asuivre, P5 mots_photo first line) — shortened;
   boxtitle then 0 DEFECT / 0 OBSERVE / 0 marginal.

Final self-check round: no overflow, overlap, footer intrusion, clipped German,
tofu, or leftover French explanation strings found on the 8 cards; badge pairing
visible P1, footer pairing on every page; P8 answers complete, min font 11.25 pt,
last answer baseline 1913.46 pt clear of the 1968 pt footer.

This is the builder's own check only — not a FINAL certification. A full
independent proofread round is still required before publication.
