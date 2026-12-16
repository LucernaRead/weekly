# Independent proofread round 4 — W52 zh-tw-fr (VOL.9)

Verdict: FINAL — zero findings in a full independent round.

## Round-3 fixes re-verified
- text.md H1 now carries the French theme (tangyuan/congé/concerts des deux dômes).
- All 8 page headings French (Première page/Vie/Culture/Sport/Jeunesse/Lecture approfondie/Langue/Test et corrigés); English-stub scan clean.

## Full round verified clean
- French layer re-read pair-by-pair vs core-zh-tw (bslib4 + content12/34/56/7/8 diffs, ~330 pairs): no mistranslation, dropped qualifier (scope/denominator/modality/total/month/deadline), or added fact. Anchors correct: HK congé 25+27 (no Boxing Day/26), Christmasland ferme 27 déc., P7 Billets-examen, Huit équipes restantes, clôture HBL, 9 000/19 000/environ 28 000, NT$, Dune troisième partie, au plus tard deadlines, jour férié officiel, place sans réservation.
- Gold quotes/À toi/teaser keep qualifiers; tu throughout, no vous/votre/vos; no TGV; photo credits French; reader-letter disclosure + VOL.10 promise intact, VOL.9/VOL.10 never split.
- Traditional core frozen: freeze diff added CJK only 法語 furniture (18 chars); checks.py PASS, SIMP_ONLY_HITS []; pdffonts TC faces only (print NotoSerif/SansCJKtc, web LucernaNoto*TC), no SC/JP.
- 150 exercises; keys unchanged vs core (diff) and arithmetic re-checked (500+500, 10−3, 1 280−180, 45 j, 7 j, 1 800×2, 111−82, 82+74, 111+139, 3 j); p8 compare CLEAN 150/150, keydiff [], note-set equal; TO-FILL 19 in SVG and text.md, same as core.
- Gates re-run by me: occlusion 0 flags (positive control fired); boxtitle 46 titles 0/0/0; spill 0 SPILL (155 OBSERVE).
- PDFs 8 pp, 1462.5×2025 pt; pdftotext -layout print vs web byte-identical, 110,802 B each. ABSTRACT single-line French, no ASCII double quote, VOL.9/A2-B2/150, HK 25+27 correct.
- 8 cards viewed in full: badge/footer/image clean, no overflow, right-edge touch, orphan punctuation, or CJK↔Latin ink overlap.
- Weekdays date -d Asia/Taipei verified (20 Sun, 22 Tue, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 31 Thu, Jan 1 Fri, Jan 3 Sun).
- Four SHA re-computed, match dispatch and KIT exactly: text ca0719ce…5fa 51,679 B; print b8aaf45b…01e 1,142,030 B; web 6aa87910…d2b 910,164 B; ABSTRACT 69d8a99f…955 614 B.
