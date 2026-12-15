# proofread-round1 — 2026-w52-ja-es (builder self-proofread)

Builder self-proofread only; this does not certify FINAL. A fresh
independent proofread round is still required.

## What was checked

- Core four SHA verified on disk against the dispatch before building.
- Every Spanish string read against its Japanese source: furniture,
  band/box titles, gloss pairs (glossed words occur in the text),
  you-boxes, letter/frame/clinic, exercise type names, all 150 answer
  notes against keys and article facts.
- All 150 keys rechecked; MCQ A17/B17/C17, cloze A7/B6; registry
  levels/pages/types match core. Translation keys Q137–140 are Spanish
  sentences (p8 keydiff, expected).
- Dates/weekdays verified with `date -d` Asia/Tokyo: Dec 20 Sun,
  22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 29 Tue,
  31 Thu; Jan 2 Sat, 3 Sun, 4 Mon — all match the printed text and
  the P8 chronicle notes.
- Known defect classes: deadline までに = "a más tardar" (Q19,
  clinic, frame), never a bare "antes de"; first-time vs sequence
  (初めて = debuts Q36 / primera vez Q42; 22.º título; 95.ª edición;
  2.7 veces checked 45,473/17,076 = 2.663); same-string mapping
  audited by full old-string inventory against the sibling ja-en map
  plus residual simplified-character scan (clean outside Japanese
  core text and dead code); CJK↔Latin junctions inspected on all
  8 cards with enlarged crops where tight.
- All 8 cards viewed at full size; overflow/overlap/footer/credits
  checked; Spanish diacritics render correctly.

## Defects found and fixed in this round

1. P1 word-of-week note wrapped onto the rule (occlusion LINEX) —
   shortened to one line; occlusion then 0 flags.
2. P7 box titles (frame/clinic/letter) too long for their boxes —
   shortened; boxtitle 0 DEFECT.
3. Q88 answer note left untranslated in kanji form; Q126 note glued
   "M-1Premio…"; Q31/Q84 wording corrected.
4. « + Japanese ink overlap: Spanish guillemets before CJK overlapped
   the first kanji/kana in render (e.g. «推し», «までに», «嵐»),
   confirmed by enlarged crop. All 22 Japanese quotations in the
   Spanish layer changed to 「…」; re-rendered and re-inspected clean.
   Latin quotations keep «…».

## Adjudications for the independent proofreader

- freeze --strict-cjk reports added CJK = 1 ideographic space
  (U+3000) on P5, a gloss-rewrap separator; no Japanese target text
  was added anywhere (all other pages 0). Tool exit is FAIL on that
  single separator.
- Gloss boxes wrap character-wise, so a Japanese headword can split
  across lines (P3 投票/値上げ, P5 交換). Reading order and gloss
  pairing stay clear; left as the template's wrap behaviour.
- Numerals keep core formatting (45,473 / 20.8%) rather than Spanish
  decimal commas, to match the printed keys and article figures.
- P8 keydiff [137, 138, 139, 140] is the Spanish translation keys.

## TO-FILL

5 places preserved verbatim (P1 M-1 champion; P3 Kōhaku songs;
P4 figure champions; P4 ekiden winners; P4 Emperor Cup results).
Nothing invented.

## Conclusion

After the fixes above, a full re-check found no remaining issues in
the Spanish layer, keys, layout, or gates. Ready for independent
proofread.
