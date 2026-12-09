# Proofread round 1 — 2026-w51-de-ko (German core + Korean explanations)

- Date: 2026-12-09. Proofreader: build agent (self-proofread).
- Sources checked: all 8 rendered cards (`cards/*.png`, 1950 px) read visually,
  plus the printed text layer (`pdftotext` on the print PDF) and the registry.
- Verdict: **FINAL candidate — zero issues in this round.**

## Method

1. Read all 8 cards end to end (headlines, articles, boxes, charts, exercises,
   images + credits, footer + page line on every page).
2. Cross-checked facts against the core: MD14 times (Bayern–Bremen Fri 18 Dec
   20:30, Leipzig–Dortmund Sat 19 Dec 18:30), Schindler–Vandenbogaerde darts
   Fri 18 Dec, Leipzig–Dortmund on Saturday (not Sunday), ex. 98 key
   `Kurzzeitpflege`, ex. 51 gloss `Zweiter im Sprint`, ex. 46 gloss
   `werden + Adjektiv: Zustandsänderung`.
3. Mechanical gates (see WEEKLY-KIT.md §gates) all green before this read.

## Findings fixed during this round

1. **Occlusion LINEX on P1 (fixed, re-verified).** The word-of-the-week second
   line `자세한 내용은 3면과 7면에 있어요.` was struck through by the row-B
   rule at y=1844: Hangul glyphs use the full em height, so at the same
   baseline where de-en's Latin ink clears the rule by ~1 px, the Korean ink
   crossed it. Fix: `content12.py`, second word-of-week para `wy + 10` →
   `wy + 14` (no text changed). Re-ran `run.py` + `occlusion_audit.py`:
   0 flags; re-rendered cards + both PDFs; re-ran `verify.py` (rc=0).

## Page-by-page read (this round, after the fix)

- **P1 front:** masthead, top strip, subtitle `독일어 주간지 VOL.8 네 번째
  대림절과 핸드볼 결승`, tagline, headline, 5-paragraph lead, gloss line,
  numbers box, JETZT ÜBEN 1–6, FRAGEN box, sommaire, word of the week
  (2nd line now clears the rule), advent image + caption + credit, KURZ & GUT,
  BLITZQUIZ 7–10. Footer + `제 1 면 / 총 8 면`. Clean.
- **P2 Leben:** article, 4 col-3 boxes (incl. UND SIE? in Korean), RECHNEN
  rule clear of the feature flow, exercises 11–28 incl. match_set 25–28.
  Footer + pageline. Clean.
- **P3 Kultur:** article, facts/vocab/UND SIE/TIPP boxes, 1930 market image +
  caption + credit (Wilhelm Ritter, public domain), exercises 29–46. Clean.
- **P4 Sport:** article, kopfball image + caption + credit (DVIDS, public
  domain), results table (11 rows, MEZ note), exercises 47–64. Clean.
- **P5 Jugend:** article, Bitcoin chart (bars 58.900 / 40.800 / 48.500 $ with
  values on both sides), facts/words/UND SIE boxes, exercises 65–82. Clean.
- **P6 Vertiefung:** article, numbers box, debate box, comparison box,
  Entlastungsbetrag chart (131 € / 393 €), exercises 83–100. Clean.
- **P7 Sprache:** A2/B1/B2 lessons with BEISPIELE boxes, exercises 101–112,
  lesesaal image + caption + credit (Carol M. Highsmith, public domain),
  toolbox, reader letters, word of the week, 8 phrases of the week with
  Korean glosses + `Seite n · level` tags, error clinic (FALSCH/RICHTIG ×4),
  next-issue teaser. Clean.
- **P8 Übungen:** battery A–G (cloze 113–120 with option lines, MC 121–132,
  reading 129–132, sentence building 133–136, paraphrase 137–140, matching
  141–144, dialogue 145–149 with chips + option lines), football 1905 image
  + caption + credit, writing strip, MUSTER (100 words), ANTWORTEN keys flow
  ends 2264/2560 with all 150 keys + Korean notes. Clean.

## Checks

- No overflow, overlap, struck-through text, or footer intrusion on any page.
- All 5 images present with correct credits (see WEEKLY-KIT.md §4).
- Korean everywhere the explanation layer belongs; German core byte-identical
  to core-de per the freeze diff adjudication (WEEKLY-KIT.md §gates).
- P8 answers min font 13.0 SVG units = 9.75 pt (floor met, exactly at floor).
- `.text.md` structure verified against de-en (EXERCISE 124/124, MATCH 24/24;
  every remaining line difference is an English→Korean explanation translation
  or a de-en stub-exporter artifact, see WEEKLY-KIT.md §text-export).
