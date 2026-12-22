# WEEKLY KIT — 2026-w53-pt-es (fan-out from core-pt, VOL.10), issue week 2026-12-28 – 2027-01-03

**Status:** built, rendered, all gates green; builder self-proofread round 1
done (see `proofread-round1.md`); independent round 2 NOT FINAL (1 problem:
P1 masthead top-line text–text overlap) fixed 2026-12-22 (see `FIX-LOG.md`);
**not final** — a further independent proofreading round follows. No insert, no commit, no push, no index.json
(per brief; parent handles those).

Fan-out of core-pt (round-6 independent FINAL, zero findings, 2026-12-21).
Only the explanation layer was translated to Spanish, written natively;
all Portuguese target content (articles, headlines, stems, options, keys,
facts, model text, TO-FILL placeholders) is unchanged — every string
position the pt-en edition kept identical to core is byte-identical here
(positional AST check, 0 frozen positions changed), p8 keydiff = [].
Reference editions: 2026-w53-pt-en (same core, translation scope and
old-string inventory) and 2026-w52-pt-es (Spanish furniture/type names).

Publish handoff (for the publisher, not done here): excerpt copied
verbatim from the donor 2026-w53-pt-en frontmatter —
"Na quinta, 31, o Brasil vira o ano de branco, na areia. Em Copacabana,
no Rio, são 13 palcos e mais de 70 shows gratuitos pela cidade." —
exercises = 150.

## Core reference (recomputed read-only at start, matches core KIT)

- text `2026-w53-pt-pt.text.md` 52,161 B · sha256 `2a171e7997822e59ec742ca0adf1e23e86430944f2145cd4ff1094a517ddaa91`
- print `A-Lucerna-VOL10.pdf` 880,475 B · sha256 `e76e468194caca20554f454a088aa3859e19c84e320eac86629447c1166b5780`
- web `2026-w53-pt-pt.web.pdf` 382,043 B · sha256 `008da2f65459a74bfb7a369ba1682163b584de6a8f222e0573d8e7c93b9dbf4e`
- ABSTRACT `ABSTRACT.txt` 448 B · sha256 `244e9be1cb7442987d0c938e9ffae1dac9b8f21c18a2cbd97a76548c47eb3c40`

## Spec

- Format per SOP §1.1: 1950×2700, newsprint `#fbfaf6`, book-green
  `#37402f`, olive `#46581f`, goose-yellow `#f6e08e`; Newsreader (Latin)
  + Noto Sans/Serif CJK SC embedded (no visible CJK beyond the U+3000
  furniture spaces); UnifrakturMaguntia masthead.
- Masthead: `A Lucerna` (Portuguese feminine article, SOP §1). Head
  lines: `VOL. 10　DÉCIMA EDICIÓN` / `CADA SEMANA EN PORTUGUÉS` (redundant
  pairing segment dropped from the top line in the round-2 fix — it collided
  with the date string; the badge line below carries the full pairing) /
  `28 DE DICIEMBRE DE 2026 AL 3
  DE ENERO DE 2027`; `SEMANARIO PORTUGUÉS　VOL.10　EL RÉVEILLON　LA
  MEGA　LA COPINHA`; badge (tables.json, verbatim) `TEXTOS EN
  PORTUGUÉS　EXPLICACIONES EN ESPAÑOL — LA EDICIÓN PARA LOS LECTORES
  HISPANOHABLANTES`. Footer (tables.json, verbatim): `A Lucerna
  SEMANARIO PORTUGUÉS VOL.10　TEXTO EN PORTUGUÉS　EXPLICACIONES EN
  ESPAÑOL`; page line `Página {n} de 8` (spelling identical in Spanish,
  kept deliberately; gloss prefix `Nota — ` likewise).
- 8-page ladder (§4) and contents identical to core-pt (see core KIT):
  P1 capa A2 ex.1–10 · P2 vida A2 11–28 · P3 cultura A2→B1 29–46 ·
  P4 esporte B1 47–64 · P5 jovens B1 65–82 · P6 aprofundamento B2
  83–100 · P7 língua A2/B1/B2 101–112 · P8 avaliação e respostas
  113–150.
