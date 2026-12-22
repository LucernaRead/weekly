# Proofread round 1 — 2026-w53-ru-pt (builder self-check, NOT FINAL)

Method: full read of the Portuguese layer in text.md against the frozen
Russian core (qualifiers checked line by line, incl. source line kept
verbatim), 150 registry notes checked against keys, weekdays `date -d`
Europe/Moscow, 8 cards viewed in full, zoom crops (scratch qc/, no
f-prefixed names), mechanical gates re-run after every fix.

Defects found and fixed before final render:
1. P1 top strip badge + Russian date line overlapped
   (check_core same-baseline) — badge shortened to
   `TEXTO EM RUSSO　EXPLICAÇÕES EM PORTUGUÊS`.
2. P7 disclosure line crossed a rule (occlusion LINEX) — shortened to
   `Sem cartas verdadeiras: exemplos da redação. Promessa: VOL.11.`
   (qualifier retained).
3. P1 `NESTE NÚMERO` box title overflow (boxtitle DEFECT +38.4px) —
   head size 24→21.
4. P2 обещание word-box definition wrapped to 2 lines and pushed the
   example out of the box over the Memorize line (card + crop) —
   definition shortened to `uma promessa a si mesmo`; re-rendered clean.
5. P8 answer 80 `письма Деду` looked glued at full-card scale — zoom
   crop + geometry scan show the space present; not a defect.

Final state: all gates green (see WEEKLY-KIT Measurements), freeze
zero drift, P8 note-set equal 150/150, seam scans clean both
directions, text.md internal-semantics grep 0, TO-FILL 10 verbatim.
Independent proofread still required; this round does not certify FINAL.
