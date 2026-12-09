# Proofread — Round 1 (2026-w51-de-nl)

Self-proofread of the rendered product: the full print text
(`scratch-fanout-de-nl-dec09/print-layout.txt`, 103,394 B, read end to
end), all 8 cards (`cards/*.png`, final build), the P8 keys at 2× (both
halves), and the P2 RECHNEN region + P6 ZAHLEN box at 2×. Read on
2026-12-09. The German core is frozen byte-identical to FINAL `core-de`
(registry freeze 0 mismatches; `freeze.py diff` reviewed string by
string), so this round checks the Dutch explanation layer, the layout,
and that every core fix survived the fan-out.

## Per page

- **P1** — Masthead, subtitle `DUITS WEEKBLAD VOL.8 VIERDE ADVENT EN
  HANDBALFINALE`, tagline `TEKSTEN IN HET DUITS UITLEG IN HET
  NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS`, headline, gloss
  (`der Adventskranz: de krans met vier kaarsen · die Hauptrunde: de
  tweede ronde van een toernooi · der Bundesrat: de kamer van de
  deelstaten · die Mehrheit: meer dan de helft van de stemmen · die
  Winterpause: de winterstop`), BLITZQUIZ 7–10 with `Lees pagina 1 en
  kies het juiste antwoord` / `Antwoorden op pagina 8`, Advent photo +
  caption, footer `Pagina 1 van 8`. Clean; no overlap, no cut text.
- **P2** — Feature, gloss box (`Uitleg — der Fahrplanwechsel: de dag
  waarop de spoorwegen nieuwe tijden invoeren · der Zwischenhalt: een
  stop onderweg · je laufenden Meter: per meter lengte · vorläufig:
  nog niet definitief · die Geldbörse: de portemonnee`), col-3 boxes,
  `UND SIE?` in Dutch (`En u? Reist u met de trein naar de
  kerstvakantie? … Schrijf twee zinnen in het Duits!`), RECHNEN WIR MAL
  (`De cijfers van de week`), exercises 11–28. The fix region checked
  at 2×: the RECHNEN rule sits clearly below the `Jahr.` line with
  clean space. Footer `Pagina 2 van 8`.
