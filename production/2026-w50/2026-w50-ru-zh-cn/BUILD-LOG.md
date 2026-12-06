# BUILD-LOG — 2026-w50-ru-zh-cn (fan-out-B, new build)

Build date: 2026-12-05. Builder: fan-out-B subagent. Method source:
`hidden_files/w50/scratch-ru-fanout-a/WORK-LOG.md` (fanout-A build) and
`scratch-ru-fanout-a-fix1/WORK-LOG.md` (fix1 + gate scripts), structural
method fanout-A, translation tables from
`scratch-ru-fanout-C/tables_zh_cn.py` + `furniture.py` (Simplified Chinese
independent table, never converted from Traditional). Build script:
`scratch-ru-fanout-b/apply_fanout_ru_B.py`.

## Build steps

1. Source build (2026-12-05 ~19:0x UTC): `apply_fanout_ru_B.py zh-cn`
   wrote content12/34/56/7/8.py, bslib4.py, svglib.py, run.py, render.py,
   ru_textmd.py, check_core.py, dump_cjk.py, assets/, ABSTRACT.txt into
   `production/2026-w50/2026-w50-ru-zh-cn/`. First verify pass failed with
   5 residual-CJK literals — all page-numbered `УПРАЖНЕНИЯ　第{n}版练习题`
   combinations missing from the CJK-allowed list; script fixed, directory
   rebuilt cleanly. Second pass: untranslated-at-expl-position=0,
   residual-CJK-literals=0, TO-FILL=8, special surgeries OK.
2. `gates.py` generated (`make_gates_ru_B.py`, B-group template + C furniture
   params). First render attempt failed on a `KeyError: 'i'` in the gates
   footer check — the C furniture `page_fmt` template uses `{i}` while the
   CHECKS call `.format(n=i, total=8)`; fixed to the bslib4 page-line
   template `第{n}版／共{total}版` and regenerated both editions.
3. Render (attempt 3, 2026-12-05 20:17–20:20 UTC): lock acquired attempt 248
   (~20.7 min wait, memory 905MB), `run.py` → `gates.py` → `render.py` →
   `webpdf.py`, all RC=0. Attempt 1 acquired the lock (attempt 303) but died
   at gates (PAGEFMT KeyError, above); attempt 2 was killed by a runtime
   restart (SIGTERM) while still waiting for the lock. Log:
   `scratch-ru-fanout-b/render-2026-w50-ru-zh-cn.log`.
4. Gates + checks: `check_edition_ru_B.sh 2026-w50-ru-zh-cn zh-cn
   "Simplified Chinese"` — 0 FAIL lines after one adjudicator fix (the zh
   adjudicator's key list was missing the MISC literal keys, reporting
   bad_removed=2 on `Четыре` / `ярмарке`; fixed, re-run bad_removed=0
   bad_added=0). Log: `scratch-ru-fanout-b/check-2026-w50-ru-zh-cn.log`.
   Spill sweep: 0 SPILL / 197 OBSERVE.
   8-card visual check: P1–P8 viewed, clean.
5. KIT + this log written. No commit, no push, no `lint --write`.

## Products (measured on disk)

- Print PDF `Lucerna-VOL7-ru-zh-cn.pdf`: 21,701,291 B, sha256
  `322e4d0b32641ad541857cab99d88b4390a863fb258ab56bbd312dbd37dcf52e`
- Web PDF `Lucerna-VOL7-ru-zh-cn-web.pdf`: 3,067,194 B, sha256
  `6d8095a9e431224f3df9927981505453773c16b9728d29ac5e9da96c26522c16`
- Text `2026-w50-ru-zh-cn.text.md`: 64,069 B, 284 blocks, sha256
  `8d29762efaebfc10738c57b1f5e2ad706e849e8c6c6721ff7659bf6109a94e42`
- Cards `cards/` P1–P8 PNG: 8,910,991 B total
- ABSTRACT.txt: 273 B, sha256
  `4c57210109bb0f3c8fff997c8287e7be68abf3626eeda16d8e45566619f5805e`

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
