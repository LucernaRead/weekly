FINAL — 0 findings. Independent proofread round 3 (fresh, skeptical, full round from the start), 2026-w53-it-nl (Italian target, Dutch explanation layer), 2026-12-21. No files changed except this report; scratch in `hidden_files/w53/scratch-reproof-it-nl/`. Nothing published; no git/insert/index.json touched.

## Round-2 fixes F1–F5 confirmed on the page
- F1 «uiterlijk op 31 december» ×4 (whitespace-normalized count 4): P1 IN BREVE　IN HET KORT MANOVRA, P8 answers 89, 100, 125 — inclusive deadline, matching core «entro il 31 dicembre» on P6.
- F2 answer 74: «De liedjes van Sanremo: het zijn er 25 en ze zijn geheim» — grammatical.
- F3 ABSTRACT: «150 oefeningen bij de onderwerpen van deze week» — one Dutch line, no ASCII double quotes, masthead/target/A2–B2/150/practice framing, themes all in the issue.
- F4 «Koppel de woorden» ×3: P2 ex. 25–28, P4 ex. 52–55, P8 ex. 141–144.
- F5 P4 section C: «Vul aan met de vergrotende of overtreffende trap.» — covers comparative ex. 56/57/59 and superlative ex. 58.

## Identity / SHA (recomputed start and end, unchanged)
- Edition: text 51,334 B `b71c7af60a4ab6fff6fa6503459ed7180bd59a2c551e446b4e14de914d4b4c41`; print 455,185 B `ae0ba7bd330b3a7e71513b883708ad85e9b5a72e7709085adba4da0b9fb569ec`; web 377,437 B `c5ef6ceba0bbb7f80c611ce3012dc72170ddee93b7a090a94f53cf92130c7859`; ABSTRACT 387 B `ad0ab2362eb12184d7c6abf669545c47aac0cd408ede946621cdf0a16c5bad20` — all match KIT §5 / FIX-LOG / dispatch.
- Core-it: text 50,453 B `b1adebf286e73c7941daf43cd43a25237f9f4505dafe6c67d6769141dba2ff9a`; print 449,679 B `854822534111efea99811dcf87cfaf24dbffeb030595db6f3b42a2dbf24486bc`; web 371,943 B `a8111222f5dac4db590551f308f1c39c2d9691c3a6e25d3927216ee009282ec7`; ABSTRACT 314 B `f1ca415808d47b46749ebb68d26fcada3d843e2e0fd42e718ad0897d6f7c656f` — full values match core KIT §8.

## Italian frozen layer
- `tools/freeze.py diff` core-vs-edition (self-run, scratch `freeze.json/.log`, removed/added lists adjudicated line by line): added CJK only U+3000 ×35 (bilingual-head separator; style_check visible CJK 0); added Latin 439 strings = Dutch explanation layer/furniture/instructions/answer notes; every removed string is explanation-layer, furniture, instruction, caption, definition or answer-note text, plus P8 model-text line re-wraps (same words). No article/headline/exercise-stem text removed or altered.
- Excerpt seed verbatim on P1 («Giovedì 31 dicembre l'Italia festeggia il Capodanno in piazza. A Palermo la Rai trasmette in diretta «L'anno che verrà», con Marco Liorni.»).

## Dutch explanation layer (page by page, full read)
- Furniture verbatim vs self-run `tools/tables.py furniture nl --target it --week 2026-w53`: badge «TEKSTEN IN HET ITALIAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS» ×1, footer «La Lucerna　ITALIAANS WEEKBLAD VOL.10　TEKSTEN IN HET ITALIAANS　UITLEG IN HET NEDERLANDS» ×8, page line «Pagina {n} van 8» 1–8, gloss prefix «Uitleg — »; P8 separators «— PAGINA {n} —».
- de/het, verb position (incl. inversion and subordinate clauses), prepositions, decimal commas (57,78; 33,27; 24,51) and thousands dots (20.000; 1.388; 1.261; 3.442) checked throughout — no errors. Bilingual heads/subtitles Dutch on every page; no residual Italian explanation layer (Italian remains only as frozen core text, quoted terms, gloss word lists, verb-form answer notes, and the frozen P4 programme line, identical in core).
- Reader letters: P7 editor's example with Dutch disclosure, no invented real letter, promise rolled to VOL.11 as core.
- No internal semantics on printed pages: `2026-w53` / `W53` / `TODO` / standalone `cover` all 0 (checks.py self-run PASS: 8 golden FRASI quotes, footer ×8, badge ×1, page lines 1–8, TO-FILL 11).

