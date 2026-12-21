NOT FINAL

# Independent proofread round 2 — 2026-w53-en-es (VOL.10, target=en, reader=es)

Independent full-round proofread, 2026-12-21. One defect found (P1 rule
striking through text). Everything else checked clean as recorded below.
No source files changed; no git; no publish.

## Defect (must fix, then re-render and re-proofread the whole round)

1. **P1, THE WORD OF THE WEEK box, last line struck through by the
   horizontal rule.** The Spanish gloss wraps to three lines
   ("los últimos segundos antes de / medianoche. “Ten, nine, eight... the /
   countdown begins.”"), pushing the tagline "Todas cuentan atrás. La
   noche es la misma." down onto the section rule. In
   `svg/p1-front.svg` the tagline baseline is y=1860.3 and the rule is the
   line y1=y2=1862 spanning x=88–1862, so the rule crosses the text at
   baseline height; visible on `cards/p1-front.png` and confirmed on a 2x
   crop (scratch `qc/p1-wordweek.png`). The core is clean (gloss two
   lines, tagline clear above the rule; crop `qc/p1-wordweek-core.png`),
   so this is fan-out-introduced. The builder's round-1 fix shortened the
   tagline to one line (removing the earlier COVER flag) but did not clear
   the rule. Note `occlusion_audit.py` reports 0 flags — the rule is
   drawn before the text, so the later-drawn-element checks do not fire;
   the defect is visual only.
   **Fix:** shorten the Spanish gloss so it wraps to two lines (e.g. drop
   "antes de medianoche" wording or tighten the quote lead-in), or move
   the tagline/rule spacing in the P1 layout; then rebuild, re-render,
   and re-run all gates. Any wording change must keep tú/Spanish layer
   and re-check freeze diff / p8 compare / pdftotext identity.

## Ambiguity for coordinator adjudication (not counted as defect)

- P2 YOUR TURN box: "Luego escribe tres frases para VOL.11 (página 2,
  «And you?»)." The box it points to is headed "¿Y TÚ?" in this edition
  (and per W52 en-es precedent), so the English cross-reference name does
  not match the heading the Spanish reader sees. It mirrors the core text
  verbatim ("page 2, “And you?”"). Either rename the reference to
  «¿Y tú?» or keep as a frozen-core carry-over — coordinator to rule.

## Four SHA recomputed (all match dispatch/KIT exactly)

- text `2026-w53-en-es.text.md` 64,902 B
  sha256 6d1a6c2646e62e77eba64e41d3eb9eb91252b1dcee4ae0b8ffe96afa587e428d
- print `The-Lucerna-VOL10-en-es.pdf` 814,972 B
  sha256 fc6b5376749f0cb61a5d7de5c74f3200816f135aed2628e09bfd906930913260
- web `The-Lucerna-VOL10-en-es.web.pdf` 365,037 B
  sha256 cb0ae8f81be7f5b687f2e9f4623981cbbe681be291915d47aeac1d1df69f1bde
- `ABSTRACT.txt` 534 B
  sha256 36499f869f640a65cb5d40c6ba76a56ea6007c2427ffd2cf0159087592a7016b

## Mechanical gates re-run independently (scratch-proof-en-es-ind/)

- freeze.py diff core-en vs edition: added Latin strings 330 (all Spanish
  explanation layer, read in full from the diff JSON), removed strings
  all English originals of the same layer — no article text, stem,
  headline or key removed. Added CJK characters: 11, all U+3000.
- p8.py compare vs core: CLEAN, noted 73/150 = core 73, missing=[],
  extra_count=0, uncertain=[], keydiff=[].
- occlusion_audit.py: selftest OK (6 planted classes fired), 0 flags
  (but see defect 1 — rule drawn before text, not caught).
- boxtitle_check.py: 29 titles, 237 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- spill_sweep.py: 45 boxes, 203 candidates, 0 SPILL, 203 OBSERVE
  (all adjacent-column observations, none a spill).
- pdftotext print vs web: byte-identical, 51,625 B each,
  sha256 50c3a7bd34ea4ad5754f3732c45e2e86598bfd1caadf4f7759bfd7cce5e85eaa.
