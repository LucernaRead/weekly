# Proofread round 1 — builder self-check (not FINAL)

2027-w01-fr-es, VOL.11, 2027-01-04–01-10. Full visible text read page by page
(text.md + 8 cards), all 150 keys re-derived against stems/articles, Spanish
explanation layer checked against the French core layer.

- Core layer untouched: content*.py/bslib4.py/run.py/dump_reg.py byte-identical to
  core-fr (cmp); registry differs only in note fields (142) and #150 key+note.
- Spanish layer: gloss terms all occur in the body (rentrée, soldes, arrêté,
  prolongés, Épiphanie, galette; prix barré, comparer, zone, passe Navigo, Smic,
  défi; frangipane, fève, couronne, sortie, premier roman; petit poucet, derby,
  journée, essai, en clair, classement; monde ouvert, mercato, gratuit, résolution;
  Conseil constitutionnel, promulgation, en vigueur, barème, sondage; saison,
  reprise, trêve). Furniture/badge/footer pairing visible, all Spanish.
- Fixes during self-check: mots_photo line shortened (boxtitle DEFECT);
  n_micro6a « Consejo requerido » → « Consejo consultado » (saisi). Rebuilt,
  gates rerun green, text.md re-exported.
- Dates/weekdays verified with TZ='Europe/Paris' date -d; TO-FILL 9 markers
  preserved verbatim, none filled.
- Mechanical gates: run.py TOTAL 150 zero warnings; freeze baseline 8/8, diff
  added CJK 16 (all U+3000); p8 CLEAN 121/121 keydiff=[150]; occlusion 0 flags;
  boxtitle 0 DEFECT; spill 0 SPILL; pdftotext print/web byte-identical.
- 8 cards viewed: no overflow, overlap, footer intrusion or tofu; images match
  captions/credits as core.

Self-check conclusion: zero remaining findings. Awaiting independent proofread;
this round does not certify FINAL.
