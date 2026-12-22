FINAL — zero findings. Independent re-proofread round 3, es-nl (target es, reader nl), 8 pages / 150 exercises, full round from the start (not only the fix). No files changed except this report; scratch in hidden_files/w53/scratch-reproof-es-nl/ (qc/ subdir created, gate logs/JSON there).

## Previous finding, verified fixed
- P8, section H ESCRIBE TÚ bridge now prints «Schrijfopdracht (niet één juist antwoord); voorbeeldtekst hieronder.» (content8.py:98; text.md line 1761; seen on card p8-ejercicios.png, top right column). Semantics correct: no single unique answer, model text below. The old «geen enige juiste oplossing» occurs 0 times in the exported text.

## Evidence

### Four SHA, edition (recomputed, all match assignment/KIT)
- text 2026-w53-es-nl.text.md: 52,238 B, be8eb1165d6cbf97344934676e90052ad544e5b6aa4d4f5fdaeb90682bfdd212
- print La-Lucerna-VOL10-es-nl.pdf: 548,763 B, aaaf804d09c492ecd2192ec5f248845e7b8c0abbe614bd3a95d004a3e2e372f1
- web La-Lucerna-VOL10-es-nl-web.pdf: 301,017 B, 35ebe5488c40bb69bfca5e6255151d426c5b46048e5b5a34214fb93df1d883f2
- ABSTRACT.txt: 600 B, 589aa24af486d3f871ab77768df8e7b3249b33138b23aedf0cb051bb4f2f5db1

### Four SHA, core-es (recomputed, all match)
- text 51,241 B d4e937a0a0d109f972ad16dbed5f4562b83ccd6772f33c363b5b2b6a3cb8d58f; print 2,087,228 B 27a784aaa089b18b1f5bc589abf5a64b8174de3803c0899ca9fa7722c671d361; web 675,636 B aef7041d6d0e9ff646b8a7f5885e02b9e8e43cdbfb518fb2dc1e8b08e5de13cd; ABSTRACT 270 B 14518432373d90e7f7579b2b70b1462fc87e3d977d214b808955f297cd6361ac.

### Dutch explanation layer (read in full, page by page, incl. all 150 answer notes)
- Furniture re-derived with `tools/tables.py furniture nl --target es --week 2026-w53` and matched verbatim: badge «TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS» (exact incl. U+3000 in source; split into font runs on the page only), footer «La Lucerna　SPAANS WEEKBLAD VOL.10　TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS» (exact in source), «Pagina N van 8» exactly once per page 1–8 in the PDF text, gloss prefix «Uitleg — » ×5 (P2–P6).
- de/het, verb position and prepositions checked throughout and clean: het Heilig Jaar, de Heilige Deur, de pelgrim, het pelgrimspaspoort, de stempel, de startgolf, het startnummer, de derby, de speelronde, het voornemen, de uitverkoop, de kassabon, het minimumloon, het pensioen, de pensionering, het meervoud, voltooid tegenwoordige tijd, toekomende tijd; instructions, bridges, «En jij?» blocks, PARA SEGUIR translations, P7 error-box notes, golden-sentence glosses, reader-letter disclosure and answer notes 1–150 all natural Dutch (time notation 11.30/18.00/19.55 uur, decimal commas 5,3 % / 3,5 % / 4,0 %). No residual Chinese or other-language explanation layer.
- ABSTRACT.txt: Dutch, single line, no ASCII double quote, names La Lucerna / VOL.10 / 28 december 2026 tot en met 3 januari 2027 / topics / A2–B2 / 150 oefeningen; grammar clean.

