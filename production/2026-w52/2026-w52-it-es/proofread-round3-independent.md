FINAL — 2026-w52-it-es VOL.9 — independent proofread round 3 (fresh, full) — 2026-12-14 — 0 issues

Independent proofreader; SOP (`/home/hatch/workspace/weekly-direct/SOP.md`)
and brief-proofreader.md read in full; WEEKLY-KIT.md, FIX-LOG.md and
round-2 independent report read. No file modified except this report;
run.py not run in the edition dir; nothing inserted/committed/pushed.

## Round-2 findings — each fix re-verified in text export, source and print PDF

1. «entro il» deadline ×4 → «a más tardar el»: answers 89 and 125
   «La manovra debe aprobarse a más tardar el 31 de diciembre», 91
   «La comisión cierra a más tardar el 16 de diciembre», 100 (see 4).
   The two legitimate «antes de Navidad» (= prima di Natale) kept:
   P1 EN BREVE «La Cámara vota antes de Navidad» and answer 25
   «Vigilia = la noche antes de Navidad». Correct.
2. Answer 58: «La final es el partido más bonito de la semana»
   (mirrors core «la partita più bella», key «più bella»). Correct.
3. Answer 41: «svelare con avere: ha svelato i 23 Big» — Italian
   example intact, now byte-identical to the core note. Correct.
4. Answer 100: «Sin ley a más tardar el 31 de diciembre, entra en
   vigor el esercizio provvisorio» — complete native sentence for
   core «scatta l'esercizio provvisorio». Correct.
Old strings «antes del», «el mejor partido», «ha svelato a los»,
«entra el esercizio»: 0 hits in text export, content*.py source and
print-PDF pdftotext (checked by me).

## Four SHA-256 — recomputed by me, all match dispatch and KIT

Edition: text `d287a841ecafa8167a5453b2c3ab7b5bdc1c7b7fb2e8431bcb01e20778b0d655`
48,891 B; print `4acddaa76b5fe34e55a917b272a372953a237878c1133d45f470d4f800a215fa`
435,599 B; web `467fb8a30e608debf38a194ba958898a9d90af5d67933d4faba42a2be24eab49`
365,566 B; ABSTRACT `25bd5d089d1578df46db1d6b3ff713717d62404aae17eb6586ea7a422891084c`
282 B (single line, native Spanish, no ASCII double quote; names
La Lucerna, italiano, A2–B2, 150 ejercicios — SOP §9 satisfied).
Core-it four SHA also recomputed and match dispatch (text ea4a3694…
47,151 B; print 83c8c4ca… 428,296 B; web 59f8a14f… 358,207 B;
ABSTRACT 1e8f85c0… 263 B).

## Full-round checks (all clean)

- **Core frozen / explanation native**: full core↔edition text diff
  read line by line (329 removed / 379 added lines). Every removed
  string is an Italian explanation/furniture string; no article,
  headline, stem, key, caption/credit, table or TO-FILL string
  removed — Italian core layer byte-identical. Added layer is native
  Spanish throughout (bridges, IN BREVE, E TU? tails, instructions/
  type names, P7 error explanations and FRASI glosses, LETTERE
  disclosure, RISPOSTE headers, furniture/footer pairing
  «TEXTO EN ITALIANO / EXPLICACIONES EN ESPAÑOL» on all 8 pages);
  accents correct (¿Y TÚ?, eslálones, clasificación, prórroga,
  penaltis, belén). Italian kept only as target material plus 25
  unchanged answer notes, adjudicated one by one (16, 17, 40, 41,
  44–46, 63, 64, 76–79, 85, 86, 93–96, 101–103, 111, 134, 136):
  verb-form grammar notes, «Soggetto + verbo…» labels and 2
  arithmetic notes (85: 39−34=5; 86: 34+34=68) — forms are target
  material, W51 precedent; the other 125 notes are Spanish.
- **150 answers rechecked**: numbering 1–150 continuous; keys
  identical to core (scripted key comparison 149/149 + ex. 150
  «✓ Texto modelo en el recuadro H (95 palabras)»; p8 keydiff=[]);
  PÁGINA 1–8 separators correct; arithmetic/percentages (42,0 /
  38,8 / 181,60 / 46 %) match the articles; contents page numbers
  and A2/B1/B2 badges match on cards.
- **TO-FILL**: exactly 11 markers, verbatim identical to core
  (diff of TO-FILL lines empty), still boxed/unfilled.
- **Dates/weekdays** re-verified with `date -d` Europe/Rome:
  21 Mon – 27 Sun Dec 2026; 28 Mon, 31 Thu Dec; 1 Fri, 2 Sat,
  6 Wed, 7 Thu Jan 2027 — all as printed. Facts inherit core-it
  FINAL round 3; Spanish layer adds no new fact.
- **8 cards visually inspected one by one**: no overflow, overlap,
  footer invasion, clipped furniture or broken image; Spanish
  furniture fits its bands/boxes; P8 answers end above the footer
  rule with fixed notes 41/58/89/91/100/125 visible; images match
  captions/credits (San Siro postcard, panettone, Mina 1960,
  Stadio Olimpico, singer CC0, Manzoni/Hayez, Vermeer — PD/CC0 as
  credited).

## Mechanical gates — rerun by me

- freeze diff vs core-it: rc=0; added CJK 44 (all U+3000
  separators), added Latin 377 (Spanish layer); removed strings are
  Italian explanation/furniture only.
- p8 compare vs core: CLEAN — 150 noted both sides, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit: selftest OK (6 planted classes fired, clean
  controls silent), 0 flags.
- boxtitle_check: 24 titles, 201 body lines, 0 DEFECT / 0 OBSERVE /
  0 marginal. spill_sweep: 29 boxes, 77 candidates, 0 SPILL,
  77 OBSERVE.
- pdftotext print vs web: plain 50,032 B and layout 105,423 B,
  both byte-identical; both PDFs 8 pages, 1462.5×2025 pt; web
  fonts embedded/subset/unicode (Newsreader, UnifrakturMaguntia,
  Noto CJK SC for U+3000 only).

One full independent round, zero findings: FINAL (SOP §8.4).
