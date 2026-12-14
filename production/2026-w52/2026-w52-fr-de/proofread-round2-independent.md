# FINAL — W52 fr-de (VOL.9) independent proofread, round 2

Independent proofreader (fresh, sceptical round), 2026-12-14. Scope per
brief-proofreader.md + dispatch: SOP read in full; edition KIT + builder
round-1 + SYNC-LOG, core-fr KIT + proofread-round3-independent (FINAL),
trend-fr, w51-promises fr §, and the W51 fr-de precedent read. All visible
text read in full (`.text.md`, 8 pages, cover to cover); all 309 `expl.py`
values read; all 150 answers rechecked against stems/articles/charts;
dates checked with `TZ='Europe/Paris' date -d`; all 8 cards viewed;
mechanical gates re-run by me. No files modified except this report;
`run.py` run only in a scratch copy, never in the edition dir. No
insert/commit/push.

## Four SHA — recomputed by me at start and end, all match dispatch and KIT

Edition:
- `2026-w52-fr-de.text.md` — 48,054 B — `d8ae48107a5064782140c00f08b59667b684715ac532104d0779fb095f1c32ca` ✓
- `La-Lucerna-VOL9-fr-de.pdf` (print) — 837,548 B — `57b6dfdf33b3af3d9cb004469fc741699f9b70d08a3cd61bd8ba122482e8b6c7` ✓
- `La-Lucerna-VOL9-fr-de.web.pdf` — 400,581 B — `7c7f2b3294bc5b5f4bed57d023918fd955e712231bffc8795306b0ed1d4cbbb8` ✓
- `ABSTRACT.txt` — 395 B — `4b2b971540c156f566612b3684a631ab467dc8a6e5a2a7de9a80d2a350157d35` ✓

Core-fr (FINAL round 3), also recomputed, all match dispatch:
text `5a437053…8760` 48,082 B; print `c12a1c46…ad7` 830,538 B;
web `d9731dd1…099` 393,579 B; ABSTRACT `f2734450…a3a` 338 B. ✓

## French core layer — frozen, byte-identical

- `content12.py`, `content34.py`, `content56.py`, `content7.py`,
  `content8.py`, `bslib4.py`, `run.py`, `dump_reg.py`: byte-identical to
  core-fr (`cmp` clean, all 8). `svglib.py` differs only in
  `_D5_READER = "latin"` (core `"cjk"`), `render.py` only in docstring +
  print PDF name — both as required for a Latin reader language.
- `expl.py`: 309 keys, key set identical to core; `stem_e1`–`stem_e5`
  byte-identical to core (frozen French reformulation keys). Only 18
  values identical to core: `note_wrap`, four bare rubric heads
  (`ZOOM`/`MICRO-DRILLS` ×2/`NIVEAU A2|B1|B2`), `stem_e1`–`e5`, and seven
  answer notes whose text is language-neutral French grammar notation
  (e.g. `aller + Infinitiv`-class keys `n_futur2`–`4`, `n_neg1`–`2`,
  `n_e4`) — verified individually, none is residual French explanation.
- `freeze.py diff` vs core (re-run by me): added CJK 29, **all U+3000**
  (furniture separator); added Latin strings 516. I adjudicated the full
  added-string list: every added fragment traces to the German `expl.py`
  layer or German furniture; the only French-looking additions are gloss
  headwords (`une bûche`, `une séance`, `LES MOTS`, `LES CHIFFRES`) and
  answer-key fragments (`134. Il est prévu…`, `147. une couronne`) —
  i.e. target-language material, not explanation residue. No French
  article sentence, stem, or fact changed.
- 8 golden sentences verbatim with core-identical counts 4/2/2/3/3/3/4/4
  (`checks.py` re-run by me: PASS; badge ×1, footer VOL.9 ×8,
  `Seite N von 8` ×1 on each page, forbidden `2026-w52`/`W52`/`cover`/
  `TODO` in SVG text = 0).
- French spelling/accents/agreement read throughout: no errors (core
  FINAL; fan-out does not touch it). « il est prévu que » + indicatif is
  stated correctly everywhere, including the German notes (gp7, n_d5,
  n_gp7) — no Konjunktiv error introduced.

## German explanation layer — native, complete, no residue

- All 309 values read. Furniture/badge/footer/page lines German
  (tables.json de column, W51 same-pair conventions); gloss boxes French
  term + German gloss; bridges/instructions German; answer notes German
  short form. No English or French explanation left (SVG text grep:
  0 `NOTE` / `Page N sur 8` / `EXPLICATIONS EN FRANÇAIS`).
- Gloss headwords all occur in the French text or are the core's own
  teaching vocabulary (`la couronne` → `der Preis der Siegerin`,
  `une séance`, `une sortie`, `les étrennes`); German renderings correct.
