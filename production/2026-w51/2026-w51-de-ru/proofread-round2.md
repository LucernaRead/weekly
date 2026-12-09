# Proofread round 2 (independent) — 2026-w51-de-ru

Date: 2026-12-09. Reader: independent round-2 proofreader (not the builder).
Scope: full round per SOP §8 — all 8 rendered cards viewed in full
(`cards/p1-front.png` … `cards/p8-uebungen.png`), print PDF + web PDF +
SVG sources, `.text.md` read end-to-end (1,493 lines), all 150 answers
re-derived from stems/articles/charts, all three mechanical gates re-run
myself. Builder's round-1 report and SYNC-LOG were treated as claims
only, not evidence.

**Verdict: FINAL — 0 issues.**

## 1. Preconditions re-verified (SHAs, sizes)

| File | Size | SHA-256 (first 8) | Match brief |
|---|---|---|---|
| `2026-w51-de-ru.text.md` | 55,805 B | `e2a8c418…` | yes |
| `Die-Lucerna-VOL8-de-ru.pdf` (print) | 7,620,854 B | `dba79470…` | yes |
| `Die-Lucerna-VOL8-de-ru.web.pdf` | 458,404 B | `a1cab279…` | yes |
| `ABSTRACT.txt` | 659 B | `5a289966…` | yes |

ABSTRACT (Russian) checked: 14–20 December 2026, fourth Advent and
women's handball final Sunday 20 December, Bundesrat care decision,
Sachsen-Anhalt, Bitcoin, Spotify Wrapped, darts world championship,
jungle camp, 150 exercises, A2–B2 — all true to this issue, no fact
outside it.

## 2. Full text proofread (`.text.md` + rendered cards)

- **German core layer**: spelling, umlauts, case/gender agreement,
  verb conjugation, punctuation, no repeated words, no truncated
  sentences. No errors found. Freeze diff (below) confirms no core
  article text was altered: every removed German string is
  explanation-layer/furniture replaced by Russian, or a re-segmented
  fragment of the same content.
- **Russian explanation layer**: every glossed word occurs in the
  article it annotates; no gloss introduces a fact outside the core.
  Checked items include P1 gloss box (Adventskranz / Hauptrunde /
  Bundesrat / Mehrheit / Winterpause), P2–P6 gloss boxes and word
  lists, P7 Werkzeugkasten, Sätze-der-Woche glosses, Fehlerklinik
  notes, and all exercise instructions/type labels (fully Russian).
  One odd-looking gloss was traced, not flagged: P7
  «die Kerze = свет из воска» is a literal translation of core-de's
  own «die Kerze = ein Licht aus Wachs» (freeze diff, P7 removed
  strings) — core wording, faithfully translated.
- **Fonts**: 0 Cyrillic characters set in Newsreader (checked all 8
  SVGs programmatically). Russian is set in Noto Sans (explanation
  layer, per SOP §1.1); Noto Sans/Serif CJK SC elements are inherited
  from core-de (U+3000 separators — core-de P1/P8 use the same fonts).
- **Cross-references**: P1 contents list matches P2–P8 section titles
  and levels (S.2 A2, S.3 A2→B1, S.4 B1, S.5 B1, S.6 B2, S.7 A2→B2,
  S.8 alle); page refs «(Seite 3/4/5/6/7)» all point at the right
  pages; «Подробнее на страницах 3 и 7» is correct (word on P3 and
  P7); P7 next-issue band (VOL.9, Heiligabend Donnerstag 24.
  Dezember) is consistent with P8 writing task (best texts printed
  in VOL.9, Seite 7 «Leserbriefe»); footer «Страница N из 8» present
  on all 8 pages; VOL.8 everywhere.

## 3. Facts, dates, weekdays — re-checked independently

- `date -d` (Europe/Berlin): 2 Dec Wed, 8 Dec Tue, 11 Dec Fri,
  13 Dec Sun, 15 Dec Tue, 16 Dec Wed, 17 Dec Thu, 18 Dec Fri,
  19 Dec Sat, 20 Dec Sun, 21 Dec Mon, 24 Dec Thu — every
  weekday/date pairing in the issue is correct.
