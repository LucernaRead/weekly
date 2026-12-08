# WEEKLY-KIT — 2026-w51-ru-it

Edition: Russian target × Italian reader, VOL.8, week 14–20 December
2026. Slug `2026-w51-ru-it`. No commit, no push (parent handles
insertion).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL). Core print PDF 17,000,656 B, sha256
  `3ef3447b5379cea97028ddfe198b5c5b70a9e4afd455f43abad437d32803891b`;
  core web PDF 2,454,802 B, sha256
  `b977da43c08aa451913af45ca410fa3764bb5e216f0aa6b618ca70a7d70f98b4`;
  core text 70,218 B, sha256
  `08dbef97501c39d05a6d8b14f840c55d897ec91e4cb5e7698b98ef04b9f54b25`.
  Lead: Russian Figure Skating Championships, Chelyabinsk 17–20 Dec.
- Reference: W50 ru-it KIT (`production/2026-w50/2026-w50-ru-it/`),
  W51 ru-es edition (complete, same week/core — the template for the
  build, gates and KIT shape), W50 Italian map
  (`hidden_files/w50/scratch-ru-it/tr_it.json`), ru-es scratch tooling
  (`hidden_files/w51/scratch-fanout-ru-es-dec07/`).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-ru-it-dec07/` (`tr_it_w51.json`,
  `gen_apply_it.py`, `apply_map_it.py`, `build/` [translated sources +
  svg/ + cards/ + PDFs], `run1.log`, `run2.log`, `checks2.log`,
  `gates1.log`, `gates2.log`, `freeze-baseline2.log`,
  `freeze-diff2.json`, `adjudicate_w51_it.py`, `adjudicate2.log`,
  `p8-extract2.json`, `p8-compare2.json`, `occlusion2.log`,
  `boxtitle2.log`, `spill2.log`, `cjk.log`, `measure_p8.py`,
  `measure_junctions.py`, `measure_junctions2.py`,
  `junction-crops/`, `render_driver.sh`, `render.log`,
  `textmd.log`, `qc-sheet-it.png`).

## Build

- Copied the FINAL ru core sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, ru_textmd.py, check_core.py,
  dump_cjk.py, assets/) unchanged, then applied the Italian
  explanation map with `apply_map_it.py` (AST span replacement for
  `.ex()` / `.match_set()` / `.gloss()` / `.bridge()` args — notes
  replaced ONLY in note position — + literal replacements with
  verified counts for furniture lines + УПРАЖНЕНИЯ two-line blocks;
  the generator `gen_apply_it.py` builds the applier from the ru-es
  applier and `tr_it_w51.json`, with spans applied end-of-file
  backwards): 391 AST replacements (68+93+101+48+81), all literals
  matched, no unmapped notes. Key sets verified identical to es
  (NOTES 116, GLOSSES 8, BRIDGES 17, QUOTES 8, CLINIC 4, TYPES 7,
  INSTRS 7, LITERALS 50).
  Changed lines vs core: content12 127 / content34 138 / content56 158
  / content7 88 / content8 102 / bslib4 13 / run.py 2 / render.py 4.
  (content56 is 158 vs es 156: the P2 word-card spill fix, see
  FIX-LOG.md.) TO-FILL occurrences identical per file (content12 2,
  content34 7, content56 1, content7 0, content8 0 — the es KIT prose
  says "6" for content34, but the actual occurrence count in the core,
  in ru-es and here is 7). Only the explanation layer changed
  (verified by freeze diff adjudication, see Gates).
- run.py (in scratch build copy — never in the edition dir): rc=0,
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150, model essay 86 words.
  By level A2 41 / B1 84 / B2 25 (matches core). By page
  10/18/18/18/18/18/12/38. By type: Completamento di frasi 54 /
  Scelta multipla 55 / Abbinamento di parole 20 / Costruzione di
  frasi 12 / Riscrittura 4 / Parafrasi 4 / Tema 1. Flow ends:
  P1-headline col 2/2 y=1539; P1-snow y=2161; P1-quiz y=2521;
  P2-feature y=615; P2-ex y=2290; P3-feature y=567; P3-ex y=1883;
  P4-main y=859; P4-ex y=1990; P5-feature col 1/2 y=1434; P5-ex col
  2/3 y=2594 (bottom 2580 — see note below); P6-main y=417; P6-ex
  y=2248; P7-a2 y=1157 / b1 y=1154 / b2 y=1154; P8-ex y=929;
  P8-keys col 3/3 y=2275.34; P8 Morozko SKIPPED (no room, same as
  core).
- Render (under the render lock, in the scratch build copy; lock
  waited on ru-ja (held from 18:29:15Z), acquired 18:32:45Z, print
  render rc=0 18:34:51Z, webpdf rc=0 18:36:14Z, both released cleanly;
  memory available 1641 MB ≥ 500 MB gate): 8 cards (1950×2700 PNG) +
  `Lucerna-VOL8-ru-it.pdf` (print) + `Lucerna-VOL8-ru-it-web.pdf`
  (via `tools/webpdf.py`, real text layer).
- Print PDF: `Lucerna-VOL8-ru-it.pdf` — 16,996,956 B, sha256
  `04c0414011f014e869d1ad4b0e1b06e0950dd1653766ff31461187ac661bd6a9`
  (cascade fix 2026-12-07; was 16,996,921 B /
  `120bb01b396c57a4406c4fd175e2f5b66994c4a71296a07a6199ba129c3972c8`).
- Web PDF: `Lucerna-VOL8-ru-it-web.pdf` — 2,465,528 B, sha256
  `3fab36f0fbdb1461c8e2bda09b3c5dd5a5afc35969d45056d821b4872c05e586`
  (59,175 text bytes; was 2,465,526 B /
  `b9bb8569639e50ac595eaaf1a468e2f2b207c9a1b94a3bf4f074df6577c10280`).
- Text export: `2026-w51-ru-it.text.md`, 66,144 B, sha256
  `d55c021735513f22d00056ceef4c7bbb25fc93de95e290ced2702909a8a06f68`
  (150 exercises, 288 blocks; exported from the build sources, not from
  the PDF; ex. 71 key `трилогия` unchanged; TO-FILL 10 occurrences).
- ABSTRACT.txt: Italian, one line, practice framing, no ASCII double
  quotes (398 B, sha256
  `9534649ccbe765fd4b831584ce69b7eb7fb70cbb6b53f89efdef3b36dec7625c`).

## Gates (final render, 2026-12-07)

- run.py: rc=0, TOTAL 150 (see Build).
- freeze.py baseline: 8/8 SVGs byte-identical (reproduction from the
  edition sources; also re-run from the edition dir after copying —
  `freeze-edition.log`, 8/8, and the 8 edition SVG hashes match the
  build hashes exactly).
- freeze.py diff core vs edition, adjudicated with
  `adjudicate_w51_it.py` (mechanical rules from the translation map):
  **PASS** — bad_removed=0, bad_added=0, a4_only=0. Added CJK only
  U+3000 (51, the bilingual-head separators). Added Latin strings 382,
  all Italian explanation layer or P8 key lines; removed strings all
  explanation-layer fragments (incl. the known wrap-split pattern:
  P8 key-line starts like `141. b — `).
- p8.py extract: 150/150 noted; compare vs core **CLEAN**,
  missing=[] extra_count=0 uncertain=[] keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK, all 6 classes fired on
  planted flags, clean controls silent).
- gates.py (edition checks, adapted from W50): 17/17 PASS, rc=0
  (footer VOL.8, letter, disclosure, headline 42 chars ≤56, P1 checks,
  residue incl. VOL.7, TO-FILL == 10, P6 chart labels 34/27/21/18%,
  gloss items 21, P7 quotes 8 all verified, readers-corner disclosure,
  page-frame crossings 0, same-baseline collisions 0; P1 top-strip gap
  148.6px ≥ 40). Re-run in the edition dir after copying: 17/17 PASS.
- checks.py (in the build copy, Italian-adapted): PASS — 8 golden
  phrases 2× each, topstrip 1, footer 8, TO-FILL 10, pagelines 1–8,
  no forbidden strings. Re-run in the edition dir: PASS.
- pdftotext print vs web: byte-identical (layout 113,387 B each;
  plain 59,175 B each; was 113,333 / 59,125 B before the cascade fix).
- P8 min font: 9.75pt (both PDFs, PyMuPDF spans; matches core).
- P8 keys LAST BASELINE y=2547.28 on the rendered P8 card
  (`119. A — 11 gennaio`, col 3) — NOT the flow cursor 2275.34;
  footer hline 2596, ~49px clear; inside the 2560 guide. Core last
  key baseline 2546.33 (same pattern). Pixel probe on the card:
  lowest dark-ink row in the keys area 2548.
- dump_cjk.py: only U+3000 separators (76 lines, no other CJK).
- boxtitle_check.py (supplementary, not a task gate): 2 flags, IDENTICAL
  in the core — P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px;
  inherited core geometry, observed not fixed (see Proofread record).
- spill_sweep.py: 0 SPILL, 203 OBSERVE after FIX1 (see FIX-LOG.md).
- Junction spacing (D2 watch): 353 spaced Cyrillic↔Latin junctions
  measured on the rendered cards, 0 real defects (see FIX-LOG.md).

## Translation decisions

Translated into Italian (W50 pair precedent): explanation layer only —
types (Дополните→Completamento di frasi, Выберите→Scelta multipla,
Сопоставьте→Abbinamento di parole, Составьте→Costruzione di frasi,
Перепишите→Riscrittura, Перефразируйте→Parafrasi, Сочинение→Tema),
instr values, gloss/bridge strings (headword kept Russian + Italian
gloss, `·` separated, no dash), ex notes (verb pairs `→`, word glosses
`=`, grammar notes translated, dates in Italian, proper names kept
Russian), match-set notes (label translated, dash dropped:
`«Serate» a`, `Kornev b`, `campionato b`), navigation heads (Italian
gloss appended after U+3000), furniture (footer
`Lucerna　SETTIMANALE RUSSO VOL.8　TESTI IN RUSSO　SPIEGAZIONI IN
ITALIANO`, page line `Pagina {n} di {total}`, gloss prefix `Nota — `,
top strip append, badge line at y=614), P7 clinic 3rd strings, quote
notes, word etymology, letters disclosure, P8 title B-style
(`ОТВЕТЫ — RISPOSTE — IN ORDINE DI PAGINA; CERCA IL NUMERO
DELL'ESERCIZIO`) + right note (`Ogni risposta con una breve nota in
italiano　✓ = tema`), essay bridge/note, P6 chart note (Russian
kept + Italian append). `render.py` print PDF renamed to
`Lucerna-VOL8-ru-it.pdf`.

Kept Russian (byte-identical to core): all article text, headlines,
captions + credits, box titles, P7 language-column paras, quote
strings, letters lt1/lt2, model essay, TO-FILL bodies, P8 keys
(Russian key parts), `Страница N` page tags in quotes (the
`ru_textmd.py` separator `— СТРАНИЦА 8 —` is the shared exporter
template, identical in ru-es).
`gates.py` / `checks.py` adapted for W51 (VOL.7→VOL.8, W51
letter/headline/dates, chart labels, Italian strings; images check
3/3 — W51 P4/P5/P6 have no photos).

## Notes (cursor vs ink — read before misreading the logs)

- P5-ex flow cursor y=2594 vs bottom 2580 looks over, but the last ink
  is at y≈2557 (ex. 82 body); pixel probe on the rendered card:
  lowest dark-ink row in the ex area 2561, footer hline 2596 —
  ~35px clear. The 2594 cursor is para-gap bookkeeping overshoot,
  not ink (same as es).
- P8-keys flow cursor 2275.34 is likewise NOT the last baseline; the
  real last key baseline is 2547.28 (see Gates).
- Min right margin 7.7px (gates check): worst element is the P5
  `КТО` run ending x=1902.3 — the inherited box-title overhang above;
  next is P1 `.` at 1891.8. Inside the page (edge 1950).
- Junction spacing: 353 spaced junctions, 0 real defects (see
  FIX-LOG.md).

## TO-FILL ×10 (carried over verbatim, none filled)

- Grand Prix Final results (P1 lead).
- First Channel Cup results/scores (P4 table ×3 + closing para).
- KHL derby «Динамо» — «Спартак» result (P4 closing para).
- «Ёлки 13» box office, first week (P5).
- Moscow weather 14–20 Dec (P1 weather box).
- «Щелкунчик» Navka show reviews/box office, first week (P3).

## Standing rules honoured

- F-MAIL: no real letters; the editor's examples + disclosure are
  printed, in Italian framing; no reader letter invented.
- P2 weather TO-FILL carried over verbatim, boxed, unfilled —
  never invent temperatures or results.
- Weekday/date pairings re-checked with `date -d` (Europe/Moscow):
  14 Dec Mon, 17 Dec Thu, 18 Dec Fri, 19 Dec Sat, 20 Dec Sun, 30 Dec
  Wed, 11 Jan 2027 Mon — all match the printed labels (incl.
  `lunedì 14 dicembre`, the P4 table Чт 10.12 / Пт 11.12 / Сб 12.12 /
  Вс 13.12 / Вт 15.12 / Ср 16.12 / Чт 17.12, and the Masha reading
  + model essay on P8).
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  Full read of the .text.md (880 lines) + visual check of all 8 cards.
  **Verdict: ZERO findings.** Observations (inherited core geometry,
  not defects): P5 `КТО` title +40.3px and P1 `2026 ` +16.7px
  (boxtitle_check, identical in core); P5-ex / P8-keys cursor-vs-ink
  notes above; junction-spacing 353/0.
- Fixes: 1, recorded in `FIX-LOG.md` (P2 word-card spill; D2 watch
  with no fix needed).
- Independent proofread round 1: proofread-round1-independent.md, 19:12:05Z, FINAL 0 issues (palladium known error excluded).
- Cascade FIX2 (palladium date) applied; independent proofread round 2: proofread-round2-independent.md, 20:00:06Z, FINAL 0 issues.
