NOT FINAL

# Independent proofread round 2 — 2026-w53-de-it (Die Lucerna VOL.10)

Fresh full round, sceptical view, on the rendered edition. German target,
Italian explanation layer. No source files changed; no git/publish action.
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-de-it-ind/`
(gate logs + `freeze-removed.txt` + `qc/p6-zahlen-crop.png`).

## Problems (3 definite + 2 minor; all in the Italian layer)

1. **P7 intro is false as printed (semantic defect).**
   Printed: „Tutto in questa pagina è in tedesco: lezioni, esempi, esercizi
   e lettere dei lettori. Le spiegazioni sono brevi e semplici —
   corrispondono al livello della colonna.“
   Evidence: on this very page the toolbox glosses, clinic notes, phrase
   glosses, defer line and this intro itself are in Italian, so "tutto …
   è in tedesco" contradicts the edition's own explanation layer (and the
   masthead promise SPIEGAZIONI IN ITALIANO). It is a literal carry-over of
   the core sentence, where the explanations really are German.
   Should be e.g.: „Lezioni, esempi, esercizi e lettere dei lettori sono
   in tedesco. Le spiegazioni, in italiano, sono brevi e semplici —
   corrispondono al livello della colonna.“
   Ambiguity note: if the intent was "the learning content is German",
   that intent still needs the rewording above; as printed it is wrong.

2. **P7 SÄTZE DER WOCHE subtitle: participle agreement.**
   Printed: „Citato alla lettera dagli articoli di questo numero — con il
   numero di pagina“. The heading's subject is plural (Sätze / le frasi),
   so masculine singular „Citato“ does not agree.
   Should be: „Citate alla lettera dagli articoli di questo numero — con
   il numero di pagina“ (or „Citazioni letterali dagli articoli …“).

3. **ABSTRACT.txt: wrong definite article.**
   Printed: „… San Silvestro e Capodanno a Berlino, i Sternsinger a
   Münster, …“. Before s + consonant the masculine plural article is
   „gli“, not „i“.
   Should be: „… gli Sternsinger a Münster, …“.

4. **Minor — P7 Fehlerklinik subtitle assumes a male reader.**
   Printed: „Quattro errori frequenti di chi studia — correggili prima da
   solo, poi confronta“. „da solo“ is masculine singular (the builder
   already removed the same assumption on P2). The tu-form itself matches
   the instruction labels and is not the issue.
   Should be e.g.: „… correggili prima per conto tuo, poi confronta“.

5. **Minor — P3 FESTWÖRTER gloss for die Kreide is garbled.**
   Printed: „die Kreide — ci si scrive sulla porta“. This does not say
   what chalk is (literally "one writes there/on it on the door").
   Should be e.g.: „die Kreide — il gessetto con cui si scrive sulla
   porta“.

No other problems found. Everything below passed.

## Four SHA (recomputed at start and at end; identical both times, match dispatch + KIT)

- text `2026-w53-de-it.text.md` 45,120 B `fe13974d3925d5f0aa3d162b81be72c98db146ead2cf89f28a4dda7e7995de39`
- print `Die-Lucerna-VOL10-de-it.pdf` 643,765 B `661c742671e4d49e0dc1915aaa278286715e285b697898ab3c290d8d806f9b2e`
- web `Die-Lucerna-VOL10-de-it.web.pdf` 329,993 B `2b1ae0e31d501751c573ea496a280fc8e089c30cc8d69f4ecfc5d96d345bb39e`
- `ABSTRACT.txt` 477 B `b162e2eb000906f6c17283ba215952e090ec5a7df5b20087130aee7748b396e5`

## Mechanical gates (self-run, logs in scratch)

- freeze.py diff core-de → edition: rc=0. Per page added/removed strings
  adjudicated line by line (`freeze-removed.txt`): every removed string
  is a German explanation/furniture/instruction string (glosses, vocab
  definitions, etvous, instr labels, footer/badge/tagline, P7 toolbox/
  clinic/phrase glosses, P8 headers); every added string is its Italian
  counterpart. No German article, headline, exercise prompt/option,
  matching word, key, note, caption, box title/item, chart/table label,
  MUSTER or teaser string was removed — the German core layer is frozen.
  (P2 fact-box „Geschäfte machen früher zu.“ correctly retained; only the
  P7 phrase gloss of the same wording was translated.) Added CJK = 6
  chars, all U+3000 fullwidth furniture separators (P1 +3, P8 +3), no CJK
  glyphs. Added Latin strings 258, all explanation-layer/furniture.
- p8.py compare --total 150: CLEAN, core 150 noted = edition 150 noted,
  missing=[], extra_count=0, uncertain=[], keydiff=[] (note-set equality).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 28 titles, 228 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. (P6 DIE ZAHLEN first line ink ends x≈1860, box edge 1862 —
  tight but inside; pixel-checked, crop in scratch qc/.)
- spill_sweep.py: 32 boxes, 0 SPILL / 89 OBSERVE (next-section headings,
  exercise numbers and neighbouring-column lines; adjudicated non-spill).
- style_check.py: 8 pages; min font P8 9.75pt (floor, as core), others
  11.62–12.75pt; paper #fbfaf6 present; badges 141 (A2 66 / B1 62 /
  B2 13), fill matches level on every badge, no non-ASCII badge text;
  visible-text CJK 0. Fills outside palette are the same 11 chart/moth
  colours as the core (identical list core vs edition) — inherited, not
  introduced by this fan-out.
- pdf_edge_scan.py: 8 pages, 0 TOUCH, 0 NEAR (min edge distance ≥53.6pt).
- pdftotext print vs web: byte-identical, 46,206 bytes each; both PDFs
  8 pages, 1462.5×2025 pts.
- pdffonts print and web: every font embedded + subset + unicode
  (Newsreader/UnifrakturMaguntia; Noto CJK subsets serve only the
  fullwidth separators). No tofu seen on cards.
- Registry vs core reg.json: 150/150 identical n/page/level/key/note,
  non-type diffs 0; numbering continuous 1–150; by page
  10/18/18/18/18/18/12/38; levels A2 69 / B1 68 / B2 13; types are the
  Italian labels (Cloze 55, Scelta multipla 52, Costruzione di frasi 13,
  Abbinamento 12, Vero o falso 8, Dialogo 5, Riscrittura 4, Scrittura 1).

## Content (full, not sampled)

- text.md read line by line (1,771 lines). German layer: no spelling,
  agreement, conjugation, punctuation, repeated-word or truncation issue
  beyond the frozen FINAL core. Italian layer fully Italian (German terms
  kept as headwords; German heads/box titles/captions/matching definitions/
  keys/notes retained per family convention); no residual German
  explanation, no English residue except the established didactic label
  „Cloze“ and frozen „LEVEL“ furniture. Glossed words all occur in the
  articles. Apart from items 1–5 above, Italian grammar/accents/address
  forms (Lei in etvous boxes, tu in instruction labels) are consistent.
- All 150 exercises checked against prompts, articles, charts and the
  printed P8 keys/notes: every key correct, numbering continuous, page
  and level badges match the registry, cross-references (Seite/Pagina
  pointers, contents box, „Risposte a pagina 8“) correct. MUSTER is
  exactly 100 words as labelled.
- Arithmetic rechecked: 4 leave days → 9 days free (26 Dec–3 Jan);
  66.80−63=3.80; 14.60−13.90=0.70 (70 Cent); Leverkusen 31 vs Bayern 29
  = 2 points; Entlastungsbetrag 393/quarter = 131/month; survey bars
  55/44/41 % proportional (385/308/287 px = 7×%); minimum-wage bars
  556/584 px match 13.90/14.60.
- Dates/weekdays verified with `date -d` Europe/Berlin: 18 Dec Fri,
  20 Dec Sun, 26 Dec Sat, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 30 Dec Wed,
  31 Dec Thu, 1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed,
  8 Jan Fri, 12 Jan Tue — all as printed (incl. sport calendar Mo–So rows
  and VOL.11 teaser Mi. 6. Januar).
- TO-FILL: 10 literal markers, same set, same order, same wording as the
  core (whitespace-normalised; only the line-wrap inside marker 8 differs
  because it sits in the Italian defer line). Nothing pre-written; no
  results invented.
- P7 Sätze der Woche: all 8 quotations verbatim from this issue's
  articles (each occurs ≥2× in the text; phrase 1 also in MUSTER = 3×),
  page/level attributions correct.
- ABSTRACT.txt: Italian, single line, no ASCII double quotes, names the
  real topics, masthead, A2–B2 and 150 esercizi — except item 3 above.
- No internal-structure semantics on the reader surface (no week/language
  codes, SOP/proofread/geometry language, repo links); TO-FILL markers
  are the mandated carried placeholders.
- All 8 cards viewed in full: no overflow, overlap or footer intrusion;
  charts and tables legible and correctly labelled. Images match their
  captions and credits: P1 Berlin fireworks/Brandenburg Gate (Leonhard
  Lenz, CC0), P3 Sternsinger with crowns (KF 2008, public domain), P4
  1907 ski-jump hill, Trondheim (Anders Beer Wilse, public domain), P7
  Library of Congress reading room (Carol M. Highsmith, public domain),
  P8 darts in board (Nick2024a, CC0) — consistent with assets/CREDITS.md.

## Verdict

NOT FINAL — fix items 1–3 (and 4–5), rebuild, and re-proofread the whole
edition in a fresh round (SOP §8.4). All mechanical gates are green and
the German core layer is intact; the defects are confined to the Italian
explanation layer / ABSTRACT.
