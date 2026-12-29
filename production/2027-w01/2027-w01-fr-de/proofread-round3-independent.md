FINAL — zero findings in this full round (round-2's 3 defects + 1 ambiguity all verified fixed).

# Independent proofread round 3 — 2027-w01-fr-de (VOL.11)

Scope: full visible text read page by page (text.md 2,031 lines, diff vs core-fr), all 150 answers re-derived against stems/articles, 8 cards viewed, key facts re-searched, every printed weekday via TZ='Europe/Paris' date -d, mechanical gates re-run by me (scratch copy for the rebuild; run.py never run in the edition dir). Core-fr FINAL text 6eb8493913524116ccc57fabbe1cb657e86cc1b7fa3c4f67c5a034a3d42fdd11 re-hashed and matched.

## Round-2 fixes verified in print (P2/P6 cards + text.md; old strings absent)

1. P2 ex. A instruction now «(Achten Sie auf Wochentag und Zahl).» — correct achten-auf construction.
2. P2 HINWEIS now «comparer : sich zwei Preise vor dem Kauf ansehen» — reflexive + adverbial inside the infinitive bracket.
3. P2 HINWEIS now «un défi : eine Herausforderung, die man schaffen muss.» — challenge sense restored.
4. Ambiguity (adjudicated fixed) P6 HINWEIS now «le Conseil constitutionnel : prüft Gesetze an der Verfassung»; fit shortenings also verified: «en vigueur : wird angewendet», «un barème : die Steuertabelle», «un sondage : eine Meinungsumfrage.» Headwords barème/sondage occur in the P6 article; no overflow on the P6 card.

## Full text & answers

- German explanation layer read throughout (glosses, instructions, furniture, footers «Seite n von 8», answer notes, ABSTRACT): spelling, gender/number, verb placement, punctuation all clean; no leftover French instruction strings («Vrai ou faux ?» ×5 is the French stem, core layer); zero CJK ideographs; gloss headwords occur in body text per page.
- French core/stems/keys unchanged vs FINAL core except translated answer notes (freeze diff + p8 keydiff below); no French-layer finding.
- All 150 keys re-checked: P1 1–10, P2 11–25, P3 26–43, P4 44–61, P5 62–78, P6 79–96, P7 97–108, P8 109–150, incl. matching sets, comparatives, negations, cloze, dialogue (145–149), reformulations, error clinic. Numbering continuous 1–150; levels A2 50 / B1 76 / B2 24, by page 10/15/18/18/17/18/12/42 (my scratch rebuild registry). Model text ex. 150 inside printed 80–100 words.
- Arithmetic re-checked: zone C/A/B 5/6/7 weeks (4 Jan → 6/13/20 Feb); Lorraine online to 9 Feb = 4 days after 5 Feb in-store; Smic 12,51 €/h → 1 897,35 €/month; galette 5,50 / 16 / 69 €.

## Facts & weekdays (re-searched this round)

- Soldes Wed 6 Jan 2027 8 h – Tue 9 Feb incl., five weeks, arrêté du 22 décembre (JO 23 déc.); Lorraine (Meurthe-et-Moselle, Meuse, Moselle, Vosges) + Guadeloupe Sat 2 Jan – Fri 5 Feb; online 6 Jan everywhere — confirmed (Service-Public/ministère pages updated 23 Dec, via kingers.fr, actuya.fr, orbevance.com, jeunejolie.fr).
- Rentrée Mon 4 Jan 2027 zones A/B/C + Corse after holidays from Sat 19 Dec 2026; winter C 6 Feb, A 13 Feb, B 20 Feb — confirmed (official 2026-2027 calendar).
- Présidentielle Sun 11 Apr / Sun 25 Apr 2027, Élysée communiqué 23 Dec 2026 — confirmed on info.gouv.fr / service-public.gouv.fr.
- Remaining core facts (1 Jan prices, budget/Conseil, Coupe de France 8–10 Jan, galette contest) unchanged from FINAL core and consistent with round-2 re-search; nothing in the German layer adds or alters a fact.
- date -d (Europe/Paris): 19 Dec 2026 Sat; 1 Jan Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue, 6 Wed, 7 Thu, 8 Fri, 9 Sat, 10 Sun, 15 Fri, 21 Thu, 28 Thu; 1 Feb Mon, 5 Feb Fri, 6/13/20 Feb Sat, 9 Feb Tue; 11/25 Apr Sun — all match print, French and German lines alike.
- Promises: rentrée 4 Jan ✓; soldes 6 Jan, Lorraine/Guadeloupe 2 Jan, five weeks with explicit VOL.10 correction ✓; Ligue 1 results TO-FILL 2027-01-03 ✓; reader mail disclosed as rédaction example, carried to VOL.12 ✓.

## TO-FILL

9 literal markers, exactly the KIT list (P2 2027-02-01; P3 2027-01-11; P4 2027-01-08/01-10/01-03; P5 2027-01-08; P6 2027-01-21 ×2; P8 2027-01-03). Per dispatch these do not block FINAL.

## Cards (8/8 viewed)

P1 Galeries Lafayette coupole (Joe deSousa, CC0), P2 Serre Chevalier (domaine public), P3 galette (Syced, CC0), P4 port de Concarneau (Paul Géniaux, domaine public) — image, caption, credit agree. No overflow, overlap, footer intrusion or clipped box on any page; round-2 fixes visible on P2/P6; P7 white space is the core layout.

## Mechanical gates (re-run by me)

- Scratch rebuild (hidden_files/w01/scratch-proof-fr-de-r3/build): TOTAL 150, A2 50 / B1 76 / B2 24, pages 10/15/18/18/17/18/12/42, zero FLOW OVERFLOW / HEAD TOO WIDE; 8/8 rebuilt SVGs byte-identical to shipped svg/.
- occlusion_audit.py: selftest OK, edition 0 flags, core 0, NEW vs core 0.
- boxtitle_check.py: 38 titles, 298 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- spill_sweep.py: 33 boxes, 112 candidates, 0 SPILL, 112 OBSERVE.
- p8.py compare vs core-fr: CLEAN, core 121 noted = edition 121 noted, missing=[] extra=0 uncertain=[], keydiff=[150] (translated writing note). 121/150 PRINT_NOTES design — adjudicated, not a defect.
- freeze.py diff vs core-fr: added CJK 19, all U+3000 fullwidth separators in German furniture; added Latin strings are the German explanation layer.
- pdftotext print vs web: byte-identical, 49 827 B each. Both PDFs 8 pages, 1462.5×2025 pt. pdffonts: Newsreader / UnifrakturMaguntia / Noto Sans+Serif CJK SC subsets / DejaVu Sans, all embedded + subset + ToUnicode.

## Four SHA (recomputed, match KIT and dispatch)

- 2027-w01-fr-de.text.md — 49 238 B — 05a1741328700ac6c2a016db1c0634e78bbe18a1c201b81132869e8876674fe1
- La-Lucerna-VOL11-fr-de.pdf — 649 740 B — 4142add4cb42f1a77f2df7a91c6269af1c9e8dfe7580432c95e9a1c84f44f136
- La-Lucerna-VOL11-fr-de.web.pdf — 340 668 B — 6a4aa86d91799825d555396a389786dce8623529cc7434c1315ea5a81c37f0d4
- ABSTRACT.txt — 517 B — 752648d2748cf8476f1adc1840f1f203d9a84dbc70471df079fc17404f3f0075 (German, single line, no ASCII double quote; content matches the issue)

Retained/adjudicated, not defects: TO-FILL 9; p8 121/150 PRINT_NOTES; answer notes «um 21 h»; HINWEIS — vs HINWEIS prefix mirroring core.

No file modified except this report; not published; no git operation.
