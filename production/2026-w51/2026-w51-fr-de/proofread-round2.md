# Proofread round 2 — 2026-w51-fr-de (independent, full round)

- Edition: fr-de (French core + German explanations), VOL.8, week 14–20 December 2026.
- Product checked (SHAs re-verified by me, identical to the brief): `.text.md`
  `a45a1dca…` 51,732 B; print PDF `cad685d8…` 14,719,829 B, 8 pages;
  web PDF `1153ba48…` 385,596 B; ABSTRACT `6ebc98bd…` 330 B.
- Method: full `.text.md` read cover to cover; all 8 cards viewed; all 150
  answers re-checked against stems/articles/charts; French core layer
  compared with core-fr (file diff + text diff + key-set check); German
  layer read in full (all 309 `expl.py` values); weekdays/dates re-checked
  with `date`; the three mechanical gates re-run myself on the final SVGs
  (see §5). Round-1 report and KIT used only as a checklist of claims to
  re-verify, not as evidence.

## 1. French core layer — unchanged

- `content12.py`, `content34.py`, `content56.py`, `content7.py`,
  `content8.py`, `bslib4.py`: byte-identical to core-fr (`cmp` clean).
  `svglib.py` differs only in `_D5_READER` (`cjk` → `latin`, as required
  for a Latin reader language); `render.py` differs only in BASE path and
  print PDF name.
- `.text.md` diff core-fr vs fr-de (198 changed lines each way): every
  removed line is French explanation layer (furniture, glosses,
  instructions, word-list French glosses, P8 answer notes in French) and
  every added line is its German counterpart. No French article sentence,
  exercise stem, or fact changed. (Core `.text.md` header line 2 is in
  Chinese — a leftover of the core exporter — and the fr-de header
  correctly replaces it with German; the header belongs to the
  reader-language layer.)
- `expl.py` key set byte-identical to core-fr and to the fr-en donor
  (309 keys); `stem_e1`–`stem_e5` byte-identical to the core (frozen French).
- Golden sentences 8/8 verbatim with core-identical counts
  (2/3/4/4/2/4/4/2) — `checks.py` PASS (re-run by me, §5).
- French spelling/accents/agreement/punctuation read throughout: no
  errors found (core FINAL round 4; nothing in the fan-out touches it).

## 2. German explanation layer — checked in full

- All 309 `expl.py` values read. Translations are faithful to the core
  French explanation layer; no English or French explanations left
  (SVG grep: 0 `NOTE` / `Page N sur 8` / `EXPLICATIONS EN FRANÇAIS`;
  `Seite N von 8` ×8, badge ×1, footer `FRANZÖSISCHE WOCHENZEITUNG VOL.8`
  ×8).
- Gloss headwords checked against the French text: `la couronne`,
  `un promu`, `immunisé`, `une épidémie` do not occur verbatim as nouns in
  the articles, but all four are the core's own French glosses
  (`core-fr/expl.py` g3/g4/g5/g2) — inherited vocabulary teaching, not
  introduced by this fan-out — and their German renderings are correct
  (`der Preis der Siegerin`; `eine gerade aufgestiegene Mannschaft`;
  `geschützt, er kann nicht gehen`; `eine Krankheit, die sich ausbreitet`).
- Rubric headings left in French (`POUR OU CONTRE ?`, `LE SAVIEZ-VOUS ?`,
  `MICRO-DRILLS`, `REFORMULATION`, …) are bare in the fr-en donor too —
  core design, not a fr-de gap. Where the donor has an English gloss,
  fr-de has the German one.
- No German spelling/grammar errors found. Spot-checks: `HINWEIS` glosses
  g1–g6, all bridges (`Ordne die TV-Wörter den Definitionen zu.`,
  `Ergänze mit dem Komparativ (plus / moins).`, `Jeder Satz hat einen
  Fehler: finde ihn und korrigiere ihn.`), date box
  (Montag, 14. Dezember … Sonntag, 20. Dezember), P8 notes
  (e.g. `Prämie: 152,45–442,11 €`, `Les Bleues in Katowice`,
  `Abstimmung: 9. Dez.`), `Vermittlungsausschuss` for
  `commission mixte`, `Streikankündigung`-sense glosses for `préavis`.
  One latent wart, not printed anywhere — see §6(a).

## 3. All 150 answers re-verified

- Numbering 1–150 continuous, no gaps/dups (stems + answer section);
  answers 1–150 all present in the RÉPONSES block.
