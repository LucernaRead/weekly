# Independent proofread round 1 — 2026-w52-ru-it

FINAL

Independent proofreader (fresh, sceptical). Edition: Russian core
frozen, Italian explanation layer, VOL.9, 21–27 December 2026.
Read in full: SOP.md, weekly-git AGENTS.md, W52 proofreader brief,
edition WEEKLY-KIT.md, builder self-check, SYNC-LOG.md. No edition
file modified; only this report written.

## Four SHA re-computed (match dispatch and KIT exactly)

- text `2026-w52-ru-it.text.md` 70,894 B
  `e4f3bb7430aa0db7f2ac9b56b2c5678fb7d1061ab817b73d2df4fef9e46182ad`
- print `Lucerna-VOL9-ru-it.pdf` 777,993 B, 8 pages
  `e5046b77b34548f998c17cf6f75bd9b02e6e2f9c4033e7a1eb4e9380f984c668`
- web q85 `Lucerna-VOL9-ru-it.web.pdf` 598,286 B, 8 pages
  `14e638fab8a6220fc901eb483dd71b5279f51e072946baf9f3ec8d2a5e3b0989`
- ABSTRACT.txt 629 B, one line, no ASCII double quotes
  `12436fb040aaa55553cea367e555ee142df04d0ebb3938f97041fc429a61a250`

## Full round

- All 8 rendered cards viewed page by page plus both PDFs: no
  overflow, overlap, clipped box title, footer collision, or box
  right edge touching the page edge. Box titles align with the core
  columns; bilingual band/box titles carry the U+3000 separator.
- Italian layer read sentence by sentence against the Russian
  semantics in the exported text (910 lines, all pages): glosses,
  bridges, bylines, captions, word lists, instructions, registry
  notes, P7 clinic/etymology/disclosure, golden-sentence glosses,
  E tu box, next-week preview, P8 furniture. Qualifiers all kept,
  including abbreviated notes (circa 1.300, più di 400 eventi, dalle
  9:00, fino al 10 gennaio, method labels on the P6 chart, 22 Dec
  main-tree / 25 Dec Kremlin children's tree / 28–30 Dec workdays,
  ABSTRACT 22 Dec qualifier). No qualifier dropped in shortened
  rewrites. Preposition + article/partitive forms correct
  throughout (delle pagine 1–2, dell'orologio, della torre, dei
  bambini in captions/notes, a pagina 8, con il salmone for
  красная рыба); no con dei-type error. Person consistent
  (pensiamo matches core «мы планируем»; confrontate/guardate match
  the Russian imperatives; instruction imperatives singular
  Completa/Collega/Leggi throughout).
- Cyrillic word spacing does not collapse on any card (serif Noto
  Serif metric parity holds visually); Cyrillic↔Latin direct
  junctions in SVG text nodes: 0. pdffonts (web): Newsreader /
  Noto Sans / Noto Serif / UnifrakturMaguntia subsets embedded,
  CJK SC only for U+3000 separators.
- TO-FILL: 19 markers, byte-verbatim vs core text (sorted set diff
  empty), none filled, none added.
- Exercises: 150 total, numbering 1–150 continuous; per page
  10/18/18/18/18/18/12/38; levels A2 41 / B1 84 / B2 25; types
  Completamento 54, Scelta multipla 55, Abbinamento 20, Costruzione
  12, Riscrittura 4, Parafrasi 4, Tema 1 — all as KIT claims
  (measured independently from the exported text). Model text 84
  words. All 150 answer notes checked against stems/articles;
  arithmetic re-verified (610−357=253; 11 holiday days 31 Dec–10
  Jan; 5 workdays + 2 free days in 21–27 Dec). Weekdays verified
  with `date -d` Europe/Moscow (21 Mon, 22 Tue, 25 Fri, 27 Sun,
  28 Mon, 30 Wed, 31 Thu; 7 Jan 2027 Thu, 10 Jan Sun).
- Badges on cards match registry levels; contents list (P1) and
  cross-references (pages 2/6/7/8, VOL.10 letters promise) correct.
- text.md first line complete: `# VOL.9 · Russian text · Italian
  explanations`.

## Mechanical gates re-run by proofreader

- occlusion_audit.py svg: selftest OK, **0 flags**.
- boxtitle_check.py: 80 titles, 805 body lines, 0 DEFECT / 0
  OBSERVE / 0 marginal.
- spill_sweep.py: 39 boxes, 174 candidates, **0 SPILL**.
- check_core.py: golden 8 (×2 each, 8th P7 only as core), BAD 0,
  gloss fails 0, orphan line-starts [], same-baseline collisions 0.
- p8.py extract: noted set 150 of 150; p8.py compare vs core:
  **CLEAN, missing=[] extra_count=0 uncertain=[] keydiff=[]**
  (P8 note-set and printed keys identical to core).
- freeze.py diff core-vs-edition: added CJK only U+3000 (51 chars);
  added Latin strings are the Italian explanation layer.
- pdftotext print = web byte-identical, 64,336 B each (text layer
  present in both).

## Verdict

FINAL — one complete independent round, zero findings.
