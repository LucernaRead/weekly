# Builder self-proofread round 1 — 2027-w01 ja-pt (VOL.11)

Scope: full Portuguese explanation layer read against the Japanese
core (glosses, instructions, band subtitles, furniture, P7 clinic /
pattern / letters / golden phrases, all 150 answer notes in
registry.tsv), dates/weekdays re-verified with `date -d` Asia/Tokyo,
all 8 cards viewed full-size, mechanical gates re-run on the final
sources. Japanese core strings unchanged (freeze --strict-cjk added
CJK 0; freeze baseline 8/8 core SVG byte-identical).

Findings during build, all fixed in source via the map and the whole
issue re-rendered:
1. P4 gloss overflowed the feature flow (FLOW OVERFLOW) — shortened
   (連覇 seguidos / 準々決勝 quartos).
2. Footer carried a third ideographic space vs core
   (freeze --strict-cjk +2) — em dash before EXPLICAÇÕES.
3. P1 numbers box title +30.5 px and P7 pattern title +15.8 px past
   their cream boxes (boxtitle DEFECT) — shortened to
   「Em números」 / 「Modelo da semana」.

Final round: no new findings. Portuguese layer checks: furniture
per tables.json pt column (SEMANÁRIO JAPONÊS, Página n de 8,
Nota —, — Página N —); no Chinese explanation remnants (译注/答案见/
中文/练习 counts 0 in text export); translation keys 137–140 in
Portuguese; 7 TO-FILL bridges present verbatim by design.

Not self-certified FINAL: independent proofread required (SOP §8),
and the 7 TO-FILL bridges must be filled after their events with a
full re-proofread before publication.