- No German spelling/grammar errors found. Checked in particular:
  HINWEIS glosses g1–g6 (`une moyenne : Summe durch Zahl`,
  `les soldes : die Preise sinken im Geschäft`,
  `un premier/second tour : die erste/letzte Wahl`), date box
  (Montag, 21. Dezember … Sonntag, 27. Dezember, all weekdays correct),
  bridges, P7 grammar notes, P8 notes (e.g. `Ifop befragte 1 884
  Wahlberechtigte`, `Partizip Perfekt: élu → élue`), readers'-corner
  comment + F-MAIL disclosure in German. German layer introduces no fact
  outside the core.
- Bare French rubric heads carried from the frozen core (`LE
  SAVIEZ-VOUS ?`, `POUR OU CONTRE ?`, `MICRO-DRILLS`, `ACHETER MALIN`,
  `2026 EN CHIFFRES`, P7 language columns) are core design, identical in
  kind to the W51 fr-de edition; where the design provides a reader
  label, the German label is present.

## P8 section heads A/B/E — adjudicated acceptable (W51 precedent)

Printed heads: A `TEXTE À TROUS`, B `CHOIX MULTIPLE`, E `REFORMULATION`
(bare French, hardcoded in frozen core `content8.py` line 80 ff.);
C `LECTURE　Lesen`, D `PHRASES　Sätze`, F `LES MOTS　Wörter`,
G `DIALOGUE　Dialog`, H `ÉCRITURE　Schreiben` carry German labels.
German labels for A/B/E exist in `expl.py` (`p8_cloze` Lückentext,
`p8_mcq` Multiple Choice, `p8_trans` Umformulierung) but the frozen core
code does not print them. **Ruling: acceptable, not a defect.** Evidence:
the W51 fr-de edition shipped the identical pattern (A/B/E bare French,
C/D/F/G/H German-labelled) and its independent proofread round 2 ruled
"Rubric headings left in French … are core design, not a fr-de gap" and
gave **FINAL — 0 issues**; changing it would require editing frozen core
content, which the fan-out architecture forbids. Recorded explicitly
here per dispatch.

## TO-FILL — 10 markers, original positions, matching KIT/core

10 literal `[TO-FILL YYYY-MM-DD]` markers in each of SVG text, `.text.md`,
print PDF text, web PDF text (counted by me in all four): P2 colis
2026-12-20; P3 cinema 2026-12-28; P4 Coupe 2026-12-20, PSG
2026-12-16, handball 2026-12-20, snow 2026-12-21, Top 14 2026-12-27;
P6 budget 2026-12-17, chart note Top 14 2026-12-27; P8 Q111 Top 14
2026-12-27 (Top 14 ×3). Item-for-item identical to the core/edition KIT
table (8 items). Three markers wrap the date to the next printed line but
remain intact and grep-visible. ✓

## Answers — all 150 rechecked, note-set equal to core

- Scratch rebuild (copy of edition sources): TOTAL 150, by page
  10/15/18/18/17/18/12/42, levels A2 51 / B1 76 / B2 23, zero
  FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings; rebuilt SVGs
  byte-identical to edition `svg/` (8/8 `cmp`). Flow ends as KIT states
  (P1-headline 1825/1812 as core, P1-quiz 2557/2560, P6-ex 2555/2560).
- Numbering 1–150 continuous in stems and in the RÉPONSES block (all 150
  present; 13 wrap the number to its own line in `.text.md`, verified
  individually). Sommaire page numbers/levels match actual pages;
  cross-page refs (page 1/2/3/4/5/6/7/8) all point correctly.
- Every key re-derived from stem/article/chart: budget figures
  (581/340/400/491, 7 vs 9 gifts, 62 %), dates, Strasbourg 24 Dec 18 h,
  Top 14 times (14 h / 18 h 05 / 21 h 05), Miss France (12 Dec, 19,
  31 candidates, May Haoues), comparatives incl. Q53/Q55/Q89/Q90 cues
  and Q91 `aussi importante`, cloze 109–116 agreement, reading 125–129,
  sentences 130–134 (incl. Q134 `commenceront`, indicatif), reformulation
  135–139, matching 140–144, dialogue 145–149, error clinic 105–108.
  No key errors; German notes agree with keys/dates/numbers.
- `p8.py extract --total 150` (re-run): printed notes **121/150**;
  `p8.py compare` vs core: **CLEAN**, `missing=[]`, `extra_count=0`,
  `uncertain=[]`, **`keydiff=[150]`**. Adjudication of [150]: the only
  differing printed key is the writing item, whose core French label is
  replaced by the German `Offene Frage — Punkte im Schreibkasten,
  Modelltext gegenüber (Bewertet nach den verlangten Punkten)` — a
  legitimate translated label, not a key change. Note-set equality with
  the core is exact, per SOP §8. Model text « Mon réveillon » = 85 words
  (counted by me), inside 80–100.

