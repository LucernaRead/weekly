# Proofread round 1 (builder self-pass, takeover) — 2026-w52-en-nl

Not a FINAL certification. Independent proofreading still required.

## Method
- Core four SHA re-verified against dispatch; core untouched.
- Full core-vs-edition text diff (239 changed lines) read line by line;
  full source diff (content12/34/56/7/8 + bslib4) read for furniture and
  instr labels not in the text export.
- TO-FILL marker list diffed: identical (T1×2, T2×2, T3/T4, T5, T6).
- Weekdays date -d verified; Dutch number/date formats checked
  (24,9 / 15.00 uur / 7u49 / 26 december).
- All 150 answer keys unchanged vs core except Q150 Dutch label
  (p8 compare keydiff=[150], noted set 75=75 CLEAN).
- All 8 rendered cards visually inspected.

## Defects found in predecessor Dutch layer and fixed (fix3.py)
1. P5 treble note: "het perfecte bezoek" (visit mistranslated) →
   "de perfecte beurt".
2. P7 passive gloss: "als de dader er niet toe doet" (doer=perpetrator) →
   "als het er niet toe doet wie het doet".
3. P3 contender gloss relative pronoun: "een persoon of lied dat kan
   winnen" → "een persoon of lied met kans om te winnen".
4. P7 error clinic hints left English: "(wrong verb)"×3 →
   "(verkeerd werkwoord)", "(wrong tense)" → "(verkeerde tijd)".
5. "ingebeelde dingen"×2 → "denkbeeldige dingen".
After fix3: rebuilt, re-exported, all gates re-run green, then rendered.

## Observations (kept, with reason)
- "Uitleg:" (bridges) vs "Uitleg —" (gloss boxes): predecessor/W51
  convention, both Dutch, kept.
- Section band titles and P8 section heads stay English (target content,
  W51 precedent); explanation subtitles under them are Dutch.
- Captions translated to Dutch per fan-out brief (图注 in explanation
  layer); credits unchanged.
- Render-lock owner anomaly at cleanup recorded in WEEKLY-KIT.md.

## Gates (final build)
run TOTAL 150 zero warnings; freeze baseline 8/8, diff CJK only U+3000×10;
p8 75=75 CLEAN; occlusion 0; boxtitle 0/0/0; spill 0 SPILL;
pdftotext print=web 45,724 B byte-identical; q80 diff print max 0.000203,
web max 0.000294 (≤0.0005); 8 pages both PDFs; min font 11.25pt.
