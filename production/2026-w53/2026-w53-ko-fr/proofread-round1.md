# Proofread round 1 — 2026-w53-ko-fr (builder self-proofread, NOT FINAL)

Date: 2026-12-22. Builder self-proofread only; a fresh full independent
round is still required before any FINAL verdict. This file does not
certify FINAL.

## Method
Read text.md French explanation layer in full against core-ko (Chinese
explanation) and the Korean frozen text; checked all 150 answer notes
against stems/core facts; viewed all 8 cards; ran mechanical gates
(freeze, p8, occlusion, boxtitle, spill, check_core, check_gloss);
verified dates/weekdays, TO-FILL count, leakage and internal-semantics
greps, pdftotext print/web identity, fonts.

## Findings and fixes (all fixed, rebuilt, gates re-run)
1. First build: P5 feature flow overflow (1703/1560) and P8 keys
   overflow (2569/2540) from longer French glosses/notes. Shortened
   P2–P6 glosses and long answer notes (qualifiers kept: consultations
   externes denominator, selon l'annonce ticket prices, Alpha Sheep
   authors' outlook, ministry crowd attribution). Final flows:
   P5 1550/1560, P8 keys 2502/2540, zero warnings.
2. Boxtitle 4 DEFECT (P1 "La semaine en chiffres", P2 "Heures du lever
   du soleil" / "Les rendez-vous de minuit", P7 "La structure de la
   semaine") + 1 occlusion TEXTX on P1. Shortened to "En chiffres",
   "Lever du soleil", "À minuit", "Structure". Re-run: boxtitle
   0 DEFECT, occlusion 0 flags.
3. Gloss accuracy restored after shortening where margin allowed:
   행사 événement, 떡국 soupe de tteok, 평년 année normale
   (P2 feature 1535/1540, within bound).
4. text.md: removed slug/internal export line in edition textmd.py;
   internal-semantics grep (standalone serif/sans, colour values,
   font names, build-log fragments) = 0. Matching/cloze stems remain
   Korean; 8 P7 quote page sources and TOC page numbers present.

## Checks with no findings
- Korean core byte-identical except Q137–139 French keys and Q140
  French stem (FR→KO, flagged in KIT).
- Answer notes: numbers/dates match core (33, 7:31, 37/44 groups,
  28,000, 10,700, 10%/5%, 48.6/20.1 per 1,000 outpatient
  consultations, 1,580, chart 210k/115k/30k/95k/430k).
- Glosses: check_core/check_gloss fails 0; gloss words occur in
  their articles; P7 quotes 8/8 verbatim with French translations.
- ABSTRACT French single line, no ASCII double quotes, framework
  "150 exercices à partir des thèmes de cette semaine", facts match.
- TO-FILL 14, wording unchanged; Han ideographs 0; leakage 0.
- 8 cards viewed: no overflow, overlap, truncation, footer intrusion.

## Conclusion
Self-proofread complete, zero remaining findings known to builder.
NOT FINAL — independent proofread required.
