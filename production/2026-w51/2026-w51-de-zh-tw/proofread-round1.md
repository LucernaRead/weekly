# Proofread round 1 — 2026-w51-de-zh-tw (builder self-proofread)

Builder round 1, 2026-12-09. Full read of `2026-w51-de-zh-tw.text.md`
(1,502 lines, all 8 pages + all 150 answers) plus visual inspection of
all 8 rendered cards at full size and the P8 answers block at 2×
(left/right crops).

## Scope checked

- German spelling, accents, agreement, conjugation, punctuation
  (articles, boxes, exercises, P7 lessons, clinic, P8 battery).
- Traditional Chinese explanations item-by-item against the German
  text: glosses, vocab lists, P7 toolbox / Sätze-der-Woche glosses,
  clinic notes, instructions, type labels, furniture.
- All 150 answers recomputed against stems and articles (arithmetic,
  dates, scores, matching letters, comparatives, passive rewrites,
  cloze/dialogue verb forms).
- Numbering continuity 1–150; cross-page references (Seite 3/4/5/6,
  S.2–S.8 contents, "答案見第8版"); page numbers and level badges;
  MUSTER 100 words.
- Facts and date/weekday pairs re-verified with `date -d`
  (Europe/Berlin): 21 pairs, all correct — 29 Nov Sun (1st Advent),
  1 Dec Tue, 2 Dec Wed, 4 Dec Fri, 5 Dec Sat, 6 Dec Sun, 7 Dec Mon,
  8 Dec Tue, 9 Dec Wed, 10 Dec Thu, 11 Dec Fri, 13 Dec Sun, 15 Dec Tue,
  16 Dec Wed, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun,
  21 Dec Mon (solstice 21:50 MEZ), 23 Dec Wed, 24 Dec Thu.
- Overflow / overlap / footer pressure on the rendered cards;
  images + credits (Adventskranz, Weihnachtsmarkt 1930, Kopfball,
  Library of Congress, Fußball 1905).
- Simplified-character sweep: no Simplified characters in the edition
  (verify.py SIMP_PROBE `{}`; full-text scan clean); item 150 intact
  in text.md, both PDFs and the P8 card (`150. offene Aufgabe
  自由評分` — no fullwidth-bracket corruption from the
  append_answers.py defect).

## Findings

**0 issues.** Nothing to fix; no rebuild needed.

Spot-checks that passed (sample of the full recomputation):

- P1: Blitzquiz 7–10 answers C/B/B/A match the lead (20 Dec, 18 Dec,
  Leipzig–Dortmund, 5:2); "42" majority, "1. Januar 2027" reform date.
- P2: 2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15; matching
  25–28 letters b/d/c/a correct.
- P3: Richtig/Falsch 29–33 correct (4,60 not 7,50; Preisdeckel drei
  Euro not fünf); word bank fills 34–38; Avengers 16.12.
- P4: comparatives 56–59 (mehr / später / früher / mehr) against the
  results table; MD12/Pokal scores 60–64; Handball 29:23 + 33:13.
- P5: Wrapped 2.12, Bitcoin low 40.800, Bad Bunny, neun Deutsche,
  Schindler 18.12; sollen rewrites 76–79; Richtig/Falsch 80–82.
- P6: 393−131=262, dreimal so viel, 3.539 Jahresbetrag, 15. Dezember
  second ballot, Übergangszeit bis 2047; passive/ob 93–96.
- P7: Komposita 105–108; Passiv 109–112 ("Über die Pflege wird am
  18. Dezember entschieden."); clinic notes correct (verb-second,
  sinken/steigen, Euro no -s plural, weil verb-final).
- P8: cloze 113–120 verb forms (zündet an / entscheidet / trinkt /
  schaut / beginnt / spielt / gilt / denkt nach); dialog 145–149
  person agreement (zünde / machst / warte / trinke / schaue);
  matching 141–144 letters b/d/a/c; item 150 intact.

## Verdict

**Round 1: FINAL, 0 issues.** The edition is ready for the
coordinator's independent round and insertion. No fixes were made in
this round, so all SHAs in WEEKLY-KIT.md stand as built.
