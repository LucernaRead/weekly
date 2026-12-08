# FIX-LOG — 2026-w51-it-fr

## Fix 1 — P8-keys flow overflow (found in build 1, fixed before round 1)

- **Symptom**: `run.py` build 1: `!! FLOW OVERFLOW [P8-keys] col 3 y=2546
  need 15 bottom 2552` and `y=2580 need 30`; flow ended y=2595
  (bottom 2552). TOTAL 150, no other overflow.
- **Cause**: 5 French P8 answer notes wrapped to 2 lines at 13pt in the
  422.5px column where the Italian note took 1 line (+5 lines total).
  Measured with `analyze_p8_wrap.py` (svglib `wrap`, 13pt serif):
  keys #2, #12, #37, #69, #125.
- **Fix** (map only; Italian source untouched):
  - #2 "L'affrontement entre Dune et Avengers s'appelle Dunesday"
    → "Le duel Dune–Avengers s'appelle Dunesday" (439.0 → 348.6px)
  - #12 "La dépense moyenne pour les cadeaux est de 216 euros par
    personne" → "En moyenne, 216 euros par personne pour les cadeaux"
    (472.1 → 386.3px)
  - #37 "indiscrezioni = des rumeurs non officielles sur les noms"
    → "indiscrezioni = des rumeurs non officielles" (442.7 → 365.3px)
  - #69 "Anna Safroncik a remporté la demi-finale avec 100 points bonus"
    → "Anna Safroncik a gagné la demi-finale avec 100 points bonus"
    (430.2 → 409.4px)
  - #125 "La loi de finances doit être approuvée d'ici les 30–31 dicembre"
    → "La loi de finances doit être votée d'ici les 30–31 dicembre"
    (425.6 → 394.7px)
- **Re-verification**: re-apply + re-export + adjudication PASS +
  collision checks clean; wrap analysis 152 = 152 lines, 0 keys wrapping
  more than Italian; build 2 `run.py`: 0 FLOW OVERFLOW, P8-keys ends
  y=2546; P8 last baseline 1902.30pt = 2536.40px (inside 2560 guide).

## Fix 2 — IN BREVE weekday language (found in round 1, fixed in build 3)

- **Symptom**: P1 IN BREVE, SERIE A item read "Il derby est domenica
  13 dicembre ; Roma–Juventus sabato 19." — Italian weekdays inside a
  French sentence, inconsistent with the same box's SANREMO item
  ("«Sarà Sanremo» est vendredi 11 dicembre") and with the P8 keys for
  the same facts (50/51: "dimanche", "samedi"), per the W50 IN BREVE
  pattern (verb + weekday in French, Italian nouns/dates kept).
- **Fix** (map only): "Il derby est dimanche 13 dicembre ;
  Roma–Juventus samedi 19. (Pagina 4)". Same lengths (8/6 chars), no
  reflow.
- **Re-verification**: re-apply + re-export (text.md diff = that one line
  only) + adjudication PASS + collision checks clean; build 3 re-rendered;
  full gates re-run, all rc=0; freeze baseline 8/8 re-run on the final
  state; P1 card re-inspected (fix in place, box layout unchanged).

## Fix 3 — P8 answer keys used French months for specific dates (found in round 2, fixed in build 4)

- **Symptom**: two P8 RISPOSTE keys broke the edition's own date
  convention (French weekday + Italian month for specific dates,
  25+ instances): key 50 read "Le derby est dimanche 13 décembre
  à 12 h 30" (the very next line, key 51, says "samedi 19 dicembre",
  and P1 IN BREVE renders the same date as "dimanche 13 dicembre");
  key 91 read "Le DPB a été envoyé à Bruxelles le 15 octobre" (the
  only October date; every other specific date keeps the Italian month).
- **Fix** (map only; Italian source untouched):
  - #50 "Le derby est dimanche 13 décembre à 12 h 30"
    → "Le derby est dimanche 13 dicembre à 12 h 30"
    (`content34.py`, same length, no reflow)
  - #91 "Le DPB a été envoyé à Bruxelles le 15 octobre"
    → "Le DPB a été envoyé à Bruxelles le 15 ottobre"
    (`content56.py`, same length, no reflow)
- **Re-verification**: source + rendered SVG + text.md + both PDF text
  layers re-grepped for French months attached to a day number — 0
  remaining (the only grep hits are Italian strings: "28 novembre" /
  "23 novembre" exercise options, `novembre` spelled the same in both
  languages; the two generic "en décembre" French-prose mentions with
  no day number are not specific dates and are unchanged). Rebuild in
  scratch copy: TOTAL 150, 0 overflow, P8-keys ends y=2546; SVG diff
  = only `p8-valutazione.svg`; text.md diff = exactly those 2 lines.
  Re-rendered under the render lock; print PDF re-slimmed via the
  wired run_build path (jpeg passthrough A4×150 q80 + font dedup,
  print PDF only): 290,767 B. Full gates re-run, all rc=0; freeze
  baseline 8/8; freeze adjudication PASS; p8 extract 150/150, compare
  CLEAN keydiff=[150]; occlusion 0 flags; boxtitle 0 DEFECT; spill
  0 SPILL; print/web text byte-identical (pdftotext 47,831 B each);
  P8 last baseline 1902.30pt = 2536.40px (inside 2560); D2 0
  zero-width gaps. Self-proofread round 3: all 8 cards visually
  inspected, FINAL — 0 issues.
- **Render-lock note**: the lock was stale-held at the start of this
  fix (owner pid 102149, agent fix-en-fr-p7-dec07, dead — no such pid,
  no render.py running; its second driver pid 2688 was polling). After
  verifying the holder dead, the stale lock dir was removed at
  22:18:24Z so the waiting en-fr driver could claim it; a third agent
  (it-ko-w51-fix-r2, pid 13698) claimed it first at 22:18:25Z and
  rendered, then this fix's driver claimed it at 22:20:44Z (85s wait,
  845MB free), rendered, and released at 22:22:49Z — immediately
  re-claimed by the en-fr driver (pid 2688).

## No other fixes

- No Italian content changed at any point (adjudication PASS on every
  rebuild: edition sources reverse to core byte-for-byte).
- No gate was lowered. TO-FILL items (8) stay boxed and unfilled.
