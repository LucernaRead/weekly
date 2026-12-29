# FIX-LOG — 2027-w01 ja-fr (VOL.11), 2026-12-28

Fixes for independent proofread round 2 findings 2–4 (French
explanation layer only; Japanese core byte-identical, answer keys
unchanged, 7 TO-FILL bridges left unfilled by design):

1. P4 gloss (`content34.py`): `準決勝 demi-fin.　連覇 suite　挑む
   viser　準々決勝 quart` → `準決勝 demi-finale　連覇 titres
   d’affilée　挑む viser un titre　準々決勝 quart de finale.`
   Gloss now wraps to 3 lines; gloss/numbers-box gaps set to 4 to
   keep the column inside its 1440 bottom (flow ends y=1437, zero
   FLOW OVERFLOW).
2. P2 gloss (`content12.py`): `松の内 décorations du Nouvel An` →
   `松の内 période des décorations du Nouvel An` (period sense).
3. P7 bridges (`content7.py`): terminal periods added —
   `初市 premier marché de l’année.` and `範囲 périmètre.`

Rebuilt in scratch (`hidden_files/w01/scratch-fix-ja-fr-r2/`,
tools/run_build.py wrapper, render under atomic render lock,
MemAvailable 1,001,696 kB at claim) and installed svg/cards/PDFs/
text.md into the edition dir. Gates re-run: TOTAL 150, zero build
warnings; freeze diff --strict-cjk added CJK = 8, all U+3000, Latin
418; p8 compare CLEAN 150/150 keydiff [137–140]; occlusion 0 flags,
NEW vs core 0; boxtitle 35 titles/484 body lines 0 DEFECT; spill
0 SPILL (125 OBSERVE); ja-core-checks kinsoku 0, TO-FILL 7,
VOL.11×10/VOL.10×0; pdftotext print=web byte-identical 53,663 B,
8 pages both; pdffonts print+web JP faces + Newsreader +
UnifrakturMaguntia only, no SC; 8 cards viewed clean.

New four SHA/bytes in WEEKLY-KIT.md (text 39,459 B dc961788…;
print 746,507 B 995704de…; web 1,375,550 B 484ff076…; ABSTRACT
460 B 3d0465a3… unchanged). Not published, no git. NOT FINAL until
TO-FILL fill + fresh full independent round.
