# Proofread round 2 — 2026-w51-de-ko (German core + Korean explanations)

**Verdict: FINAL — 0 issues.**

- Date: 2026-12-09. Proofreader: independent round-2 proofreader (not the builder).
- Sources checked: all 8 rendered cards (`cards/*.png`, 1950 px) read visually end
  to end, print PDF text layer (`pdftotext -layout`), web PDF text layer,
  `2026-w51-de-ko.text.md` (1497 lines), the P8 SVG registry, and the frozen
  `core-de/` SVGs. The builder's round-1 report and KIT were read only as
  pointers to what to re-check; every finding below is from my own re-run.
- Note on method: `verify.py` was re-run in the edition directory as part of
  this round; it re-saved the SVGs (mtimes 17:38) but reported them
  byte-identical, and the four deliverable SHAs below were re-checked after
  that run and are unchanged.

## SHA verification (re-checked, matches brief/KIT)

- `2026-w51-de-ko.text.md`: 49,841 B, `c093d7d2…`
- print `Die-Lucerna-VOL8-de-ko.pdf`: 10,114,986 B, `e5c91a05…`, 8 pages,
  1462.5 × 2025 pt
- web `Die-Lucerna-VOL8-de-ko.web.pdf`: 1,471,008 B, `c1fb71d3…`
- `ABSTRACT.txt`: 374 B, `663f87b2…`

## Mechanical gates — independently re-run

1. **p8.py compare** (core P8 vs edition P8, total 150): **CLEAN** —
   core 150 noted, edition 150 noted, missing=[] extra_count=0
   uncertain=[] keydiff=[].
2. **occlusion_audit.py** (selftest first): selftest OK (all six planted
   classes fired, clean controls silent); edition audit **0 flags**.
3. **freeze.py diff** (core SVG vs edition SVG): added CJK 2173 chars,
   added Latin 216 strings — totals exactly as the builder reported, and I
   adjudicated them myself:
   - Added CJK: 290 distinct characters, **all Hangul or U+3000** — no Han,
     Kana, or Cyrillic. All Korean explanation layer.
   - Added Latin 216: inspected the full list — all are run-split fragments
     of frozen German text (vocab/gloss lines split at Korean boundaries,
     e.g. `der Adventskranz: `, `— der Fahrplanwechsel: `; P8 key-flow
     fragments split at Korean note boundaries, e.g. `1. vierte (12`,
     `) · 2. 18. Dezember (12`; `VOL.8` footer splits; `— VOL.9` teaser
     split). No new German content.
   - Removed strings (292): inspected all 169 with German markers — every
     one is explanation-layer German replaced by Korean (vocab glosses,
     `tb` explanations, P7 phrase 2nd elements, P8 key notes) or furniture
     (`Seite N von 8`, `ERKLÄRUNGEN AUF DEUTSCH`, instructions) replaced by
     Korean. No article, headline, exercise-stem, or MUSTER German removed.
     The P7 items that at first look like missing core sentences (e.g.
     `Der Sonntag, an dem die vierte Kerze brennt.`, `16 Millionen Bäume —
     jedes Jahr.`) are the Sätze-der-Woche 2nd-element glosses, correctly
     rendered in Korean in the edition; the quoted German sentences
     themselves are all present verbatim.
4. **pdftotext print vs web**: byte-identical, 102,855 B each.
5. **verify.py** (re-run): rc=0. TOTAL 150; by page 10/18/18/18/18/18/12/38;
   by level A2 69 / B1 68 / B2 13; numbering continuous 1..150; SVGs
   byte-identical after re-run; style audit pass; CJK on all 8 pages;
   fullwidth punctuation 0; P8 min font 13.0 SVG units = 9.75 pt (floor
   met, exactly at floor); MUSTER 100 words (recounted independently from
   the SVG: exactly 100, identical to core); registry freeze vs core
   150/150 page/level/key; 113 notes translated; no stale strings
   (`Le Lucerna`, `The Lucerna`, `VOL.7`, `TODO`, `TO-FILL`, `译注`,
   `ERKLÄRUNGEN AUF DEUTSCH`, `Antworten auf Seite 8` all absent).
6. **Web PDF images**: `pdfimages -list` shows all 5 images with `image`
   (JPEG/DCTDecode) encoding — no Flate raw-pixel images.
7. **Chart bars**: P5 widths 706.8/489.6/582.0 = 12 × 58.9/40.8/48.5;
   P6 widths 288.2/864.6 = 2.2 × 131/393. Both proportional.

## Full proofread — page by page (rendered cards + text layer)

- **P1 front:** masthead, subtitle, tagline, headline, 5-paragraph lead,
  gloss line, numbers box, JETZT ÜBEN 1–6, FRAGEN box, sommaire, word of
  the week, advent image + caption + credit (PHILIP János 2015, CC0),
  KURZ & GUT, BLITZQUIZ 7–10. Footer + `제1면 / 총8면`. Clean.
  - **Word-of-the-week fix re-verified visually (zoomed crop):** the
    second line `자세한 내용은 3면과 7면에 있어요.` now sits clearly below
    the row-B rule with daylight above it — no strikethrough. Fix
    confirmed on the rendered card, not just in the audit log.
  - Sommaire page/level tags match the actual pages (S.2 A2, S.3 A2→B1,
    S.4 B1, S.5 B1, S.6 B2, S.7 A2→B2, S.8 alle).
- **P2 Leben:** article, 4 col-3 boxes, RECHNEN strip, exercises 11–28.
  Korean gloss and UND SIE correct. Clean.
