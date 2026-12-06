# BUILD-LOG — 2026-w50-ru-zh-tw (fan-out-B, new build)

Build date: 2026-12-05. Builder: fan-out-B subagent. Method source:
`hidden_files/w50/scratch-ru-fanout-a/WORK-LOG.md` (fanout-A build) and
`scratch-ru-fanout-a-fix1/WORK-LOG.md` (fix1 + gate scripts), structural
method fanout-A, translation tables from
`scratch-ru-fanout-C/tables_zh_tw.py` + `furniture.py` (Traditional Chinese
independent table, never converted from Simplified). Build script:
`scratch-ru-fanout-b/apply_fanout_ru_B.py`.

## Build steps

1. Source build (2026-12-05 ~19:0x UTC): `apply_fanout_ru_B.py zh-tw`
   wrote content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
   ru_textmd.py, check_core.py, dump_cjk.py, assets/, ABSTRACT.txt into
   `production/2026-w50/2026-w50-ru-zh-tw/`. Verify: untranslated-at-expl-
   position=0, residual-CJK-literals=0, TO-FILL=8, special surgeries OK.
2. `gates.py` generated (`make_gates_ru_B.py`, B-group template + C furniture
   params) with the PAGEFMT fix already in (bslib4 page-line template
   `第{n}版／共{total}版`; the C furniture `page_fmt` `{i}` template raised
   KeyError on the zh-cn first render — fixed before this edition's render).
3. Render (2026-12-05 20:24–20:58 UTC): lock acquired attempt 385 (~32 min
   wait, memory 2389MB), `run.py` → `gates.py` → `render.py` → `webpdf.py`,
   all RC=0, first try. Log:
   `scratch-ru-fanout-b/render-2026-w50-ru-zh-tw.log`.
4. Gates + checks: `check_edition_ru_B.sh 2026-w50-ru-zh-tw zh-tw
   "Traditional Chinese"` — 0 FAIL lines, first run (the zh adjudicator's
   MISC-keys fix was already in from the zh-cn round). Log:
   `scratch-ru-fanout-b/check-2026-w50-ru-zh-tw.log`.
   Spill sweep: 0 SPILL / 197 OBSERVE.
   8-card visual check: P1–P8 viewed, clean.
5. KIT + this log written. No commit, no push, no `lint --write`.

## Products (measured on disk)

- Print PDF `Lucerna-VOL7-ru-zh-tw.pdf`: 22,135,331 B, sha256
  `97d64c8262c58dd0c9c7d3e93f6b0cad819cc586a944a08a3fa7109a35725064`
- Web PDF `Lucerna-VOL7-ru-zh-tw-web.pdf`: 3,158,865 B, sha256
  `fc013060eded82a67e129c717cc4f3ec664cf37c50eb40a953e2960d6980e34f`
- Text `2026-w50-ru-zh-tw.text.md`: 64,070 B, 284 blocks, sha256
  `59844eadcb85947e578e43a919ca9d1b4a4256fce59b9088aea9a20b32b30639`
- Cards `cards/` P1–P8 PNG: 8,953,326 B total
- ABSTRACT.txt: 273 B, sha256
  `1063fb79233f3bc21eb8cc991f2ca6cf5d6d8dcc27bd5c9a041b9343cf21f04d`

## Gate summary (all numbers in WEEKLY-KIT.md §Gates)

- gates.py 17/17 PASS; freeze baseline 8/8; freeze diff bad 0/0;
  p8 CLEAN 150/150; occlusion 0 flags; boxtitle 0 DEFECT 1 OBSERVE
  (P1 `2026 ` +16.7px, core-inherited); spill 0; print/web text layer
  57,599 B identical, TO-FILL 8; P8 min font 9.75pt; edge scan 0 TOUCH
  0 NEAR; check 0 FAIL lines.

## Known items (recorded, not fixed in source — fix round's job)

- P1 boxtitle OBSERVE `2026 ` +16.7px, inherited from core (Legacy-2,
  same as en/es/fr).
- The gates P7-quotes check passes vacuously (0 quotes matched by the
  template regex) — same as ru-pt; template quirk, not an edition defect.
- 6 audit-flagged Russian literals are frozen core BODY text
  (`4/5/11/12 декабря` date options, P4 table strings) and must stay Russian.
- 8 TO-FILL items (core KIT §9) — fill on 2026-12-07, never invent.

## Status

Built, rendered, gated. NOT proofread as a standalone edition — round-1
full proofread still required before delivery.