- 150 exercises, continuous numbering, P8 answers generated from the
  registry; Q150 prints `150. ✓ Texto modelo arriba (90 palabras)`.
- Images: same PD/CC0 files as core (licences in core KIT); captions in
  Spanish, credit lines unchanged.
- Print PDF: CairoSVG full render + `flate_to_jpeg.py --quality 80`.
  Web PDF: `tools/webpdf.py` + same q80 pass; text layer present and
  byte-identical to print.

## Translation scope (what is Spanish, what stays Portuguese)

- Spanish: masthead furniture, footer/page line, all gloss definitions
  (25 items, P2–P6) plus the P1 vocabulary bridge, exercise instruction
  bridges and labels (Completa / Construye / Reescribe / Escribe /
  Responde / Relaciona cada palabra), type names (Completar la frase /
  Opción múltiple / Relacionar las palabras / Construir la frase /
  Verdadero o falso / Reescribe / Redacción), the three P7 teaching
  bridges, word-of-the-week definitions (P1+P7), `¿Y tú?` prompt bodies
  (P2–P5), photo captions (P1/P2/P3/P5/P7/P8), reader-letter label +
  editor's disclosure (P7), P8 answers head + open-question bridge, all
  150 answer notes, ABSTRACT.txt. Portuguese examples inside Spanish
  notes are shown in original form (e.g. `cair en presente (ele): cai`,
  `«em» con la fecha: em 31 de dezembro`); PT `bilhão` rendered
  `1000 millones`, never `billón`.
- Qualifiers kept in Spanish: Copacabana caption `se esperan unos 2,5
  millones de personas` (expected, approximate); Mega note/abstract
  `premio estimado de más de 1000 millones de reales` (estimated, over);
  `busca — la búsqueda en internet, todavía sin reserva` (search, not a
  booking). Spanish number format: `R$ 1743` (no thousands separator;
  the frozen Portuguese body keeps its own `R$ 1.743`), `1 entre
  50 063 860`, decimal commas kept (`R$ 6,00`, `51,79 %`).
- Portuguese (unchanged): articles, headlines, section/box heads, band
  subtitles, bylines, stems and options, matching definitions (rights),
  keys (150/150, keydiff = []), facts and fact boxes, error clinic,
  example letter, quotes + their glosses, next-week preview, model
  text, all 14 TO-FILL placeholders verbatim.
- Map: 195 entries, 421 replacements (`scratch-fanout-pt-es/map.json`,
  generated by `gen_map.py` from `es_translations.py`, applied by
  two-phase `apply_map.py` which verifies every count on in-memory
  copies before writing; replacement is by token position aligned
  core↔pt-en, so same-string collisions — type name vs label for
  Complete/Construa/Reescreva/Escreva, and note strings identical to
  body sentences — cannot touch the frozen Portuguese). Three further
  answer notes (Q109–Q111) had the grammar name put in Spanish
  (`futuro del subjuntivo`) after the map pass.

## Build / repro commands

