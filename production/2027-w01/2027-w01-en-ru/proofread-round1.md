# Proofread round 1 (builder self-check) — 2027-w01-en-ru (VOL.11)

Builder self-check only — **not FINAL**. Independent proofread
still required (SOP §8.4).

## Scope checked

- Full Russian explanation layer against core-en sources: masthead
  badge (ТЕКСТЫ ПО-АНГЛИЙСКИ　ПОЯСНЕНИЯ ПО-РУССКИ), furniture,
  footers (Страница N из 8), glosses (Прим. —), bridges
  (Примечание:), captions, exercise instructions/types, answer
  notes, Readers' Corner disclosure, ABSTRACT.txt (Russian, single
  line, no ASCII double quotes).
- Core layer untouched: freeze baseline 8/8 byte-identical;
  freeze diff removed strings explanation/furniture/captions only;
  added CJK 12 all U+3000.
- All 150 answer keys vs core p8 extract: identical except Q150
  (open-question key in Russian). Q115 = wears, note
  "wears = третье лицо". Registry 150, pages 10/17/18/18/18/18/12/39,
  levels A2 60 / B1 68 / B2 22, MODEL 92 words.
- Dates/weekdays with `date -d` (Europe/London): Mon Jan 4,
  Tue Jan 5, Wed Jan 6, Thu Jan 7, Fri Jan 8, Sun Jan 10,
  Mon Jan 11, Sun Jan 17, Mon Jan 25, 2027; press Mon Dec 28, 2026.
  All match the printed core text and Russian captions/notes.
- TO-FILL: 6 markers (T1 ×2 P1+P4, T2 P4, T3 P5, T4 P6, T5 P6)
  in text export and PDF text; no answer depends on them.
- Golden sentences: each exactly 2× in text export.
- Duplicate-word scan clean; no "wear = plural" residue.
- 8 cards inspected visually (P1–P8): no overflow, overlap, footer
  intrusion or tofu after fixes below. Caption seams re-checked at
  crop magnification (P1/P3/P4).
- Gates: run TOTAL 150 zero warnings; occlusion 0 flags;
  boxtitle 30 titles 0 DEFECT; spill 46 boxes 0 SPILL;
  p8 EXTRA_ONLY missing=[] extra=[103] keydiff=[150];
  pdftotext print=web=raws byte-identical 54,771 B;
  pdfinfo 8 pages both; pdffonts all embedded;
  P8 answers last baseline y=2558.78, min font 15 units.

## Defects found and fixed (explanation layer only)

1. P1 searches-chart line "столбцы показывают относительный
   интерес," overflowed its box (boxtitle DEFECT +32.5px) →
   shortened to "столбцы показывают интерес,".
2. Answer note "32 кубковых матча" (17 chars) broke the P8
   note-print rule (≤12 chars), dropping Q48's printed note
   (p8 SHORT missing=[48]) → "32 матча" (all 4 occurrences).
3. P2 phrase-panel sub "к новому учебному периоду" wider than its
   panel on the card → "к новому периоду".
4. Latin↔Cyrillic serif caption seams glued on cards
   ("Palaceв", "Groundв", "краю.Sydney") → junction pad
   (size×0.2) at those run boundaries in svglib Page.text;
   wrap geometry unchanged, anchored totals include pads.

After fixes: rebuilt in scratch, all gates re-run green,
re-rendered under render lock (own lock released), 8 cards
re-inspected clean, pdftotext print=web byte-identical.

## Retained / adjudicated

- p8 EXTRA_ONLY Q103: note "cup = FA Cup" printed in both core
  and this edition; core parser misses it at a wrap split,
  Russian layout parses it. Adjudicated acceptance per SOP.
  Printed header "76 with short notes" matches core.
- Print PDF 1,008,886 B (>1MB, Cyrillic subsets; de-ru precedent).
- Exercise type "Paraphrase" stays English (en-de precedent);
  its instruction/note are Russian.
- Image credit lines stay English (core/en-de precedent).

## Verdict

Zero remaining findings in builder self-check. **Not FINAL** —
awaiting independent proofread.
