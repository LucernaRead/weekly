# FIX-LOG — 2026-w51-it-pt

## 1. P8 keys flow overflow in build 1 — Portuguese notes wrap longer than Spanish (2026-12-08, build 1 → build 2)

- **Found by:** build 1 `run.py` output (mechanical gate, before any proofread).
- **Defect:** build 1 printed two `!! FLOW OVERFLOW [P8-keys]` warnings and the
  keys flow ended col 3 y=2580 (bottom 2552) — outside the 2560 guide.
  The it-es sibling build ended y=2559 with zero warnings; the core ends y=2531.
- **Root cause:** six Portuguese answer-key notes wrap to 2 lines at 13 pt in
  the 422.5-unit P8 keys column where the Spanish notes fit in 1 (measured
  with the edition's own `svglib.wrap`: pt 159 wrapped key lines vs es 155,
  core 153). The notes are explanation-layer text, so shortening them changes
  no target content, no key, no fact.
- **Fix** (notes only, meaning preserved):
  - ex 2: `O confronto entre Dune e Avengers chama-se Dunesday` →
    `O confronto Dune–Avengers chama-se Dunesday`
  - ex 65 + 80 (same note string, 2 occurrences): `Alex Fontana ganhou o X
    Factor na quinta-feira, 3 de dezembro` → `Alex Fontana ganhou o X Factor
    a 3 de dezembro`
  - ex 121: `O Dunesday nos Estados Unidos é na sexta-feira, 18 de dezembro`
    → `O Dunesday nos EUA é na sexta-feira, 18 de dezembro`
  - ex 130: `Na quinta-feira, 17 de dezembro, o Marco vai ao cinema ver
    Özpetek` → `O Marco vai ao cinema ver Özpetek a 17 de dezembro`
  - ex 137: `16 de dezembro de 2026 é quarta-feira, não terça-feira` →
    `16 de dezembro de 2026 é quarta, não terça`
  - ex 139: `A greve é na sexta-feira, 18 de dezembro, não no dia 19` →
    `A greve é sexta-feira, 18 de dezembro, não dia 19`
- **Re-verification (build 2):**
  - `run_build.py --steps run`: TOTAL 150, 0 FLOW OVERFLOW / 0 HEAD TOO WIDE;
    P8-keys ends y=2516 (bottom 2552).
  - Only p8 SVG changed (sha256 compared per file); p1–p7 identical to build 1.
  - Freeze diff rc=0 (same totals: CJK 35, Latin 347); p8 extract 150/150,
    compare CLEAN (keydiff=[]); occlusion audit 0 flags; spill 0; boxtitle
    0 DEFECT; head check PASS; D2 scan 109 junctions, min advance 17.00,
    0 swallowed.
  - Re-rendered under the render lock; print PDF 337,039 B; web PDF 964,523 B.
  - Text layers: print == web (plain + layout), slim == fat (plain + layout).
  - P8 last key baseline (rendered print PDF): 1902.3 pt = 2536.40 SVG units
    (guide 2560); SVG measurement agrees exactly. Last key: 37. indiscrezioni.
  - `.text.md` re-exported (50,396 B); registry keydiff vs core still [150] only.
- **Status:** fixed, verified, closed. No other fixes.

## 2. Coordinator scope addition — P5 native-language date check (2026-12-08, no change)

- **Check requested:** the zh-tw-fr cascade fix found P5 dates in that
  edition's reader-native notes still printing pre-correction dates while the
  target text was corrected. Check this edition the same way for the three
  P5 dates (Bocchi Nov 13, 2026; Leslie Jan 4, 2027; Hi-Life Dec 9, 2026).
- **Finding:** none of the three dates exists anywhere in this edition or in
  the it core — they belong to the zh-tw target's P5 story set, not the
  Italian core. `Leslie` / `Hi-Life`: 0 hits in edition sources, core sources
  and the print text layer. `Bocchi`: 1 hit only — the person Noemi Bocchi
  in the Italian target article (P5, unchanged from core), no date attached.
- **Broader sweep:** every Portuguese date string in the edition's sources
  (35 occurrences: 16/18 Dec Dunesday, 17 Dec Özpetek, 11 Dec Sarà Sanremo,
  16 Dec manovra/IMU, 13 Dec derby, 19 Dec Roma–Juventus/Ballando,
  6 Jan Mercatino, 16–20 Feb 2027 Sanremo, 3 Dec X Factor, 17–18 Dec
  tregua, 30–31 Dec manovra, 7 Jan tregua) was compared against the
  corresponding Italian core fact — all match; no stale native-language
  date string exists.
- **svglib:** untouched by this check; the edition's `svglib.py` still differs
  from the core only in `_D5_READER = "latin"` (verified by diff).
- **Status:** checked, nothing to fix, no re-render, no re-gating needed.
  No target-language string was touched.
