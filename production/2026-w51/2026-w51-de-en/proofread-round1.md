# Proofread — Round 1 (2026-w51-de-en)

Visual proofread of the rendered product: all 8 cards (`cards/*.png`, final
build after the P2 fix + re-render), the P8 keys at 2× (both halves), and the
P2 fix region at 2×. Read on 2026-12-07.

## Per page

- **P1** — Masthead, subtitle `GERMAN WEEKLY VOL.8 FOURTH ADVENT AND
  HANDBALL FINAL`, tagline, headline, gloss, BLITZQUIZ 7–10, footer
  `Page 1 of 8`. Clean; no overlap, no cut text.
- **P2** — Feature, gloss box `Note — der Fahrplanwechsel: …`, col-3 boxes,
  `UND SIE?` in English, RECHNEN WIR MAL, exercises 11–28. The fix region
  (`Jahr.` line + RECHNEN rule) checked at 2×: the rule sits clearly below
  the `Jahr.` line with clean space. Footer `Page 2 of 8`.
- **P3** — Article, gloss box, FESTWÖRTER (English glosses), `UND SIE?`,
  DER TIPP, 1930 market image + caption, exercises 29–46. Clean.
- **P4** — Article, results table (12. Spieltag & DFB-Pokal, all rows
  legible), gloss box, `UND SIE?`, exercises 47–64. Clean.
- **P5** — Article, Bitcoin chart (bars + values), gloss box,
  JUGENDWÖRTER, `UND SIE?`, exercises 65–82. Ex. 71 reads
  `Am 2. Dezember erschien das Spotify ___.` (key `Wrapped`, unchanged).
  Clean.
- **P6** — Article, comparison box, bar chart, DIE ZAHLEN, DIE DEBATTE,
  gloss box, exercises 83–100. Clean.
- **P7** — Three lessons (A2/B1/B2), WERKZEUGKASTEN with English glosses,
  LESERBRIEFE (editor's example + disclosure: no real letters had arrived
  by press time, they will appear in VOL.9), NOCH EIN WORT, SÄTZE DER
  WOCHE with English translations, FEHLERKLINIK with English notes,
  VOL.9 teaser band. Clean.
- **P8** — Battery A–H (113–150), MUSTER `Model text (100 words)`,
  ANTWORTEN `ALL ANSWERS WITH SHORT NOTES (PAGES 1–8)`. Keys checked at
  2×, both halves: legible throughout. Spot checks: 11. 13. Dezember,
  16. 50 (2 × 25 = 50), 71. Wrapped (Jahresrückblick), 101. leuchtet
  (3. Person), 116. B (schaut 3. Person — stem `Am Freitag`, round-4 fix
  preserved), 141–144 matching keys, 145–149 dialogue keys, 150. offene
  Aufgabe. All match the registry. Footer `Page 8 of 8`.

## Weekday check (re-verified after translation, `date -d`, Europe/Berlin)

All weekday+date pairs correct: Sonntag 20 Dec, Freitag 18 Dec, Mittwoch
2 Dec, Dienstag 8 Dec, Montag 21 Dec, Freitag 11 Dec, Samstag 19 Dec,
Dienstag 15 Dec, Donnerstag 24 Dec, Donnerstag 17 Dec, Sonntag 13 Dec,
Samstag 5 Dec, Mittwoch 9 Dec, Mittwoch 16 Dec; short forms Di 01.12.,
Fr 04.12., Mi 02.12., Mo 07.12., Sa 05.12., So 06.12., So 13.12.

## Defect found and fixed during the gates (before this visual round)

One defect, found by the occlusion audit on the first build: the full-width
RECHNEN rule on P2 cut through the article's last line `Jahr.`
(`[LINEX] p2-leben.svg 'Jahr.'`). Root cause: the RECHNEN section's `dy`
was computed from the col-3 boxes only; the shorter English UND SIE box
pulled `dy` to 1519.6, rule at 1507.6, through the feature flow's col-0
last line (ink to y≈1518.3). Fix in `content12.py`: `dy = max(sy3 + sh
+ 26, 1545)` (rule at 1533, ~15 clear of the ink). A higher floor (1566)
was tried first and overflowed the P2 exercises flow (the 395-unit
match_set no longer fit col 3), so the floor stays at the minimum that
clears. Rebuilt, re-rendered P2 + both PDFs, re-ran all gates, and
confirmed the fix visually at 2×. The visual round on the final product
found no further issues.

## Gates (final build)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys flow end 2327
  (inside the 2560 guide).
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs byte-identical
  after verify run, style audit clean, P7 verbatim 2× each, no forbidden
  terms, no CJK, English footer + `Page N of 8` on all 8 pages, MUSTER
  label + 100 words, P8 floor 9.75pt, registry freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 247 added Latin strings, all explanation-layer /
  furniture, reviewed string by string; removed strings all German
  furniture / explanations — no article text, no keys, no notes removed.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- `pdftotext` print vs web: byte-identical (103,431 bytes each).
- Registry vs core: page/level/key/note identical 150/150; types differ
  only by the translated labels (expected).
- `.text.md` export: 48,423 bytes, 150 exercises, registry keydiff [].

**Verdict: FINAL — 0 issues.**
