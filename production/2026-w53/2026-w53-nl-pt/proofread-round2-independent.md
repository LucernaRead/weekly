FINAL

# Independent proofread round 2 — 2026-w53-nl-pt (De Lucerna VOL.10)

Zero findings in a full independent round. Dutch core frozen; explanation
layer European Portuguese throughout. No edition files changed, nothing
published; only this report (and qc/p1-topstrip.png crop) written.

## Four SHA (recomputed, byte-identical to KIT, before and after)
- text 2026-w53-nl-pt.text.md 53,269 B fe91e5cb722866e96ba01996bea1f1ee43ee8a47ea3630f5d850d84a904199ed
- print De-Lucerna-VOL10.pdf 882,859 B 4d8a7b5be5b7cfbc7067d8ae402e43a6e22bb2a5dbb91f0ff81769e965486324
- web De-Lucerna-VOL10-web.pdf 471,579 B ff4714ae8084246de8c51c4973e91ce4db7ad62b3b9eaf001b05291edaaee9aa
- ABSTRACT.txt 572 B be05ab2460cdfb9017ddcdac19f80e83488089f827539b8bb2a09f9794c2d4ed
  (Portuguese, single line, no ASCII double quotes; VOL.10, A2–B2, 150.)

## Mechanical gates (self-run)
- freeze.py diff vs core-nl: added CJK 9, all U+3000 (2/1/1/1/1/1/1/1 per
  page), no added CJK letters; added Latin 449 strings = Portuguese layer.
  Dutch body zero drift. CJK letters in .text.md: 0.
- p8.py compare: CLEAN, 150/150 noted both, missing=[], extra=0,
  keydiff=[137, 138] (sanctioned Portuguese translation keys); note-set
  equality holds.
- Answers three-way (core registry vs edition registry vs P8 printed keys,
  dump_reg.py + p8 extract): n/page/level 150/150 identical; registry
  keydiff [137, 138, 150] sanctioned only (139/140 Portuguese stems, Dutch
  keys frozen verbatim); printed vs registry 149/150 verbatim + 150 printed
  ✓ for the open writing task (model 90 words, recounted). Levels
  A2 46 / B1 72 / B2 32; pages 10/18/18/18/18/18/12/38. Notes identical to
  core only 87, 105, 106, 107 (language-neutral: "30 + 15 = 45",
  "wij + mogen", "je + moet", "de burgemeester + kan"). All 150 answers
  rechecked against stems/text/chart (incl. 98−10=88, 30+15=45, 9 songs).
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 25 titles, 235 body lines, 0 DEFECT / 0 OBSERVE.
- spill_sweep: 26 boxes, 0 SPILL, 67 OBSERVE (adjacent-column furniture).
- pdf_edge_scan (print): 8 pages, 0 TOUCH, 0 NEAR.
- style_check: 8 pages, paper #fbfaf6, P8 min font 10.12 pt, badges 144
  (A2 43/B1 72/B2 29, fill matches level, Latin-only), CJK visible 0;
  non-palette fills are chart colours, fill set byte-identical to core.
- pdftotext print == web byte-identical, 53,973 B each; both 8 pages,
  1462.5×2025 pt; pdffonts web all embedded with ToUnicode.
- .text.md internal-semantics grep, all classes 0: serif/sans standalone
  lines, serif/sans words, colour codes, font names, saved,/exercises so
  far/TOTAL exercises/MODEL words/flow tags, adjacent duplicate (wrap)
  lines, SOP/proofread/lint/scratch/freeze/occlusion/boxtitle. No double
  spaces, no "?."/".." artefacts.

## Text layer (full read, page by page)
- Portuguese is European throughout (tu/teu/tua, patinagem, desporto,
  lotaria, prémio, secção, presidente da câmara; ordinals 12.ª/23.ª/27.ª/
  28.ª); no Brazilian markers, no Dutch explanation residue (Dutch remains
  only in frozen core text/stems/captions/credits, e.g. archiefbeeld,
  Pagina n in golden sentences — core precedent), no CJK residue.
- Qualifiers kept, incl. source-line class: a partir dos 12 anos (P1, P7,
  answers 3/137-area), até 3 de jan. inclusive (24), segundo a imprensa
  (91; Dutch volgens mediaberichten frozen in P6 body), nessa padaria
  (23, single-bakery price), quem sabota (P5 Nota, 70), bron: Nederlandse
  Loterij retained beside the Portuguese chart summary (P6), 14% as
  palpite não prova (81), Conselho de Saúde aconselha não proíbe (82),
  corridas na Bélgica (49, 62). Glossed words all occur in the Dutch text.
- Furniture matches W52 nl-pt / W53 de-pt precedent (SEMANÁRIO NEERLANDÊS,
  TEXTOS EM NEERLANDÊS, EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS
  LEITORES PORTUGUESES, Nota —, Página n de 8), VOL.9→10.
- TO-FILL 8, same set and order as core (T1, T2, T3, T4, T2, T5, T6, T1),
  in .text.md, print and web pdftotext; no results pre-written.
- Dates/weekdays verified TZ=Europe/Amsterdam date -d: 28 Dec Mon,
  29 Tue, 30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 8 Fri,
  24 Dec Thu — all printed pairings agree.
- Excerpt for insert verified verbatim against published donor nl-en and
  nl-de frontmatter (identical in both), exercises=150 in both donors.

## Cards (8/8 viewed in full)
No overflow, overlap, footer intrusion or caption/photo mismatch. P1 top
strip re-verified on card and qc/p1-topstrip.png crop: "ELKE WEEK IN HET
NEDERLANDS  CADA SEMANA  WEEK VAN 28 DECEMBER 2026 TOT EN MET 3 JANUARI
2027" — clear gaps, no collision (builder's shortening holds). P8 answers
legible, clear of the footer rule.

Verdict: FINAL — zero findings.
