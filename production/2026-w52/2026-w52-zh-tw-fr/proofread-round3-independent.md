# Independent proofread round 3 — W52 zh-tw-fr (VOL.9)

Verdict: NOT FINAL — 2 defects (both text.md only; print/web clean).

## Defects

1. **text.md H1 has no theme.** Line 1: `# Lucerna — Hebdomadaire en chinois traditionnel, VOL.9` — masthead + VOL.9 present, theme absent (cf. P1 strap 冬至湯圓・聖誕連假・雙蛋演唱會). Add the theme in French to the H1 (export argument), re-export, update KIT SHA.
2. **text.md page headings are English stubs.** Lines 3/536/1405/2323/ 3229/4072/4751/5310: `## Page N — Front/Life/Culture/Sport/Youth/ Deep read/Language focus/Test and keys`. Reader language is French; page titles must be French (e.g. Première page/Vie/Culture/Sport/ Jeunesse/Lecture approfondie/Langue/Test et corrigé). Root cause: `export_zhtw_textmd.py` PAGES names hardcoded in English — fix there, re-export, update KIT text SHA/bytes. No re-render needed.

## Verified clean (full round, not only round-2 items)

- French layer re-read line-by-line vs core-zh-tw (content12/34/56/7/8 + bslib4 diffs): no mistranslation, contradiction, added fact, or dropped qualifier found. Spot anchors all correct: trois jours de congé (HK 25+27, no Boxing Day/26), Christmasland ferme 27 déc., Billets-examen, Huit équipes restantes, clôture HBL (not finale), premier chanteur solo japonais au Dôme, trains supplémentaires, chemin de fer de Taïwan, jour férié officiel, place sans réservation, 9 000/19 000/environ 28 000 coureurs, 4,8 millions de visites, NT$, Dune troisième partie, deadlines au plus tard.
- Person: tu throughout (À toi, Tu as compris ?, Calcule, Marche, vois d'abord, redoutes-tu, lis les barres); no vous/votre/vos. No TGV. Photo credits French. Gold quotes/teaser/And-you keep qualifiers. Reader-letter disclosure complete in Chinese (editor example, no real letter/best essay, VOL.10, next theme in teaser); VOL.9/VOL.10 never split.
- Traditional core frozen: freeze diff added CJK only 法語 furniture (18 chars); checks SIMP_ONLY_HITS []; pdffonts TC faces only (print NotoSerif/SansCJKtc, web LucernaNoto*TC), no SC/JP.
- 150 exercises (A2 44/B1 74/B2 32; pages 10/18/18/18/18/18/12/38; MCQ A27/B29/C23 — registry re-measured in scratch, KIT counts exact); p8 compare CLEAN 150/150, keydiff []; TO-FILL 19, same dates/order as core in SVG and text.md.
- Gates re-run by me: occlusion 0 flags (positive control fired); boxtitle 46 titles 0/0/0; spill 0 SPILL (155 OBSERVE); scratch rebuild TOTAL 150, zero warnings, 8 SVGs byte-identical to shipped; text.md re-export byte-identical to shipped (defects are in the export inputs, not staleness). Scratch deleted.
- PDFs 8 pp, 1462.5x2025 pt; pdftotext -layout print vs web byte-identical 110,802 B; q80 both, KIT render diffs 0.00014/ 0.000204 ≤0.0005 (no q85 used). ABSTRACT single-line French, no ASCII double quote, VOL.9/A2-B2/150, HK 25+27 correct.
- 8 cards viewed in full: no overflow, badge/footer/image overlap, right-edge touch, kinsoku orphan, or CJK↔Latin ink overlap.
- Weekdays date -d Asia/Taipei verified (20 Sun, 22 Tue, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu, Jan 1 Fri, Jan 3 Sun).
- Four SHA re-computed, match dispatch and KIT exactly: text b3911d44…fe8 51,586 B; print b8aaf45b…01e 1,142,030 B; web 6aa87910…d2b 910,164 B; ABSTRACT 69d8a99f…955 614 B.

Fix items 1–2 (text.md + KIT SHA), then a fresh full independent
round is required before FINAL.
