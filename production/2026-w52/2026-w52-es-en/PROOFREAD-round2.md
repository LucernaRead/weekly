NOT FINAL — 2 issues (independent full proofread, round 2, es-en, VOL.9 / 2026-W52)

Read-only proofread. Only this report was written. SOP
(/home/hatch/workspace/weekly-direct/SOP.md) and the W52 proofreader
brief were read in full first; then P1–P8 line by line in the exported
text, all 8 rendered cards viewed, all 150 stems/keys/notes rechecked
against the articles and charts, and the English explanation layer
diffed string by string against the frozen Spanish core
(core-es, FINAL round 3) and its Chinese explanation layer.

## Issues

1. **P5 fact box + P8 answer notes 65, 79, 128 — modality mistranslation
   of the survey claim.**
   - Spanish (P5 article): "el 56 % de los encuestados **se plantea
     regalar** algo de segunda mano" = 56% are *considering* giving
     something second-hand (core gloss: 考虑送二手礼物).
   - Printed English: P5 box "(Milanuncios/Appinio; **would give
     second-hand**)" (text.md lines 983–985); P8 "65. B — 56%
     **would give second-hand** (Milanuncios/Appinio)" (line 1916);
     "79. Verdadero — 56% **would give second-hand**, up from 54% in
     2025" (line 1938); "128. A — 56% **would give second-hand**"
     (line 2001).
   - "Would give" states hypothetical willingness/intention and drops
     *se plantea* (is considering); it also lacks an object. The
     survey figure is thereby reported more strongly in English than
     in the Spanish text it explains, in the fact box and in three
     answer notes (the same-string mapping repeated).
   - Fix: "are considering giving second-hand presents" (box:
     "(Milanuncios/Appinio; considering second-hand presents)";
     notes 65/79/128 likewise). Rebuild and re-run boxtitle /
     occlusion / P8 flow after the longer wording.

2. **P3 gloss note — *el presentimiento* glossed with the wrong
   connotation.**
   - Printed (text.md lines 508–510): "Note — la corazonada, a hunch
     (corazón, heart, inside it) · **el presentimiento, a foreboding**
     · trasplantado, transplanted · la caseta, a stall · el musgo,
     moss."
   - In the article *presentimiento* is neutral-to-positive and is
     equated with *corazonada*: "Una corazonada es un presentimiento:
     eso que sientes sin saber por qué" — Edu's hunch leads him to
     buy and share the ticket. "A foreboding" in English is a feeling
     that something *bad* will happen, which contradicts the example
     being glossed (core gloss is neutral 预感).
   - Fix: "el presentimiento, a premonition (a feeling)".