## Facts, dates, promises

- Dates/weekdays verified by me with `TZ='Europe/Paris' date -d`:
  12 Dec Sat, 13 Sun, 16 Wed, 19 Sat, 21 Mon … 27 Sun, 31 Thu;
  1 Jan 2027 Fri, 2–3 Jan Sat–Sun, 4 Jan Mon, 6 Jan Wed;
  18 Apr 2027 Sun, 2 May Sun; 27 Nov Fri, 4 Nov Wed. All match the
  paper, including every German date-box line.
- Facts are the core's (core FINAL round 3 re-sourced them externally);
  the German layer adds none and alters none — verified note by note.
- W51 fr promises: Christmas Fri 25 Dec headlined P1, New Year's Eve
  Thu 31 Dec previewed P6/P7; 2026 year-in-review P5; Ligue 1 resumption
  previewed P4/P7 (results VOL.10); real reader letters — none arrived,
  editor example + disclosure printed P7 with German comment/disclosure
  (F-MAIL); best « Mon Noël » writing — none arrived, same example +
  disclosure, carried to VOL.10. All as core KIT records. ✓

## Cards p1–p8 viewed — clean

- P1: masthead, badge line visible, Colmar photo + caption/credit
  (Tangopaso, domaine public), HINWEIS box, quiz 7–10, footer
  `Seite 1 von 8`. Clean.
- P2: Serre Chevalier photo + credit, date table German glosses,
  exercises 11–25. Clean.
- P3: Rue des Orfèvres photo + credit (Valentin R., CC0), word list,
  ZOOM/dates boxes, exercises 26–43. Clean.
- P4: Les Menuires photo + archive caption (« photographiées un
  25 décembre », Markfox2, domaine public), exercises 44–61. Clean.
- P5: no photo (core layout), TV word list, exercises 62–78. Clean.
- P6: calendar chart with German sub/note, exercises 79–96, 5 px flow
  margin as core, nothing clipped. Clean.
- P7: A2/B1/B2 columns, golden sentences, Fehlerklinik 105–108,
  readers' corner with disclosure, VOL.10 teaser. Clean.
- P8: sections A–H (heads as adjudicated above), model text, RÉPONSES
  with German notes, footer `Seite 8 von 8`. Clean.
- No overflow, overlap, footer intrusion, stray glyphs, or
  caption/picture mismatch on any page; images credited, captions match
  pictures.

## Mechanical gates (re-run by me)

- `occlusion_audit.py svg`: selftest OK (all 6 planted classes fired),
  **0 flags** ✓
- `boxtitle_check.py .`: 40 titles, 296 body lines, **0 DEFECT**,
  0 OBSERVE ✓
- `spill_sweep.py .`: 33 boxes, 109 candidates, **0 SPILL** / 109 OBSERVE ✓
- `p8.py compare`: CLEAN, 121/150 both sides, keydiff=[150] (above) ✓
- `freeze.py diff`: added CJK 29 all U+3000, added Latin 516, all
  adjudicated German layer/furniture ✓
- `checks.py`: PASS ✓
- pdftotext print vs web: **byte-identical**, 48,605 B each,
  sha256 `0268329ad95b6bdcf5c53536aa516e8f8051df28bdb61c485da7996c2f673314`;
  both PDFs 8 pages, 1462.5 × 2025 pts; web fonts embedded (Newsreader,
  UnifrakturMaguntia, Noto Sans/Serif CJK SC subsets, DejaVu Sans) ✓
- ABSTRACT.txt: single line of German, no ASCII double quotes (grep
  count 0), masthead + target/reader languages + A2–B2 + 150 Übungen +
  real topics (Weihnachten am Freitag, Geschenke, Strasbourg markets,
  Rugby 27 Dec, Miss France 2027, presidential polls) + week dates +
  search phrase « Französisch lernen durch Lesen » ✓

## Retained, not defects

- P8 printed notes 121/150 (core PRINT_NOTES design, note-set equal).
- P8 A/B/E bare French heads (adjudicated above, W51 FINAL precedent).
- Bare French rubric heads / P7 French language columns (frozen core
  design, W51 precedent).
- P6-ex 5 px and P1-quiz 3 px flow margins, P1-headline flow 1825/1812
  (core layout, visually clear on cards).
- F-MAIL editor example + disclosure; `tables.py furniture` VOL
  allocation note in KIT (furniture strings themselves verified against
  tables.json de column / W51).

**Verdict: FINAL — 0 issues in this full independent round.**