- Advent 2026: 1st Advent 29 Nov → 4th Advent 20 Dec; 26 days
  (29 Nov–24 Dec inclusive) ✓. Winter solstice Mon 21 Dec, 21:50
  CET — verified against external sources (20:50 UTC = 21:50 Berlin).
- Arithmetic re-derived: 2×25=50, 2×33=66, 2×17=34, 2×22=44,
  10 € + 50 % = 15 €; 393−131=262; 131×3=393 («dreimal so viel» ✓);
  Bitcoin 58,900 → 40,800 = −30.7 % ≈ 31 % in three days ✓;
  12th Spieltag goals 1+4+4+2+2+3+3+1+7 = 27 in nine games ✓;
  table Dortmund 27, Bayern 26, Leverkusen 25, Freiburg 24,
  Leipzig 22 ✓; AfD 39/83, majority 42 ✓; school holidays
  5 Länder from 21 Dec + 10 from 23 Dec + Bayern 24 Dec = 16 ✓.
- Exercises 57/58 (the two whose kickoff times are not printed in
  the paper): verified against the real MD13 schedule —
  Hamburg–Schalke Fri 11 Dec 20:30, Dortmund–Augsburg Sat 12 Dec
  15:30, Hoffenheim–Bayern Sun 13 Dec 17:30 — so 57. später
  (18:30 > 15:30) ✓ and 58. früher (Fri 11 Dec < Sun 13 Dec
  17:30) ✓. Core round 5 had already derived the same; external
  sources agree.
- Sätze der Woche (P7): all 8 quotes verbatim against the articles
  (P1 ×2, P2, P3, P4, P5, P6 ×2), page and level tags correct.
- MUSTER (P8): counted independently from the text — exactly
  100 words; verify.py agrees (strict count also 100).

## 4. All 150 answers re-verified

Numbering continuous 1–150 (P1 1–10, P2 11–28, P3 29–46, P4 47–64,
P5 65–82, P6 83–100, P7 101–112, P8 113–150), no gaps or duplicates.
Every key re-derived from its stem + article/chart:

- Fill-in/choice: 1–24, 29–33, 39–42, 47–51, 60–69, 83–92,
  121–132 — all match the articles (dates, scores, figures above).
- Matching: 25–28 (b/d/c/a), 52–55 (b/d/c/a), 141–144 (b/d/a/c)
  — definitions match the terms.
- Comparatives 56–59: mehr (27>26), später (18:30>15:30),
  früher (Fri< Sun 17:30), mehr (7 goals > 1 goal) ✓.
- Grammar 93–96, 101–112, 113–120, 133–140, 145–149: verb forms
  (3rd person singular in A/E, 1st/2nd person in dialogue G),
  passive (wird + Partizip II), «ob» indirect question, separable
  verbs — all correct. 139. «Über die Pflege wird am 18. Dezember
  vom Bundesrat entschieden.» ✓. 150. open task ✓.
- P8 keys read at native resolution (3 column crops) and cross-checked
  against the registry: all 150 present and legible; p8.py compare
  (below) confirms key-by-key equality with core.

## 5. Page-by-page visual check (cards, full view)

- **P1**: clean. Masthead, Russian subtitle/tagline, lead band,
  headline, gloss box, DIE WOCHE IN ZAHLEN, JETZT ÜBEN 1–6,
  FRAGEN DER WOCHE, contents, word of the week, KURZ & GUT,
  BLITZQUIZ 7–10. No line struck through any Russian text.
  The residual P1 SPILL (see §6) is visually contained — see below.
- **P2**: clean. Article, gloss box, RECHNEN, side boxes
  (Fahrplanwechsel / Wussten Sie das? / Und Sie? / Adventszeit),
  exercises 11–28. No overflow or overlap.
- **P3**: clean. Article, FESTWÖRTER, gloss box, 1930
  Weihnachtsmarkt image + caption + credit, exercises 29–46.
- **P4**: clean. Article, DIE ERGEBNISSE table (MD12 + DFB-Pokal
  + 13th Spieltag preview), gloss box, Kopfball image + caption,
  exercises 47–64. Table weekdays/times match the article.
- **P5**: clean. Article, Bitcoin chart (bars proportional:
  58.9 / 40.8 / 48.5), JUGENDWÖRTER, gloss box, exercises 65–82.
