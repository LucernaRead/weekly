# Proofread — Round 1, Independent (2026-w51-de-en)

Independent proofread (SOP §8) of edition 2026-w51-de-en (German target text,
English explanations), by a fresh agent. Read on 2026-12-07 (Mon, press day).
The previous independent proofreader (agent 68fd83ae) was interrupted before
writing a verdict; its gate evidence was re-run from scratch in my own
scratch dir and spot-checked on disk, not taken on trust.

Scratch (mine):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-de-en-dec07b/`
(run.log, verify.log, p8-compare.log/json, occlusion.log/json,
occlusion-selftest.log, freeze-baseline.log, freeze-diff.log/json,
print-layout.txt, web-layout.txt, print.txt, web.txt, svg-hashes-*.txt,
qc/p2-rule-2x.png, qc/p8-seite6-header-3x.png, qc/p8-col2-top-2x.png,
qc/p8-answers-bottom.png)

## 0. Product identity (SHAs measured myself — all match the claimed values)

| product | bytes | SHA-256 |
|---|---|---|
| print `Die-Lucerna-VOL8-de-en.pdf` | 7,430,006 | `54767a8cdf3c24c8fd0257f75f24365a6f62bff0295731ea308eb44318a4c7fd` |
| web `Die-Lucerna-VOL8-de-en.web.pdf` | 1,194,957 | `3cfb393b8003e191a56577799933feda8b008f9a627c6c96446f6bebc8852833` |
| `2026-w51-de-en.text.md` | 48,423 | `c1e64dc3010ef9fda810e4195fbc33358288e13ad1e1ab343beb8eab707af3be` |
| `ABSTRACT.txt` (English, reader's language) | 358 | `3a96e492faf434d81eb0f8a126792ced4ed1897cc649a302ff5405a5441ebc30` |

`pdftotext -layout` print vs web: byte-identical, 103,431 B each (cmp clean);
raw `pdftotext` also byte-identical. Web PDF carries a text layer.

## 1. Gates re-run by me (scratch copy only — nothing executed in the edition dir)

- `run.py` in scratch copy: rc=0, TOTAL 150, 0 FLOW OVERFLOW / TOO WIDE.
  Rebuilt SVGs byte-identical to the edition's (8/8 hashes match
  `svg-hashes-edition.txt`); the edition `svg/` dir re-hashed afterwards —
  untouched. `content*.py` use `__file__`-relative OUT, so the scratch run
  cannot write through to the edition.
- `verify.py` (repointed BUILD to my scratch copy): rc=0. TOTAL 150;
  by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38}; by level
  A2 69 / B1 68 / B2 13; numbering continuous 1–150; SVGs byte-identical
  after re-run; SOP §1.1 style audit True, old-style hexes [];
  P7 verbatim 2× each (8 quotes); forbidden terms all empty (incl.
  `Le Lucerna`, `The Lucerna`, `VOL.7/6/5`, `Nikolaus`, `TO-FILL`, `TODO`,
  `HINWEIS`, `ERKLÄRUNGEN AUF DEUTSCH`, `Antworten auf Seite 8`);
  no real CJK on pages; P1 headline 20 chars (limit 56); English footer +
  `Page N of 8` on all 8 pages; MUSTER label + 100 words (see §4);
  P8 answers floor 9.75pt; chart checks 2×25=50, 2×33=66, 2×17=34,
  2×22=44, 393−131=262, 131×3=393, 58.9→40.8=−30.7%; date checks
  13 Dec+7, 20 Dec+1, 8 Dec+7, 11 Dec+7, 2 Dec+5 all True;
  registry freeze vs core: OK 150/150.
- `p8.py compare --total 150` (core vs edition P8 SVG): **CLEAN**,
  missing=[], extra_count=0, uncertain=[], keydiff=[]; 150/150 noted both.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean
  controls silent); edition `svg/`: **0 flags**.
- `freeze.py baseline` (core-de build dir): 8/8 SVGs byte-identical;
  core integrity re-hash clean.
- `freeze.py diff` (core vs edition): rc=0. Added CJK: 6, all U+3000
  separators only. Added Latin strings: 247 — my `freeze-diff.json` is
  identical (json-normalised diff: empty) to the previous agent's, and I
  read every added/removed string in the review: all added strings are
  explanation-layer / furniture (English glosses, `EXPLANATIONS IN
  ENGLISH`, `Page N of 8`, exercise instructions in English, P7 English
  notes); all removed strings are the German furniture / explanations.
  No article text, no key, no note removed or added.

## 2. Visual review — all 8 cards viewed myself (cards/*.png)

- **P1** — Masthead, subtitle `GERMAN WEEKLY VOL.8 FOURTH ADVENT AND
  HANDBALL FINAL`, tagline, headline, gloss, BLITZQUIZ 7–10, Advent wreath
  photo + credit (PHILIP János, 2015 — CC0), footer `Page 1 of 8`. Clean.
  Spot arithmetic: MD12 goals 1+2+4+2+4+3+3+1+7 = 27 ✓.
- **P2** — Feature, gloss box, col-3 boxes, `UND SIE?` in English,
  RECHNEN WIR MAL, exercises 11–28, footer `Page 2 of 8`. Clean.
  The P2 fix region re-checked at 2× (my own crop `qc/p2-rule-2x.png`):
  the rule line (y=1533 in `p2-leben.svg`) sits clearly below the
  feature-flow last line `Jahr.` (baseline y=1518.1) with visible
  clearance; no ink contact. Fix in `content12.py:227`
  (`dy = max(sy3 + sh + 26, 1545)`) present and holding. Arithmetic
  2×25=50, 2×33=66, 2×17=34, 2×22=44, 10+50%=15 ✓.
- **P3** — Article, gloss box, FESTWÖRTER (English glosses), `UND SIE?`,
  DER TIPP, 1930 market image + caption/credit (Wilhelm Ritter, public
  domain), exercises 29–46. Clean.
- **P4** — Article, results table (12. Spieltag & DFB-Pokal, all rows
  legible), gloss box, `UND SIE?`, exercises 47–64. Clean.
- **P5** — Article, Bitcoin chart (bars 58.9/40.8/48.5), gloss box,
  JUGENDWÖRTER, `UND SIE?`, exercises 65–82. Ex. 71 reads
  `Am 2. Dezember erschien das Spotify ___.` (key `Wrapped`, unchanged
  vs core registry). Clean.
- **P6** — Article, comparison box, bar chart (131 vs 393), DIE ZAHLEN,
  DIE DEBATTE, gloss box, exercises 83–100. Clean.
- **P7** — Three lessons (A2/B1/B2), WERKZEUGKASTEN with English glosses,
  LESERBRIEFE (editor's example + disclosure: no real letters had arrived
  by press time, they will appear in VOL.9), NOCH EIN WORT, SÄTZE DER
  WOCHE with English translations, FEHLERKLINIK with English notes,
  VOL.9 teaser band, Library of Congress photo + credit. Clean.
- **P8** — Battery A–H (113–150), MUSTER `Model text (100 words)`,
  ANTWORTEN `ALL ANSWERS WITH SHORT NOTES (PAGES 1–8)`, 1905 football
  photo + credit, footer `Page 8 of 8`. Keys legible throughout at full
  size and in the 3× bottom crop. Spot checks: 11. 13. Dezember,
  16. 50 (2 × 25 = 50), 69. B (18. Dezember), 71. Wrapped
  (Jahresrückblick), 101. leuchtet (3. Person), 116. B (schaut 3. Person —
  stem `Am Freitag`, the core round-4 fix preserved), 125. B
  (18. Dezember), 127. B (29:23), 141–144 matching keys, 145–149
  dialogue keys, 150. offene Aufgabe. All match the registry.
  **Last printed key baseline measured myself from `p8-uebungen.svg`:
  y = 2551.96** (col x=989, keys 126–128; the other columns end 2545.1 /
  2520.2 / 2305.6). This is inside the 2560 guide (8 units of margin).
  The builder's "2327" is the flow cursor in the last column, not the
  last baseline — not used here. The `— SEITE 6 —` header baseline is
  y=2559.1 (see observation O1 below).

## 3. Fresh fact-check (2026-12-07 sources, not the builder's or core's checks)

Weekday re-check (`date -d`, Europe/Berlin): every dated weekday pair in
the edition is correct — Sonntag 20 Dec, Freitag 18 Dec, Mittwoch
2 Dec, Dienstag 8 Dec, Montag 21 Dec, Freitag 11 Dec, Samstag 19 Dec,
Dienstag 15 Dec, Donnerstag 17 Dec, Mittwoch 9 Dec, Mittwoch 16 Dec,
Samstag 5 Dec, Sonntag 13 Dec, Dienstag 1 Dec, Freitag 4 Dec,
Montag 7 Dec, Sonntag 6 Dec. Ex. 116 stays "Am Freitag" (18 Dec,
Schindler v Vandenbogaerde — confirmed below).

Headline facts, each verified against a fresh 2026-12-07 source:
- **Darts (PDC World Championship 2027):** starts Fri 11 Dec at Alexandra
  Palace, defending champion Luke Littler opens vs Christian Kist;
  (12) Martin Schindler vs Mario Vandenbogaerde, Fri 18 Dec afternoon
  session; Ricardo Pietreczko vs Daniel Klose, Sat 19 Dec evening
  session (Sky Sports / PDC schedule / Alexandra Palace). ✓
- **Spotify Wrapped 2026:** released Wed 2 Dec; Bad Bunny most-streamed
  global artist for a fifth time; Djo "End of Beginning" top song;
  new Audio Twin, Sound Status, Intro Track; counting 1 Jan–15 Nov
  (Guinness World Records / AP / Hypebeast). "In Deutschland liegen
  Linkin Park vorn" is the German chart claim; "wie in jedem Jahr seit
  2021 an einem Mittwoch" holds (2021–2026 releases all fell on
  Wednesdays). ✓
- **Handball (Women's EHF EURO 2026):** Germany beat Sweden 29:23 and
  Serbia 33:13 in Bratislava (EHF table: Germany 62:36 after 2 games);
  group win already certain; Germany vs Slovakia Tue 8 Dec 18:00 CET;
  main round (Group II) starts Fri 11 Dec; semi-finals Fri 18 Dec;
  final Sun 20 Dec in Katowice (EHF schedule / Wikipedia, updated to
  matches played 6 Dec). ✓
- **Bundesliga MD12:** Schalke 0–1 Dortmund and Elversberg 5–2 Stuttgart
  (Sun 6 Dec), Dortmund top with 27 pts (bundesliga.com / Sportradar).
  MD14 fixtures: Bayern–Bremen Fri 18 Dec 20:30, Leipzig–Dortmund
  Sat 19 Dec 18:30 (multiple fixture lists). ✓
- **DFB-Pokal round of 16 (1–2 Dec):** all 8 results confirmed —
  Stuttgart–Dresden 2:1, Kiel–Köln 5:2, Bayern–Hertha 6:1,
  Gladbach–Darmstadt 1:2, Leverkusen–Leipzig 4:5 n.V.,
  Kaiserslautern–Freiburg 1:2, Frankfurt–Dortmund 5:2 (Ebnoutalib
  hat-trick), Bochum–Augsburg 1:2 (bayer04.de / OneFootball / AFP). ✓
- **Champions League MD6:** Bayern vs Slavia Prague and Man United vs
  Leipzig Tue 8 Dec 21:00 CET; Dortmund vs Inter and Stuttgart vs Lille
  Wed 9 Dec 21:00 CET (UEFA schedule / bundesliga.com). League-phase
  table after MD5: Dortmund 10, Bayern 8, Stuttgart 7, Leipzig 6
  (FBref / bundesliga.com). ✓
- **Biathlon, Hochfilzen:** Philipp Nawrath 2nd in the men's sprint
  (Fri 4 Dec); Janina Hettich-Walz 3rd in the women's pursuit (Sat 5 Dec),
  first German women's podium of the season; relays won by France
  (women) and Norway (men); next stop Le Grand-Bornand 10–13 Dec
  (biathlonworld.com / ProXCskiing). ✓
- **Bitcoin:** $58,900 (Wed 2 Dec) → low ≈ $40,800 (Sat 5 Dec), −30.7%
  in three days; forced liquidations $3.5–4.3bn in 24h; NSA warning on
  post-quantum cryptography on 2 Dec; Monday recovery to ≈ $48,500
  intraday (Finnhub candles: 2 Dec low 58,800; 5 Dec low 40,832.87;
  7 Dec high 48,766.96). ✓
- **Dschungelcamp:** 20th season, Jan 2027, 18 episodes (longest ever,
  Ad Alliance); no candidate officially confirmed by RTL; Michelle,
  Thomas Helmer and Jochen Horst among the names reported as rumoured
  (prisma.de / rhein-wied-news.com) — the edition frames them with
  "sollen" and calls them unconfirmed rumours. ✓
- **Sachsen-Anhalt:** Landtag votes Tue 8 Dec, 09:30, on a new
  minister-president; Ulrich Siegmund (36), AfD 39 of 83 seats, 42
  needed; rival candidates Petra Grimm-Benne (SPD) and Eva von Angern
  (Linke) — exactly the three candidates known at press time
  (Landtag / joyn / EU Insider). ✓
- **Winter solstice:** Mon 21 Dec, 20:50 UTC = 21:50 CET in Berlin
  (US Naval Observatory). ✓
- Man City / SPOTY / Strictly (named in the brief as examples) do not
  occur in this German-target edition — no mentions found; they are
  EN-target headlines, not de-en facts. The de-en headline facts above
  were checked instead.

## 4. Confirmations required by the brief

- **TO-FILL ×6 verbatim from core:** the edition KIT lists the same six
  items as core KIT §8 — handball final + semi results, MD14 results,
  Darts-WM R1 results, Bundesrat Pflege decision result, Sachsen-Anhalt
  vote result, real reader letters. Nothing invented; pending results are
  written as fixtures/previews with disclosure. ✓
- **Ex. 71 key `Wrapped` unchanged:** registry key `Wrapped`
  (note `Jahresrückblick`), identical to core; key mismatches vs core
  registry: 0/150. ✓
- **No CJK in reader-visible text:** my own scan of all 8 SVGs, the
  text.md and ABSTRACT.txt finds no real CJK characters in any rendered
  text. The only CJK code points are U+3000 separators (the standard
  furniture separator) and the three characters 三色蛾 inside the moth
  brand mark's `<title>` metadata on P1 — byte-identical to the core,
  not rendered text. The text.md contains only U+3000 (67×). ✓
- **English footer + `Page N of 8` on all 8 pages:** confirmed by my
  verify.py re-run (all 8 SVGs). ✓
- **MUSTER label + 100 words:** label `MUSTER　Model text (100 words)`
  present; I re-extracted the model text from `p8-uebungen.svg` and
  counted 100 words by whitespace split. ✓
- **No forbidden terms:** re-grepped the SVGs myself — 0 for
  `Le Lucerna`, `The Lucerna`, `VOL.7/6/5`, `Nikolaus`, `TO-FILL`,
  `TODO`, `HINWEIS`, `ERKLÄRUNGEN AUF DEUTSCH`, `Antworten auf Seite 8`.
  ✓
- **No international politics:** 0 hits for Ukraine / Russland / Krieg /
  Gaza / Trump / Putin. The political content is German domestic
  (Sachsen-Anhalt vote, Bundesrat care reform) — allowed. ✓
- **Builder fix 1 (P2 RECHNEN rule):** present (`content12.py:227`) and
  visually confirmed clear at 2× (§2). ✓
- **Builder fix 2 (exporter stub extension):** present in
  `scratch-fanout-de-en-dec07/export_text_fanout_de_en.py` — the
  `Flow` stub carries `.y`, `.p`, `.x`, `.w` and `._fit` (lines 51–64),
  the attributes the en-es-derived exporter lacked. The export it
  produced reconciles: 124 EXERCISE lines + 12 matching items (24 MATCH
  lines: terms + options) + 8 P8-cloze option lines (113–120) + 5
  dialogue option lines (145–149) + 1 writing prompt (150) = 150
  exercises; the appended answers section lists all 150, numbers 1–150,
  keys identical to the registry. ✓
- **Image credits:** all five photos carry printed credits on the page
  and full PD/CC0 verification in `assets/CREDITS.md` (P1 Advent wreath
  new for W51, CC0, verified 2026-12-07; P3/P4/P7/P8 reused PD images
  from W45–W50). ✓
- **ABSTRACT.txt:** English, single paragraph, names the real topics
  (Fourth Advent, handball final, Bundesrat care reform, Saxony-Anhalt,
  Bitcoin crash, Spotify Wrapped, Darts-WM, jungle camp), 150 exercises,
  A2–B2. ✓

## 5. Observations (not issues — no fix required for this edition)

- **O1 — Widowed `— SEITE 6 —` header on P8 (inherited from the core,
  not a fan-out defect).** In the answers block the `— SEITE 6 —`
  separator sits alone at the bottom of column 2 (baseline y=2559.1,
  0.9 units above the 2560 content bottom), while its keys 83–100 begin
  at the top of column 3 with no header above them (confirmed in my
  3× crop `qc/p8-seite6-header-3x.png` and 2× crop
  `qc/p8-col2-top-2x.png`). All 150 keys are present, correctly numbered
  and in order (`p8.py compare`: CLEAN), so nothing is lost or
  misattributed — it is a cosmetic widow. The geometry is byte-identical
  in the core (`core-de/svg/p8-uebungen.svg`: same header at y=2559.1,
  same last key baseline 2551.96), which passed five proofread rounds
  and is FINAL. Fixing it here alone would diverge this edition's P8
  layout from the frozen core. Suggested handling: coordinator ruling
  for the core (e.g. keep the header with its keys by forcing it to the
  top of the next column, or rebalance the answers flow); not a blocker
  for this edition.
- **O2 — P1 sentence "Deutschland ist nach zwei Siegen in der
  Hauptrunde".** Read in isolation it can be misparsed as "two wins in
  the main round"; the natural German parse is "is in the main round
  after two wins", and the P4 article states it unambiguously
  ("gewann beide Vorrundenspiele … die Hauptrunde … erreicht").
  Verified correct; no change needed. Noted only because a learner
  could stumble on it.

## 6. Scope discipline

No commit, no push. Nothing under `production/2026-w50/`, `issues/`,
`covers/`, or `hidden_files/w50/` was touched. `run.py` / `verify.py`
were run only in my scratch copy; the edition `svg/` dir was re-hashed
afterwards and is unchanged. No build sources were edited.

**Verdict: FINAL — 0 issues.**