- Levels from the rendered badges + build registry: A2 51 / B1 76 / B2 23
  (matches KIT; verified per page: P1 7/3, P2 14/1, P3 8/10, P4 1/17,
  P5 1/16, P6 5/11→ B1 5/B2 13, P7 4/5/3, P8 16/19/7).
- Recomputed: Ligue 1 J13 scores sum to 21 goals
  (2+2+1+3+0+2+3+7+1); Téléthon 83 819 032 > last year 83 504 259
  ("un peu mieux" correct); polls internally consistent (Minute News
  average Le Pen 32,5 / Mélenchon 17,9 / Lisnard 13,1; Ifop 22 % vs 20 %,
  second round 47/53; Ipsos 13,5–17 %); Q53 `moins vite` and Q63 A
  (public) match the articles; cloze 109–116 agreement correct
  (114 `aimé` — COD after verb; 115 `jouent` plural); Q119 C
  (jeudi 26); Q130–139 reformulations correct
  (135 `déjà`, 136 `plus vite`, 137 `depuis`, 138 futur proche,
  139 `pas encore`); Q105–108 error-clinic fixes correct.
- Weekdays re-checked with `date` (Europe/Paris): 14 Mon, 15 Tue,
  16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun Dec 2026; 25 Dec Friday;
  5 Sat, 6 Sun, 7 Mon, 8 Tue, 9 Wed, 11 Fri, 12 Sat, 13 Sun Dec;
  26 Nov Thu; 4 Jan 2027 Mon; 15 Jan 2027 Fri; 18 Apr 2027 Sun;
  2–3 Jan 2027 Sat–Sun. All match the paper. No invented facts in the
  German layer; `chart_note` and all notes introduce nothing outside
  the core.
- Sommaire page numbers and levels match the actual pages (p.2–p.8);
  P7 lesson page refs (pages 1/2/3/6) all point at the article where
  each golden sentence occurs; VOL.9 teaser consistent with W50 promises.
- Model text « Mon Noël »: 91 words (whitespace split), inside the
  80–100 requirement.
- ABSTRACT.txt: one line of German, no ASCII double quotes, real facts
  only (budget deadline 17 Dec, Fête des Lumières, Ligue 1, handball
  final, Miss France, 150 Übungen, A2–B2, 14.–20. Dezember 2026).

## 4. Cards viewed 8/8 — no overflow, overlap, or footer intrusion

- P1: masthead, badge, Palais Bourbon photo + caption/credit, HINWEIS
  box, quiz 7–10, footer `Seite 1 von 8`. Clean.
- P2: Bouisset photo + caption/credit, date table with German glosses,
  exercises 11–25, footer `Seite 2 von 8`. The whitespace below the flu
  paragraph is the core layout (feature ends y=1207/1540), not a defect.
  Clean.
- P3: Fourvière photo + caption, word list, ZOOM/dates boxes,
  exercises 26–43, footer `Seite 3 von 8`. Clean.
- P4: Colombes 1924 photo + caption, exercises 44–61, commentator
  phrases, footer `Seite 4 von 8`. Clean.
- P5: Lumière photo + caption, exercises 62–78, footer `Seite 5 von 8`.
  The film-strip image's top edge is cut identically in core-fr (source
  asset crop, core-carried). Clean.
- P6: calendar box, exercises 79–96, footer `Seite 6 von 8`. Clean.
- P7: Vaugelas portrait + caption, lessons A2/B1/B2, phrases 97–104,
  Fehlerklinik 105–108, readers' letters with disclosure, VOL.9 teaser,
  footer `Seite 7 von 8`. Clean.
- P8: sections A–H, model text, RÉPONSES with German notes, Atget photo
  + caption/credit, footer `Seite 8 von 8`. Clean.

### The 4 round-1 fixes — each independently verified

1. **P7-outils**: heading is now `WERKZEUGKASTEN` alone, fits on one line;
   `run.py` reports 0 `HEAD TOO WIDE` (KIT build log) and the P7 card
   shows no overflow. ✓
2. **P8 Atget photo**: photo is in place at the bottom right
   (`<image x=1439.5 y=2126.0 …>`, 422.5×300) with caption
   « Paris, autrefois : une rue, des passants — la ville où l'on écrit »
   and credit `Eugène Atget (1857-1927), domaine public`; keys end
   y≈2116 with the last answer (150) printed just above the photo, no
   overlap; answer keys unchanged (`p8.py compare` CLEAN, §5). ✓
3. **P6 chart_note**: `Die Abstimmung vom 9. Dezember und die
   Entscheidung vom 17. Dezember folgen.` sits inside the calendar box
   as its last line; no spill into MICRO-DRILLS; occlusion audit
   0 flags (§5). ✓
