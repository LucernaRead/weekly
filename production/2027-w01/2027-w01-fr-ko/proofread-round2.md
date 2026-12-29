FINAL — 2027-w01-fr-ko (VOL.11) independent proofread round 2: zero findings.

## Scope (full, no sampling)
- Read SOP + proofreader brief + WEEKLY-KIT + round1 + trend-fr; read all
  visible text (text.md, 8 pages) and all 309 expl.py values against core-fr.
- Core layer frozen: content12/34/56/7/8.py, bslib4.py, run.py, dump_reg.py
  cmp-identical to core-fr; core text SHA 6eb84939…dd11 recomputed, matches. Only expl.py (309/309 keys, 23 unchanged by design: note_wrap, 9 French box
  heads, 5 frozen stems, arrows/never-notes, 2 fixtures, Bonne rentrée !),
  KR svglib and render.py output name differ.
- Korean layer: native 해요체 throughout, no residual French explanation
  beyond designed heads/captions/stems; gloss headwords 36/36 present in
  core French; digit audit per key — all differences explained (month
  numbers added, 21 h→밤 9시, spelled-out numbers); Hanja 0; no internal
  labels (week code/slug/SOP/lint/scratch grep 0). Badge P1, footer pairing every page.
- Answers: all 150 re-derived against stems/articles/chart; registry vs
  core differs only in 142 notes + #150 writing key; n 1–150 continuous,
  pages 10/15/18/18/17/18/12/42, levels A2 50 / B1 76 / B2 24; writing
  model 84 words (80–100). No answer depends on a TO-FILL.
- Facts/dates: TZ='Europe/Paris' date -d verified 18/19/21/22/23 Dec 2026
  and 1–10, 15, 21, 28 Jan, 1/5/6/9/13/20 Feb, 11/25 Apr 2027 weekdays —
  all match print and trend-fr (rentrée 4, soldes 6 five weeks to 9 Feb,
  Lorraine/Guadeloupe 2, Épiphanie 6, Coupe/Champions Cup 8–10, budget
  Conseil deadline 21 Jan, présidentielle 11/25 Apr). Promises from W53
  (rentrée, corrected soldes, Ligue 1 TO-FILL, disclosed rédaction example
  courrier, no invented letter) all honoured.
- TO-FILL: 9 verbatim in text.md/print/web, matching KIT list (adjudicated
  design, non-blocking). p8 noted 121/150 both sides (PRINT_NOTES design).

## Gates re-run independently
- Scratch rebuild: run.py TOTAL 150, zero warnings; 8 SVGs byte-identical to shipped.
- occlusion_audit: 0 flags, NEW vs core 0 (selftest fired).
- boxtitle_check: 52 titles, 637 body lines, 0 DEFECT/OBSERVE/marginal.
- p8.py compare: CLEAN, 121=121, missing=[] extra=0, keydiff=[150].
- freeze.py diff: added CJK 2,820 (Korean layer, adjudicated), Latin 276 fragments.
- pdftotext print = web byte-identical, 49,853 B each; 8 pages both.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Sans/Serif
  CJK KR only (no SC/TC/JP), embedded/subset/unicode yes.
- 8 cards viewed in full: no overflow, overlap, footer intrusion or tofu;
  4 images match captions/credits (Galeries Lafayette CC0 Joe deSousa,
  Serre Chevalier public domain, galette CC0 Syced, Concarneau public
  domain Paul Géniaux); KR glyphs correct.

## Four SHA recomputed (match dispatch and KIT)
- text dba58d5ef7362f0824299390b1e6b0fedb0e6063b1816c2509a84861b1b1a555 / 49,862 B
- print d462bf7b2d4304f00309e4ef0d927ff52379c93ea3e238ddf4bb64632d12a8e7 / 679,477 B
- web 35ea824c412c589f27ad61d986db03fc2000b495d23c89e98886fc530cb25f06 / 653,687 B
- ABSTRACT 72e8922e19221985102e5c9b01c01c1b7779c9b38fff0b29e224b0b0b0b17e74 / 430 B
  (single line, Korean, no ASCII double quotes, facts match issue)

No files changed except this report; no git operations.