Work dir: `/home/hatch/workspace/weekly-git/production/2026-w53/2026-w53-pt-es`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-pt-es`
Python: `/home/hatch/workspace/weekly-git/tools/venv/bin/python`

```
# sources copied from core-pt (assets/svg/cards + *.py), then:
python <scratch>/gen_map.py        # writes map.json (195 entries, counts)
python <scratch>/apply_map.py      # two-phase verify-then-write
python run.py                      # TOTAL 150, zero warnings
python dump_reg.py
python <scratch>/export_text.py    # -> 2026-w53-pt-es.text.md
# render (shared lock tools/render.lock.d, atomic mkdir + owner.txt
# verified own before rendering and before releasing, releases only
# its own lock, memory gate >=500MB; <scratch>/render_driver.sh)
sh <scratch>/render_driver.sh      # render.py + webpdf.py + flate_to_jpeg q80 x2
# gates (from weekly-git/tools/)
python freeze.py baseline --build <edition> --core-svg <edition>/svg --out <scratch>/freeze-baseline2
python freeze.py diff --core-svg <core-pt>/svg --edition-svg <edition>/svg --json <scratch>/freeze-diff.json
python p8.py extract --p8 <edition>/svg/p8-avaliacao.svg --total 150
python p8.py compare --core-p8 <core-pt>/svg/p8-avaliacao.svg --edition-p8 <edition>/svg/p8-avaliacao.svg --total 150
python occlusion_audit.py <edition>/svg --core <core-pt>/svg
python boxtitle_check.py <edition>
python spill_sweep.py <edition>
python <scratch>/three_way_check.py
```

Build fixes (in-map, before render): build 1 `FLOW OVERFLOW [P4-main]`
and P8-keys y=2564 > bottom 2560 — 15 Spanish strings shortened
(P4 gloss/prompt, P1 gloss, several answer notes); final P4-main ends
y=1069/1105, P8-keys y=2548/2560, zero warnings.
Render 2026-12-22 (round-2 fix re-render): lock claimed at attempt 1645
after a shared queue (owner.txt verified own, 1,142 MB available),
released by owner; print raw 4,927,985 B → 881,772 B after q80; web raw
1,322,559 B (53,344 text bytes) → 383,349 B after q80.

## Measurements

- Print PDF: `A-Lucerna-VOL10.pdf` · **881,772 B** (<1 MB) · 8 pp ·
  1462.5×2025 pt · sha256 `5d42db8f30dbccd84fc6c43f37acdc5385933c84551c387adfb636c53dfe50ca`
- Web PDF: `2026-w53-pt-es.web.pdf` · **383,349 B** (<7 MB) · 8 pp ·
  **53,344 text bytes** · sha256 `b151411fedd920a4b6fc331390a9a6f2aa78a7382df72dbf6f0ddf511a37a7a2`
- Text layer: print vs web `pdftotext` 53,344 B each, byte-identical
  (plain and `-layout`, 111,009 B each).
- text.md: `2026-w53-pt-es.text.md` · **52,301 B** · 1,095 lines ·
  sha256 `2a600f75e11c545cc7bbdeab7675b1da3f82b486f2933a975145320bd24deab1`
- ABSTRACT.txt: **532 B**, Spanish, single line, no ASCII double
  quotes · sha256 `035cb91c82a2fa34cb1e0e59eea7dd2089d51576eb9341f0842ba52fc2cee853`
- Registry: TOTAL 150; A2 47 / B1 72 / B2 31; by page
  10/18/18/18/18/18/12/38; by type Completar la frase 74, Opción
  múltiple 49, Relacionar las palabras 12, Construir la frase 7,
  Verdadero o falso 3, Reescribe 4, Redacción 1; model words 90
  (80–100 asked).
- P8 answer min font **10.125 pt** (PyMuPDF on print PDF; floor
  9.75 pt, = core). P8 last answers baseline **1905.7 pt** (span
  `36. silenciosos — fogos silenciosos = fuegos de luz, sin ruido`),
  ink to 1908.3 pt, footer baseline 1968 pt. P8 keys flow ended
  y=2548 (bottom 2560).
- SVG sha256: p1 `ae6c97bdd061c26dc843ec98ef0fff937d3f8170b5f352d1568a981e47650d18` ·
  p2 `2e3d5ca34df013efddafb38bddb30977a7d4035d6df6f401e1c4163568f3cc37` ·
  p3 `aae3f1bcfa527bca866b46e4b9035cee277489b29bc651df2afcaf25c18cf9d8` ·
  p4 `772965b57a540e4295bd40e09f5b1a84c21fc0d893e381ada40c21dc61286e80` ·
  p5 `b82760879db4343cb31ff3d4d90b3972507bfb571c61248a9c8f0f3221e81d6b` ·
  p6 `b8f55fac12cf2601e56415e2cf7a4301edbbf21228df4a6f8248ff1b5dda3f0a` ·
  p7 `ec0b9040b4986904d36d3e2c8c1ce30f6f0fb182f8a24b9589114a1292c7c28b` ·
  p8 `526abeabb5bb9c5fb5a6e54ac0bf10957f3748e86a5e26540750d3b5efe19226`.

## Gate results (final build)

- `run.py`: rc 0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE /
  BOX TITLE TOO WIDE.
- `freeze.py baseline`: **8/8 SVGs byte-identical**.
- `freeze.py diff` (core vs edition): p1 +27/−25, p2 +30/−31,
  p3 +35/−35, p4 +27/−28, p5 +33/−34, p6 +24/−24, p7 +38/−39,
  p8 +180/−174; added CJK = 1 × U+3000 only (P1 masthead furniture,
  same benign artifact as pt-en). Positional AST check: 0 frozen
  (core = pt-en) string positions changed; 421 explanation positions
  translated (+3 grammar-name notes).
- `p8.py extract`: noted set **150/150**. `compare`: **CLEAN**
  (missing=[], extra=0, uncertain=[], keydiff=[]) — note-set equality.
- `occlusion_audit.py`: **0 flags** (selftest OK, 6 classes fired;
  core 0, NEW vs core 0).
- `boxtitle_check.py`: 20 titles, 224 body lines, **0 DEFECT /
  0 OBSERVE / 0 marginal**.
- `spill_sweep.py`: 31 boxes, **0 SPILL**, 61 OBSERVE.
- Three-way check: TO-FILL in SVG = 14 = core (also 14 in text.md);
  internal-semantics grep on text.md = 0 (standalone serif/sans,
  colour values, font names, build-log fragments); TOC page numbers
  Pág. 2–8 present; golden quotes carry source page; pairing badge
  ×1 (P1 badge line; top-line segment dropped in round-2 fix), footer
  pairing ×8; Portuguese explanation
  residue strings = 0 (matching-definition rights stay Portuguese by
  design).
- `pdftotext` print vs web byte-identical (plain + layout);
  `pdffonts` both PDFs: Newsreader + UnifrakturMaguntia + Noto
  Sans/Serif CJK SC embedded (emb/sub/uni = yes).
- Dates/weekdays verified with `date -d` (America/Sao_Paulo):
  28/12 Mon, 29 Tue, 31 Thu, 1/1 Fri, 2 Sat, 3 Sun, 4 Mon, 5 Tue,
  11 Mon, 18 Mon — matches the Spanish notes.
- Visual: all 8 cards viewed (contact sheet in scratch-fix qc/) plus P1
  top-strip enlarged crop; no overflow, overlap (P1 top line now ends
  well before the date string), footer intrusion or clipped caption.
- `gates_core.py` is the core's Portuguese checker (footer/gloss
  strings hard-coded); not applicable to this edition, left as
  inherited.

## TO-FILL (carried from core, verbatim, 14 markers / 13 items)

1. P1: Mega da Virada drawn numbers and winners (1 Jan).
2. P2: federal ponto facultativo start time, 31 Dec.
3. P3: substitute act for Jorge & Mateus in Salvador.
4. P3: Lisbon metro minimum services / transport plan, 31 Dec.
5. P4: São Silvestre champions and times, 31 Dec.
6. P4: Copinha scores, 2 and 3 Jan.
7. P4: Benfica × Sporting derby result, 29 Dec.
8. P4: VOL.9 leftovers — Intercontinental Cup final result (16 Dec)
   and Liga Portugal results (21, 22, 27 Dec) [two markers].
9. P5: exact Brazilian release date of «Angry Birds 3» (31 Dec or
   1 Jan).
10. P6: minimum-wage decree in the Diário Oficial.
11. P6: STF judgment on the 42-hour week.
12. P6: official time/programme of the 5 Jan inauguration ceremony.
13. P4 note: summary of the 29/31 Dec and 2/3 Jan results (items 5–7).
No exercise depends on any of these results; nothing pre-written.

## Files

- `2026-w53-pt-es.text.md` (52,301 B) · `A-Lucerna-VOL10.pdf` (print) ·
  `2026-w53-pt-es.web.pdf` (web, text layer) · `ABSTRACT.txt` (532 B)
- `WEEKLY-KIT.md` (this file) · `SYNC-LOG.md` · `proofread-round1.md`
  (builder self-check, NOT FINAL)
- `svg/` (8), `cards/` (8 PNG), `assets/` (same as core), `content*.py`,
  `bslib4.py`, `svglib.py`, `run.py`, `render.py`, `dump_reg.py`,
  `gates_core.py` (inherited core checker)
- Scratch (not in edition): map.json (195 entries), es_translations.py,
  gen/apply scripts, export_text.py, render_driver.sh,
  three_way_check.py, run/gate/render logs, freeze diff JSON,
  pdftotext outputs, qc/contact-sheet.png.
