# Proofread round 1 (builder self-proofread) — 2027-w01 ja-en, VOL.11

Full visible text read page by page (text.md + all 8 cards viewed
full-size), all 150 answer keys/notes re-checked against the
articles/chart/registry (registry.tsv), English explanation layer
checked against the Japanese core (glossed words all occur in the
text), dates/weekdays verified with `date -d` Asia/Tokyo
(Jan 4 Mon – Jan 10 Sun, Jan 11 Mon, Jan 16 Sat, Jan 17 Sun,
Jan 23 Sat, Jan 24 Sun).

## Found and fixed (source changed via map, whole issue re-rendered)

1. P4 feature FLOW OVERFLOW: English gloss box one line taller than
   the Chinese, pushing the numbers box past the feature bottom.
   Gloss shortened (挑む pair dropped; meaning kept in #58 note).
2. Freeze --strict-cjk added CJK 1: an ideographic space retained
   mid-line in the P7 A2 gloss bridge where the core wrap dropped
   it. Second separator changed to an em dash; added CJK now 0.
3. boxtitle_check 2 DEFECT: P1 box title `Week in numbers` was
   `The week in numbers` (+19.5 px) and P7 `Weekly pattern` was
   `Pattern of the week` (+3.8 px). Both shortened; 0 DEFECT.

## Checked, no change

- Japanese core byte-identical: freeze baseline 8/8, freeze diff
  added CJK 0, p8 compare CLEAN 150/150 (keydiff 137–140 are the
  English translation keys).
- All 150 English notes agree with their keys/articles/chart
  (match sets P2 c/d/b/a, P3 c/d/a/b, P8 c/d/a/b; chart 7+2+1=10,
  names 8+2=10; writing model 154 chars, prompt 150–200).
- Explanation layer fully English; remaining Han/kana is Japanese
  core or gloss headwords. No Chinese furniture left (footer,
  page line, Note prefix, P8 separator all English).
- Golden phrases 8, each verbatim from this issue (PHRASE=1 each);
  English renderings match. TO-FILL bridges 7, unchanged Japanese.
- pdftotext print = web 52,175 B; pdffonts JP + Newsreader, no SC;
  P8 answer max baseline y=2514.92, min font 13.3 px.
- 8 cards: no overflow, overlap, footer intrusion, or caption/
  image mismatch. Print slim render diff is the known font_dedup
  subset effect (as W53); no glyph damage seen.

Not self-certified FINAL — independent proofread required (SOP §8),
after the TO-FILL fill sweep.
