# FIX-LOG — 2027-w01-ko-fr (round-2 fix, 2026-12-28)

Problems from `proofread-round2-independent.md`, both fixed in source:
1. « le sport en salle à la cote » -> « a la cote » (avoir la cote):
   content7.py P7 quote translation + content8.py Q139 answer key.
   Same-class scan: every other French à is a true preposition
   (à la une / à vous / pêche à / à Hanoï / texte à trous / à midi /
   de lundi à jeudi / à noter / à l'aube); plain « a » occurs only as
   matching-option letters. No other à/a misuse.
2. P2 Et-vous box word-break « lumière / s? »: shortened to
   « Et vous ? Glace ou lumières ? Écrivez-nous deux phrases en coréen. »
   (content12.py, both occurrences); wraps clean, space before ? kept.
   Same-class scan of all 8 SVG line sets: no other orphan-letter break
   (remaining hits are a./b./c./d. option labels).

Core Korean untouched (core text sha256
`18286ecc5904a2b7f6edbe825c0f2ff114c18d8870d73f722b91c210ac00362b`
recomputed, matches); TO-FILL still exactly 11.

Rebuild + gates (all green): run.py TOTAL 150 zero warnings; freeze
baseline 8/8 identical, diff added CJK 2 (날/팀, adjudicated), added
Latin 475; p8 compare CLEAN 150/150 missing=[] extra=0
keydiff=[137,138,139]; occlusion 0 flags NEW 0; boxtitle 97 titles
0 DEFECT/OBSERVE/marginal; check_core/check_gloss fails 0, P7 quotes
8/8 verbatim; pdftotext print = web byte-identical 98,213 B (-layout),
8 pages both; pdffonts Newsreader + Noto Serif/Sans CJK KR +
UnifrakturMaguntia only, no SC; 8/8 cards viewed (P2 box verified).

Four SHA (final build):
- text.md 40,436 B `6146455dc829650d305e21a3d9348a412e11516abf6db639b8b2887ddc0ea77d`
- print PDF 664,390 B `243473cd54da77be9f345629d3d8089d41f27b3e960b4f5b0a3dc481d9403efe`
- web PDF 1,210,687 B `6e370066695285d57a25af7e55dc2427896ccca859acce051d537185a82e7241`
- ABSTRACT.txt 560 B `622ab6b9038d0366f990718426b224000cc77960707d17fec42905d7c905a377`

Not published: no insert/commit/push/index.json. Awaiting round 3.