### Spanish frozen (zero change vs core)
- Source-level literal check (own script): every non-CJK string literal of the core build sources is present in the edition sources with at least the same multiplicity — 2,221 literals / 797 distinct, only 2 "missing", both output filenames (La-Lucerna-VOL10.pdf / -web.pdf → edition filenames), no Spanish content. Marta example letter fullwidth parentheses are core-verbatim (not a finding, per assignment/KIT).
- freeze.py diff core vs edition: 451 added Latin strings (Dutch layer + re-wrapped Spanish fragments); added CJK = 8, all U+3000 furniture separators (1 per page); style_check CJK visible = 0.

### TO-FILL
- 11 spots, lines byte-identical to core and in the same order (diff of TO-FILL lines: identical); nothing pre-written. Distribution P1 ×1, P3 ×2, P4 ×6, P6 ×2 as KIT lists.

### Answers / numbering
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN, missing=[], extra_count=0, uncertain=[], keydiff=[137, 138] only — the two Spanish→Dutch translation keys, both correct Dutch («Eén druif per klokslag.», «Op donderdag opent de Heilige Deur.»). Prompts 139/140 are Dutch («Het minimumloon stijgt naar 1.286 euro.», «De raming is niet definitief.») with correct Spanish keys. All 150 answers re-read against their questions, body text and charts; numbering 1–150 continuous (matching sets 25–28, 52–55, 141–144 share badges), contents/cross-references (Pág. 2–8, Antwoorden op pagina 8) and level badges consistent; style_check badges 141 (A2 40 / B1 76 / B2 25), mismatch 0. P8 model text 83 words (80–100 required).

### Mechanical gates (re-run by proofreader, logs in scratch)
- occlusion_audit: selftest OK (6 planted classes), 0 flags, NEW vs core 0.
- boxtitle_check: 48 titles, 306 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- spill_sweep: 38 boxes, 150 candidates, 0 SPILL (150 OBSERVE). pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- style_check rc=0: 8 pages, paper #fbfaf6, font minima P1/P3/P5/P7 11.62 pt, P2/P4/P6 12.75 pt, P8 10.12 pt (≥ SOP §1.1 floor 9.75 pt).
- pdftotext print vs web: 53,227 bytes each, cmp identical; both PDFs 8 pages, 1462.5×2025 pt; fonts embedded/subset/unicode throughout (Newsreader + UnifrakturMaguntia + Noto CJK SC subsets for the U+3000 separator; web Lucerna* subsets).

### Cards viewed (all 8, full size)
- No overflow, overlap, footer intrusion, or clipped Dutch on any page; badge and footers correct; P8 bridge confirmed on the page. Images match captions/credits: P1 Paret 1773 Puerta del Sol (dominio público, Wikimedia Commons), P3 Puerta Santa shown closed, caption says so (August Dominus, CC0), P5 editorial microphone line drawing labelled «no una fotografía», P7 medieval book of hours (dominio público), P8 swan pen (dominio público). P6 charts match their values (1.221→1.286; 1,50/2,95/3,99/28,67 €).

### Glosses, golden sentences, arithmetic, dates
- All 28 gloss headwords occur in the Spanish body (acreditar/cotizar as acredita/cotizados, lemma in gloss — same as core).
- 8 golden sentences each occur exactly twice in the exported text (whitespace-normalised count; body + P7), verbatim.
- Arithmetic re-checked: 1.286−1.221=65; 65/1.221=5,32 % → 5,3 %; 1.286×14=18.004; 1,29/0,045=28,67 €/kg (≈9,7× the 2,95 blanca, «unas diez veces»); 40.000+2.000=42.000.
- Dates/weekdays re-checked with `date -d` (Europe/Madrid): 2026-12-23 Wed, 12-28 Mon, 12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat, 01-03 Sun, 01-04 Mon, 01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu, 07-25 Sun — all as printed.

### Reader surface
- No internal semantics in the PDF text (no SOP/proofread/occlusion/index.json/W53/2026-w53/scratch; the only W53 string is the .text.md export heading, not printed). TO-FILL slots are the core's, as assigned.

## Verdict
FINAL — one full independent proofread round, zero findings. No git, no insert, no index.json change made.
