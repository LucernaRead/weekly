FINAL

# Independent proofread round 2 — 2026-w53-de-fr (Die Lucerna VOL.10)

Date: 2026-12-21. Independent proofreader, fresh full round per SOP §8
and brief-proofreader.md. Fan-out of FINAL core-de; German layer frozen,
explanation layer French. Zero problems found in this round.

## Four SHA (recomputed, all match builder claim / KIT)

- text `2026-w53-de-fr.text.md` 45,561 B
  `14119b65c7227ac34cee14f7e13d583aebecaa27a34110078fbaf4cc27c9e0b7` ✓
- print `Die-Lucerna-VOL10-de-fr.pdf` 647,518 B
  `0fa4910af22c6f9098195635a4e15c60051ed14ff21f8a9893fecd30b5db10f5` ✓
- web `Die-Lucerna-VOL10-de-fr.web.pdf` 333,760 B
  `9a853b803e5c637722b0b92856a5bbe824cf0de0438012721cbfc3f397e7c557` ✓
- `ABSTRACT.txt` 494 B
  `bb969c171073facd294335abfe291f1663b9b42c32d71485b594911081c97593` ✓
- Core-de four SHA also recomputed, match core KIT §8 (text
  4a2d001a…/45,249; print 1fd0321b…/642,022; web bcec3072…/328,233;
  ABSTRACT f70b5c26…/314).

## Freeze / registry / P8 (self-run shared tools)

- `freeze.py diff` core-de → de-fr: rc=0; added CJK = 6 chars, all
  U+3000 fullwidth furniture separators (P1 +3, P8 +3), no CJK glyphs;
  266 added Latin strings, all French explanation/furniture; removed
  strings all German explanations/furniture. Full text.md diff read
  line by line: every changed line is explanation layer, instr/type
  label, or furniture — German articles, stems, options, matching
  words, keys, notes, MUSTER, captions, heads, box titles/items,
  chart labels, table rows, P7 lessons/clinic sentences, reader
  letter, teaser, writing prompt, `— SEITE n —` separators unchanged.
- Registry vs core reg.json: n/page/level/key/note identical 150/150,
  numbering 1–150 continuous; pages 10/18/18/18/18/18/12/38;
  levels A2 69 / B1 68 / B2 13; only type labels translated
  (Texte à trous 55, Choix multiple 52, Construction de phrases 13,
  Appariement 12, Vrai ou faux 8, Dialogue 5, Réécriture 4,
  Rédaction 1).
- `p8.py compare`: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equality holds).
- All 150 keys re-verified against stems/articles/charts via registry
  + P8 identity with the FINAL core; arithmetic spot-checked
  (66,80−63=3,80; 14,60−13,90=70 Cent; 4 Urlaubstage→9 freie Tage;
  charts 55/44/41 % and 13,90→14,60; 31 vs 29 = zwei Punkte).

## French explanation layer

- Full visible text read page by page; furniture French throughout:
  HEBDO ALLEMAND VOL.10, TEXTES EN ALLEMAND / EXPLICATIONS EN
  FRANÇAIS, Page 1–8 sur 8 (8/8), Note — gloss prefix (5/5, matching
  core HINWEIS 5/5), LES FEMMES SUR LE TREMPLIN, CHAQUE SEMAINE,
  Plus à la page 3/2, Réponses à la page 8, Les données de la
  semaine, Choix :, Texte modèle (100 mots), TOUTES LES RÉPONSES
  AVEC DE COURTES EXPLICATIONS (PAGES 1–8), Exercices & réponses /
  Test final / Toutes les réponses au bas de cette page.
- No residual German explanation strings (grep Ergänzen / Antworten
  auf Seite / Mehr dazu / HINWEIS / ERKLÄRUNGEN / Auswahl: /
  MUSTERTEXT / Und Sie? etc.: zero hits); remaining German is the
  frozen core layer. Instr verbs Complétez/Calculez/Choisissez/
  Décidez/Associez/Ordonnez/Reformulez consistent.
- Glosses: German term kept with article (die Schanze, das Ticket,
  der Feiertag, das Silber, der Brückentag, der Gottesdienst, …;
  article-less only for verbs/adjectives: erstmals, gesetzt,
  sparsam, sich vornehmen, billigen), French explanation correct;
  glossed terms all occur in their page's German article (terms
  unchanged from core). Bridges, vocab lists, P7 toolbox/clinic
  notes, et-vous boxes, word-of-week: grammatical French, decimal
  comma kept (14,60 / 13,90), French spacing before : ? ! applied.
- ABSTRACT.txt: French, single line, no ASCII double quotes; names
  Die Lucerna / Hebdo allemand VOL.10, dates, real topics
  (quatre tremplins, Saint-Sylvestre Berlin Yeah 27!, Sternsinger
  Münster, Dinner for One, Das NEINhorn, résolutions, salaire
  minimum 14,60), 150 exercices A2–B2, apprendre l'allemand.

## Dates, TO-FILL, external surface

- Weekdays re-verified `date -d` Europe/Berlin: 28 Dec Mon, 29 Tue,
  30 Wed, 31 Thu, 1 Jan Fri, 2 Sat, 3 Sun, 5 Jan Tue, 6 Wed, 8 Fri —
  all as printed.
- TO-FILL: exactly 10 literal markers (1,2,3,5,6,7,8,9 once, 4
  twice), identical set to core, printed verbatim (incl. marker 8
  inside the French defer line); no results pre-written or invented.
- No internal semantics on the printed surface beyond the TO-FILL
  markers carried from the core (no SOP/proofread/lint/scratch/
  week-code strings).

## Geometry / PDFs / cards

- `occlusion_audit.py`: selftest OK (6 planted classes fired),
  0 flags.
- `boxtitle_check.py`: 28 titles, 235 body lines, 0 DEFECT /
  0 OBSERVE / 0 marginal.
- pdftotext print vs web: byte-identical, 46,650 bytes each,
  10 TO-FILL markers; both PDFs 8 pages, 1462.5×2025 pts; web fonts
  embedded/subset/unicode (Newsreader + UnifrakturMaguntia, CJK
  subsets for fullwidth separators only), text layer present.
- All 8 cards viewed in full: no overflow, overlap, footer
  intrusion or clipped gloss; images/credits as core (P1 Berlin
  fireworks CC0, P3 Sternsinger public domain, P4 1907 ski jump
  public domain, P7 reading room public domain, P8 darts CC0),
  captions match images.

## Verdict

FINAL — one full independent round, zero problems. No source files
changed by this proofread; no git, no publish.
