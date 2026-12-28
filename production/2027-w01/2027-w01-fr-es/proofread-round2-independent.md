FINAL
# Proofread round 2 — independent (2027-w01-fr-es, VOL.11, 2027-01-04–2027-01-10)

Independent full proofread per brief-proofreader.md + SOP.md (weekly-direct).
Core: core-fr FINAL round3, text sha256
6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 (recomputed, matches).
Zero findings this round, subject to the adjudications below.

## Adjudications applied (dispatch)
- TO-FILL 9 markers are by design, pending their dates, and do not block FINAL;
  re-proofread after filling. Locations/dates verified against KIT list:
  P2 Dry January bilan [TO-FILL 2027-02-01]; P3 cinema first-weekend entries
  [TO-FILL 2027-01-11]; P4 Clermont/Red Star place [TO-FILL 2027-01-08],
  weekend results [TO-FILL 2027-01-10], Ligue 1 15e j. + Top 14 14e j.
  [TO-FILL 2027-01-03]; P5 Clermont/Red Star place [TO-FILL 2027-01-08];
  P6 budget decision/promulgation [TO-FILL 2027-01-21] ×2 (article + calendar);
  P8 cloze repeats weekend-results [TO-FILL 2027-01-03]. Count: text.md 9,
  pdftotext print 9. None filled, none extra.
- fr p8 printed notes 121/150 is the PRINT_NOTES design, not a defect;
  web q90 JPEG passthrough is not a defect.

## Four SHA recomputed (all match dispatch/KIT)
- 2027-w01-fr-es.text.md 48,932 B
  1ad2bbfbe712aad759eabf57ee73b399cef60268b9efb7bb11ad11fe53a70cab
- La-Lucerna-VOL11-fr-es.pdf 646,048 B
  617a69b427a22e064366982e11482c0cab3b13f17387fdeb40b1e9ca80243d32
- La-Lucerna-VOL11-fr-es.web.pdf 336,984 B
  101d03afa4a1471d5079aaead075fd2ad553cb8c764dffb11da25d10660e72bb
- ABSTRACT.txt 509 B, single line, no ASCII double quotes, Spanish native
  a3b24ee5e98b7de4e160042cfd4ae7c095a2756487d0f132a690eba13782dc82

## Full-text proofread
- All visible text read page by page (text.md + 8 cards): French core layer
  spelling/accents/agreement/conjugation/punctuation clean; no repeated-word
  or truncation defects (adjacent-repeat scan hits are option labels/echoes
  in answer notes only).
- Core layer untouched: content12/34/56/7/8.py, bslib4.py, run.py,
  dump_reg.py byte-identical to core-fr (cmp); svglib.py differs only
  _D5_READER cjk→latin; render.py only docstring + print PDF name.
- Spanish explanation layer fully Spanish, no residual French explanation
  (French retained only as core text, gloss headwords, captions/credits per
  SOP §6, and frozen reformulation stems); gloss terms occur in the body/
  sidebars of their pages (rentrée/soldes/arrêté/prolongés/Épiphanie/galette;
  prix barré/comparer/zone/passe Navigo/Smic/défi; frangipane/fève/couronne/
  sortie/premier roman; petit poucet/derby/journée/essai/en clair/classement;
  monde ouvert/mercato/gratuit/résolution; Conseil constitutionnel/
  promulgation/en vigueur/barème/sondage; saison/reprise/trêve).
  Spanish spelling/accents/agreement checked incl. furniture
  (SEMANARIO FRANCÉS VOL.11, TEXTO EN FRANCÉS / EXPLICACIONES EN ESPAÑOL,
  Página n de 8, N.º 11), badge pairing visible on P1 and in every footer.
- All 150 answers re-derived against stems/articles/charts; numbering
  1–150 continuous, no gaps/dupes (parsed answer block: 150 entries);
  directory page/level badges and cross-references (pages 2–8) correct.
  Arithmetic spot-verified: soldes 6 Jan–9 Feb = five weeks, Lorraine/
  Guadeloupe 2 Jan–5 Feb, online ends four days after Lorraine shops;
  zones C/A/B five/six/seven weeks of classes from 4 Jan.
- Dates/weekdays verified with TZ='Europe/Paris' date -d: 2027-01-02 Sat,
  01-03 Sun, 01-04 Mon, 01-06 Wed, 01-08 Fri, 01-09 Sat, 01-10 Sun,
  01-15 Fri, 01-17 Sun, 01-21 Thu, 02-01 Mon, 02-05 Fri, 02-09 Tue,
  04-11 Sun, 04-25 Sun — all as printed. Facts consistent with trend-fr.md
  and the FINAL core (rentrée, soldes arrêté 22 Dec five weeks, Épiphanie,
  cinema/books 6–7 Jan, Coupe/Champions Cup 8–10 Jan, budget Conseil
  deadline 21 Jan, présidentielle 11/25 Apr, polls Harris 2 059 / Ifop 1 605).
- Promises: W53 rentrée/soldes (Lorraine corrected to 2 Jan, five weeks)
  delivered P1/P2/P6; reader mail honestly disclosed as rédaction example,
  no invented letter, carried to VOL.12 (P7); next-week preview present.
- 8 cards viewed: no overflow, overlap, footer intrusion or tofu; images
  match captions/credits (Galeries Lafayette CC0 Joe deSousa P1; Serre
  Chevalier public domain P2; galette CC0 Syced P3; Concarneau port public
  domain Paul Géniaux P4).

## Mechanical gates rerun (scratch-proof-fr-es-r2)
- occlusion_audit: selftest 6 classes fired; 0 flags.
- boxtitle_check: 38 titles, 288 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep: 33 boxes, 0 SPILL / 110 OBSERVE.
- p8.py compare core→edition: CLEAN, noted 121/121 (of 150, PRINT_NOTES
  design), missing=[] extra=0 uncertain=[] keydiff=[150] (translated
  writing label only).
- freeze.py baseline (core, scratch copy): 8/8 SVGs byte-identical,
  core integrity re-hash unchanged.
- freeze.py diff core→edition: added CJK = 16 chars, all U+3000 fullwidth
  furniture separators, no CJK glyphs; removed strings are the French
  explanation layer only.
- pdftotext print vs web byte-identical (49,504 B each); both PDFs 8 pages,
  1462.5×2025 pt; web fonts embedded subsets (Newsreader, UnifrakturMaguntia,
  Noto Sans/Serif CJK SC for separators, DejaVu Sans), reader layer Latin.

Not published, no git operations.
