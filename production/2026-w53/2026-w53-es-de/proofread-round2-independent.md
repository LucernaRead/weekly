NOT FINAL

# Independent proofread round 2 — La Lucerna VOL.10, es-de (2026-W53)

Scope: SOP (weekly-direct/SOP.md) full text; W53 proofreader brief;
es-de WEEKLY-KIT.md + builder self-pass proofread-round1.md; core-es
WEEKLY-KIT.md (frozen baseline, core verdict FINAL round 6). All
visible text read page by page (2026-w53-es-de.text.md in full,
1,994 lines), 8 cards viewed full size, all 150 answers re-checked
against prompts/body/charts, dates re-verified with date -d
(Europe/Madrid), mechanical gates re-run by me (not builder's logs).
No source changed, no git, no publish.

## Finding (1)

1. P8 answer note 148 does not match the key/prompt.
   - Prompt (P8, G EN LA TIENDA): "— ¿Dónde está la ___ del Sol?
     (A. Puerta · B. Liga)"; key: A (Puerta).
   - Printed note: "148. A — ¿dónde está la plaza? Wo ist der Platz?"
   - The note explains a different noun (plaza) than the keyed
     answer (Puerta / Puerta del Sol); a reader checking the key
     gets no confirmation of "Puerta". The Spanish half is inherited
     verbatim from core-es (core text.md: "148. A — ¿dónde está la
     plaza?") and the German half translates it faithfully, but the
     answer note is explanation layer, so it is fixable in this
     edition without touching the frozen Spanish core, e.g.
     "148. A — ¿dónde está la Puerta del Sol? Wo ist die Puerta
     del Sol?" P8 note-set (by number) is unaffected.
   - Fix + re-render + full re-proofread required before FINAL.

## Four SHA-256 (recomputed, all match builder/KIT claims)

- text 2026-w53-es-de.text.md: 52,446 B,
  a124ba6dbc9778170b5a40d6c3adaa9d9a7366ab07f879d40db6047b6465d2e6 ✓
- print La-Lucerna-VOL10-es-de.pdf: 552,669 B,
  df897e8cdb121be82684ad72b87eced30b226c93bb6c85fddb5fd033da4fd197 ✓
- web La-Lucerna-VOL10-es-de-web.pdf: 304,961 B,
  2e60d76836b98e6defa8a5ff1a5f237e9612c19f07a7f186bfbd917ca1104f76 ✓
- ABSTRACT.txt: 400 B,
  b8b5a5b133161332819b8b666b5a830830eb27157ede7d2c228ccafcdd45e99a ✓

## Mechanical gates (re-run by me)

- freeze.py diff core-es vs es-de: added Latin strings 456 (German
  explanation layer + re-wrapped Spanish fragments); added CJK
  characters 13, all U+3000 (per page 1/2/2/2/2/2/1/1); rc=0.
- Source-level freeze (my AST literal check, all *.py): every
  non-CJK string literal of core-es is present in es-de with at
  least the same multiplicity; only differences are the two PDF
  filenames (La-Lucerna-VOL10{,-web}.pdf → -es-de variants).
  Spanish body/prompts/keys verbatim frozen; sole key exceptions
  are translation items 137/138 (German keys), as claimed.
- p8.py extract: noted set 150/150. p8.py compare vs core: CLEAN,
  missing=[], extra_count=0, uncertain=[], keydiff=[137, 138].
- occlusion_audit.py: selftest OK (6 planted classes), 0 flags,
  NEW vs core 0.
- boxtitle_check.py: 48 titles, 313 body lines, 0 DEFECT,
  0 OBSERVE, 1 marginal. spill_sweep.py: 38 boxes, 0 SPILL.
- style_check.py rc=0: 8 pages, paper #fbfaf6, badges 141
  (A2 40 / B1 76 / B2 25) mismatch 0, CJK visible 0; font minima
  P1/P3/P5/P7 11.62 pt, P2/P4/P6 12.75 pt, P8 10.12 pt
  (≥ SOP §1.1 floor 9.75 pt). pdf_edge_scan: 8 pages, 0 TOUCH,
  0 NEAR.
- pdftotext print vs web: 53,470 B each, byte-identical (cmp).
  Both PDFs 8 pages, 1462.5×2025 pt; web fonts are Lucerna*
  subsets with text layer.

## Content checks (all pass except finding 1)

- Explanation layer fully German: furniture, box subtitles,
  instructions (Ausfüllen/Umformen/Zuordnen/Übersetzen/Schreiben,
  Richtig oder falsch), HINWEIS glosses, ¿Y TÚ? German halves,
  PARA SEGUIR German lines, P7 grammar notes, sentences-of-the-week
  German glosses, reader-letter disclosure, all 150 answer notes.
  No Chinese explanation residue; no other-language explanation
  residue (Spanish retained only as core text, prompts, keys,
  quoted examples, and the Spanish halves of notes 43–46/133–140,
  which mirror the core's note format).
- Pairing badge visible on P1 masthead area: "SPANISCHER TEXT /
  DEUTSCHE ERKLÄRUNGEN — DIE AUSGABE FÜR DEUTSCHSPRACHIGE LESER";
  footer every page "TEXT AUF SPANISCH / ERKLÄRUNGEN AUF DEUTSCH /
  Seite N von 8"; masthead La Lucerna, SPANISCHE WOCHENZEITUNG
  VOL.10.
- ABSTRACT.txt: German, single line, no ASCII double quote; names
  La Lucerna / VOL.10 / 28. Dezember 2026 bis 3. Januar 2027 /
  twelve grapes, Heilige Pforte, San Silvestre Vallecana, Liga
  derbies, new 1-January figures / 150 exercises A2–B2 / German
  explanations. Facts match this issue only.
- 150 exercises: numbering 1–150 continuous in prompts and in the
  answer section (machine-checked); per-page counts and level
  badges agree with contents (Pág. 2–8, A2→B1, B1, B1, B2, A2→B2,
  todos); every key re-derived from prompt/body/chart — all
  correct, incl. 48 A 40.000 (popular cap), 49 C 19:55 (elite
  women; rest 19:56), 56 más famosa, 57 muchísimos, 58 peor,
  59 mejor, 60–64 pretérito perfecto forms, 75–78 gerunds
  (riendo), 79–82 Verdadero/Falso/Verdadero/Falso, 83–96 chart
  and IPC figures, 101–112 future/gustaría/brindamos/subjunctive,
  113–132, 133–136 sentence building, 137/138 German translation
  keys ("Eine Traube je Glockenschlag." / "Am Donnerstag öffnet
  sich die Heilige Pforte."), 139/140 German prompts with Spanish
  keys, 141–144 b/c/d/a, 145–149 A/A/A/A/A, 150 model text
  83 words (80–100 required, recounted).
- Calculations re-done: 1.286−1.221=65, 65/1.221=5,3 %,
  1.286×14=18.004, 1,29/0,045=28,67 €/kg. German notes use German
  decimal comma / thousands point consistently (1.286 Euro,
  5,3 %, 200.000 Euro, 30.12.).
- Dates/weekdays (date -d, Europe/Madrid): 2026-12-28 Mon,
  12-30 Wed, 12-31 Thu; 2027-01-01 Fri, 01-02 Sat, 01-03 Sun,
  01-05 Tue, 01-06 Wed, 01-07 Thu, 01-14 Thu, 2027-07-25 Sun —
  Spanish body and German notes agree throughout (incl. "25. Juli
  2027 ist Sonntag: Heiliges Jahr", note 30).
- Glosses: every HINWEIS gloss word occurs in the issue body
  (campanada/cuartos/preuvas/brindar; inocentada/monigote/uva/
  pepita/atasco; Año Santo/Puerta Santa/peregrino/credencial/
  sello; oleada/dorsal/derbi/jornada, acreditar as "acredita" in
  body; propósito/rebajas/cuesta de enero/tique; salario mínimo/
  pensión/jubilación, cotizar/convalidar via cotizados/
  convalidación in body). Spanish nouns carry their article
  (la/el/las); German equivalents correct.
- Sentences of the week (P7): 8/8 quoted verbatim from P1–P6
  (spot-verified by string count = 2, body + P7, for the six
  single-line quotes; the two wrapped quotes read identical),
  German gloss under each, page references correct.
- TO-FILL: exactly 11 spots in text and PDF (P1 audience; P3
  Puerta Santa ceremony + box office; P4 ×5 San Silvestre/LaLiga
  results incl. table + table note; P6 ×2 December IPC
  adelantado), same slots as core, no results pre-written.
- Reader surface: no internal semantics in the PDF (no SOP,
  proofread, core-es, es-de, W53 strings; TO-FILL slots are the
  core's printed placeholders, per instruction). Images and
  credits as core (P1 Paret 1773 PD, P3 August Dominus CC0,
  P5 editorial microphone labelled not a photograph, P7 book of
  hours PD, P8 swan pen PD); captions match images.
- 8 cards viewed full size: no overflow, overlap, footer
  intrusion, or clipped German; P8 answer block ends well above
  the footer rule; badge and German footers legible on all pages.

## Observations (not counted as findings)

- P7 reader letter: fullwidth parentheses "（ejemplo, escrito por
  la redacción）" are in the frozen Spanish core itself (core-es
  content7.py, identical line); style_check counts CJK visible 0
  (fullwidth punctuation, no ideographs). Not fixable in the
  fan-out without breaking the freeze; core-level item if the
  coordinator wants it changed everywhere.
- Answer-note terseness (e.g. 79 "nichts zu Gesundheit und Geld",
  96 "0,1 Punkte Unterschied sind normal", 100 "Bestätigung
  danach") matches the elliptical note style used throughout the
  150 notes; readable and unambiguous in context. Not flagged.
- P1/P2 HINWEIS German glosses omit the definite article
  (Scherz, Papierfigur, Traube …) where P3–P6 include it
  (der Pilger, die Rente …); both are standard dictionary forms,
  Spanish article is always given. Not flagged.

## Verdict

NOT FINAL — 1 finding (answer note 148). Everything else in this
round is clean: four SHA match, freeze/P8/occlusion and all other
gates pass as claimed, German layer complete, 150 keys correct.
After the note-148 fix and re-render, a fresh full independent
round is required (SOP §8).