No other findings. In particular the remaining English glosses, box
parentheticals, instructions, furniture and all 150 answer notes were
checked against the Spanish stems/articles/charts and the core
explanation layer (numbers, survey attributions, dates, tax/odds
arithmetic 400,000 − 40,000 = 360,000, 20% = 72,000, 328,000 in hand;
second prize 108,000; 176/350; 15,304 per series; 1 in 100,000) with
no further mistranslation, contradiction, or deadline/first-vs-order
error found. Translation items 137–140: prompts and keys agree
(137 "Sharing gives us life.", 138 "On Wednesday the new Cortes are
constituted.", 139/140 Spanish keys unchanged from the core).

## Mechanical gates (re-run independently)

- Four SHA-256, edition — all match the brief and KIT:
  text 4ac9bb224a3821f85bd538c6ee9ffd7081a12e41f42a33f801a9f46ab8b46f29
  (53,987 B); print
  c559e28315ba5f6a1d10d5c605cf4daefd0011f008bc85aca1f27ac66a5658bb
  (466,167 B); web
  ec05800cea22f4024d134576d1454cfaf7e071ad14d2baa50c9d294b42a7f477
  (283,006 B); ABSTRACT
  31198af336af790f87f4e4f818b2bc02514efd0b3fd7c229b737a23b6308b1c2
  (287 B).
- Four SHA-256, core — all match: text
  57d9c792bc17a8eaffed6ba498c9e71b91292115230386fb1b37d2d1b20ede5f
  (53,052 B); print
  b0b9ba23aa110bccb6ee51c4ec0d2f7c37c8cfc45970235587d2abbd894a9c57
  (2,429,198 B); web
  be76b5d67fc5e7172164686d1b8d77dd6e0e96989926e2cd90f0a84ef2927e86
  (711,879 B); ABSTRACT
  4d55d5eb1ba4064da3cf2415c33486a6e30af5c0bc7538f3248f7e995a1ae988
  (244 B).
- freeze.py diff core vs edition: 470 added Latin strings (English
  explanation layer + re-wrapped Spanish fragments); added CJK 9,
  all U+3000 furniture separators; 0 CJK ideographs in visible text.
  Source diff core vs edition confirms the Spanish layer is
  byte-identical except translation keys 137/138, reverse-translation
  stems 139/140, and the Q150 registry key.
- Registry rebuilt in a scratch copy (run.py never run in the edition
  directory): TOTAL 150, no FLOW OVERFLOW / HEAD TOO WIDE; by page
  10/18/18/18/18/18/12/38; by level A2 48 / B1 74 / B2 28; model text
  89 words; rebuilt 8 SVGs byte-identical to the edition SVGs.
  Registry vs core: level/page diffs none; key diffs only
  [137, 138, 150] (translation layer).
- p8.py compare: CLEAN, core 150 noted, edition 150 noted,
  missing=[], extra_count=0, keydiff=[137, 138] — P8 note set equal.
- occlusion_audit: selftest OK, 0 flags, NEW vs core 0.
- boxtitle_check: 47 titles, 331 body lines, 0 DEFECT, 0 OBSERVE,
  1 marginal (P5 title "Presents in figures", ink 0.7 px past the box
  edge, within the tool's 1.0 px tolerance; visually clean on the
  card). spill_sweep: 38 boxes, 0 SPILL. style_check rc=0 (8 pages,
  paper #fbfaf6, badges 138, 0 mismatches, CJK visible 0, P8 min font
  10.12 pt). pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR. checks.py PASS.
- Print and web PDFs: 8 pages each; pdftotext plain byte-identical
  (54,956 B each) and -layout byte-identical.
- TO-FILL: 10 spots, verbatim identical to the core (P1×1, P2×2,
  P3×1, P4×4, P6×2), compared as extracted bracket strings.
- 29-N wording verbatim: proclamation not complete at the 14 Dec
  close ("aún no estaba completada"), JEC rejection of the Vox CERA
  appeals and order to proclaim per the general count, investiture
  with no official date, and "no imprime escaños por partido como
  resultado oficial" — no party seats printed as official results
  anywhere (Vox appears only re the rejected appeals).
- Dates/weekdays re-verified with date -d (Europe/Madrid):
  19 Sat – 21 Mon, 22 Tue, 23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun,
  28 Mon, 31 Thu Dec 2026; 1 Fri, 2 Sat, 4 Mon, 5 Tue, 6 Wed Jan
  2027; claim deadline Mon 22 Mar 2027 — all as printed.
- P7 sentences of the week: each of the 8 quoted sentences occurs
  exactly twice in the exported text (body + P7), page references
  correct; English renderings faithful.
- ABSTRACT.txt: English, single line, no ASCII double quotes, names
  the issue's real topics, 150 exercises A2–B2.
- Cards P1–P8 viewed: no overflow, overlap, footer intrusion, or
  clipped English; masthead pairing badge and footers correct;
  images/captions match (1890 Teatro Real engraving, editorial
  illustrations labelled as such, medieval manuscript, swan quill).
  The tight P1 contents line "herramientasA2→B2" and the P3 matching
  line ending near the Q42 chip are identical to the core layout, with
  positive ink gap and 0 occlusion flags — not defects of this
  edition.

Verdict: NOT FINAL. Fix issues 1–2, rebuild, and re-proofread the
whole edition in a fresh full round before FINAL.