- pdfinfo: both 8 pages, 1462.5 x 2025 pts. pdffonts: all fonts
  embedded/subset/unicode in both PDFs (Newsreader,
  UnifrakturMaguntia, Noto Serif/Sans CJK SC subsets for U+3000;
  web = Lucerna* renamed subsets).

## Content checks (full round, no sampling)

- Full visible text P1–P8 read (text export 2,605 lines + all 8 cards
  viewed). English core layer frozen per freeze diff above.
- Spanish explanation layer read in full (furniture, badge, glosses,
  captions, instructions, type names, answer notes, Readers' Corner
  promise/disclosure, CHECK YOURSELF, abstract): native Spanish, no
  residual English explanation beyond the KIT-declared kept-English
  furniture/teaching material; accents correct (inglés, página, Opción,
  Diálogo, Paráfrasis, Sídney, Canadá, Edimburgo, Letonia, Chequia,
  Nochevieja, « … » quotes on P2/P4 render correctly).
- Address tú throughout: Lee/Completa/Reescribe/Escribe/Cuenta/Búscalas/
  Dila/dilo/envía/Úsala/apréndelas, abstract "para que aprendas",
  ¿Y TÚ? heading. Word-boundary grep for usted/ustedes/vosotros/
  vosotras: zero hits.
- All 150 answers checked one by one against stems, articles and chart:
  all correct. Numbering 1–150 continuous; by page 10/17/18/18/18/18/
  12/39; by level A2 60 / B1 68 / B2 22; by type Completar la frase 33,
  Opción múltiple 45 (key spread A12 B14 C10 D9), Relacionar 20,
  Reescribir 16, Completar la frase de oro 8, Texto con huecos 8,
  Lectura de gráfico 6, Diálogo 5, Corregir el error 4, Paráfrasis 4,
  Redacción 1. Clock arithmetic verified (Auckland midnight = 11 a.m.
  London; Sydney = 1 p.m.; Toronto = 5 a.m. Jan 1). P8 model text
  94 words.
- Golden sentences: all 8 occur exactly twice in the text export
  (article + P7), attributions match pages.
- Dates/weekdays verified with `date -d` (Europe/London): Dec 21 Mon,
  Dec 25 Fri, Dec 26 Sat, Dec 28 Mon, Dec 29 Tue, Dec 30 Wed, Dec 31
  Thu, Jan 1 Fri, Jan 2 Sat, Jan 3 Sun, Jan 4 Mon, Jan 5 Tue — all match
  print, including Spanish answer notes (jue. 31 de dic., vie. 1 de ene.,
  dom. 3 de ene.).
- TO-FILL: 8 boxes printed as in core (T1/T2 P1, T7 P1, T2 P3, T1 P4,
  T6/T7 P4, T3/T4 P4, T5 P5, T8 P6), none pre-filled; no answer depends
  on a TO-FILL result; press-time line (Monday, December 21, 2026) kept
  on P6; Readers' Corner editor's-example disclosure in Spanish, no
  name/city, promise rolled to VOL.11.
- No internal semantics in the printed PDFs (no SOP/proofread/occlusion/
  week-code/edition-slug strings in pdftotext output; TO-FILL markers
  are the intended boxes). Adjacent duplicate words in pdftotext are
  all column-order artifacts, verified in context.
- Abstract: Spanish, single line, no ASCII double quotes, tú form,
  names VOL.10, dates, topics, 150 exercises, A2–B2, page 8 answers.
- Cards p2–p8 viewed: no overflow, overlap or footer intrusion; images
  match Spanish captions (English Bay postcard, Edinburgh Castle,
  Alexandra Palace, Sydney summer sky with bridge at edge, Samuel
  Johnson); P1 top strip "La vida real, en inglés" clear of the week
  line; masthead pairing badge visible; P8 answers end above the footer
  rule. P1 defect is item 1 above.

## Verdict

NOT FINAL — 1 defect (P1 rule through tagline) + 1 ambiguity
(«And you?» cross-reference) for the coordinator.
