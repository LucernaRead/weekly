# FIX-LOG — 2026-w53-de-ru (seam audit, 1 finding, fixed 2026-12-21)

Source of finding: seam专项审计 (scratch-seam-de-ru, gaps.py char-geometry
scan of the whole print PDF + qc/qc-p7-tb.png), after builder final.
German core text untouched (core four SHA re-verified unchanged).
Source edit by count-asserted Python replace script (svglib.py only).

## Serif Cyrillic seam: collapsed inter-word space, P7 toolbox
«Es steht noch aus. = Результата пока / нет.» rendered «Результатапока»
(ink gap 1.37pt vs normal ~3.46pt). Root cause measured: the serif
Cyrillic run «Результата» is classed "serif" (Noto Serif CJK SC) and the
following space is its own Newsreader run; Page.text advanced cur by the
PIL raqm-kerned width of «Результата» (112.77px at 20.5) while CairoSVG
draws the run unkerned (115.98px) — the 3.22px kern delta ate most of
the 4.98px space. Other Cyrillic words have kern deltas ≤1.05px, which
is why the audit found exactly one collapse in the whole edition.
Fix in edition `svglib.py` Page.text (it-ru/en-ru D2 extension, scoped):
a serif-class run containing Cyrillic and followed by another run
advances by its unkerned width (sum of per-char advances). German
Newsreader runs and sans runs keep their exact prior advances;
`_runs`/`text_w` untouched, so wrap geometry and run log are unchanged
(run.log byte-identical to builder final, TOTAL 150, zero warnings).
SVG census vs before: text sequence and y identical on all 8 pages;
162/2135 text elements shifted right, max 3.2px (the defect itself,
«пока»); P6/P8 SVGs byte-identical. No closing-bracket extra space and
no new gluing (see rescan).

## Seam rescan (whole edition, same gaps.py on new print PDF)
Flag-set diff before→after: only removals, zero new flags. Removed:
the P7 «Результата пока» GAP 1.37pt flag (new ink gap 3.77pt; reference
«женские прыжки» 3.75pt; P7 toolbox crop qc/qc-p7-tb-after.png in
scratch-fix-de-ru/qc/), plus three tight Cyrillic→punctuation gaps
(P1 «выходными,» −0.65pt, P1 «выходным.» −0.66pt, P7 «выходными.»
−0.57pt) now below threshold. Remaining flags are the audit's
adjudicated non-defects (letter-spaced furniture, «55 %», «→___», etc.).
pdftotext now extracts «Результата пока» with its space (50,088 B,
was 50,087 B).

## Rebuild and gates (all re-run, scratch-fix-de-ru logs)
- run.py zero warnings, TOTAL 150, log identical to builder final;
  verify.py rc=0, log identical. Render under atomic lock twice
  (available 911,612 kB / 863,908 kB ≥ 500 MB gate, own lock released).
- freeze baseline 8/8 byte-identical, core integrity unchanged;
  freeze diff log identical to builder (added CJK 6 × U+3000 only).
- p8 compare CLEAN, noted 150/150, missing=[], extra=0, keydiff=[].
- occlusion_audit selftest OK, 0 flags (NEW vs core 0).
- boxtitle_check 28 titles, 0 DEFECT / 0 OBSERVE.
- spill_sweep 32 boxes, 0 SPILL / 97 OBSERVE (same as builder).
- style_check rc=0 (P8 min font 9.75pt, CJK visible 0, badges 141).
- pdf_edge_scan 8 pages, 0 TOUCH, 0 NEAR (P7 right min_dist 64.1pt).
- pdftotext print/web byte-identical, 50,088 B each; TO-FILL 10.
- 8 cards viewed in full: no overflow/overlap/footer intrusion.

## New four SHA-256
- text `2026-w53-de-ru.text.md`, 49,042 B (unchanged):
  `8b3c44c2b39c4a7caf2e50625c9c4458f4122b0a5772d82a5f439408c9191a24`
- print `Die-Lucerna-VOL10-de-ru.pdf`, 1,017,274 B:
  `ccde857a64dfd454e91b4d4965d60021de637b16cd309e834699db1a38c61b82`
- web `Die-Lucerna-VOL10-de-ru.web.pdf`, 563,837 B:
  `8d2bd248e19d538de023957eb7a5db8986abfefbd5b482b954c2a05faafb2694`
- ABSTRACT `ABSTRACT.txt`, 704 B (unchanged):
  `64f748dab2c3e3d55c441b294f64077fe1d84951052b0cffe9dfcedf2686907c`

Not FINAL: a fresh full independent proofread round is required.
No git/insert/publish performed.
