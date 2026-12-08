# WEEKLY-KIT — 2026-w51-ru-es

Edition: Russian target × Spanish reader, VOL.8, week 14–20 December
2026. Slug `2026-w51-ru-es`. Second ru-family edition (ru-en builds in
parallel). No commit, no push (parent handles insertion).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL). Core print PDF 17,000,656 B, sha256
  `3ef3447b5379cea97028ddfe198b5c5b70a9e4afd455f43abad437d32803891b`;
  core web PDF 2,454,802 B, sha256
  `b977da43c08aa451913af45ca410fa3764bb5e216f0aa6b618ca70a7d70f98b4`;
  core text 70,218 B, sha256
  `08dbef97501c39d05a6d8b14f840c55d897ec91e4cb5e7698b98ef04b9f54b25`.
  Lead: Russian Figure Skating Championships, Chelyabinsk 17–20 Dec.
- Reference: W50 ru-es fan-out (its KIT, FIX1/FIX2-LOG.md, gates.py) —
  the pair precedent for which strings are translated; W50
  `seg_ru50.py` tables (TYPES/INSTRS/FURN/HEADS) reused as the map base.
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-ru-es-dec07/` (apply_map.py,
  inventory.py/.json, diff-w50-*.txt, build/ [translated sources + svg/
  from run1], run1.log, gates1/2.log, freeze-baseline/diff logs,
  p8-extract/compare, occlusion.log, render.log, adjudicate_w51.py,
  boxtitle.log, boxtitle-core.log, textmd.log, cjk.log).
- Sibling template: `2026-w51-en-zh-cn/WEEKLY-KIT.md` (file layout and
  gate commands).

## Build

- Copied the FINAL ru core sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, ru_textmd.py, check_core.py,
  dump_cjk.py, assets/) unchanged, then applied the Spanish explanation
  map with `apply_map.py` (AST span replacement for `.ex()` /
  `.match_set()` / `.gloss()` / `.bridge()` args — notes replaced ONLY
  in note position — + literal replacements with verified counts for
  furniture lines + УПРАЖНЕНИЯ two-line blocks; per-file occurrence
  grouping after an EXHEAD re-read bug was fixed): 391 AST replacements
  (68+93+101+48+81), all literals matched, no unmapped notes.
  Changed lines vs core: content12 127 / content34 138 / content56 156 /
  content7 88 / content8 102 / bslib4 13 / run.py 2 / render.py 4.
  TO-FILL counts identical per file (content12 2, content34 7,
  content56 1, content7 0, content8 0). Only the explanation layer
  changed (verified by freeze diff adjudication, see Gates).
- run.py (in scratch build copy — never in the edition dir): rc=0,
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150, model essay 86 words.
  By level A2 41 / B1 84 / B2 25 (matches core). By page
  10/18/18/18/18/18/12/38. By type: Completar 54 / Opción múltiple 55 /
  Emparejamiento 20 / Frases 12 / Transformación 4 / Parafrasear 4 /
  Redacción 1. Flow ends: P1-headline col 2/2 y=1539; P1-snow y=2161;
  P1-quiz y=2521; P2-feature y=615; P2-ex y=2341; P3-feature y=538;
  P3-ex y=1883; P4-main y=859; P4-ex y=1990; P5-feature col 1/2 y=1434;
  P5-ex col 2/3 y=2594 (bottom 2580 — see note below); P6-main y=417;
  P6-ex y=2248; P7-a2 y=1157 / b1 y=1154 / b2 y=1154; P8-ex y=929;
  P8-keys col 3/3 y=2275.34; P8 Morozko SKIPPED (no room, same as core).
- Render (under the render lock, in the scratch build copy; print render
  17:59:11–17:59Z, webpdf second claim, both released cleanly; memory
  available 1430 MB ≥ 500 MB gate): 8 cards (1950×2700 PNG) +
  `Lucerna-VOL8-ru-es.pdf` (print) + `Lucerna-VOL8-ru-es-web.pdf`
  (via `tools/webpdf.py`, real text layer). Cascade re-render
  2026-12-07 20:06–20:09Z in the edition dir (lock claimed 20:06:16Z
  after 5s tight polling; memory 969 MB); see FIX-LOG.md.
- Print PDF: `Lucerna-VOL8-ru-es.pdf` — 17,001,901 B, sha256
  `a4b5dab69df4453b0f5faee99f9d948d25bdce2785acb245467606410442f3b9`
  (cascade re-render 20:06–20:09Z, see FIX-LOG.md; was 17,001,866 B,
  `4e2d8c71…`).
- Web PDF: `Lucerna-VOL8-ru-es-web.pdf` — 2,470,499 B, sha256
  `1cc12bc05966361206ec3b27891161dcd2027635a8e8b3419d04f14d237f95b5`
  (59,546 text bytes; was 2,470,464 B, `a6316ef7…`).
- Text export: `2026-w51-ru-es.text.md`, 65,814 B, sha256
  `8bcc01be7566c8e77c3bc27119e888e6a3f18a34a4b8a3d736b255e207ddb03f`
  (150 exercises, 288 blocks; exported from the build sources, not from
  the PDF; ex. 71 key `трилогия` unchanged; TO-FILL 10 occurrences).
- ABSTRACT.txt: Spanish, one line, practice framing, no ASCII double
  quotes (426 B, sha256
  `c5f1b4b5852f08ec5c45f8b45836d2c6862968299cf6b8ea5040141ea9d5739b`).

## Gates (final render, 2026-12-07)

- run.py: rc=0, TOTAL 150 (see Build).
- freeze.py baseline: 8/8 SVGs byte-identical (reproduction from the
  edition sources; core integrity re-verified).
- freeze.py diff core vs edition, adjudicated with
  `adjudicate_w51.py` (mechanical rules from the translation map):
  **PASS** — bad_removed=0, bad_added=0, a4_only=0. Added CJK only
  U+3000 (51, the bilingual-head separators). Added Latin strings 386,
  all Spanish explanation layer or P8 key lines; removed strings all
  explanation-layer fragments (incl. the known wrap-split pattern:
  P8 key-line starts like `141. b — `).
- p8.py extract: 150/150 noted; compare vs core **CLEAN**,
  missing=[] extra=[] uncertain=[] keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK, all 6 classes fired on
  planted flags, clean controls silent).
- gates.py (edition checks, adapted from W50): 17/17 PASS, rc=0
  (footer VOL.8, letter, disclosure, headline 42 chars ≤56, P1 checks,
  residue incl. VOL.7, TO-FILL == 10, P6 chart labels 34/27/21/18%,
  gloss items 21, P7 quotes 8 all verified, readers-corner disclosure,
  page-frame crossings 0, same-baseline collisions 0; P1 top-strip gap
  126.6px ≥ 40).
- `checks.py` in the task's gate list = this edition's `gates.py`
  (no separate checks.py exists in tools/ or the sibling editions).
- pdftotext print vs web: byte-identical (59,546 B raw; 112,015 B
  with `-layout`).
- P8 min font: 9.75pt (both PDFs, PyMuPDF spans; matches core).
- Cascade fix 2026-12-07 (palladium date, P6): see FIX-LOG.md —
  print/web re-rendered 20:06–20:09Z, all gates re-run green.
- P8 keys LAST BASELINE y=2547.28 on the rendered P8 card
  (`119. A — 11 de enero`, col 3) — NOT the flow cursor 2275.34;
  footer hline 2596, ~45px clear; inside the 2560 guide. Core last
  key baseline 2546.33 (same pattern).
- dump_cjk.py: only U+3000 separators (no other CJK).
- boxtitle_check.py (supplementary, not a task gate): 2 flags, IDENTICAL
  in the core — P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px;
  inherited core geometry, observed not fixed (see Proofread record).

## Translation decisions

Translated into Spanish (W50 pair precedent): explanation layer only —
types (Дополните→Completar, Выберите→Opción múltiple,
Сопоставьте→Emparejamiento, Составьте→Frases, Перепишите→
Transformación, Перефразируйте→Parafrasear, Сочинение→Redacción),
instr values, gloss/bridge strings (headword kept Russian + Spanish
gloss, `·` separated, no dash), ex notes (verb pairs `→`, word glosses
`=`, grammar notes translated, dates in Spanish, proper names kept
Russian), match-set notes (label translated, dash dropped:
`«Veladas» a`, `Kornev b`, `campeonato b`), navigation heads (Spanish
gloss appended after U+3000), furniture (footer
`Lucerna　SEMANARIO RUSO VOL.8　TEXTO EN RUSO　EXPLICACIONES EN
ESPAÑOL`, page line `Página {n} de {total}`, gloss prefix `Nota — `,
top strip append, badge line at y=614), P7 clinic 3rd strings, quote
notes, word etymology, letters disclosure, P8 title B-style
(`ОТВЕТЫ — SOLUCIONES — ORDENADAS POR PÁGINA; BUSCA EL NÚMERO DE
EJERCICIO`) + right note (`Cada respuesta con una breve nota en
español　✓ = redacción`), essay bridge/note, P6 chart note (Russian
kept + Spanish append). `О ЧЁМ ПИШУТ` set to 24pt pre-emptively per
W50 fix2 (27pt overflowed its cream box). `render.py` print PDF renamed
to `Lucerna-VOL8-ru-es.pdf`.

Kept Russian (byte-identical to core): all article text, headlines,
captions + credits, box titles, P7 language-column paras, quote
strings, letters lt1/lt2, model essay, TO-FILL bodies, P8 keys
(Russian key parts), `Страница N` page tags in quotes.
`gates.py` adapted for W51 (16 exec-Python replacements: VOL.7→VOL.8,
W51 letter/headline/dates, chart labels, gloss-headword check made
hyphen-insensitive — `масс-спектрометрия` wraps as `масс /
спектрометрия` in the core too; images check reduced to 3/3 — W51
P4/P5/P6 have no photos).

## Notes (cursor vs ink — read before misreading the logs)

- P5-ex flow cursor y=2594 vs bottom 2580 looks over, but the last ink
  baseline is y=2557.22 (ex. 82 body), ink bottom ≈2563, footer hline
  2596 — ~33px clear. The 2594 cursor is para-gap bookkeeping overshoot,
  not ink (confirmed on the rendered card + pixel probe: lowest dark
  ink row 2559 in the ex column area).
- P8-keys flow cursor 2275.34 is likewise NOT the last baseline; the
  real last key baseline is 2547.28 (see Gates).
- Min right margin 7.7px (gates check): worst element is the P5
  `КТО` run ending x=1902.3 — the inherited box-title overhang above;
  next is P1 `.` at 1891.8. Inside the page (edge 1950).
- Junction spacing: 460 Cyrillic↔Latin junctions measured on the
  rendered cards, 0 real defects (see proofread-round1.md §5).

## TO-FILL ×10 (carried over verbatim, none filled)

- Grand Prix Final results (P1 lead).
- First Channel Cup results/scores (P4 table ×3 + closing para).
- KHL derby «Динамо» — «Спартак» result (P4 closing para).
- «Ёлки 13» box office, first week (P5).
- Moscow weather 14–20 Dec (P1 weather box).
- «Щелкунчик» Navka show reviews/box office, first week (P3).

## Standing rules honoured

- F-MAIL: no real letters; the editor's examples + disclosure are
  printed, in Spanish framing; no reader letter invented.
- P2 weather TO-FILL ×10 carried over verbatim, boxed, unfilled —
  never invent temperatures or results.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  Full read of the .text.md (878 lines) + visual check of all 8 cards.
  **Verdict: ZERO findings.** Observations (inherited core geometry,
  not defects): P5 `КТО` title +40.3px and P1 `2026 ` +16.7px
  (boxtitle_check, identical in core); P5-ex / P8-keys cursor-vs-ink
  notes above; junction-spacing 460/0.
- Cascade fix: `FIX-LOG.md` in this directory (palladium date,
  2026-12-07; source sentence was already new, render was stale;
  re-rendered, all gates green).
- Independent proofread: pending (this edition is ready for it).