- **P3** — Article, gloss box, FESTWÖRTER (Dutch glosses), `UND SIE?`
  (`En u? Drinkt u glühwein op de kerstmarkt? Wat kost hij bij u?
  Schrijf twee zinnen in het Duits!`), DER TIPP, 1930 market image +
  caption, exercises 29–46 (`Beslis: juist of onjuist?`, `Zet de
  woorden op volgorde!`, `Vul in uit het kader.`). Clean. (The word-bank
  split `Wintersonnenwende · Pfand` across the top of col 2 is the
  core's own N1 cosmetic layout, carried over unchanged.)
- **P4** — Article, results table (12. Spieltag & DFB-Pokal, all rows
  legible), gloss box, `UND SIE?` (`En u? Dortmund of Bayern — wie
  wordt herfstkampioen? En wie wint het EK handbal?`), exercises 47–64.
  Clean.
- **P5** — Article, Bitcoin chart (bars + values), gloss box, JUGENDWÖRTER
  (Dutch glosses), `UND SIE?` (`En u? Wie is uw topartiest van 2026?
  Heeft u bitcoin — of alleen een Wrapped?`), exercises 65–82. Ex. 71
  reads `Am 2. Dezember erschien das Spotify ___.` (key `Wrapped`,
  unchanged). Clean.
- **P6** — Article, comparison box, bar chart, DIE ZAHLEN (checked at
  2×: all five rows have clear number/description separation; the
  `131 → 393` row wraps cleanly), DIE DEBATTE, gloss box, exercises
  83–100. Clean.
- **P7** — Three lessons (A2/B1/B2), DER WERKZEUGKASTEN with Dutch
  glosses (`20. Dezember = vierde advent`, `die Kerze = een licht van
  was`, `anzünden = een kaars aansteken`, `Es steht noch aus. = De
  uitslag staat nog open.`, `verfallen = verloren als je het niet
  gebruikt`, `Meiner Meinung nach ... = Ik vind ...`), LESERBRIEFE
  (editor's example + disclosure: no real letters had arrived by press
  time, they will appear in VOL.9), NOCH EIN WORT (`«der
  Adventskranz» (pagina 1): een krans met vier kaarsen. Op de vierde
  advent branden ze alle vier.`), SÄTZE DER WOCHE with Dutch
  translations (`Letterlijk geciteerd uit de artikelen van dit nummer —
  het paginanummer staat erbij`), FEHLERKLINIK with Dutch notes
  (including `Euro heeft geen meervoud met -s: één euro, vijf euro.
  Maar: de euro's in de spreektaal.`), VOL.9 teaser band. Clean.
- **P8** — Battery A–H (113–150), MUSTER `Modeltekst (100 woorden)`,
  ANTWORTEN `ALLE ANTWOORDEN MET KORTE UITLEG (PAGINA'S 1–8)`. Keys
  checked at 2×, both halves: legible throughout. Spot checks: 11. 13.
  Dezember, 16. 50 (2 × 25 = 50), 46. `werden + Adjektiv:
  Zustandsänderung`, 57. später (18.30 > 15.30), 71. Wrapped
  (Jahresrückblick), 98. Kurzzeitpflege, 101. leuchtet (3. Person),
  116. B (schaut 3. Person — stem `Am Freitag`, round-4 fix preserved),
  118. A (spielt 3. Person — stem `Am Samstag`, round-4 fix preserved),
  141–144 matching keys, 145–149 dialogue keys, 150. offene Aufgabe.
  All match the registry. Footer `Pagina 8 van 8`.

## Weekday check (re-verified after translation, `date -d`, Europe/Berlin)

All weekday+date pairs correct: Sonntag 20 Dec, Freitag 18 Dec,
Mittwoch 2 Dec, Dienstag 8 Dec, Montag 21 Dec, Freitag 11 Dec,
Samstag 19 Dec, Dienstag 15 Dec, Donnerstag 24 Dec, Donnerstag 17 Dec,
Sonntag 13 Dec, Samstag 5 Dec, Mittwoch 9 Dec, Mittwoch 16 Dec; short
forms Di 01.12., Fr 04.12., Mi 02.12., Mo 07.12., Sa 05.12., So 06.12.,
So 13.12.

## Numbering check (programmatic, after the visual read)

- Answers block in `print-layout.txt`, whitespace-normalized: 150/150
  numbers present, none missing.
- `.text.md` answers, whitespace-normalized: 150/150, none missing.
- (An earlier naive regex pass reported 5 "missing" answers — 43, 45,
  73, 75, 110 — because `pdftotext -layout` breaks the line right after
  the number; re-running on normalized text shows all 150 present. Not
  a defect.)

## Defects found in this round

None. Zero issues in the full round.

## Gates (final build)

- `run.py`: TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE; P8-keys flow end
  2327 (inside the 2560 guide).
- `verify.py`: rc=0 — TOTAL 150, numbering continuous, SVGs
  byte-identical after verify run, style audit clean, P7 verbatim 2×
  each, no forbidden terms, no CJK, Dutch footer + `Pagina N van 8` on
  all 8 pages, top band no overlap, edition line width 1219.42 < 1774,
  MUSTER label + 100 words, P8 floor 9.75pt, registry freeze OK 150/150.
- `freeze.py baseline` (core re-render): 8/8 SVGs byte-identical.
- `freeze.py diff` core vs edition: rc=0; added CJK only U+3000
  separators (6); 255 added Latin strings, all explanation-layer /
  furniture, reviewed string by string (`freeze-strings-review.txt`,
  432 lines); removed strings all German furniture / explanations — no
  article text, no keys, no notes removed.
- `p8.py extract`: 150/150 noted. `p8.py compare`: CLEAN, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- `occlusion_audit.py`: 0 flags (selftest OK).
- Web PDF slimming: unslimmed 1,193,792 B (5/5 Flate) →
  `flate_to_jpeg.py --quality 80` → 347,511 B, 5/5 DCTDecode
  (`pdfimages -list` + pikepdf); `pdftotext` print vs slim
  byte-identical (46,545 B default, 103,394 B `-layout`); P8 min span
  9.75pt on both; render diff worst 0.000259 (p1), all ≤0.0005. See
  `SLIM-LOG.md`.
- Registry vs core: page/level/key/note identical 150/150; types differ
  only by the translated labels (expected).
- `.text.md` export: 48,802 bytes, 150 exercises, registry keydiff [].

**Verdict: FINAL-candidate — 0 issues in the full round.**
