# FIX2-LOG — 2026-w51-ko-zh-cn (round-2 fix, 2026-12-08)

Round-2 independent proofread (`proofread-round2.md`) returned NOT FINAL
with exactly **1 finding**. This log records the fix, rebuild and re-gates.
No commit, no push, no Discord. Round-3 re-proofread follows separately.

## Defect (round-2 finding 1, the only one)

- **Location:** P6 gloss box, `content56.py:144`:
  `f.gloss("통과 通过 · 유예 猝期、暂缓 · 전년 동월 去年同月。")`
- **Defect:** 「猝期」 is not a Chinese word (猝 = sudden, abrupt, as in
  猝死 / 猝然). 유예 = 延期、暂缓 (postponement / deferral).
- **Fix:** 「유예 猝期、暂缓」 → 「유예 延期、暂缓」.
- **Occurrences before the fix (coordinator-verified on disk):** 1 each in
  `content56.py:144`, `2026-w51-ko-zh-cn.text.md:737`,
  `svg/p6-gipi.svg`, and the text layers of both PDFs.
- **Occurrences after the fix:** 「猝期」 0 in all sources, all 8 SVGs,
  text.md, and both PDF text layers; 「延期」 1 in each of those places.

## Root cause

The core-ko source line itself carries the typo, and this edition is an
identity fan-out of core-ko, so the typo was reproduced verbatim.
**core-ko was NOT touched** (already round-3 FINAL; per brief, each ko
edition fixes this inside its own build — ko-zh-tw and ko-en already did
the same in-edition fix). Verified after the fix: core-ko
`content56.py:144` still reads 「유예 猝期、暂缓」; no file under
`production/2026-w51/core-ko/` was modified.

## Fix applied (exactly one line)

- `content56.py:144`: 猝期 → 延期. No other source line changed, no
  layout change, no re-flow. (The remaining 「猝期」 hits in the edition
  dir are only in `proofread-round2.md`, the round-2 report itself —
  a record, not a deliverable; left as-is.)

## Rebuild (2026-12-08 ~22:34–22:57 UTC)

- `run.py`: rc=0, 0 FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150
  (A2 50 / B1 73 / B2 27; by page 10/18/18/18/18/18/12/38; by type
  identical to the pre-fix build). All flow ends identical to the KIT
  measurements (P6-feature 948/1180, P6-ex 2282/2580, P8-keys 2351/2540,
  etc.). Model chars 151.
- `dump_reg.py`: rc=0, registry 150. (Note: `dump_reg.py` has the previous
  scratch path hardcoded, so it rewrote
  `scratch-fanout-ko-zh-cn-dec08/registry.json`; a copy of the dumped
  registry is saved in this fix's scratch as `registry.json`. Content is
  byte-identical to the core registry — see gates — so the overwrite is
  harmless.)
- `textmd.py`: rc=0, 555 items, pages 1–8; `text.md:737` now reads
  「통과 通过 · 유예 延期、暂缓 · 전년 동월 去年同月。」.
