# Round-3 Self-Proofread — 2026-w51-it-ko (Italian × Korean)

- **Edition:** `2026-w51-it-ko` — Italian target, Korean native (VOL.8, 14–20 December 2026)
- **Date:** 2026-12-07
- **Proofreader:** fix agent (self-proofread after fixing the round-2 defect; did the fix, the rebuild, the re-render and the re-gating). A fresh independent round-4 proofread follows per SOP §8.
- **Scope:** the round-2 defect (P8 keys 105, 106, 107, 109, 110 carrying untranslated English `subjunctive` / `conditional`) plus a full re-check that nothing else changed: all 8 cards viewed, all gates re-run, PDF text layers verified.
- **Verified SHAs (new):** print `5715330cb5c92454743b8587349e0de3735f169f0254522cbd3b7619212ee59d` (385,075 B); web `9436b81805952cf97561679730166233ab08be300a5c901994ee5f10ba0aa5aa` (1,318,166 B); text `8d6df3f0bf601ede106e5f35cc9de4374add668ca8eae1e5536482a3dc9191fe` (47,959 B); ABSTRACT `2fed491d22fb28953ef8a59aae3b87e16e32c10f4dff77e981ccbd8304beca20` (373 B, unchanged).

## The fix — verified in every layer

Source: `content7.py` lines 36, 38, 40, 52, 54 (the P7 exercise notes that print as P8 keys). No other source line touched; the SVG was not hand-edited — the fix was rebuilt through `run_build.py --steps run` and re-rendered.

| Key | Before (round 2) | After (this build) |
|---|---|---|
| 105 | `porti — è bello che + subjunctive: porti` | `porti — è bello che + 접속법: porti` |
| 106 | `vinca — pensare che + subjunctive: vinca` | `vinca — pensare che + 접속법: vinca` |
| 107 | `sia — spero che + subjunctive: sia` | `sia — spero che + 접속법: sia` |
| 109 | `cambierebbero — se + subjunctive → conditional` | `cambierebbero — se + 접속법 → 조건법` |
| 110 | `leggeremmo — se + subjunctive → conditional: leggeremmo` | `leggeremmo — se + 접속법 → 조건법: leggeremmo` |

Verified verbatim in all four places:
- Rebuilt P8 SVG (`svg/p8-valutazione.svg`, SHA `af5e9b9d202a9f667f4eaa9e989637aab962a280b89b63dbbda236309bc72b6c`): the 5 keys read exactly as above when the wrapped `<text>` elements on each baseline are joined in x order (y = 2306.20, 2334.52, 2362.84, 2419.48, 2447.80). Neighbours 104, 108, 111, 112 unchanged.
- Rendered P8 card (`cards/p8-valutazione.png`): viewed at full size and at a 2× zoom of keys 105–112 — all 5 keys show 접속법/조건법, no overlap, no clipped glyphs.
- `2026-w51-it-ko.text.md` lines 1235–1245: the 5 keys as above; file 47,959 B, −14 B vs build 1, exactly the byte delta of the 5 substitutions (`subjunctive` 11 B → `접속법` 9 B ×5, `conditional` 11 B → `조건법` 9 B ×2).
- Both PDFs' text layers (`pdftotext`): the 5 keys as above; 0 occurrences of `subjunctive` / `conditional` in either PDF.

Residual-English sweep: `subjunctive` / `conditional` = 0 in all `.py` sources, all 8 SVGs, the `.text.md`, `ABSTRACT.txt`, and both PDFs' text layers. Italian `congiuntivo` / `condizionale` untouched and still present where the Italian layer uses them (keys 93–96, 111, P7 B1/B2 paras). The KIT build-1 claim "leftover EN literals: none" is now true.

## Nothing else changed

- Rebuild diff vs build 1: only `svg/p8-valutazione.svg` changed (569,260 → 570,569 B). p1–p7 SVGs byte-identical (SHAs unchanged). The P7 SVG is identical because the exercise notes do not print on P7 — they print only in the P8 keys.
- `run.py` TOTAL 150, 0 overflows (by page 10/18/18/18/18/18/12/38; A2 46 / B1 71 / B2 33; model words 87). P8-keys flow ends 2499/2552, P7 col3 ends 1559.5 — identical to build 1.
- Print PDF after render 14,855,148 B → jpeg_passthrough 4,209,113 B → font_dedup 385,075 B (web PDF NOT deduped: 44 distinct fonts, per-page CJK subsets intact). Dedup verified: `pdftotext` byte-identical to the pre-dedup slim PDF.
- Deduped print p. 7 and p. 8 rendered at 110 dpi and viewed: identical to the cards, all Korean glyphs correct, no tofu/blank glyphs.

## Gates re-run (2026-12-07, `tools/venv/bin/python`)

- `run.py`: **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE / OPTION TOO WIDE / MATCH RIGHT.
- `checks.py`: **PASS** (FOOTER 8, TO-FILL 8, FORBIDDEN 2026-w51/W51/TODO/cover all 0, PAGELINE 1 each, 8 golden FRASI quotes at expected counts [1,2,1,1,1,1,1,1]).
- `freeze.py baseline` (self-reproduction): **8/8 byte-identical** (p8 now `af5e9b9d…`).
- `p8.py extract`: **150/150**. `p8.py compare` vs core-it P8: **CLEAN, keydiff=[]**.
- `occlusion_audit.py`: **0 flags** (selftest OK).
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE** (32 titles, 336 body lines).
- `spill_sweep.py`: **0 SPILL** (29 boxes, 135 OBSERVE).
- Print vs web text: `pdftotext` plain **byte-identical** (48,790 B) and `-layout` **byte-identical** (103,672 B).
- Print PDF size **385,075 B < 1 MB**. Web PDF text layer 48,790 text bytes, 8 pages.
- **P8 min answer font: 9.75 pt** (both PDFs, PyMuPDF p. 8 span sizes).
- **P8 last baseline: key 150 at y = 2483.66** (SVG `<text y>`; PDF span origin 1862.746 pt × 2700/2025 = 2483.66). Max non-footer text baseline 2536.40 (PDF origin 1902.301 pt); footer baseline 2624; guide 2560, footer rule 2596. PASS.

## Layout / geometry — all 8 cards viewed

All 8 re-rendered cards (`cards/p1-prima.png` … `cards/p8-valutazione.png`) viewed at full size: no overlaps, spill, cut glyphs, or occlusion. P7 LETTERE box ends 1559.5, visually clear of the FRASI rule. P8 keys end well above the footer rule. The 8 TO-FILL markers are unchanged from build 1 (still unfilled, awaiting the fill round).

## Reader-facing hygiene

- No residual English in the Korean layer (see sweep above). No internal labels/week codes/"cover" in SVG text (checks.py). ABSTRACT.txt unchanged.
- The `.text.md` H1 still carries the masthead name — established export format, identical in the it-en sibling; not a defect (same as round 2).

## TO-FILL

Unchanged from build 1: 8 markers, 5 items (Sanremo 23 Big + Giovani winner; Serie A MD14 Mon 7 Dec games; Champions League MD6 8–9 Dec; Serie A MD15 results 11–14 Dec; manovra commission votes 16 Dec). None filled with invented results.

**Verdict: FINAL — 0 issues.**
