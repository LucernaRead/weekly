# FIX-LOG — 2026-w51-it-ko

Every fix made during this build. (Build 1; no rebuild was needed — all gates
passed on the first build.)

## Translation-layer fixes (applied via maps, before build 1)

1. `map_ko.json` count fix: "The tax-free thirteenth month's pay…" expected
   count 1 → 2 (appears in both the `wh =` wrap computation and the p.para).
   Caught by apply_map.py's per-entry count verification on the first run.
2. `True or false` split: `instr="True or false"` → `참 거짓` applied first,
   then bare `"True or false"` → `참 거짓 판단`; total pre-split count
   verified as 6.
3. Removed 5 duplicate IT entries from `map_it.json` already covered by the
   EN map (`è bello che + congiuntivo: porti`, `pensare che + congiuntivo:
   vinca`, `spero che + congiuntivo: sia`, `Il giorno della settimana viene
   prima`, `La domanda comincia con «a che ora»`).

## Build / render fixes

4. Disk-quota block (2026-12-07 ~21:31 UTC): the first `run_build.py`
   dry-run failed writing its log ("Disk quota exceeded", df 108G used).
   No files deleted, no other agent's scratch touched; writes worked again
   minutes later (transient quota peak, df fell to ~109G). Dry-run + build
   re-run clean.
5. Print PDF size: after `jpeg_passthrough.py` the print PDF was still
   4,209,188 B (CairoSVG per-page CJK subsets). Ran `tools/font_dedup.py`
   (merge per-page CJK subsets) → 385,151 B, under the 1 MB gate. Verified
   the dedup: pdftotext identical to the pre-dedup slim PDF, and print p. 1
   rendered + viewed — Korean glyphs all correct.

## Measurement fixes (scripts only, not the edition)

6. D2 junction measurement: the first (en-ko v2 verbatim) run reported 22
   zero-gaps that were measurement artifacts — a 1 px antialiased edge of
   the left glyph straddling the boundary column. Rewrote the gap as the
   blank run between the two glyph clusters (and added light-on-dark band
   inversion). Result: 170 junctions, 0 at ≤1 px, min U+3000 gap 7 px.
   The 6 band-head junctions unmeasurable by the pixel script were verified
   visually (2× zooms).

## No other fixes

- No content fixes after build 1: run.py TOTAL 150 with 0 overflows, all
  gates green, proofread round 1 found 0 issues. The 8 TO-FILL markers are
  inherited from core and await the fill round (not fixes).

## Round-2 fix (build 2, 2026-12-07 ~22:13–22:22 UTC)

7. Proofread round 2 found 1 issue (NOT FINAL): P8 keys 105, 106, 107, 109,
   110 carried untranslated English `subjunctive` / `conditional` in the
   Korean explanation layer (copied verbatim from the it-en sibling). Fixed
   at the source only — `content7.py` lines 36, 38, 40, 52, 54 (the P7
   exercise notes that print as P8 keys):
   `subjunctive` → `접속법` (×5), `conditional` → `조건법` (×2). No other
   text changed; the SVG was not hand-edited.
8. Rebuild via `tools/run_build.py --steps run` into
   `scratch-fix-it-ko-r2-dec07/run-build`: TOTAL 150, 0 overflows; only
   `svg/p8-valutazione.svg` changed (p1–p7 byte-identical; P7 notes do not
   print on P7). Only the changed SVG was copied into the edition dir.
   Text re-exported from source (`export_it_ko.py`): 47,959 B (−14 B, exactly
   the 5 substitutions), 0 `subjunctive`/`conditional` in all `.py`, all 8
   SVGs, the `.text.md`, and both PDFs' text layers.
9. Re-render under the render lock (token `it-ko-w51-fix-r2`, claimed
   22:18:25Z, memory available at claim 1236 MB, gate ≥500; the lock was
   held by `fix-en-fr-p7-dec07` until 22:18, waited with 5 s polling, never
   touched): render.py exit 0 → print 14,855,148 B, web 1,318,166 B;
   jpeg_passthrough → 4,209,113 B; font_dedup (print only, never web) →
   385,075 B. Dedup verified: pdftotext byte-identical to pre-dedup; print
   pp. 7–8 rendered at 110 dpi and viewed — Korean glyphs all correct.
   Lock released 22:20:43Z.
10. All gates re-run green (see WEEKLY-KIT §3): freeze baseline 8/8, p8
    extract 150/150 + compare CLEAN, occlusion 0 flags, boxtitle 0 DEFECT,
    spill 0 SPILL, print vs web text byte-identical (plain 48,790 B,
    -layout 103,672 B), P8 min answer font 9.75 pt, P8 last baseline key 150
    at 2483.66 (SVG `<text y>` = PDF span origin 1862.746 pt × 2700/2025).
11. Self-proofread round 3 (`proofread-round3.md`): all 8 cards viewed, 2×
    zoom of P8 keys 105–112, fix verified verbatim in SVG, card, `.text.md`
    and both PDFs' text layers. **FINAL — 0 issues.** (Independent round 4
    follows per SOP §8.)