4. **P5 bridge_match5**: `Ordne die TV-Wörter den Definitionen zu.`
   is a single line at the foot of column 2; no orphan `zu.` at the top
   of column 3. ✓

## 5. Mechanical gates — re-run by me on the final build

- `tools/p8.py compare` (core-fr vs fr-de, total 150): **CLEAN** —
  `missing=[]`, `extra_count=0`, `keydiff=[150]`. I verified #150
  myself: core French « Question ouverte — les points sont dans
  l'encadré d'écriture, le modèle est dans l'encadré ci-contre (Noté
  sur les points demandés) » vs fr-de « Offene Frage — Punkte im
  Schreibkasten, Modelltext gegenüber (Bewertet nach den verlangten
  Punkten) » — the same writing label, translated. Printed notes
  121/150 both sides (design value).
- `tools/occlusion_audit.py` (edition vs core): **0 flags**
  (core 0, NEW vs core 0); selftest run separately: all 6 planted
  classes fired (BOXTITLE/COVER/EDGE/FOOTER/LINEX/TEXTX), clean
  controls silent.
- `tools/freeze.py diff` (core SVG vs edition SVG): added CJK 27,
  **all U+3000** (furniture separator, same as core); added Latin 496.
  My own adjudication spot-check: all 496 added Latin strings trace to
  the German `expl.py` / German `.text.md` / German furniture
  (0 unexplained); removed strings trace to the French explanation
  layer, the only exceptions being the 8 French page-line furniture
  strings (`Page N sur 8`), as expected.
- `checks.py` (edition self-checks): **PASS** — golden sentences 8/8
  with core-identical counts, badge ×1, footer ×8, forbidden strings 0,
  `Seite N von 8` ×1 on each of the 8 pages.
- `pdftotext` print vs web PDF: byte-identical, 52,023 B each.
- P8 minimum font: 11.25 pt in both print and web PDF (PyMuPDF; SOP
  §1.1 target met).
- Web PDF images: `pdfimages -list` 7/7 jpeg, 0 Flate.
- My own print-vs-web render check (pdftoppm 100 dpi, mean abs diff):
  worst page 1 at 0.00147, P6 (no photo) 0.000003 — the difference is
  confined to the JPEG-recompressed photos; text is vector-identical
  in both files (see pdftotext result above).
- All gate outputs saved in
  `hidden_files/w51/scratch-proof-fr-de-r2-dec09/`
  (`p8-compare.txt/.json`, `occlusion.txt/.json`,
  `occlusion-selftest.txt`, `freeze-diff.txt/.json`, `checks-ed.txt`,
  `print.txt`, `web.txt`, `text-checks.txt`, `german-values.txt`,
  `textmd-diff.txt`, `weekdays.txt`, `renderdiff/`).

## 6. Observations — not issues, not counted in the verdict

- (a) `expl.py` key `bridge_trains` reads
  « Richtig oder falsch? Ein Streikvoravis ist kein Streik. »
  — `Streikvoravis` is not standard German (standard:
  `Streikankündigung` / `Streikwarnung`). It is a **dead key**: no build
  source references it, it renders in no SVG and appears in no
  `.text.md`. Nothing the reader sees is affected; fix it in `expl.py`
  for hygiene if the key is ever wired up. The same key is dead in
  core-fr and fr-en with their own values.
- (b) Answer 149 « Bon prime ! » is odd French, but it is the core's
  own dialogue/answer (core `.text.md` identical) — core-frozen, not a
  fan-out matter.
- (c) Two P8 notes for the same event use different words:
  `n_vf4`/`n_lyon2` « Der Aufstieg ist am 8. » vs `dates3_note`
  « der Fackelzug ist Dienstag, den 8. » Both are intelligible; the
  second is the better term. Style inconsistency only.
- (d) Carried core traits, not defects: P6-ex 5 px margin (2555/2560),
  P2-ex 2540/2560 tight, P2 feature-flow whitespace, 9 TO-FILL items
  carried verbatim from the core (no literal `TO-FILL` in the SVGs).

## 7. Red-line compliance

- Only `proofread-round2.md` written in the edition dir; no other file
  in the edition dir, core-fr, or any other edition modified. No
  insert/commit/push; `index.json` untouched; `.git`, weekly-rebase,
  W50 stash, weekly-direct untouched. No rebuild run (`run.py` /
  `render.py` not executed — gates are read-only).

**Verdict: FINAL — 0 issues.**
