# FIX LOG — W51 pt-es fan-out build

Fan-out builder, 2026-12-08. Target pt, reader es, VOL.8, week Dec 14–20,
2026. Core is FINAL (proofread-round3, 0 issues). All fixes made via
`gen_map.py` + fresh core copy + re-apply — NO edition .py/.md file was
ever hand-edited with write/edit tools. Nothing committed or pushed.
Core directory untouched.

## Fixes (all in gen_map.py / map.json, 203 entries)

### F1 — P8 bridge wrap (content8.py bridge)

First Spanish bridge — `...el texto modelo tiene 100 palabras, véase
abajo.` — wrapped to 3 lines at 20.5pt, pushing the P8-ex flow end to
978.87 and tripping `assert img_h >= 130`.

Replaced with:
`Pregunta abierta (sin respuesta única); el modelo, de {NWORDS} palabras,
está abajo.`
(2 lines, verified with wrap().) P8-ex now ends 949, P8 image ends
~1243.25, same as core/siblings.

### F2 — match_set instr overflow (content12.py / content34.py / content56.py)

`Relaciona cada palabra con su definición` at 19.5pt ends at x+559,
crossing into the next column (col width 422.5; even the PT original
ends 434.3, inside the 28px gutter).

Shortened to `Relaciona cada palabra` (ends 401.7, inside column).
Applies to all 3 match_set calls (P2 D, P4 B, P8 F).

### F3 — P8 answers-zone overflow (content8.py registry notes)

First build had `FLOW OVERFLOW [P8-keys]` ×3, flow ending 2589 vs
bottom 2560. Cause: 9 Spanish answer notes wrapped to 2 lines at 13.5pt
serif.

Shortened 9 notes (all verified 1-line as full `N. KEY — note` lines):

- Q13 → `En la segunda cuota caen el INSS y el IR.`
- Q15/Q23 → `Bolsa Família: mínimo de R$ 691 por familia.`
- Q32 → `La 4.ª vela (día 20) es morada; la rosa se encendió el 13.`
- Q80 → `Correcto: la segunda fase dura dos días.`
- Q89 → `El aumento: PJ.2.1 + baja adhesión a los refuerzos.`
- Q98 → `internação = estancia en el hospital para tratarse`
- Q104 → `«Pai Natal» en Portugal; en Brasil «Papai Noel»`
- Q116 → `El Palmeiras es pentacampeón: 5 títulos de Copa.`

P8-keys now ends 2507, exactly the core value.

## Non-fixes / findings (no change made)

### N1 — Stale shipped core p8 SVG (coordinator decision needed)

`core-pt/svg/p8-avaliacao.svg` mtime 2026-12-07 15:18 — AFTER the 15:01
print PDF and 15:03 web PDF renders (other SVGs 15:16). It contains
standalone content8.py numbering (exercises 1–38, F match_set 29–32)
instead of unified numbering (113–150, 141–144). Core PDFs are correct;
only the SVG on disk is stale (likely overwritten by a standalone
content8.py run at 15:18). Same P8 delta pattern appears in pt-en
(+221/−106) and pt-de (+183/−202) freeze diffs — known artifact, not
caused by this edition. This edition was built from core SOURCES and
verified independently (registry keydiff [], three-way 150/150). No fix
attempted here — the core directory is read-only for this task.

### N2 — Render queue congestion (no action taken on other agents' locks)

Five driver rounds over ~2h10m (2026-12-08 21:26–23:07 UTC): rounds 1
and 3 aborted at 360 attempts (30 min each) waiting on other agents;
round 2 killed by a runtime restart at attempt 53; round 4 aborted at
360; round 5 claimed at attempt 1. Holders observed: ko-nl, ko-en,
ko-it, ko-zh-cn, zh-cn-nl, ko-ru, pt-it, pt-ko, zh-cn-pt, ko-pt,
zh-cn-nl-fixF1, ko-ja, zh-cn-ru-r2, zh-cn-de, zh-cn-es, ko-zh-cn-r2,
zh-cn-ko, zh-cn-pt-f1. Every holder's pid was alive while holding, so
no stale-lock action was ever taken.

### N3 — Render lock dir vanished mid-queue

At 2026-12-08 23:05 UTC the lock directory `tools/render.lock.d/` did
not exist at all (owner.txt gone, no render.py/webpdf process running,
my driver killed by a runtime restart at attempt 347). The lock was
free, so I recreated the empty directory and re-ran the driver, which
claimed it at attempt 1 and rendered cleanly (render.py exit=0,
webpdf.py exit=0, lock released by owner). No other agent's lock was
touched; the dir was absent, not held.

## Build record

- gen_map.py: 203 map entries (Spanish explanation layer only).
- apply_map.py: applied cleanly, all counts verified.
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO
  WIDE; levels A2 48 / B1 71 / B2 31; model words 100.
- dump_reg.py: registry 150 entries; export_text_fanout.py:
  `2026-w51-pt-es.text.md` 53,025 bytes; registry keydiff vs core = []
  (all keys byte-identical).
- freeze.py baseline: 8/8 SVGs byte-identical, rc=0.
- freeze.py diff vs shipped core SVG: rc=0, P1–P7 translation-only,
  P8 +234/−105 (inflated by N1).
- freeze.py diff vs true core (fresh unified rebuild): rc=0,
  P8 +186/−189, translation-only.
- p8.py extract: noted set 150/150, rc=0. p8.py compare vs true core:
  CLEAN, missing=[], extra_count=0, keydiff=[150] (Q150 by design).
  p8.py compare vs shipped core SVG: PARSE_FAIL, rc=2 (N1).
- occlusion_audit.py: 0 flags, rc=0. boxtitle_check.py: 0 DEFECT,
  0 OBSERVE, 0 marginal, rc=0. spill_sweep.py: 0 SPILL, 68 OBSERVE,
  rc=0. three_way_check.py: 150/150, 150/150, 64 checked 0 missing.
- Render 2026-12-08 23:06:04–23:07:19Z: render.py exit=0, webpdf.py
  exit=0. Print PDF 9,429,425 B; web PDF 936,818 B (50,075 text bytes).
- Text layer: print vs web pdftotext byte-identical, 50,075 bytes.
- P8 true last baseline: SVG 2554.37 (PDF 1915.78pt), clearance 31.22
  PDF pt to footer rule. Min fonts: whole-doc 10.125pt, P8 10.125pt,
  answers-zone 10.125pt.
- Visual: all 8 cards viewed, no overflow/overlap/truncation/orphan/
  wrong image/footer intrusion.
- Self round-1 proofread (`proofread-round1-self.md`): 0 issues found.
  NOT FINAL — independent proofreader is the coordinator's job.