- **P3 Kultur:** article, facts/vocab/UND SIE/TIPP boxes, 1930 market
  image + caption + credit (Wilhelm Ritter, public domain), exercises
  29–46. Clean.
- **P4 Sport:** article, kopfball image + caption + credit (DVIDS, PD),
  results table (11 rows), exercises 47–64. Clean.
- **P5 Jugend:** article, Bitcoin chart (bars 58.900 / 40.800 / 48.500 $,
  values on both sides), facts/words/UND SIE boxes, exercises 65–82.
  Clean.
- **P6 Vertiefung:** article, numbers box, debate box, comparison box,
  Entlastungsbetrag chart (131 € / 393 €), exercises 83–100. Clean.
- **P7 Sprache:** A2/B1/B2 lessons with BEISPIELE boxes, exercises
  101–112, lesesaal image + caption + credit (Carol M. Highsmith, PD),
  toolbox, reader letters (editor's example, honestly flagged as such —
  no real reader letters had arrived by deadline), word of the week,
  8 Sätze der Woche with Korean glosses + `Seite n · level` tags, error
  clinic (FALSCH/RICHTIG ×4 with Korean notes), next-issue teaser. Clean.
- **P8 Übungen:** batteries A–H (cloze 113–120, MC 121–132, reading
  129–132, sentence building 133–136, paraphrase 137–140, matching
  141–144, dialogue 145–149), football 1905 image + caption + credit,
  writing strip, MUSTER (100 words), ANTWORTEN keys flow ending
  2264/2560 with all 150 keys + Korean notes. Zoomed crop of the answers
  block: fully legible, no clipping, ends `150. offene Aufgabe (자유 채점)`,
  clear of the footer. Clean.

## Answers — all 150 re-verified against stems, article, and charts

Every key was checked against its stem and source text; all 150 are
correct. Spot-verified arithmetic: 2×25=50, 2×33=66, 2×17=34, 2×22=44,
10+50%=15; 393−131=262; 393=3×131; (58.9−40.8)/58.9≈30.7%≈31%; MD12
goals 1+4+4+2+2+3+3+1+7=27; AfD 39/83, majority 42, three short.
Answer keys in `.text.md` are byte-identical to the FINAL donor `de-en`
for all 150 items (levels also all match); only the note text and type
labels are translated into Korean. `.text.md` structure vs de-en:
EXERCISE 124/124, MATCH 24/24; answers section numbered 1–150, no gaps
or duplicates.

## Facts, dates, weekdays — re-checked with the calendar

Week 14–20 Dec 2026: Mon 14, Tue 15, Wed 16, Thu 17, Fri 18, Sat 19,
Sun 20; Mon 21 Dec; Fri 1 Jan 2027; Thu 24 Dec. All weekday claims in
the edition agree: Fahrplanwechsel Sun 13 Dec; Flixtrain since Mon 7 Dec;
ferien from Mon 21 Dec; Heiligabend Thu 24 Dec; Advents 29 Nov / 6 Dec /
13 Dec / 20 Dec (Advent 2026 = 26 days, 29 Nov–24 Dec inclusive);
Bundesrat Fri 18 Dec; Landtag Tue 8 Dec, second ballot by Tue 15 Dec;
Bundesliga MD14 Bayern–Bremen Fri 18 Dec 20:30, Leipzig–Dortmund Sat
19 Dec 18:30; DFB-Pokal Tue 1 / Wed 2 Dec; Handball semi Fri 18 Dec,
final Sun 20 Dec, Slovakia Tue 8 Dec, Hauptrunde from Fri 11 Dec;
Champions League Tue 8 / Wed 9 Dec; Biathlon Le Grand-Bornand 10–13 Dec;
Bitcoin Wed 2 → Sat 5 → Mon 7 Dec; Wrapped Wed 2 Dec; Darts-WM from
Fri 11 Dec, Schindler vs Vandenbogaerde Fri 18 Dec, Pietreczko vs Klose
Sat 19 Dec; Dune previews Tue 15 Dec, premiere Thu 17 Dec, Avengers
Wed 16 Dec; ex. 98 key `Kurzzeitpflege`; ex. 51 key `Zweiter im Sprint`
(C). All confirmed.

## Korean explanation layer — checked item by item

Every gloss, vocab list, UND SIE box, instruction, type label, P7
toolbox/clinic/Sätze gloss, and all 113 translated P8 notes were read
against the German text they explain. All are faithful: the glossed word
appears in the article, numbers/dates/scores in notes are unchanged
(`12월 20일`, `42표`, `1,600만`, `40,800달러`), and no note introduces a
fact outside the core. Korean is natural and correctly spelled
throughout; syllable-level line breaks (e.g. `화/환`) are normal Korean
wrapping, not defects. No Korean line on any page is struck through by a
rule — checked visually on all 8 cards and by the occlusion audit.

## Checked and deliberately NOT flagged

- **Ex. 57/58** (Leipzig–Dortmund `später` vs Dortmund–Augsburg;
  Hamburg–Schalke `früher` vs Hoffenheim–Bayern): the compared kickoff
  times are not printed in the results table. The stems and the P8 key
  notes (`18:30 > 15:30`, `Hamburg–Schalke vor Topspiel`) are
  byte-identical to the frozen `core-de` (verified in both SVGs), i.e.
  core content that passed five core proofread rounds; the answers are
  self-consistent with the standard Saturday 15:30 slot vs the 18:30
  Topspiel. Not a fan-out defect; nothing to fix in this edition.

## Open items

None.
