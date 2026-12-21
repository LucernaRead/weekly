FINAL

# Independent proofread round 4 — 2026-w53-de-it (Die Lucerna VOL.10)

Fresh full round after the round-3 fix, sceptical view, on the rendered
edition (SOP §8.4). German target, Italian explanation layer. No source
files changed; no git/publish action. Scratch (gate logs, freeze
added/removed listing, pdftotext outputs):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-de-it-r4/`

No problems found. This is a whole-round zero-problem result.

## Four SHA (recomputed at start and at end; identical both times, match dispatch + KIT)

- text `2026-w53-de-it.text.md` 45,135 B `f03849db89f6448ea11ee149165261e7900b1139b879aeff18bdceea99313a39`
- print `Die-Lucerna-VOL10-de-it.pdf` 643,787 B `09d3a973f3681f935963b9e864fa71eccf0b2a1575f3a7f5bef1a938067034cc`
- web `Die-Lucerna-VOL10-de-it.web.pdf` 330,019 B `ef8e6c1feab2a7a96ab69184abaad7cef1c36726692e9886b6c9c3bd327cfae0`
- `ABSTRACT.txt` 479 B `62567451660f4a109dc8c3f5801f17add8ca6192cff428edf026f8addb8fe008`

## Round-2 five fixes verified in place

1. P7 intro reads „Lezioni, esempi, esercizi e lettere dei lettori sono
   in tedesco. Le spiegazioni, in italiano, sono brevi e semplici —
   corrispondono al livello della colonna.“ (text.md + card P7);
   „Tutto in questa pagina“ occurs 0 times in text.md and pdftotext.
2. P7 SÄTZE DER WOCHE subtitle: „Citate alla lettera dagli articoli di
   questo numero — con il numero di pagina“ (agreement fixed).
3. ABSTRACT: „gli Sternsinger a Münster“ (article before s+consonant).
4. P7 Fehlerklinik subtitle: „Quattro errori frequenti di chi studia —
   correggili prima per conto tuo, poi confronta“ (gender-neutral).
5. P3 FESTWÖRTER: „die Kreide — il gessetto con cui si scrive sulla
   porta“ (wraps to two lines inside the box on card P3, no overflow).
   Old strings („Citato alla lettera“, „da solo“, „ci si scrive“,
   „i Sternsinger“) occur 0 times in text.md/ABSTRACT.

## Mechanical gates (self-run, logs in scratch `gates/`)

- freeze.py diff core-de → edition: rc=0. Added/removed strings
  adjudicated line by line: every removed string is a German
  explanation/furniture/instruction string; every added string is its
  Italian counterpart. No German article, headline, exercise
  prompt/option, matching word/definition, key, note, caption, box
  title/item, chart/table label, MUSTER or teaser string was removed —
  the German core layer is frozen (P2 fact-box „Geschäfte machen früher
  zu.“ correctly retained; only the P7 phrase gloss was translated).
  Added CJK = 6 chars, all U+3000 fullwidth furniture separators
  (P1 +3, P8 +3), no CJK glyphs. Added Latin strings 259, all
  explanation-layer/furniture.
- p8.py compare --total 150: CLEAN, core 150 noted = edition 150 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (P8 note-set
  equality with the core).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 28 titles, 229 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 32 boxes, 0 SPILL / 89 OBSERVE (next-section headings,
  exercise numbers, neighbouring-column lines; adjudicated non-spill).
- style_check.py: rc=0, 8 pages; min font P8 9.75 pt (floor, as core),
  others 11.62–12.75 pt; paper #fbfaf6 present; badges 141
  (A2 66 / B1 62 / B2 13), fill matches level on every badge, no
  non-ASCII badge text; visible-text CJK 0. Fills outside palette are
  the same 11 chart/moth colours as the core — inherited, not
  introduced by this fan-out.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR (min edge distance
  ≥53.6 pt).
- pdftotext print vs web: byte-identical, 46,221 bytes each; both PDFs
  8 pages, 1462.5×2025 pts.
- pdffonts print and web: every font embedded + subset + unicode
  (Newsreader/UnifrakturMaguntia; Noto CJK subsets serve only the
  fullwidth separators). No tofu seen on cards.
- Registry vs core reg.json: 150/150 identical n/page/level/key/note,
  numbering continuous 1–150; by page 10/18/18/18/18/18/12/38; levels
  A2 69 / B1 68 / B2 13; types are the Italian labels (Cloze 55,
  Scelta multipla 52, Costruzione di frasi 13, Abbinamento 12,
  Vero o falso 8, Dialogo 5, Riscrittura 4, Scrittura 1).

## Content (full, not sampled)

- text.md read line by line (1,772 lines). German layer: no spelling,
  agreement, conjugation, punctuation, repeated-word or truncation
  issue beyond the frozen FINAL core. Italian layer fully Italian
  (German terms kept as headwords; German heads/box titles/captions/
  matching definitions/keys/notes retained per family convention); no
  residual German explanation, no English residue except the
  established didactic label „Cloze“ and frozen „LEVEL“ furniture.
  Glossed words all occur in the articles. Italian grammar, accents
  and address forms (Lei in etvous boxes, tu in instruction labels)
  are consistent.
- All 150 exercises checked against prompts, articles, charts and the
  printed P8 keys/notes: every key correct, numbering continuous, page
  and level badges match the registry, cross-references (Seite/Pagina
  pointers, contents box, „Risposte a pagina 8“) correct. MUSTER is
  exactly 100 words as labelled.
- Arithmetic rechecked: 4 leave days → 9 days free (26 Dec–3 Jan);
  66.80−63=3.80; 14.60−13.90=0.70 (70 Cent); Leverkusen 31 vs Bayern 29
  = 2 points; Entlastungsbetrag 393/quarter = 131/month; survey bars
  55/44/41 % proportional (385/308/287 px = 7×%); minimum-wage bars
  556/584 px match 13.90/14.60 (40 px per euro).
- Dates/weekdays verified with `date -d` Europe/Berlin: 15 Dec Tue,
  18 Dec Fri, 20 Dec Sun, 26 Dec Sat, 27 Dec Sun, 28 Dec Mon,
  29 Dec Tue, 30 Dec Wed, 31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun,
  5 Jan Tue, 6 Jan Wed, 8 Jan Fri, 12 Jan Tue — all as printed (incl.
  sport calendar Mo–So rows and VOL.11 teaser Mi. 6. Januar).
- TO-FILL: 10 literal markers, same set, same order, same wording as
  the core (whitespace-normalised sequence equal; 4 twice, rest once;
  text.md and pdftotext both 10). Nothing pre-written; no results
  invented.
- P7 Sätze der Woche: all 8 quotations verbatim from this issue's
  articles (each occurs ≥2× in the text; phrase 1 also in MUSTER = 3×),
  page/level attributions correct.
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, names the
  real topics, masthead, A2–B2 and 150 esercizi.
- No internal-structure semantics on the reader surface (no week/language
  codes, SOP/proofread/geometry language, repo links); TO-FILL markers
  are the mandated carried placeholders.
- All 8 cards viewed in full (P3/P7 in particular): no overflow,
  overlap or footer intrusion; charts and tables legible and correctly
  labelled. Images match their captions and credits: P1 Berlin
  fireworks/Brandenburg Gate (Leonhard Lenz, CC0), P3 Sternsinger with
  crowns (KF 2008, public domain), P4 1907 ski-jump hill, Trondheim
  (Anders Beer Wilse, public domain), P7 Library of Congress reading
  room (Carol M. Highsmith, public domain), P8 darts in board
  (Nick2024a, CC0) — consistent with assets/CREDITS.md.

## Verdict

FINAL — whole-round zero problems (SOP §8.4). All mechanical gates
green, the five round-2 fixes are in place, the German core layer is
intact and the Italian explanation layer is clean.
