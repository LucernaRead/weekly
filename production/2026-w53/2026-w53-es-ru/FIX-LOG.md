# FIX-LOG — 2026-w53-es-ru (proofread round 2, 4 findings, fixed 2026-12-21)

Source of findings: `proofread-round2.md` (independent, NOT FINAL).
Spanish core text untouched. All source edits by count-asserted Python
replace scripts (scratch-fix-es-ru/fix_round2.py, fix_seam_render.py).

## 1. Serif Cyrillic seam: space before closing parenthesis
Root cause measured: PIL measures the serif Cyrillic run with
NotoSerif-Medium advances; CairoSVG renders family "Noto Serif" at
Regular advances (probe: «виноград; 1 января праздник» at 21 px —
PIL Medium 315.73 px, Regular 311.92 px, CairoSVG ink width 311 px).
The closing `)` was its own Newsreader run placed at the PIL Medium
advance, opening a ~4 px (space-width) gap on long runs; short runs
(«(со сроком)») looked tight. Fix in edition `svglib.py`: in
`Page.text`, a closing bracket (`)`/`»`, plus trailing closing
punctuation) after a Cyrillic run joins that run in the emitted SVG,
so CairoSVG positions it tight. `_runs`/`text_w` untouched — an
earlier attempt that reclassed the bracket in `_runs` widened
`text_w` ~1 px and reflowed P2-feature/P4-main into FLOW OVERFLOW;
reverted. Run log after fix is byte-identical to the builder final
(zero FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE, TOTAL 150).
Zoom crops (scratch-fix-es-ru/qc/after-*.png) verify all 6 flagged
spots tight: P2 «(виноград; 1 января праздник)», «(шествие и Три
короля)»; P3 «(первая волна забега)», «(удары колокола и виноград)»;
P5 «(маленькое и конкретное)»; P6 «(обычный пенсионный возраст)».
Previously tight «(со сроком)», «(на виду)» still tight; earlier
gluing still absent («Минимальная зарплата растёт…» P8 Q139,
«четверг, 31 декабря» answers — correct spaces). Spanish-only runs
unchanged (probe: identical runs/text_w); freeze diff added CJK =
8 × U+3000 only; 8 golden sentences each occur exactly twice.

## 2. Q139 prompt tense (content8.py, count 1)
«Минимальная зарплата вырастет до 1 286 евро. → ___» →
«Минимальная зарплата растёт до 1 286 евро. → ___»
(present, matching frozen key «El salario mínimo sube a 1.286 euros.»).

## 3. Q140 prompt number (content8.py, count 1)
«Предварительная оценка — не окончательные данные. → ___» →
«Предварительный показатель — не окончательный. → ___»
(masculine singular, matching frozen key «Adelantado no es definitivo.»).

## 4. Answer 79 note reversed meaning (content56.py, count 1)
«хороший розыгрыш — без здоровья, аварий и денег» →
«хороший розыгрыш — не касается здоровья, аварий и денег»
(body P5: «no toca la salud, los accidentes ni el dinero»).

## Rebuild and gates (all re-run, scratch-fix-es-ru logs)
- run.py: zero warnings, TOTAL 150, MODELO 83 words; run log identical
  to builder final. Render under atomic lock (attempt 1, available
  1,313 MB ≥ 500 MB gate, own lock released); print/web JPEG q80.
- freeze baseline 8/8 byte-identical; freeze diff vs core: added CJK
  8 × U+3000 only, no CJK ideographs.
- p8 extract noted set 150/150; p8 compare CLEAN, missing=[],
  extra=0, keydiff=[137, 138] only (139/140 Spanish keys unchanged).
- occlusion_audit selftest OK, 0 flags (NEW vs core 0).
- boxtitle_check: 48 titles, 350 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep: 38 boxes, 0 SPILL (153 OBSERVE).
- style_check rc=0: 8 pages, P8 min font 10.12 pt, CJK visible 0,
  badges 141 (A2 40 / B1 76 / B2 25) mismatches none, paper #fbfaf6.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print/web: 62,637 B each, byte-identical; both PDFs
  8 pages, 1462.5 × 2025 pt. P8 lowest answer baseline y=2552.04 px,
  footer rule 2596, clearance 43.96 px.
- TO-FILL 11 spots, same values/order as core, none pre-written.
- Registry 150 answers rechecked for the touched items: 79 note as
  above; 139 key «El salario mínimo sube a 1.286 euros.» ↔ prompt
  растёт; 140 key «Adelantado no es definitivo.» ↔ prompt
  Предварительный показатель — не окончательный.
- 8 cards inspected: no overflow/overlap/footer intrusion; brackets
  tight in P1–P6 boxes.

## New four SHA-256
- text `2026-w53-es-ru.text.md`, 61,586 B:
  `4543eec9392cdec2518292d41ac911e3dc349eb5cf5f624aca26ae202542fea7`
- print `La-Lucerna-VOL10-es-ru.pdf`, 866,056 B:
  `efd80c6b11ed9391e7fa2dcd46b853f58034a3d26097c66311330c9ab093bf83`
- web `La-Lucerna-VOL10-es-ru-web.pdf`, 614,763 B:
  `f03ebd8de3da103f0a026d9f38ba3d319f4bf36c90d396cc3870efc6045cf027`
- ABSTRACT `ABSTRACT.txt`, 673 B (unchanged):
  `d3c0065e75c3133d8d1e7805237d0b61ef5484c7ad7fbd77a00943211c5c83bb`

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.

---

# FIX-LOG addendum — proofread round 3 (3 seam findings, fixed 2026-12-21)