- **P6**: clean. Article, Entlastungsbetrag comparison + chart
  (131 bar vs 393 bar, ratio 1:3 ✓), DIE ZAHLEN, DIE DEBATTE,
  gloss box, exercises 83–100.
- **P7**: clean. Three lesson columns, BEISPIELE boxes, exercises
  101–112, LESERBRIEFE, SÄTZE DER WOCHE, FEHLERKLINIK, next-issue
  band. **NOCH EIN WORT fix verified**: the shortened 3-line gloss
  («der Adventskranz» (страница 1): венок с четырьмя свечами.
  В четвёртый Адвент горят все.) fits inside the box fill with
  margin — 0 SPILL on this page (spill_sweep confirms).
- **P8**: clean. Batteries A–H (113–150), MUSTER (100 words),
  ANTWORTEN keys in 3 columns, Fussball 1905 image + caption.
  Last content baseline y=2552.0 (measured from SVG), 8 px above
  the 2560 content bottom; P8 minimum font 9.75 pt (verify.py).

## 6. Residual P1 SPILL — independently verified, benign

- spill_sweep on de-ru: 1 SPILL — «Mittwoch, 2. Dezember.
  (Seite 5)», x=1461.5, y=2300.4, BELOW +10.40 px.
- Byte-identical in core-de and de-en: same text, same
  coordinates, same +10.40 px flag; spill_sweep on core-de and on
  de-en each report the identical single SPILL. It is core content,
  not a fan-out defect.
- Visual check at native resolution (crop of the KURZ & GUT box):
  the line sits fully inside the cream box fill with clear margin
  below it; it is not clipped, not struck through, and does not
  touch the BLITZQUIZ rule below. Harmless. Not an issue.

## 7. Mechanical gates — re-run by me (scratch: `scratch-proof-de-ru-r2-dec09/`)

- **p8.py compare** (core P8 vs edition P8, total 150):
  `status: CLEAN`, 150/150 noted on both sides, `missing=[]`,
  `extra_count=0`, `uncertain=[]`, `keydiff=[]`. rc=0.
  (`p8-compare.json`)
- **occlusion_audit.py**: synthetic selftest OK (all 6 planted
  classes fired, clean controls silent); edition run: **0 flags**.
  rc=0. (`occlusion.json`)
- **boxtitle_check.py**: 32 titles, 490 body lines,
  **0 DEFECT, 0 OBSERVE, 0 marginal**.
- **spill_sweep.py**: 32 boxes, 104 candidates, **1 SPILL**
  (the P1 item, §6), 103 OBSERVE.
- **freeze.py diff** (core SVG vs edition SVG):
  added CJK total 6 — U+3000 ×6 only (P1 ×3, P8 ×3, separator
  spaces in Russian furniture); added Latin total 199.
  Spot-check: the added Latin strings are run-split fragments of
  the P8 answer keys and gloss lines (e.g. `) · 114. A
  (entscheidet, 3-`, `(29:23) · 128. B (2. Dezember) · 129. A (`),
  and the removed strings are the same keys/glosses re-segmented
  plus German explanation-layer text replaced by Russian — no
  article text, no exercise stem, no key deleted. Adjudication
  confirmed. (`freeze-diff.json`, `freeze-diff.log`)
- **pdftotext print vs web**: byte-identical, 109,906 B,
  md5 `467798479aa45ba730c972a2fe81bea4`.
- **web PDF images**: `pdfimages -list` — 5/5 `jpeg` (DCTDecode),
  0 Flate.
- **verify.py** (independent re-run): rc=0; TOTAL 150, numbering
  continuous 1..N, SVGs byte-identical after re-run, MUSTER 100
  words, P8 min font 9.75 pt, registry freeze vs core 150/150,
  84 translated notes, chart arithmetic confirmed
  (2×25=50, 2×33=66, 2×17=34, 2×22=44; 393−131=262;
  58.9→40.8 = −30.7 %). All 4 file SHAs unchanged after the
  re-run. (`verify-r2.log`)
- P8 chart bars (verify.py): P5 706.8/489.6/582.0, P6 288.2/864.6
  — proportional to the stated values.

## Issues found

None. 0 issues.

**Verdict: FINAL — 0 issues.**
