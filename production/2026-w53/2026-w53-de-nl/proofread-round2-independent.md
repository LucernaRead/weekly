FINAL

# Independent proofread round 2 — 2026-w53-de-nl (Die Lucerna VOL.10)

Fresh full independent round (suspicious-eye, on the rendered cards +
text.md), per SOP §8 and brief-proofreader.md. No source files changed,
no git, no publish. Scratch/logs:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-proof-de-nl-ind/`

## Four SHA (recomputed at start and at end — identical both times, match dispatch/KIT)

- `2026-w53-de-nl.text.md` 45,023 B `55d5361142ffac8faf9ded2f9318b13e5bd7c384c5c97f3c3acb9b957a6465f1`
- `Die-Lucerna-VOL10-de-nl.pdf` 642,163 B `ee454fe9a4ba584dfe6d16c800e2615619e7180ef57a8f0932cd3b52ccfbe370`
- `Die-Lucerna-VOL10-de-nl.web.pdf` 328,419 B `2501b026dd471673da716280e7a6cc733eb4ac36c4134d645de2a56309ee40da`
- `ABSTRACT.txt` 465 B `d1dc4448eb52b5ea521b72e222a108b06dd9705bdeb5d2a2d233342781f9c5d4`

## Mechanical gates (self-run, shared tools)

- freeze.py diff core-de→edition rc=0: added CJK = 6 chars, all U+3000
  furniture separators; 261 added Latin strings adjudicated one by one —
  all Dutch explanation layer / furniture (bridges, glosses, instr/type
  labels, etvous, defer, P7 toolbox/clinic/sentence glosses, P8 band);
  removed strings are the German explanation/furniture equivalents.
  No core-layer text altered.
- p8.py compare --total 150: CLEAN, noted 150/150 both, missing=[],
  extra_count=0, uncertain=[], keydiff=[] (note-set equal to core).
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags.
- boxtitle_check.py: 28 titles, 231 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal.
- spill_sweep.py: 32 boxes, 0 SPILL / 87 OBSERVE (neighbouring headings,
  captions, adjacent-column lines — adjudicated non-spill on cards).
- style_check.py rc=0: 8 pages, P8 min font 9.75 pt, paper #fbfaf6,
  badges 141 (A2 66 / B1 62 / B2 13), no badge mismatches, no CJK in
  visible text; off-palette fills are inherited core moth/chart colours.
- pdf_edge_scan.py rc=0: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print vs web: byte-identical, 46,114 B each
  (sha256 fbbf57af3214a7c69892f05e938e97d0dc6dc4cdd8de2ceda091427d7be516f4).
  Both PDFs 8 pages, 1462.5×2025 pts.
- pdffonts print + web: every font emb=yes sub=yes uni=yes
  (Newsreader Regular/Bold/Italic, UnifrakturMaguntia, Noto CJK subsets
  for fullwidth separators only). No tofu on cards.
- Furniture vs `tables.py furniture nl --target de --week 2026-w53`:
  badge/footer/page_line/gloss_prefix verbatim — footer segments
  `Die Lucerna　DUITS WEEKBLAD VOL.10　TEKSTEN IN HET DUITS　UITLEG IN
  HET NEDERLANDS` on 8/8 pages, badge `TEKSTEN IN HET DUITS　UITLEG IN
  HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS` on P1,
  `Pagina {n} van 8` 8/8, gloss prefix `Uitleg — ` P2–P6.

## Content (full, no sampling)

- text.md read line by line (1,774 lines). German core layer unchanged
  (freeze diff above); explanation layer fully Dutch — glosses, vocab
  lists, instr/type labels, etvous boxes, P7 toolbox/clinic notes/
  sentence glosses/intro, defer line, word-of-week, BLITZQUIZ caption,
  P8 band/MUSTER label/ANTWORTEN header. Retained German by design
  (frozen core): heads/box titles, captions, matching options, P7 lesson
  text, answer keys+notes, MUSTER, writing prompt.
- Dutch checked for grammar/idiom: glosses, `Schrijft u …` formal
  imperative in etvous, exercise imperatives (Vul in/Bereken/Beslis/
  Orden/Koppel/Herschrijf), clinic notes, toolbox, ABSTRACT — no errors.
- Gloss terms all occur in the body (Schanze/erstmals/Ticket/Feiertag/
  Silber; zwischen den Jahren/Urlaub/Umtausch/Kassenzettel/Gutschein/
  Kulanz; Gottesdienst/Segen/Sketch/Dialekt/Wachs/Glücksbringer;
  Gesamtwertung/gesetzt/Verlängerung/Weihnachtstabelle/Silvesterlauf;
  Vorsatz/sich vornehmen/sparsam/sich weiterbilden/Umfrage;
  billigen/Entwurf/Feinstaub/Debatte; vocab-box terms likewise).
- 150 exercises verified one by one against prompts/articles/charts;
  numbering continuous 1–150, by page 10/18/18/18/18/18/12/38, levels
  A2 69 / B1 68 / B2 13; registry vs core identical in n/page/level/
  key/note 150/150 (type differs only by Dutch labels), keydiff=[].
  All printed keys correct, incl. comparatives 56–59, nicht-rewrites
  76–79, passive 93/139, dialogue 145–149; MUSTER exactly 100 words.
- Arithmetic: 4 vacation days → 9 free (26 Dec–3 Jan inclusive);
  66.80−63=3.80; 14.60−13.90=0.70 (70 Cent); chart bars proportional
  (55/44/41 % → 385/308/287; 13.90/14.60 → 556/584); 131×3=393;
  table gap 31−29=2. All correct.
- Dates/weekdays re-verified `date -d` Europe/Berlin: 18 Dec Fri,
  20 Dec Sun, 27 Dec Sun, 28 Dec Mon, 29 Dec Tue, 31 Dec Thu,
  1 Jan Fri, 2 Jan Sat, 3 Jan Sun, 5 Jan Tue, 6 Jan Wed, 8 Jan Fri,
  12 Jan Tue — all as printed (incl. sport calendar Mo–So rows).
- TO-FILL: 10 markers in text.md and pdftotext, same values and order
  as core (3,2,7,5,1,4,4,6,9,8; item 4 twice), marker 8 verbatim inside
  the Dutch defer line; nothing pre-written or invented.
- P7 Sätze der Woche: 8 quotes verbatim from this issue's articles
  (each found in body + quote), page/level tags correct, Dutch glosses
  introduce no new facts.
- ABSTRACT.txt: Dutch, single line, no ASCII double quotes, real topics
  (Vierschanzentournee, Berlin, Sternsinger Münster, Dinner for One,
  Das NEINhorn, voornemens, nieuwe regels), masthead/VOL.10/dates,
  A2–B2, 150 oefeningen.
- No internal/structural semantics on reader pages beyond the core
  TO-FILL markers (no week codes, SOP/proofread/geometry language).

## Cards (all 8 viewed in full)

No overflow, overlap, or footer intrusion. P2 and P5 Dutch gloss boxes
run one line longer than the English sibling and sit fully inside their
cream boxes with clear padding, no overlap with neighbouring text
(occlusion 0 flags, boxtitle 0, spill 0 SPILL confirm). Images match
captions/credits: P1 Berlin fireworks/Brandenburg Gate (Leonhard Lenz
CC0), P3 Sternsinger with crowns (KF 2008 public domain), P4 1907
Trondheim ski hill (Anders Beer Wilse public domain), P7 Library of
Congress reading room (Carol M. Highsmith public domain), P8 darts in
board (Nick2024a CC0).

## Findings

None. Zero problems in this full independent round — FINAL.
