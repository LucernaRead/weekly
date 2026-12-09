# Self-proofread round 1 — 2026-w51-pt-zh-cn

Builder self-check (NOT independent, NOT FINAL). Builder may not
self-certify FINAL; an independent proofread round is still required
before insertion.

## Method

- Full read of the rendered print PDF's text layer (`pdftotext`,
  2,637 lines, 48,553 bytes) — all 8 pages, headlines, article
  paragraphs, boxes, captions, exercises 1–150, answers 1–150.
- All 8 cards (`cards/p1…p8`) viewed at full page size.
- D2 CJK↔Latin boundary crops at 2× zoom: P7 A2/B2 teaching
  paragraphs, P1 gloss box, P2 gloss box, P8 keys 15–20.
- Cross-checked against core-pt (FINAL, round 3, 0 issues) and the
  W50 pt-zh-cn pair precedent.

## Verdict: CLEAN — 0 defects found

No fix was made after this read. (The D2 port and the Q150
type-check entry were planned build steps in the translation map,
not post-build fixes — no FIX-LOG.md.)

## Verified

- Core layer byte-identical: registry keys vs core 150/150, keydiff
  `[]`; freeze diff adjudicated PASS (added CJK 2,927 = the intended
  Chinese explanation layer; 0 removed CJK; 0 new Latin words).
- 150 exercises; A2 48 / B1 71 / B2 31; by page 10/18/18/18/18/18/12/38.
  Types: 完成句子 74 / 选择题 49 / 词语配对 12 / 造句 7 / 判断正误 3 /
  改写 4 / 写作 1. Model text 100 words.
- Q150 prints `150. ✓ 范文见下（100 词）` (type-check entry fixed the
  pt-en latent bug: `e_["type"] == "Escreva"` → `"写作"`).
- P8: 150/150 noted, compare CLEAN, keydiff `[]`; last answer baseline
  y=2550.59 (Q118 note, 2nd line), footer hline 2596 — 45.4 clear;
  P8 min font 10.125 pt (same as core).
- Dates/weekdays checked with `date -d` (America/Sao_Paulo): 14 Mon,
  15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 25 Fri,
  26 Sat, 2027-01-01 Fri — all match the edition.
- W50 pt promises honoured: 4th Advent candle Sun 20 Dec (purple);
  summer Mon 21 Dec 17h50; Enem reapplication Tue 15 + Wed 16;
  cinema Thu 17 (Avengers Wed 16, Dune Thu 17); Encontro de Natal
  Sat 26 Dec Palco Rio Copacabana; Christmas Fri 25 Dec; reader
  letters (editor example + disclosure, promise carries to VOL.9).
- Captions: 5/5 present with credits; P7 quotes: 8/8 with correct
  page attributions; VOL.9 preview band complete.
- TO-FILL: exactly 1 — P3 Prêmio Multishow 2026 winners (ceremony
  Wed 9 Dec, after press time).
- No internal labels in reader-facing text; no mojibake (U+FFFD: 0).
- D2 boundaries: spaces preserved at every checked CJK↔Latin
  junction (gloss boxes, P7 teaching paragraphs, P8 keys) — no eaten
  spaces.
- All 8 cards: no overflow, overlap, truncation, orphan, wrong
  image, or footer intrusion. Spill OBSERVE items on P7 (A PALAVRA
  box lines above the CARTAS box) confirmed visually inside their
  own boxes, no overlap.

## Observations (not defects, no change made)

1. P7 B2 Chinese paragraph condenses the Portuguese
   `«quando», «se» e «quem»` to `«quando»«se»«quem»` (no enumeration
   commas). Grammatical and clear as written; left as-is.
2. P1 `AGORA VOCÊ Vamos praticar` keeps the Portuguese `Vamos
   praticar` beside the box title — core design, same as pt-en/pt-de.

## Gates (all green or adjudicated-pass; full numbers in WEEKLY-KIT.md)

run.py rc=0 (TOTAL 150, zero warnings) · freeze baseline 8/8
byte-identical · freeze diff --strict-cjk adjudicated PASS ·
p8 extract 150/150, compare CLEAN · occlusion 0 flags (selftest OK) ·
boxtitle 20 titles, 289 body lines, 0 DEFECT · spill 0 SPILL ·
print/web text byte-identical (48,553 B raw; 106,011 B -layout) ·
three-way (a) 150/150 (b) 149/150, only Q150 ✓ by design (c) 64 checked,
0 missing.
