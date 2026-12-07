# WEEKLY-KIT — 2026-w51-ru-nl

Edition: Russian target × Dutch reader, VOL.8, week 14–20 December
2026. Slug `2026-w51-ru-nl`. Second ru-family edition (ru-es builds in
parallel). No commit, no push (parent handles insertion).

## Source

- Core: `/home/hatch/workspace/weekly-git/production/2026-w51/core-ru/`
  (FINAL). Core print PDF 17,000,688 B, sha256
  `357c922b39951a4764acf2d756b82c8606f31021536616c9b2903e2b56af14f5`;
  core web PDF 2,454,831 B, sha256
  `832283a1ccbddcd9294d2677c3c3d9b801984ed42cb21b75d4523feb05a44eeb`;
  core text 70,266 B, sha256
  `9702c3d5ef2a2db21c512e2b000b29066c5b05687db90a77bef16f135df8d0be`.
  Lead: Russian Figure Skating Championships, Chelyabinsk 17–20 Dec.
  NOTE: the core in the working tree already contains the fixed
  palladium date (content56.py:130: "О работе сообщили 2 декабря: она
  вышла в журнале Nature Communications 11 сентября.") — the fix the
  task brief said was "in flight" had landed before the copy; see
  proofread-round1.md §6. The ru-es sibling still carries the old wrong
  text.
- Reference: W50 ru-nl fan-out (its KIT, gates.py) — the pair precedent
  for which strings are translated; W51 ru-es sibling (its KIT,
  proofread-round1.md, apply_map.py) — the week template the Dutch map
  was derived from (Spanish→Dutch value replacements).
- SOP: `hidden_files/w51/SOP-2026-w51.md`.
- Scratch (this build):
  `hidden_files/w51/scratch-fanout-ru-nl-dec07/` (apply_map.py,
  make_nl_map.py, inventory.py/.json, adjudicate_w51.py, render_lock.sh,
  build/ [translated sources + svg/ from run1], run1.log, gates1.log,
  freeze-baseline/diff logs, p8-extract/compare, occlusion.log,
  boxtitle.log, boxtitle-core.log, spill.log, textmd.log, cjk.log,
  check_core.log, junction.log, edition-svg.sha256, junction crops
  j1/j2, j-topstrip, j-p2band, j-p8badge*).

## Build

- Copied the FINAL ru core sources (content12/34/56/7/8.py, bslib4.py,
  svglib.py, run.py, render.py, ru_textmd.py, check_core.py,
  dump_cjk.py, assets/) unchanged, then applied the Dutch explanation
  map with `apply_map.py` (AST span replacement for `.ex()` /
  `.match_set()` / `.gloss()` / `.bridge()` args — notes replaced ONLY
  in note position — + literal replacements with verified counts for
  furniture lines + УПРАЖНЕНИЯ two-line blocks; built by transforming
  the ru-es `apply_map.py` via `make_nl_map.py`, count-checked):
  391 AST replacements (68+93+101+48+81) + 5 EXHEAD blocks, all literals
  matched, `apply_map.py --check` 0 UNMAPPED, 0 Spanish remnants.
  Changed lines vs core: content12 127 / content34 138 / content56 156 /
  content7 88 / content8 102 / bslib4 13 / run.py 2 / render.py 4
  (identical counts to ru-es — same AST spans replaced).
  TO-FILL counts identical per file (content12 2, content34 6,
  content56 1, content7 0, content8 0). Only the explanation layer
  changed (verified by freeze diff adjudication, see Gates).
- run.py (in scratch build copy — never in the edition dir): rc=0,
  0 FLOW OVERFLOW / 0 HEAD TOO WIDE, TOTAL 150, model essay 86 words.
  By level A2 41 / B1 84 / B2 25 (matches core). By page
  10/18/18/18/18/18/12/38. By type: Aanvullen 54 / Meerkeuze 55 /
  Koppelen 20 / Zinnen maken 12 / Herschrijven 4 / Anders zeggen 4 /
  Opstel 1. Flow ends: P1-headline col 2/2 y=1539; P1-snow y=2161;
  P1-quiz y=2521; P2-feature y=615; P2-ex y=2341; P3-feature y=538;
  P3-ex y=1883; P4-main y=889; P4-ex y=1990; P5-feature col 1/2 y=1464;
  P5-ex col 2/3 y=2594 (bottom 2580 — see note below); P6-main y=417;
  P6-ex y=2248; P7-a2 y=1157 / b1 y=1154 / b2 y=1154; P8-ex y=929;
  P8-keys col 3/3 y=2346; P8 Morozko SKIPPED (no room, same as core).
- Render (under the render lock, in the scratch build copy; lock
  acquired 19:03:15 UTC, DONE 19:06:27 UTC; memory available ≥500 MB
  gate): 8 cards (1950×2700 PNG) +
  `Lucerna-VOL8-ru-nl.pdf` (print) + `Lucerna-VOL8-ru-nl-web.pdf`
  (via `tools/webpdf.py`, real text layer).
- Print PDF: `Lucerna-VOL8-ru-nl.pdf` — 16,998,162 B, sha256
  `71787ac022926381f0242df6e43d8798a1afaf4addae55e8da64d1f76ae1bfc5`.
- Web PDF: `Lucerna-VOL8-ru-nl-web.pdf` — 2,466,740 B, sha256
  `0f125e27c6da0a835ac7b0fb9d0ccd696f72be453c5ec9042e64e910b93a276f`
  (59,245 text bytes).
- Text export: `2026-w51-ru-nl.text.md`, 65,050 B, sha256
  `a3d2d79ddafd6f8a6b34da5105b9754a29537c1e9539db994b6d14c8f2f36f20`
  (150 exercises, 288 blocks; exported from the build sources, not from
  the PDF; ex. 71 key `трилогия` unchanged; TO-FILL 10 occurrences).
- ABSTRACT.txt: Dutch, one line, practice framing, no ASCII double
  quotes (484 B, sha256
  `797fcc9f69f6f06ec7645db94d7078815429699d3c506ecb3aaee94285a5aa26`).

## Gates (final render, 2026-12-07)

- run.py: rc=0, TOTAL 150 (see Build).
- freeze.py baseline: 8/8 SVGs byte-identical (reproduction from the
  edition sources; core integrity re-verified).
- freeze.py diff core vs edition, adjudicated with
  `adjudicate_w51.py` (mechanical rules from the translation map):
  **PASS** — bad_removed=0, bad_added=0, a4_only=0. Added CJK only
  U+3000 (51, the bilingual-head separators). Added Latin strings 386,
  all Dutch explanation layer or P8 key lines; removed strings all
  explanation-layer fragments.
- p8.py extract: 150/150 noted; compare vs core **CLEAN** (with the
  required `--total 150` flag), missing=[] extra=[] keydiff=[].
- occlusion_audit.py: 0 flags (selftest OK).
- gates.py (edition checks, adapted from W50/ru-es): 17/17 PASS, rc=0
  (footer VOL.8, letter, disclosure, headline 42 chars ≤56, P1 checks,
  residue incl. VOL.7, TO-FILL == 10, P1 top-strip gap 74.0px ≥ 40,
  page-frame crossings 0, same-baseline collisions 0, P6 chart labels
  34/27/21/18% coverage 0.0, gloss items 21, P7 quotes 8 all verified,
  readers-corner disclosure, images+credits 3/3, P7 quotes clear of
  preview box 2372.67).
- `checks.py` in the task's gate list = this edition's `gates.py`
  (no separate checks.py exists in tools/ or the sibling editions).
- check_core.py: rc=0 — GOLDEN 8/8, gloss fails 0, orphan line-starts
  [], same-baseline collisions 0.
- pdftotext print vs web: byte-identical (111,494 B each).
- P8 min font: 9.75pt (both PDFs, PyMuPDF spans; matches core).
- P8 keys LAST BASELINE y=2546.33 on the rendered P8 card
  (`tijd`, col 3) — NOT the flow cursor 2346; footer hline 2596,
  49.67px clear; inside the 2560 guide. Core last key baseline
  2546.33 (same pattern).
- dump_cjk.py: only U+3000 separators (no other CJK).
- boxtitle_check.py (supplementary, not a task gate): 2 flags, IDENTICAL
  in the core — P1 `[BODY] 2026 ` +16.7px, P5 `[TITLE] КТО` +40.3px;
  inherited core geometry, observed not fixed (see Proofread record).
- spill_sweep.py: 0 SPILL, 203 OBSERVE (tool's known-noise class).

## Translation decisions

Translated into Dutch (W50 pair precedent): explanation layer only —
types (Aanvullen/Meerkeuze/Koppelen/Zinnen maken/Herschrijven/Anders
zeggen/Opstel), instr values, gloss/bridge strings (headword kept
Russian + Dutch gloss, `·` separated, no dash), ex notes (verb pairs
`→`, word glosses `=`, grammar notes translated, dates in Dutch,
proper names kept Russian), match-set notes (label translated, dash
dropped), navigation heads (Dutch gloss appended after U+3000),
furniture (footer
`Lucerna　RUSSISCH WEEKBLAD VOL.8　TEKSTEN IN HET RUSSISCH　UITLEG IN
HET NEDERLANDS`, page line `Pagina {n} van {total}`, gloss prefix
`Uitleg — `, top strip append, badge line at y=614), P7 clinic 3rd
strings, quote notes, word etymology, letters disclosure, P8 title
B-style (`ОТВЕТЫ — ANTWOORDEN — PER PAGINA; ZOEK HET OPGAVENUMMER`)
+ right note (`Bij elk antwoord een korte toelichting　✓ = opstel`),
essay bridge/note, P6 chart note (Russian kept + Dutch append).
Boxtitle shortenings applied during the build so Dutch appendages fit
their cream boxes (see FIX-LOG.md): P1 `HET WOORD VAN DE WEEK` →
`HET WOORD`; `DE WEEK IN CIJFERS` → `IN CIJFERS`; `IN DIT NUMMER` →
`INHOUD`; P6 `VOOR EN TEGEN` → `VOOR/TEGEN`; P7 `ZINNEN VAN DE WEEK
(...)` → `(letterlijk uit de artikelen van dit nummer)`.
`render.py` print PDF renamed to `Lucerna-VOL8-ru-nl.pdf`.

Kept Russian (byte-identical to core): all article text, headlines,
captions + credits, box titles, P7 language-column paras, quote
strings, letters lt1/lt2, model essay, TO-FILL bodies, P8 keys
(Russian key parts), `Страница N` page tags in quotes.
`gates.py` adapted for W51 (footer, page line, disclosure, bridge
prefix `Uitleg — ` per W50 precedent).

## Notes (cursor vs ink — read before misreading the logs)

- P5-ex flow cursor y=2594 vs bottom 2580 looks over, but the last ink
  baseline is y=2557.22 (ex. 82 body), lowest dark ink row 2561 in the
  ex column area, footer hline 2596 — ~33px clear. The 2594 cursor is
  para-gap bookkeeping overshoot, not ink (confirmed on the rendered
  card + pixel probe; identical pattern to ru-es).
- P8-keys flow cursor 2346 is likewise NOT the last baseline; the
  real last key baseline is 2546.33 (see Gates).
- Min right margin 7.7px (gates check): worst element is the P5
  `КТО` run ending x=1902.3 — the inherited box-title overhang above;
  next is P1 `.` at 1891.8. Inside the page (edge 1950).
- Junction spacing: 124 Cyrillic↔Latin junctions measured on the
  rendered cards (adjacent cross-script run pairs), 0 real defects
  (see proofread-round1.md §5). The ru-es 460 count used a different
  enumeration; 124 is the complete adjacent-pair set under this
  method.
- `scratch/edition-svg.sha256` was stale (written before the final
  boxtitle/spill re-run); it was recomputed from the current edition
  SVGs after the final render. Build-copy SVGs == edition SVGs 8/8.
- First render-driver launch (pid 29962) ran the unadapted ru-es
  `render_lock.sh` (adapt script's count assertion failed but the
  nohup line still executed); killed within ~2 min before acquiring
  the lock (ru-ja held it) — no harm, nothing rendered into the
  ru-es build. Relaunched correctly as pid 30303.

## §5 — Edition SVG hashes (final render)

```
123eb74378633afcd77baf6168ea8ba15253d8b4ee7467189a8914c5a0d6c36a  p1-pervaya.svg
dfbf07e4dd02bd262871fc66ca2d22b9ba0c860de02d3ba63494876c48201e1f  p2-zhizn.svg
09c18280f205ad583c699a099d4778b880fb9665c80ffaf290a8ebd55db6162f  p3-kultura.svg
9a167284bced61396403effac9c1f96d1a72ad9de6a5efe20294971d0ace5aca  p4-sport.svg
ce1a41d9f9ab51e5dc36b1348d87e1352fb1e39ba1e9c98c96c47ae82ad0c733  p5-molodezh.svg
f1a21905b80c09d90c91ae578602ba7cf4d8c446a4b14c5a3916590186bdb1fe  p6-razbor.svg
c2eb7fba0c05a2df327072866dd0ec30cd6918d9f4ab55aa9e59817ebeccc3d2  p7-yazyk.svg
ae3d5fe4b8aa8b5c2f9da8b20c71a14f00ba34482fab38d8c7c4bd8ae344e9d6  p8-test.svg
```

## TO-FILL ×10 (carried over verbatim, none filled)

- Grand Prix Final results (P1 lead).
- First Channel Cup results/scores (P4 table ×3 + closing para).
- KHL derby «Динамо» — «Спартак» result (P4 closing para).
- «Ёлки 13» box office, first week (P5).
- Moscow weather 14–20 Dec (P1 weather box).
- «Щелкунчик» Navka show reviews/box office, first week (P3).

## Standing rules honoured

- F-MAIL: no real letters; the editor's examples + disclosure are
  printed, in Dutch framing; no reader letter invented.
- P2 weather TO-FILL carried over verbatim, boxed, unfilled — never
  invent temperatures or results.
- No commit, no push (parent handles insertion).

## Proofread record

- Self-proofread round 1: `proofread-round1.md` in this directory.
  Full read of the .text.md (878 lines) + visual check of all 8 cards.
  **Verdict: FINAL — 0 issues.** Observations (inherited core geometry,
  not defects): P5 `КТО` title +40.3px and P1 `2026 ` +16.7px
  (boxtitle_check, identical in core); P5-ex / P8-keys cursor-vs-ink
  notes above; junction-spacing 124/0.
- FIX-LOG.md in this directory records the build fixes (see below).
- Independent proofread: pending (this edition is ready for it).
