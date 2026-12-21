NOT FINAL — 5 findings (1 factual deadline shift in 4 places, 1 ungrammatical Dutch answer note, 1 ABSTRACT preposition, 1 incomplete matching label ×3, 1 incomplete grammar instruction). Independent proofread round 2, 2026-w53-it-nl (Italian target, Dutch explanation layer), 2026-12-21. No files changed except this report; scratch in `hidden_files/w53/scratch-proof-it-nl/`.

## Findings

### F1. Dutch deadline shifted one day early: «vóór 31 december» for core «entro il 31 dicembre» (4 places)
- Locations / printed text:
  - P1 IN BREVE　IN HET KORT, MANOVRA: «De Senaat moet de wet vóór 31 december goedkeuren. (Pagina 6)»
  - P8 answer 89: «De Senaat moet vóór 31 december goedkeuren»
  - P8 answer 100: «Zonder wet vóór 31 december: esercizio provvisorio»
  - P8 answer 125: «De manovra moet vóór 31 december worden goedgekeurd»
- Should be: «uiterlijk op 31 december» (or «vóór 1 januari»).
- Evidence: core P6 article (frozen, printed in this edition): «il Senato la esamina dal 28 al 30 dicembre e deve approvarla entro giovedì 31 dicembre»; «la scadenza del 31 dicembre»; exercise 89/100/125 stems likewise «entro il 31 dicembre». Dutch «vóór 31 december» excludes 31 December itself (deadline = 30 December), contradicting the Italian text on P6 of the same issue. Sibling fan-outs render the same core note inclusively (it-en «by 31 December», it-de «bis zum 31. Dezember», it-fr «d'ici le 31 décembre»).

### F2. Ungrammatical Dutch in P8 answer note 74
- Location / printed text: «74. canzoni — De liedjes van Sanremo zijn met 25 en geheim»
- Should be: «…het zijn er 25 en ze zijn geheim» (or «…zijn met z'n vijfentwintigen en geheim» is not apt for songs; «er zijn er 25» is the natural form, cf. answer 69/118/140 «Er zijn 25 Campioni…» in the same answer block).
- Evidence: core note «Le canzoni di Sanremo sono 25 e segrete»; Dutch «zijn met + cardinal» requires a person/group subject with «met z'n …-en» construction; with «de liedjes» as subject the sentence is not grammatical Dutch.

### F3. ABSTRACT.txt: wrong preposition «oefeningen op de onderwerpen»
- Location / printed text: ABSTRACT.txt «…150 oefeningen op de onderwerpen van deze week, niveaus A2–B2, met antwoorden.»
- Should be: «150 oefeningen bij / over / rond de onderwerpen van deze week».
- Evidence: Dutch «oefeningen op» does not take a topic complement; sibling W53 Dutch abstracts use «150 oefeningen bij de thema's van de week» (de-nl, es-nl, ja-nl) and «150 oefeningen rond de onderwerpen van deze week» (fr-nl). Rest of ABSTRACT verified: one Dutch line, no ASCII double quotes, masthead + target name + A2–B2 + 150 + practice framing, themes all in the issue (Palermo piazzas, cenone/linzen, Fenice, Orvieto jazz, Bormio, Serie A 2 January, Sanremo 2027, manovra).

### F4. Matching-exercise label incomplete: «Koppel aan de definitie» (P2 ex. 25–28, P4 ex. 52–55, P8 ex. 141–144)
- Should be: «Koppel de woorden» (the registry type name, as printed in sibling nl editions) or «Koppel aan de juiste definitie».
- Evidence: core label is «Abbina le parole» (object present); the edition's own registry type for these 12 exercises is «Koppel de woorden» (scratch run.py: by type Koppel de woorden 12); sibling W53 nl editions print «Koppel de woorden» (de-nl, en-nl, es-nl) or a full sentence «Koppel elk …woord aan zijn definitie.» (fr-nl). As printed, the label lacks its object and uses singular «de definitie» for four definitions.

### F5. P4 section C instruction names only the comparative, but ex. 58 requires the superlative
- Location / printed text: P4 «C　I COMPARATIVI / Vul aan met de vergrotende trap.»; ex. 58 «Per i tifosi, Bologna–Juventus è la partita ___ della giornata. (bella)» → answer 58 «più bella», note «De mooiste wedstrijd van de dag».
- Should be: «Vul aan met de vergrotende of overtreffende trap.»
- Evidence: Dutch «vergrotende trap» = comparative only, «overtreffende trap» = superlative; ex. 56/57/59 are comparatives, ex. 58 is a relative superlative. (Core Italian «Completa con il comparativo» covers both in Italian school usage; the Dutch rendering does not. Sibling es-nl prints «vergrotende trap of de …» for the analogous section.)

## Verified clean (full round, evidence)

### Identity / SHA (recomputed start and end, unchanged)
- Edition: text 51,299 B `dc2bd9520c1c0ff7600a6ec4bd73ee030d30308d5e14016a4bbf871dd1d3f87e`; print 455,211 B `3167a2ef752d1da83456a88c76419f4eca21be82496d263dda378c2481073d49`; web 377,454 B `4b6885d9ab0d34f2d267867c1dc1afb60ad83129cb0d163e0ce1a1aed5cb99bd`; ABSTRACT 386 B `ffc0e93b1aa2766059779fd8b00a75b4a24f2850c12fda758328f30f108947b3` — all match KIT §5 / SYNC-LOG / dispatch.
- Core-it: text 50,453 B `b1adebf2…ff9a`; print 449,679 B `85482253…86bc`; web 371,943 B `a8111222…2ec7`; ABSTRACT 314 B `f1ca4158…656f` — full values match core KIT §8, unchanged.

### Italian frozen layer
- `tools/freeze.py diff` core-vs-edition (self-run, scratch `freeze-diff.json/.log`): added CJK only U+3000 ×35 (bilingual-head separator; style_check visible CJK 0); added Latin 437 strings = Dutch explanation layer/furniture/instructions/answer notes; every removed string adjudicated from `freeze-removed.txt` — explanation-layer, furniture, instruction, caption, definition and answer-note strings only, plus P8 model-text line re-wraps (same words, verified in `freeze-added.txt`). No article/headline/exercise-stem text removed or altered.
- Excerpt seed verbatim on P1 («Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni.»).

### Dutch explanation layer (page by page, beyond F1–F5)
- Furniture verbatim vs self-run `tools/tables.py furniture nl --target it --week 2026-w53`: badge «TEKSTEN IN HET ITALIAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS», footer «La Lucerna　ITALIAANS WEEKBLAD VOL.10　TEKSTEN IN HET ITALIAANS　UITLEG IN HET NEDERLANDS» ×8, page line «Pagina {n} van 8» 1–8, gloss prefix «Uitleg — »; P8 separators «— PAGINA {n} —» (spelling identical in Dutch).
- de/het checked throughout (het plein/theater/diner/voorgerecht/hoofdgerecht/vuurwerk/orkest/koor/podium/hoogteverschil/onderzoek/spaardoel/uur; de gang/uitverkoop/senaat/wet/grafiek/vertrouwenskwestie/begrotingswet/kaart; het klassieke cenone, aanvullend pensioen); verb position incl. inversion («op maandag 28 december keert de wereldbeker … terug», «Wijzigt de Senaat de tekst, dan gaat de wet terug naar de Kamer», subordinate «vuurwerk dat in veel steden verboden is»); prepositions otherwise correct (op het plein, in Milaan/Sassari, vanuit Palermo, om middernacht/11.15 uur, van 16 tot en met 20 februari, met oud en nieuw, bij het ter perse gaan).
- Dutch number formats in Dutch notes: decimal commas 57,78 / 33,27 / 24,51; thousands dots 20.000 / 1.388 / 1.261 / 3.442 — all match core figures.
- Bilingual heads/subtitles Dutch on every page (HET NIEUWS, DAGELIJKS LEVEN, CULTUUR, Skiën/volleybal, JONGEREN, VERDIEPING, TAAL, ANTWOORDEN; IN HET KORT, NU JIJ, SNELQUIZ, OEFENINGEN, EN JIJ?, FOUTEN, ZINNEN VAN DE WEEK, VOLGENDE WEEK). No residual Italian explanation layer (Italian remains only as frozen core text, quoted terms, gloss word lists, verb-form answer notes, and the frozen P4 programme line «Risultati di sci, pallavolo e Serie A: TO-FILL, da inserire dopo le gare.», identical in core and sibling fan-outs).
- Reader letters: P7 editor's example «esempio della redazione» with Dutch disclosure «Voorbeeld van de redactie: er is geen echte brief op tijd aangekomen. Stuur die van jullie in: de beste verschijnen in VOL.11.» — in place, no invented real letter, promise rolled to VOL.11 as core.
- No internal semantics on the printed pages: grep of text export for `2026-w53` / `W53` / `TODO` / standalone `cover` = 0 (checks.py self-run PASS: 8 golden FRASI quotes counts [1,1,2,2,1,1,1,1], footer ×8, badge ×1, page lines 1–8, TO-FILL 11).

### Exercises / answers / arithmetic / dates
- Scratch-copy `run.py` (never in edition dir): TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; by page P1 10, P2–P6 18 each, P7 12, P8 38 (=150); by level A2 46 / B1 71 / B2 33; by type Vul de zin aan 62, Meerkeuze 61, Koppel de woorden 12, Maak zinnen 7, Waar of niet waar 3, Vind de fout 4, Schrijven 1; model text 88 words (80–100). Numbering 1–150 continuous (P8 extract set 1–150); contents box page/level cross-refs match.
- `tools/p8.py extract`: noted set 150/150. `tools/p8.py compare` core-vs-edition: **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**. Registry keydiff only no. 150 label: core «(tema aperto, testo modello sotto)» → «(open opdracht, modeltekst hieronder)» (content8.py:107 both dirs); printed P8 H label «Schrijfopdracht (geen één juist antwoord); de modeltekst (88 woorden) staat hieronder.» and answer «150. ✓ Modeltekst in kader H (88 woorden)».
- All 150 answer keys re-checked against stems/articles/chart: correct (incl. verb forms 16–20, 34–46, 56–64, 70–82, 93–112; matching 25–28 = b/a/d/c, 52–55 = b/d/a/c, 141–144 = b/d/a/c; error items 137–140).
- Arithmetic: 57,78 − 33,27 = 24,51 (ex. 84); 582 + 679 = 1.261 (ex. 86); chart single scale 57,78 / 33,27 / 582 / 1.388 with sources Federconsumatori + Tecnè/Federalberghi, labelled real data; percentages scoped as core (91% all-holiday travellers; 33,5%/27,3% only-Capodanno staying in Italy).
- Weekdays `date -d` Europe/Rome: 28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 7 Thu Jan 2027; 6 Sat, 7 Sun, 16 Tue, 20 Sat Feb 2027; 4 Oct 2027 Mon — all match print (incl. ponti box: 1–3 Jan three days, +4–5 Jan leave = six days).

### TO-FILL / gloss / promises
- TO-FILL occurrences 11 in edition = 11 in core, same items, same order, same surrounding Italian text (P1 ×2 Rai cast/crowds/ratings; P3 cinema box office; P4 Bormio results, volleyball semifinalists, Serie A results/standings, fixtures-box results, programme-line results; P5 cinema box office; P6 manovra votes/Gazzetta, president's message). Nothing pre-written: no cast, crowd, rating, score, semifinalist, standing, vote outcome or presidential words anywhere; Tuffo printed as «atteso» only.
- Gloss list terms 26 (P2 6 + P3 5 + P4 5 + P5 5 + P6 5) all present in the body text (scratch `gloss.py` counts; «entrare in vigore» present inflected «entra in vigore» ×2); P1 inline pair conto alla rovescia / cenone likewise explained and present.

### Mechanical gates (all self-run, logs in scratch)
- `occlusion_audit.py` edition `--core` core: selftest OK (6 planted classes fired, clean controls silent), **0 flags, NEW vs core 0**.
- `boxtitle_check.py`: 24 titles, 202 body lines, **0 DEFECT / 0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 29 boxes, 99 candidates, **0 SPILL**, 99 OBSERVE adjudicated (head/band/neighbour-column texts at box edges, geometry as core; no text outside its box on the cards).
- `style_check.py` rc=0: 8 pages, P8 min font 9.75 pt, paper #fbfaf6, badges 141 (A2 43 / B1 68 / B2 30; three 4-item matching ranges carry one badge each, 150−9=141), badge mismatches none, visible CJK 0.
- `pdf_edge_scan.py`: 8 pages, **0 TOUCH, 0 NEAR**.
- `pdftotext` print vs web: plain byte-identical 52,505 B; `-layout` byte-identical 114,066 B; both PDFs 8 pages, 1462.5×2025 pt, embedded subset fonts, text layer present.

### Cards (8/8 visually inspected)
- P1 Politeama old photo + Dutch caption matches; P2 dessert/Asti spumante caption matches; P3 Capecchi/Fenice 1950 caption matches; P4 Bormio tribunes caption matches, Serie A fixtures box + programme table legible; P5 Mina Sanremo 1960 caption matches; P6 chart bars proportional on one scale, labels/sources legible; P7 Manzoni/Hayez caption matches, reader-letter disclosure in place, FRASI 8 with Dutch glosses + page refs; P8 exercises A–H + all 150 answers fit above footer, band title «VALUTAZIONE E RISPOSTE　ANTWOORDEN» no overlap, Vermeer letter caption matches. No overflow, overlap, footer intrusion or truncated text on any page.

## Verdict
NOT FINAL. Fix F1–F5 in source, re-render whole issue, then a fresh full independent proofread round is required. Nothing published; no git/insert/index.json touched by this round.
