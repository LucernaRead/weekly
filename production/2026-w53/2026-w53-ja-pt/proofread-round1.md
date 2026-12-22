# Proofread round 1 (builder self-proofread) — 2026-w53-ja-pt

Scope: full Portuguese explanation layer (glosses, word boxes,
E tu? boxes, band/box titles, exercise instructions, all 150 answer
notes via dump_reg, golden phrases, clinic/frame/reader-letter
notes, ABSTRACT), furniture, 8 cards viewed page by page, dates/
weekdays re-verified with date -d (Asia/Tokyo: Dec 28 Mon, 29 Tue,
30 Wed, 31 Thu, Jan 1 Fri, 2 Sat, 3 Sun, 4 Mon — Portuguese weekday
names in cloze notes 113–120 match).

Findings fixed in-cycle (Portuguese layer only, map re-applied from
fresh core sources, whole issue re-rendered):
1. freeze --strict-cjk added CJK 3 (P1 U+3000 from gloss wrap +
   quiz instruction separator; P8 予測 from P7 note 109 repeating
   the Japanese term where core had simplified Chinese). Fixed by
   shortening the P1 gloss, em-dash separator in the quiz
   instruction, Portuguese left side in note 109. Added CJK = 0.
2. occlusion LINEX 1 (P1 word-of-week gloss second line crossing
   the rule). Gloss shortened. 0 flags.
3. boxtitle DEFECT 1 (P1 numbers box title +30.5px) and spill
   SPILL 2 (P2 word-box glosses wrapping below their boxes).
   Titles/glosses shortened. 0 DEFECT, 0 SPILL.

Checks with no findings:
- All 150 answer notes re-read against core notes (scope,
  denominators, modality, forecast labelling retained; JTB figures
  marked previsão, never resultados).
- Portuguese numeral format in the explanation layer (24.039,
  2.001–3.000, 38,89 milhões, 69,9%, 100,0 km); frozen keys and
  article figures unchanged.
- European Portuguese throughout: tu forms (E tu? / Fala de ti /
  Escreve / envia-as / fazes / receberes / gastas), equipas,
  râguebi, autocarro-class Brazilian lexicon sweep 0, você 0.
- までに deadline sense kept inclusive in clinic/frame notes
  (prazo incluído).
- Golden phrases: Japanese verbatim (PHRASE=1 each x8), Portuguese
  translations match the P8 translation keys 137–140.
- Reader-letter note includes editor's example disclosure, best
  writing of previous issue not received, VOL.11, theme kept.
- text.md internal-semantics grep (saved, / exercises so far /
  wrap literals) = 0; TO-FILL 6 in core order, none pre-written.
- pdffonts: JP faces only + Newsreader + UnifrakturMaguntia,
  no SC/TC/KR in print or web PDF.
- 8 cards viewed: no overflow, overlap, footer intrusion or
  missing image credit; diacritics render correctly.

Conclusion: builder self-proofread complete, ready for independent
proofread. Not self-certified FINAL (SOP §8); the 6 TO-FILL bridges
remain by design pending the post-event fill sweep.
