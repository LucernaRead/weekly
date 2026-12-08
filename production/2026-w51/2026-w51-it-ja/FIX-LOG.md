# FIX-LOG — 2026-w51-it-ja (fan-out build, 2026-12-07)

Build fixes made during this round. Nothing here changes Italian target
content; all fixes are to the Japanese explanation layer, the build
tooling, or the render pipeline.

## 1. Map ordering bug — type labels vs instr (before applying)

- Found: `build_map.py` review showed `"Completa",` at 118x (62 type +
  56 instr). The type-label entry would have replaced the instr
  positions too (`instr="Completa"` → `instr='文を完成させなさい'`),
  and the later instr entry would then find 0 and abort.
- Fix: moved all six instr entries before the type-label entries in
  `build_map.py` and made counts sequential in map order (apply each
  pair to the work copy, then count the next). After the fix:
  instr="Completa" 56, type "Completa", 62; instr="Riordina" 7,
  type 7; instr="Vero o falso" 3, type 3. Total 449 replacements.

## 2. Missing P8 note in the map (before applying)

- Found: inventory-vs-map coverage check showed one EX note with no
  map entry — P8 A ex7 "Gli emendamenti alla manovra sono circa 6.558"
  (distinct from the P6 note "Gli emendamenti sono circa 6.558").
  Without the fix it would have stayed Italian.
- Fix: added the entry → "予算法案の修正案は約6,558件だ。" Coverage
  check re-run: 0 missing.

## 3. P8-keys FLOW OVERFLOW (build 1 → build 2)

- Found: first build ended `flow[P8-keys] col 3/3 y=2580 (bottom 2552)`,
  4 FLOW OVERFLOWs — Japanese answer notes wrap longer than the
  Italian originals (core ends 2531). Simulation (`sim_p8.py`)
  confirmed 161 vs 153 key lines; 11 keys wrapped to 2 lines vs 1 in
  the core.
- Fix: shortened 10 note strings (11 key occurrences), meaning
  preserved and wrap-verified at 13 px before applying (see
  `p8-shorten.log` in scratch). Second build: P8-keys ends 2484/2552,
  0 overflows, 0 HEAD TOO WIDE. No layout or type change; notes print
  only in the P8 answers section.

## 4. checks.py G-check bug (self-check, no product impact)

- Found: the first version picked the FIRST "150." node (the H
  exercise number in the top flow, y=544.9) instead of the P8 answer
  line, so the last-baseline check passed vacuously.
- Fix: restrict to answer-region nodes (y > 1408). Real last-key
  baseline: y=2468.8, inside the 2560 guide.

## 5. export_text_fanout.py stub gaps (no product impact)

- Found: the en-ja stub missed names the it sources use — `PAPER`
  (content34), `GUT` (content56), `text_w` (content56), `Flow.y`/`ci`
  (content7/8), `Flow.keep_next`.
- Fix: added all five to the stub (values from `svglib.py`/`bslib4.py`).
  Export then ran clean: 53,088 B, 150 exercises, registry keydiff [].

## 6. D2 false FAIL — method corrected (no product change)

- Found: the first `d2_check.py` measured ALL cross-script adjacent
  pairs, including unspaced ones (Japanese "は12月", "2本"), and
  reported min −2.32 pt — a false FAIL, since no space is intended
  at those junctions.
- Fix: rewrote the check to spaced junctions only, with the SVG as
  ground truth and PDF char alignment. Result: 73 measured + 9
  verified by hand, min ink gap 0.604 pt, PASS.

## 7. Render lock queue (no product impact)

- The render driver waited through six holders (it-de, ja-it, ja-es,
  it-es, it-fr, ja-fr) with 5 s polls, claimed the lock 21:35:23Z,
  rendered + webpdf OK 21:37:36Z, released 21:37:37Z. No lock was
  touched; no stale removal needed.

## 8. Print PDF slimming (wired path, after render)

- The render driver calls `render.py` directly, so the
  `run_build.py` render-step slimming (jpeg_passthrough + font_dedup)
  did not run. Ran both tools manually in order: 18,433,962 B →
  7,787,927 B (passthrough) → 576,653 B (font dedup, < 1 MB target).
  pdftotext plain + layout byte-identical to the fat render at each
  step, and print == web (50,129 B each).