## Exercises / answers / arithmetic / dates
- Scratch-copy `run.py` (never in edition dir): TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE; by page P1 10, P2–P6 18 each, P7 12, P8 38; by level A2 46 / B1 71 / B2 33; by type Vul de zin aan 62, Meerkeuze 61, Koppel de woorden 12, Maak zinnen 7, Waar of niet waar 3, Vind de fout 4, Schrijven 1; model text 88 words (80–100). Numbering 1–150 continuous; contents-box page/level cross-refs match.
- `tools/p8.py extract`: noted set 150/150. `tools/p8.py compare` core-vs-edition: CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[].
- All 150 answer keys re-checked against stems/articles/chart: correct (matching 25–28 = b/a/d/c, 52–55 = b/d/a/c, 141–144 = b/d/a/c; error items 137–140).
- Arithmetic: 57,78 − 33,27 = 24,51 (ex. 84); 582 + 679 = 1.261 (ex. 86); chart single scale 57,78 / 33,27 / 582 / 1.388 with sources Federconsumatori + Tecnè/Federalberghi, labelled real data; percentage scopes as core (91% all-holiday travellers; 33,5%/27,3% only-Capodanno staying in Italy).
- Weekdays `date -d` Europe/Rome: 28 Mon, 29 Tue, 30 Wed, 31 Thu Dec 2026; 1 Fri, 2 Sat, 3 Sun, 5 Tue, 6 Wed, 7 Thu Jan 2027; 6 Sat, 7 Sun, 16 Tue, 20 Sat Feb 2027; 4 Oct 2027 Mon — all match print (incl. ponti box: 1–3 Jan three days, +4–5 Jan leave = six days).

## TO-FILL / gloss / promises
- TO-FILL occurrences 11 in edition = 11 in core, same items, same order, identical surrounding Italian text (verified context-by-context). Nothing pre-written: no cast, crowd, rating, score, semifinalist, standing, vote outcome or presidential words; Tuffo printed as «atteso» only.
- Gloss terms 26 (P2 6 + P3 5 + P4 5 + P5 5 + P6 5) all present in the body text («entrare in vigore» inflected «entra in vigore»); P1 inline pair conto alla rovescia / cenone likewise explained and present.

## Mechanical gates (all self-run, logs in scratch)
- `occlusion_audit.py` edition `--core` core: selftest OK (6 planted classes fired, clean controls silent), 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 24 titles, 202 body lines, 0 DEFECT / 0 OBSERVE / 0 marginal.
- `spill_sweep.py`: 29 boxes, 99 candidates, 0 SPILL, 99 OBSERVE adjudicated (head/band/neighbour-column texts at box edges, geometry as core; no text outside its box on the cards).
- `style_check.py` rc=0: 8 pages, P8 min font 9.75 pt, paper #fbfaf6, badges 141 (A2 43 / B1 68 / B2 30), badge mismatches none, visible CJK 0.
- `pdf_edge_scan.py`: 8 pages, 0 TOUCH, 0 NEAR.
- `pdftotext` print vs web: plain byte-identical 52,526 B; `-layout` byte-identical 114,935 B; both PDFs 8 pages, 1462.5×2025 pt, embedded text layer.

## Cards (8/8 visually inspected)
- P1 Politeama old photo + Dutch caption, F1 in IN HET KORT; P2 spumante caption, F4 at 25–28; P3 Fenice 1950 caption; P4 Bormio tribunes caption, F4 at 52–55, F5 section C, Serie A fixtures box + programme table legible; P5 Mina Sanremo 1960 caption; P6 chart bars proportional on one scale, labels/sources legible; P7 Manzoni/Hayez caption, reader-letter disclosure, FRASI 8 with Dutch glosses + page refs; P8 exercises A–H + all 150 answers fit above footer (F1 answers 89/100/125, F2 answer 74, F4 at 141–144 all on page), band title no overlap, Vermeer caption matches. No overflow, overlap, footer intrusion or truncated text on any page.

## Verdict
FINAL — one full independent proofread round, zero findings.
