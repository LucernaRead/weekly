# Proofread round 1 (builder self-proofread) — 2027-w01-zh-tw-ko

Scope: full read of the Korean explanation layer against the frozen
Traditional Chinese core (glosses, word entries with Korean
definitions, instr, P8 notes 1–150 against keys, furniture, badge),
all 8 cards viewed full-size, dates/weekdays re-verified with
date -d Asia/Taipei, TO-FILL inventory counted in SVG/text.md/PDFs.

Findings fixed during build (each followed by full re-render and
gate re-run):
1. Caption credits wrapped to a second line and were covered by the
   next sidebar box (occlusion COVER, P2/P5 'Unsplash)'). Credits
   shortened to (Commons/Unsplash), one line; occlusion 0 flags.
2. Seam scan: 4 negative ink gaps at Latin→Hangul junctions
   (YOASOBI + Hangul). D2 pad extended to Hangul, one note
   reworded, D2d junction guard ported. Final: 2,126 junctions,
   min gap 0.66 pt, 0 negative.
3. No other findings: Korean spacing complete, 해요체 consistent,
   no Simplified glyphs or mainland vocabulary introduced (core
   frozen; checks SIMP_ONLY_HITS []), badge pairing visible P1 and
   every footer, P6 sync sentence verbatim, answers/notes agree
   (p8 CLEAN, keydiff []), charts exact, no overflow/overlap on
   any card, CJK junctions clean at card level.

Retained as-is: team names in Korean notes follow core naming
(특공/몽상가 transliteration, 킹스/라이오니어스); print PDF
1,129,424 B (family precedent zh-tw-de 1,104,263 B; web 932,081 B).

Conclusion: builder round 1 zero remaining findings. Not FINAL:
independent proofread still required, and 31 TO-FILL markers must
be filled after their events with a full re-proofread.
