# Proofread round 1 — 2027-w01-fr-ru (builder self-check, NOT FINAL)

Scope: full visible text read (text.md + 8 cards), all 309 explanation strings read
in Russian, registry diffed against core, all mechanical gates run. Core French
layer frozen (freeze baseline 8/8, content files byte-identical except the
layout-only badge_opt size in content8.py).

Checks:
- Russian explanation layer: furniture/badge/footer pairing visible P1 and every
  page footer; gloss terms all occur in the French body (g1–g6, mots lists);
  dates/weekdays verified with date -d (4 Jan Mon … 10 Jan Sun, 9 Feb Tue,
  11/25 Apr Sun); Russian date/time forms (4 января, 8:00, 21:00) in notes,
  French fill-in tokens kept verbatim in bridge instructions.
- Answers: registry vs core differs only in note fields (141) and #150 writing
  key; stems/keys identical; p8 compare CLEAN 121/150 both (PRINT_NOTES design).
- TO-FILL: 9 markers preserved verbatim (text.md / print / web), none filled.
- Gates: run TOTAL 150 zero warnings; freeze baseline 8/8, diff added CJK 22 all
  U+3000; occlusion 0; boxtitle 0 DEFECT; spill 0; pdftotext print=web
  byte-identical 56,708 B; render diff print 0.000164 / web 0.000303.
- 8 cards viewed: no overflow, overlap, footer intrusion or tofu; images credited.

Fixes during build: g6 gloss shortened (P6 overflow), dates3_note shortened
(spill), mots_tennis/mots_photo lines shortened (boxtitle), bridge_dialogue5
shortened, badge_opt 19.5→19 (P8 dialogue occlusion), bridge_micro4 tokens
restored to French forms (20 h 45 …). Rebuilt and re-gated after each fix;
final round zero findings in this self-check.

Not FINAL — awaiting independent proofread.
