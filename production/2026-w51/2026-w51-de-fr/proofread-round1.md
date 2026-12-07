# Proofread round 1 (self) — 2026-w51-de-fr

Builder's self-proofread on the rendered product (cards in the edition
dir, rendered 2026-12-07 18:51–18:54 UTC under the shared lock). All 8
cards viewed one by one at full size; P8 keys block and the P2 fix
region re-checked at 2×. French explanations proofread against the
German text; German target content verified byte-frozen (registry freeze
OK 150/150, freeze diff adjudicated, p8 compare CLEAN).

## Per-page check

- **P1 — front.** Masthead `Die Lucerna`, subtitle `HEBDO ALLEMAND
  VOL.8 QUATRIÈME AVENT ET FINALE DE HANDBALL`, tagline `TEXTES EN
  ALLEMAND EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS
  FRANCOPHONES`, top strip `WÖCHENTLICH AUF DEUTSCH CHAQUE SEMAINE`.
  Lead «Vier Kerzen, ein Finale» with French gloss
  (`der Adventskranz : une couronne de quatre bougies…`), word of the
  week in French, `Plus à la page 3` / `Plus aux pages 3 et 7.`,
  BLITZQUIZ caption `Lisez la première page et choisissez la bonne
  réponse — Réponses page 8`. Headline 20 chars. No overflow, no
  overlap; footer `Page 1 sur 8`.
- **P2 — Leben.** Feature flow ends cleanly; the RECHNEN rule sits
  below `Jahr.` with clear space (fix F2, verified at 2×). `UND SIE?`
  box in French; `Les données de la semaine`; `Réponses à la page 8`;
  bridges/instr in French (`Complétez` / `Calculez` / `Associez`).
  Exercises 11–28 present, numbering continuous. No invented
  temperatures: the core P2 carries no weather slot and none was added.
- **P3 — Kultur.** French gloss box (`Note — der Preisdeckel : un prix
  maximum fixé par l'État…`), vocab box with French glosses,
  `UND SIE?` in French, exercises with French bridges/instr
  (`Décidez` / `Complétez` / `Ordonnez`). Image + caption clean.
  See N1 (inherited) below.
- **P4 — Sport.** Gloss box ends at 1050, above the results table at
  1140 (fix F1). Results table times `20.30` / `18.30` intact
  (round-2 core fix). `UND SIE?` in French; exercises with French
  bridges. No overflow.
- **P5 — Jugend.** Chart bars correct; vocab box with French glosses
  including `der Pfeil — la fléchette`; `UND SIE?` in French. Ex. 71
  stem `Am 2. Dezember erschien das Spotify ___`, key `Wrapped`
  (note `Jahresrückblick`) unchanged.
- **P6 — Vertiefung.** Numbers box and chart intact; French gloss
  (`der Entlastungsbetrag : l'argent qui aide les familles…`).
  `Kurzzeitpflege` present (7× in print text); zero
  `Verhinderungspflege` / `Passiv-ähnlich` (round-3 core fix intact).
  Key 98 `Kurzzeitpflege (Kurzzeitpflege)`.
- **P7 — Sprache.** French intro (`Tout sur cette page est en
  allemand…`); toolbox with French glosses (`die Kerze = la bougie`,
  `verfallen = être perdu si on ne l'utilise pas`); LESERBRIEFE carries
  the editor's example letter (German, frozen) + the French disclosure
  (`Aucune vraie lettre ni aucun texte n'était arrivé à la clôture de
  la rédaction — ils paraîtront dans le VOL.9.` — no real letter
  invented); word of the week in French; phrases of the week with
  French second lines; clinic notes in French. Next-issue teaser
  (German, frozen) mentions VOL.9.
- **P8 — Übungen & Antworten.** Band `ÜBUNGEN & ANTWORTEN Exercices &
  réponses` / `SCHLUSSTEST Test final Alle Antworten unten auf dieser
  Seite Toutes les réponses au bas de cette page`. `Choix :` in French.
  Ex. 116 stays `Am Freitag (116)___ sie die Darts-WM im Fernsehen`
  (Fri 18 Dec, PDC schedule — core round-5 fix intact); key 116
  `B (schaut 3. Person)`. MUSTER label `MUSTER Texte modèle (100
  mots)`, 100 words. ANTWORTEN header in French; all 150 keys present
  with German notes (frozen), checked at 2×. Last baseline on the
  rendered P8 card: y=2559.10 (`— SEITE 6 —` separator; last keys-text
  baseline 2551.96) — inside the 2560 guide, footer rule at 2596.

## Weekday re-check (after translation, `date -d`, Europe/Paris)

- 18 Dec 2026 = Friday: `Am Freitag, dem 18. Dezember` (Bundesrat
  Pflege decision, MD14 start, handball semi) — correct.
- 8 Dec 2026 = Tuesday: all four remaining `Am Dienstag` are dated
  Tue 8 Dec (Sachsen-Anhalt vote, handball vs Slovakia, Champions
  League, MUSTER) — correct.
- 20 Dec 2026 = Sunday (fourth Advent, handball final); 11 Dec 2026 =
  Friday (Hauptrunde begins); 21 Dec 2026 = Monday (Christmas holidays
  begin) — all correct.
- Zero `Am Dienstag (116)` in print text.

## Inherited cosmetics (recorded, not repaired — core layout, identical in the core and both siblings)

- **N1 — P3 exercise-B word bank splits across columns.** The bank
  string in the core source lists 5 words; line 1 (`Adventskranz ·
  Glühwein · Preisdeckel ·`) sits at the bottom of col 0 (y=2555) and
  line 2 (`Wintersonnenwende · Pfand`) at the top of col 1. All 5 bank
  words present, no overlap. Identical coordinates in the core SVG.
- **N2 — P1 KURZ & GUT box spill (+10.4px).** `spill_sweep` flags the
  last line `Mittwoch, 2. Dezember. (Seite 5)` 10.4px below the shaded
  box bottom (2290.0). Identical box, text and offset in the core and
  in de-es; the line is fully legible on the rendered card. Core
  layout — a fan-out must not change it.
- **N3 — P2 section headers sit at column bottoms** (B/C/D headers at
  the foot of one column, their exercises starting in the next).
  Same flow structure and same P2-ex end (2270) as de-es. Cosmetic,
  inherited.

## Gates (see WEEKLY-KIT.md §6 for logs)

`run.py` TOTAL 150, 0 overflows; `verify.py` rc=0 (footer True on all 8
pages, MUSTER label found, registry freeze OK 150/150); freeze baseline
8/8; freeze diff adjudicated clean; `p8.py` extract 150/150, compare
CLEAN; occlusion 0 flags; boxtitle 0 DEFECT; spill 1 SPILL = inherited
N2 (core-identical); print/web `pdftotext` byte-identical (47,064
default / 105,122 layout bytes).

**Verdict: FINAL — 0 issues.**
