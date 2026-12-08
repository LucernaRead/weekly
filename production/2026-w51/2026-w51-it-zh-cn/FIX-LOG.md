# FIX-LOG — 2026-w51-it-zh-cn (Italian target, Simplified Chinese explanations)

Fan-out of FINAL core-it (round-3 proofread). Italian target content
byte-identical to core; only the explanation layer translated, natively into
Simplified Chinese (never copied/converted from it-zh-tw or any Traditional
source). Chinese explanations use Noto Sans CJK SC (SOP §1.1). W50 it-zh-cn
pair precedent followed for explanation style; W51 it-es scratch used for
the build pattern (apply script, render driver, export).

## Build 1 (2026-12-08 07:58–08:11 UTC)

- `run.py`: TOTAL 150 (P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12,
  P8 38; A2 46 / B1 71 / B2 33; 完成句子 62, 单选 61, 词汇配对 12,
  造句 7, 判断对错 3, 找错误 4, 写作 1). 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
  Model text 87 words.
- All gates green on build 1 (freeze baseline 8/8, freeze diff rc=0,
  registry keydiff [], p8 extract 150/150 + compare CLEAN, occlusion 0,
  spill 0, boxtitle 0, head PASS) — see WEEKLY-KIT.md.
- D2 watch item FAILED on build 1: 10 of 102 Latin→CJK junctions measured
  0–1px. Crops viewed: genuinely swallowed spaces, e.g. P8 "—主语"
  (key 44) and "= 逆转" (key 55). Cause: CairoSVG strips the trailing
  whitespace of a `<text>` element and draws without the raqm kerning PIL
  measured with, so a run ending with a space under-advances the next run.

## Build 2 (2026-12-08 ~08:20–08:29 UTC) — ko D2 pattern

- Ported the ko D2 fix verbatim into the edition's `svglib.py` only
  (`Page.text()`: runs ending with a space advance by unkerned width =
  sum of per-char advances). No content touched.
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE; col3 ends
  unchanged (P2 1329.75, P3 1319.9, P4 1112.95, P5 1265.9, P6 1096.5,
  P7 1501.5). All gates re-green.
- Re-measurement problem: the first junction script reported gap by the
  empty run *containing* the boundary column, which reads 0 whenever the
  following CJK glyph's ink starts exactly at its x-origin — even with a
  real 5px gap (P8 key 55 measured 0, true gap 5px). Rewrote the metric
  as the true ink-to-ink gap (first ink col ≥ boundary minus last ink col
  < boundary, tight cap-height band). True gaps on build 2: 102 junctions,
  1 at 0px — P8 key 44 only.
- Key 44 root cause (measured): the 50-char run "44. Sanremo 2027 si
  tiene dal 16 al 20 febbraio. — " — PIL kerned 300.31, unkerned 301.75,
  but CairoSVG draws the run 1.92px wider than the unkerned sum (dash ink
  ends at col 839 from x=538.5), i.e. ~0.04px/char of raster surplus the
  ko port does not cover. Crop of build 2 confirmed visually ("—主语"
  still touching).

## Build 3 (2026-12-08 ~08:31–08:40 UTC) — D2 margin extension, FINAL

- Extended the D2 fix: trailing-space runs advance by unkerned width +
  0.05px/char (covers the measured ~0.04px/char surplus; longest run
  +2.5px, short runs <1px). `svglib.py` only; `wrap()`/`text_w()` untouched,
  so no line reflows — col3 ends identical to build 1/2.
- `run.py`: TOTAL 150, 0 FLOW OVERFLOW, 0 HEAD TOO WIDE.
- All gates re-green on build 3 (see WEEKLY-KIT.md).
- D2 re-measured (true ink gap): 102 junctions, **min 3px, 0 at ≤1px**.
  Crop of P8 key 44 visually confirmed: "— 主语" properly spaced.
- Changed SVGs vs build 2: p2, p3, p4, p5, p6, p7, p8 (x-shifts only);
  p1 unchanged.

## Deliberate deviations / decisions

- P8 key-150 check is `== "写作"` (not `== "Scrittura"` as in W50): the
  global type rename makes the core form dead code in W50 (it never fires
  with type 写作); the it-es build made the analogous fix
  (`== "Escritura"`). P8 key 150 prints "150. ✓ H 区范文（87 词）".