Source of findings: `proofread-round3.md` (independent, NOT FINAL):
(1) space after opening parenthesis in P8 notes 16-20 and 56;
(2) word gluing at Cyrillic seams (P2 «(Aledoв одной сети)», P8
notes 30/67/84/85/94); (3) Q139 sentence period swallowed
(«евро→ ___»). Source strings were correct in every case.
Spanish core text untouched; no content file changed.

## General seam fix (svglib.py, Page.text render time only)
Root cause, measured: CairoSVG renders glyphs at unkerned
advances (probe: Newsreader ink width = unkerned per-char sum,
not PIL kerned getlength; embedded serif Cyrillic face is
NotoSerif-Medium, matching PIL measurement). The defect was
glyph-class assignment at the seam: spaces/punctuation/digits
next to Cyrillic were emitted as separate thin Newsreader runs
against Medium-weight Cyrillic, so they read as glued on one
side («на5,3 %», period dot merged into «о») and as an extra
space on the other («( я собираюсь»). Per-string compensation
was rejected (same class, third round).
Fix: in `Page.text`, for serif strings containing Cyrillic,
every maximal segment of spaces/punctuation/digits/symbols
touching Cyrillic on either side joins the Noto Serif run
(noto_i when italic) -- opening/closing brackets, sentence
period, dash, digits after a Russian word, the space between
a Latin and a Russian word, line-end segments alike. Latin
letters stay Newsreader, so Spanish-only strings are
byte-identical; characters Noto Serif lacks (→, ✓, U+3000)
keep their class (the period and space before the arrow join
the Cyrillic run, so «евро. →» shows its period). `_runs`/
`text_w` untouched: wrap geometry unchanged, run log
byte-identical to the round-2 build, registry identical.
Anchored lines the fix touched total by the unkerned advance
CairoSVG renders; untouched strings keep the historical total.
Edit by count-asserted Python replace
(scratch-fix2-es-ru/fix_seam2.py, count 1).

## Verification
- Zoom crops (scratch-fix2-es-ru/qc/after-*.png): notes 16-20
  «(я собираюсь)» tight both sides; note 56 likewise; P2
  «(Aledo в одной сети)» space present; note 30 «2027-й —
  Святой год» dash spaced both sides; notes 67/84/85/94
  «предыдущие 30», «на 5,3 %», «год 18 004», «инфляция 2,6 %»
  spaces present; Q139 «евро. → ___» period visible.
- Whole-book seam geometry scan (PyMuPDF char origins + glyph
  ink boxes xMin/xMax, de-ru audit method;
  scratch-fix2-es-ru/seam_scan.py, gaps-before/after.txt):
  7,241 Cyrillic-seam no-space pairs, ink gap median 0.089 em,
  p95 0.166 em, max 0.291 em -- the only 10 flags above
  0.22 em are the letter-spaced P1 kicker
  «НАСТОЯЩИЙ ИСПАНСКИЙ КАЖДУЮ НЕДЕЛЮ» (spacing by design);
  1,384 space pairs, ink gap min 0.255 em (before 0.251),
  median 0.352 em -- zero glued, zero extra-space.
- Spanish frozen: run log byte-identical, registry identical,
  8 golden sentences each exactly twice, excerpt verbatim,
  source-literal preservation unchanged (3 accounted items),
  Marta fullwidth parentheses verbatim in source.

## Rebuild and gates (all re-run, scratch-fix2-es-ru logs)
- run.py zero warnings, TOTAL 150, MODELO 83 words. Render
  under atomic lock (attempt 1, available 1,092 MB >= 500 MB
  gate, own lock released); print/web JPEG q80.
- freeze baseline 8/8 byte-identical; freeze diff vs core:
  added CJK 8 x U+3000 only (string-count deltas vs round 2
  are the moved run boundaries, text unchanged).
- p8 extract noted set 150/150; p8 compare CLEAN, missing=[],
  extra=0, keydiff=[137, 138] only.
- occlusion_audit selftest OK, 0 flags (NEW vs core 0).
- boxtitle_check: 48 titles, 338 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep: 38 boxes, 0 SPILL (153 OBSERVE).
- style_check rc=0: 8 pages, P8 min font 10.12 pt, CJK visible
  0, badges 141 (A2 40 / B1 76 / B2 25) mismatches none.
- pdf_edge_scan: 8 pages, 0 TOUCH, 0 NEAR.
- pdftotext print/web: 62,637 B each, byte-identical; both
  PDFs 8 pages, 1462.5 x 2025 pt. P8 lowest answer baseline
  y=2552.04 px, footer rule 2596, clearance 43.96 px.
- TO-FILL 11 spots, same values/order as core, none pre-written.
- 8 cards inspected: no overflow/overlap/footer intrusion;
  brackets tight, seam spaces present throughout.

## New four SHA-256
- text `2026-w53-es-ru.text.md`, 61,557 B:
  `fde17ec91c751ef3f857374835597eb8d8dc5c4762a328e93dafd5992305ba53`
- print `La-Lucerna-VOL10-es-ru.pdf`, 868,170 B:
  `3b0792dce19be78971c7f72d13f092d239a62ba09c555752067db0d1bf736dcd`
- web `La-Lucerna-VOL10-es-ru-web.pdf`, 616,879 B:
  `5163acc167fdbf122b9c92055c35fd7f51e93e1a230e2a0e9535587ea7fe7bc9`
- ABSTRACT `ABSTRACT.txt`, 673 B (unchanged):
  `d3c0065e75c3133d8d1e7805237d0b61ef5484c7ad7fbd77a00943211c5c83bb`

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.
