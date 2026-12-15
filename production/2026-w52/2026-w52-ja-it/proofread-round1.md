# proofread-round1 — 2026-w52-ja-it (builder self-proofread, takeover)

Builder self-proofread only; this does not certify FINAL. A fresh
independent proofread round is still required (SOP §8).

## What was checked

- Core four SHA verified on disk against the dispatch; core FINAL
  round 4 (Kōhaku 紅21+白21=42, Q31 key A, TO-FILL 5).
- Predecessor state audited before continuing: Italian translation
  complete, 8 SVGs + text.md + ABSTRACT present, no cards/PDFs/KIT.
- Every Italian string read against its Japanese source: furniture
  (P1 footer carries the full pairing SETTIMANALE GIAPPONESE VOL.9 /
  TESTI IN GIAPPONESE / SPIEGAZIONI IN ITALIANO), band/box titles,
  gloss pairs (glossed words occur in the text), you-boxes,
  letter/frame/clinic, exercise type names, all 150 answer notes
  (registry dump) against keys and article facts.
- All 150 keys rechecked; MCQ A17/B17/C17, cloze A7/B6; registry
  levels/pages/types match core. Translation keys Q137–140 are
  Italian sentences (p8 keydiff, expected). P8 noted set 150/150
  equal to core.
- Dates/weekdays verified with `date -d` Asia/Tokyo: Dec 14 Mon,
  19 Sat, 20 Sun, 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat,
  27 Sun, 28 Mon, 29 Tue, 31 Thu; Jan 2 Sat, 3 Sun, 4 Mon, 10 Sun —
  all match the printed text and the P8 chronicle notes.
- Known defect classes: deadline までに = `entro` (Q19, clinic,
  frame; note 96 scope `entro aprile 2027`, not `fino a tutto
  aprile`); first-time (Q36 7 gruppi al debutto; 22º titolo; 95ª
  edizione); Italian numerals in notes (45.473, 20,8%, 21,0975,
  570.000) vs frozen Japanese key formats; articulated prepositions
  (dei voti/lettori, degli errori, dell'anno, con て/ので);
  reported Bondoro figure kept reported in the Japanese core;
  selection priority not guarantee (Q58); 品薄 = scarsa
  disponibilità; sentence-building notes corrected to the actual
  Japanese structure (Q39/Q133/Q134/Q136).
- All 8 cards viewed full-size (1950x2700); enlarged junction crops
  (P1 gloss/footer, P7 clinic/schema, P8 answers): CJK↔Latin gaps
  clear, no negative-gap overlap, no overflow/footer intrusion.
  Italian diacritics (à è é ì ò ù ō) render correctly. Fonts JP +
  Newsreader only, no SC face (SVG + pdffonts both PDFs).

## Defects found and fixed in this round

1. Q88 answer note left in Japanese `「嵐」45,473票` → Italian.
2. Q126 note glued `M-1Premio…` → `Premio M-1: …`.
3. Note 96 `fino a tutto aprile 2027` overstated the までに scope
   → `entro aprile 2027`.
4. Band titles left as Chinese gloss （体育/青年） → Sport/Giovani.
5. Wording/grammar: Q58 precedenza, Rikuryu coppia di pattinaggio,
   Q80 è esaurito, si chiama (Q81/Q102/Q104/Q108), Q105 chi fa
   ridere, Q110/Q111 definitions, Q147 non arriva per Capodanno,
   gruppi for 組 (Q2/Q31/Q36), gloss articles （優勝 la vittoria,
   家計 il bilancio familiare, 品目 tipi di articolo).
All fixes via count-verified script (scratch fix_takeover.py),
then full rebuild + re-gate + render.

## Adjudications for the independent proofreader

- freeze --strict-cjk reports added CJK = 20: Japanese core words
  quoted in Italian notes （敗者復活/ゆず湯/値上げ/は・です） + 1
  ideographic space. No new target text; zero Simplified Chinese.
- Gloss boxes wrap character-wise, so a Japanese headword can split
  across lines (P3 値上げ, P5 転売, P6 発行）. Pairing stays clear;
  template wrap behaviour, as adjudicated in ja-es.
- Italian decimal commas/thousands dots in notes while frozen
  Japanese keys keep core formats — intended (W51 ja-it precedent).
- P8 keydiff [137, 138, 139, 140] is the Italian translation keys.
- Japanese-only section heads retained from core （今週のトレンド,
  年末の数字 etc.) and P8 band subtitle, as in all ja siblings.

## TO-FILL

5 places preserved verbatim (P1 M-1 champion; P3 Kōhaku songs;
P4 figure champions; P4 ekiden winners; P4 Emperor Cup results).
Nothing invented.

## Conclusion

After the fixes, a full re-check found no remaining issues in the
Italian layer, keys, layout, or gates. Ready for independent
proofread. Not FINAL.