- P4 E TU?: header only, NO Chinese paragraph — P4 col3 ends 1112.95 and
  the schedule table starts at ty=1140; adding the 2-line Chinese para
  (+78px) would overlap. Same as W50.
- P1 LA PAROLA DELLA SETTIMANA second para is the 2-line version
  "“il Dunesday”：同日上映。意大利12月16日周三，美国12月18日周五。"
  (a 3-line draft's 3rd baseline would cross the row-B hline at y=1864).
- `svglib.py` is otherwise byte-identical to core except the D2 fix
  (+ margin extension). `_D5_READER` stays `"cjk"`.
- `render.py` is the W51 it-es render (print + web via `tools/webpdf.py`)
  with zh-cn names; `run.py` docstring only.
- H-bridge wrap: "写作主题（没有唯一正确答案），范文（87 词）在下面。"
  breaks after "词" with "）" on line 2 — readable, normal CJK wrap;
  left as is (round 1).

## TO-FILL (unchanged from core, 8 markers / 5 items)

Sanremo 23 Big list; Serie A MD14 Mon 7 Dec results; Champions MD6 8–9 Dec
results; Serie A MD15 results 11–14 Dec; manovra votes 16 Dec.

## KIT-only correction (2026-12-08) — no source change, no re-render, build 3 unchanged

Independent proofread round 2 (`proofread-round2-independent.md`) returned
NOT FINAL with 1 issue, a KIT record defect only (paper: 0 content issues).
Fix per the round-2 report option (b): accurate record, no invented run,
no new `checks.py` written.

- `WEEKLY-KIT.md:53` (Gates section):
  - Before: `` `checks.py`: PASS (run via `run_build.py` — see `build3.log`) ``
  - After: `` `checks.py`: NO edition-local `checks.py` exists for this
    edition (none in the edition dir, none in `tools/`); `run_build.py`
    never invokes one and `build3.log` (155 lines) records no such run —
    the earlier "PASS" line was copied from the sibling it-en pattern and
    is withdrawn. The equivalent checks were verified instead in
    independent proofread round 2 (`proofread-round2-independent.md`,
    2026-12-08), all passing: 8 golden P7 FRASI quotes verbatim with
    counts [1,2,1,1,1,1,1,1]; footer
    `La Lucerna　意大利语周报　VOL.8　正文意大利语　讲解简体中文` on all
    8 pages; TO-FILL == 8 in text.md and in SVGs; no `2026-w51` / `W51` /
    `TODO` / standalone `cover` in SVG text; page lines present on all 8
    pages. ``
  - Why: no edition-local `checks.py` exists (verified by `find` over the
    edition dir and `tools/` — none; `grep checks tools/run_build.py` = 0
    matches; `build3.log` = 155 lines, 0 `checks` mentions). The substance
    was verified independently in round 2 and all passes, so the record now
    cites that verification instead of a run that never happened.
- `WEEKLY-KIT.md` Proofread section (same correction round): the stale
  "Independent proofread: pending (coordinator dispatch)." line now records
  round 2 (2026-12-08, NOT FINAL, 1 KIT-record issue, corrected here;
  paper 0 content issues, all gates re-run green by the proofreader).
- Whole-KIT sweep: `grep -i checks WEEKLY-KIT.md` finds no other `checks.py`
  mention (only the corrected line 53 and the round-2 note). Every other
  cited run/log was checked against the builder scratch
  (`scratch-fanout-it-zh-cn-dec08/`): `build3.log`, `headcheck3.log`,
  `freeze-diff3.log/json`, `p8-compare3.log`, `occlusion3.log`,
  `spill3.log`, `boxtitle3.log` all exist; the line-26 statement that
  `run_build.py` runs the font-dedup step is true
  (`tools/run_build.py` lines 616–645+ run jpeg_passthrough + font dedup).
  No other false attestation found.
- Artifacts unchanged: SHA-256 of both PDFs, text.md, ABSTRACT.txt and all
  8 SVGs re-measured after the edit — identical to the before-edit values
  and to KIT §5 (print `92600417…`, web `d5c6abfa…`, text.md `94ccfc4d…`,
  ABSTRACT `7bad914f…`). Build number stays 3. No PDF, SVG, or source file
  touched. Logs: `hidden_files/w51/scratch-fix-it-zh-cn-kit-dec08/
  verify-fix.log` (+ `shas-before.txt` / `shas-after.txt`).
