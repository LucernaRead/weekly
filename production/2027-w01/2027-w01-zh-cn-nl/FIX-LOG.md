# FIX-LOG — 2027-w01-zh-cn-nl
## Round-2 independent proofread fixes (2026-12-28)
Source: proofread-round2.md (4 issues, Dutch explanation layer only;
Chinese core untouched).
1. P7 quote: "Morgen wordt beter." -> "Morgen wordt het beter."
2. P7 quote: "Weer aan het werk, en de games gaan voor." ->
   "Eerste werkdag: 's avonds eerst de wedstrijden."
   (wedstrijden for 球赛; 第一天晚上 restored)
3. P8 answer-51 note: "Wacht op officiële wedstrijden en verslagen." ->
   "Wacht op de officiële scores en vul ze daarna in."
4. P8 answer-143 note: "Draagt een dikke jas en kijkt CBA." ->
   "Draagt een dikke jas en kijkt naar de CBA."
Same-class sweep (remaining 6 quotes + all 130 answer notes): one more
hit fixed — P8 note "Morgen wordt beter, 8 jan." ->
"Morgen wordt het beter, 8 jan." No other missing-word/mistranslation.
Rebuild: scratch-fix-zh-cn-nl-r2 copy, OUT/BASE repointed, run.py
TOTAL 150 zero warnings; render under own lock (MemAvailable 4343 MB),
webpdf + flate_to_jpeg q80 + font_dedup both PDFs, dump_reg --textmd;
svg/cards/text/PDFs copied back, own lock released.
Gates re-run: occlusion_audit selftest OK 0 flags; freeze diff
--strict-cjk added CJK = 0, added Latin 531; p8 compare --total 150
CLEAN 150/150 keydiff []; pdftotext print = web byte-identical
49,597 B; both PDFs 8 pp 1462.5x2025pt; TO-FILL 8 places kept;
P7 card visually checked, fixed lines render clean.
New SHA-256 / bytes: text 962d4cfd...09f8 / 50,238 B; print
0d96bb2f...40c1 / 876,265 B; web 7631b4ab...666 / 713,914 B;
ABSTRACT unchanged e0c54804...16 / 465 B.
Not published, no git, not self-certified FINAL; fresh full
independent proofread required.

## Round-3 independent proofread fixes (2026-12-28)
Source: proofread-round3.md (2 issues, Dutch explanation layer only;
Chinese core untouched).
1. P7 A2 head/first sentence: "Telwoorden" / "Deze week heb je
   telwoorden nodig" -> "Maatwoorden" / "Deze week heb je
   maatwoorden nodig:" (telwoord = numeral, maatwoord = measure word).
2. P7 B2: "Het ene haalt geld af aan de kassa, het andere geeft later
   geld terug." -> "Bij het ene gaat er aan de kassa geld van het
   totaal af, bij het andere krijg je later geld terug."
Same-class sweep (P7 grammar terms + all korting/teruggave wording):
Patroon/Zinspatroon/Regels lezen/Foutenkliniek correct; two hits fixed
-- "geen vaste korting" (直降) -> "geen directe korting" (P7 quote +
P6 exercise note, consistent with existing directe usage). No other
mistranslation.
Rebuild: scratch-fix-zh-cn-nl-r3 copy, OUT/BASE repointed, run.py
TOTAL 150 zero warnings; render under own lock (MemAvailable 2675 MB),
webpdf + flate_to_jpeg q80 + font_dedup both PDFs, dump_reg --textmd;
svg/cards/text/PDFs copied back, own lock released.
Gates re-run: occlusion_audit selftest OK 0 flags; boxtitle_check
62 titles/632 lines 0 DEFECT/0 OBSERVE/0 marginal; freeze diff
--strict-cjk added CJK = 0, added Latin 531; p8 compare --total 150
CLEAN 150/150 keydiff []; pdftotext print = web byte-identical
49,628 B; both PDFs 8 pp 1462.5x2025pt; pdffonts SC + Newsreader +
UnifrakturMaguntia only; TO-FILL 8 places kept; P7 card visually
checked, fixed lines render clean.
New SHA-256 / bytes: text 47397fb5...bb4d6 / 50,272 B; print
75985207...d4f73d / 876,384 B; web 52d5f415...ff745 / 714,026 B;
ABSTRACT unchanged e0c54804...16 / 465 B.
Not published, no git, not self-certified FINAL; fresh full
independent proofread required.
