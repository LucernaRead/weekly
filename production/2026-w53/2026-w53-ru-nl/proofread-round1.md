# Proofread round 1 (builder self-check) — 2026-w53-ru-nl

Builder self-check only. NOT independent, does NOT certify FINAL.
Ready for independent proofread.

## Method

- SOP, fan-out brief, core-ru KIT and core proofread-round4-independent
  (FINAL) read in full before building. Core four SHA re-computed at
  start and end; all match core KIT.
- Dutch explanation layer read in full in `2026-w53-ru-nl.text.md`
  (glosses, bridges, captions, bylines, box/band titles, golden
  glosses, disclosure, ABSTRACT) and on the 8 rendered cards.
- All 150 registry notes checked against keys/stems; numbering 1–150
  continuous; by page 10/18/18/18/18/18/12/38; by level A2 41 / B1 84
  / B2 25; model text 89 words.
- Weekdays verified with `date -d` Europe/Moscow: 2026-12-28 Mon,
  29 Tue, 30 Wed, 31 Thu; 2027-01-01 Fri, 02 Sat, 03 Sun, 04 Mon,
  07 Thu, 09 Sat, 10 Sun, 11 Mon, 14 Thu. All weekday mentions in the
  Dutch layer (ma. 28 december note) agree.
- Arithmetic re-checked: 28.935 − 27.093 = 1.842 roebel (+6,8%);
  11 time zones, 10-hour wave; holidays 31 Dec–10 Jan = 11 days;
  28 Dec–3 Jan = 3 working + 4 holiday days; 2027 m promise run.
- Dutch checks: de/het (het woord, het museum, de ijsbaan, het
  bestaansminimum, de vertoningsperiode), verb position (Vul het
  werkwoord in de juiste vorm in; in januari veranderen de
  pensioenen niet), prepositions (op Kamtsjatka, in Jaroslavl, om
  14.00 uur, vanaf 6 jaar, tot 27 juni), decimal comma (5,2 miljoen,
  6,8%), thousands dot (28.935 roebel), no-unique-answer bridge
  `geen eenduidig antwoord`, gloss words all occur in the body
  (check_core gloss fails 0).
- TO-FILL ×10 present verbatim in core order in text.md and
  pdftotext, none pre-filled. Excerpt seed verbatim in P1 export.
  No internal semantics on the reader surface.

## Defects found and fixed (all before final render)

1. Boxtitle DEFECT: `НЕДЕЛЯ В ЦИФРАХ　DE WEEK IN CIJFERS` over width
   (+99.4px) → `DE CIJFERS`.
2. P7 reader-letter disclosure wrapped across a rule (occlusion LINEX
   1, spill 1) → shortened to `Nog geen echte brieven:
   redactievoorbeelden. Belofte: VOL.11.`
3. P2 word-list example `de openingstijden van het museum op 1
   januari` spilled below its box → `openingstijden museum 1 januari`.
4. P8 Dutch answer notes wrapped to extra lines; keys ended
   y=2374.6 and the Morozko image was skipped. Notes shortened
   (articles dropped, pattern notes `onderwerp–ww–tijd/plaats/
   voorwerp/ww`); keys now end y=2160.2, Morozko caption ends
   2501.8, footer rule 2596.
5. P1 masthead badge `TEKSTEN IN HET RUSSISCH　UITLEG IN HET
   NEDERLANDS` touched the Russian date line → centre shifted
   x=975→880, string unchanged; crop viewed clean.
6. Latin→Cyrillic space eaten in rendering (`is полдень`,
   `middags. Полночь`) → reworded with dash/colon forms; crops
   viewed clean.
7. Match note for «Летучая мышь» (Die Fledermaus operetta) was `Muis`
   → `Vleermuis`.
8. P7 error-clinic Dutch lines shortened (instrumentalis / meervoud
   forms) to clear the column box.

## Gates (final build, evidence in scratch-fanout-ru-nl/)

- run.py TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- check_core: golden 8 ×2, BAD 0, gloss fails 0, orphan [];
  one same-baseline collision p1 'полночь' vs '»' as in core, card clean.
- occlusion_audit 0 flags; boxtitle 0 DEFECT; spill 0 SPILL;
  p8 compare CLEAN keydiff=[] (150/150 noted both);
  freeze baseline 8/8 byte-identical; freeze diff added CJK only
  U+3000 ×47, added Latin 450 = Dutch layer.
- style_check rc=0 (P8 min 9.75pt); pdf_edge_scan 0 TOUCH / 0 NEAR;
  pdftotext print = web byte-identical 64,522 B.
- 8 cards viewed in full; P1 top/word-box and P7 right column
  re-viewed as crops after fixes. No overflow, overlap or footer
  intrusion seen.

## Conclusion

Builder self-check complete; no remaining known defects. This round
does not certify FINAL — an independent proofread round with zero
findings is still required (SOP §8) before insert.