- Render (lock waiter protocol, `render_driver.sh` in this fix's scratch):
  driver start 22:34:50Z, memory 1348 MB available (≥500 MB gate);
  holders in order resume-ko-ja, fix-zh-cn-ru-r2, fanout-zh-cn-de,
  fanout-zh-cn-pt, fanout-ko-ru, fanout-zh-cn-es; lock claimed 22:52:57Z
  after ~213 polls; `render.py` rc=0 (22:55:57Z), `webpdf.py` rc=0
  (22:57:16Z); lock released by the driver's own trap. No other holder's
  lock was touched.
- SVG check: 7/8 edition SVGs still byte-identical to core-ko; only
  `p6-gipi.svg` differs (core `b9587b1add70…` → edition `8a9f168fa4bb…`).

## New artifacts (4 SHAs)

| File | Bytes | SHA-256 |
|---|---|---|
| `2026-w51-ko-zh-cn.text.md` | 39,859 | `3d65551010eeb50023a1b309199c05da96d749703f4d09d952503fdbb4239a73` |
| `Lucerna-VOL8.pdf` (print) | 55,071,922 | `c1b991cb7f14155d938f9b527f58188e445586431f5a6547e0cc17645d97f003` |
| `Lucerna-VOL8-web.pdf` (web) | 2,586,986 | `d2385dc0ca33a89884cb313191ef1909b0e000d58303b438e2567430cb8341c7` |
| `ABSTRACT.txt` (unchanged) | 422 | `79900d17efca58b0603d502de1957e49d00ff613cebda4b33a9233fb767e718c` |

Print PDF is 48 bytes smaller than the pre-fix build (glyph change only);
web PDF is 472 bytes smaller. Text.md is the same byte size (猝 → 延 is
a same-length substitution). ABSTRACT.txt untouched (SHA matches the KIT).

## Gates re-run on the rebuilt artifacts (all in this fix's scratch)

- **P8 equality** — `tools/p8.py compare` (core P8 vs edition P8):
  **CLEAN**, 150 noted / 150 noted, missing=[] extra=0 keydiff=[].
- **Key-in-article** — `check_core.py`: rc=0, gloss fails **0**, P7
  phrases **8/8 verbatim**, orphan issues **0**, dates re-verified.
  `check_gloss.py`: 16 misses, **byte-identical log to the pre-fix run**
  (the same 16 adjudicated false positives: instruction lines ×8,
  dictionary-vs-inflected ×1, wrap-split ×7). Registry three-way check:
  edition registry vs core `reg.json` — **identical, 150/150**.
- **Occlusion** — `tools/occlusion_audit.py`: selftest OK (all 6 planted
  classes fired, clean controls silent), **0 flags** on the rebuilt SVGs.
- **Abstract** — ABSTRACT.txt unchanged, 422 B, 1 line, 0 ASCII double
  quotes, Simplified Chinese, SHA `79900d17…` (matches the KIT).
- **Freeze diff** (core → edition, `--strict-cjk`): P1–P5, P7, P8
  **+0/−0**; P6 **+1/−1** — added string 「延期、暂缓」 ×1, removed
  string 「猝期、暂缓」 ×1, added CJK char {延: 1}. That is exactly the
  fix and nothing else. The `--strict-cjk` verdict is rc=1 solely because
  of this deliberate one-character divergence from the core (the gate
  assumes identity fan-out); it is not a new defect.
- **Text layer** — pdftotext print vs web **byte-identical** (51,185 B
  raw, same as the pre-fix build); both PDFs contain 「延期」 ×1 and
  「猝期」 ×0.
- **Leakage scan** — 0 hits for `TO-FILL` / `TODO` / `FIXME` / `VOL.7` /
  `VOL.6` / `2026-w50` / `2026-w49` / `猝期` in SVG text nodes, text.md
  and ABSTRACT.txt. (`W49`/`W50` raw-byte substrings remain only inside
  base64 image data, 0 in any `<text>` node — same as the pre-fix build.)
- **Visual check** — P6 gloss box on the rebuilt card
  (`cards/p6-gipi.png`, crop in scratch `qc-p6-gloss.png`): the gloss
  line reads 「译注｜通过 通过 · 유예 延期、暂缓 · 전년 동월 去年同月。」
  cleanly, no overflow, no overlap, box intact.

## No new defects

The re-run gates found **no new defects** beyond the single round-2
finding fixed above. Nothing else was changed in-map; nothing was
silently passed over.

## Note for the coordinator / round-3 proofreader

- `WEEKLY-KIT.md` measurements (print/web PDF size + SHA, text.md SHA)
  still list the pre-fix values; the current values are in the table
  above. The KIT was not edited in this fix round.
- Q39 / Q111 / Q112 do not apply to this edition (per brief).
- Scratch for this fix:
  `hidden_files/w51/scratch-fix-ko-zh-cn-r2-dec08/` (build.log,
  dump-reg.log, export.log, render_driver.sh, render.log, sha256.txt,
  p8-compare.json/.log, check_core.log, check_gloss.log, occlusion.log,
  freeze-diff.json/.log, registry.json, qc-p6-gloss.png).
