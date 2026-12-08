# FIX-LOG — 2026-w51-fr-es

Build fixes made by the fan-out builder (2026-12-07). All fixes were
re-gated (run.py rc=0 zero warnings, freeze baseline 8/8, p8 CLEAN,
occlusion 0 flags) before render.

## F1 — P7-outils heading too wide (build 1 → build 3)

- Symptom: build 1 `HEAD TOO WIDE [P7-outils]` for
  `BOÎTE À OUTILS　CAJA DE HERRAMIENTAS` at 27 pt.
- First try `BOÎTE À OUTILS　HERRAMIENTAS` (build 2) was still too wide
  (506.9 px at 27 pt; the P7 column fits ≈407 px — the fr-en
  `BOÎTE À OUTILS　TOOLBOX` at 407.5 px is the widest that fits).
- Fix: `head_outils` → `CAJA DE HERRAMIENTAS` alone (374.7 px at 27 pt),
  the exact form of the W50 same-pair edition (2026-w50-fr-es).
  No content-file change. Build 3: zero warnings.

## F2 — P5 word-list heading spilled past the right page edge (build 3 → build 4)

- Symptom: `occlusion_audit.py` flagged 1 EDGE on p5-jeunesse.svg:
  `MOTS DE LA TÉLÉ　PALABRAS DE TELE` ink box to x=1954.9, 4.9 px past
  the 1950.0 page edge (rendered at 23 pt in the P5 right column).
- Fix: `head_mots_photo` → `MOTS DE LA TÉLÉ　TELE` (313.8 px at 23 pt),
  the exact form of the W50 same-pair edition (2026-w50-fr-es).
  No content-file change. Build 4: zero warnings; occlusion re-run
  0 flags. Only p5 SVG changed (hashes of p1–p4, p6–p8 identical
  between build 3 and build 4).

## Preemptive patch (not a fix — no warning was ever observed)

- `content12.py:127` `head_budget3` size 23 → 22 pt, applied before
  build 1: the Spanish heading `EL PRESUPUESTO EN TRES FRASES`
  (28 chars) is the same string the W50 same-pair edition set at
  22 pt, and the W51 fr-en sibling needed 21 pt for its longer
  English heading. Build 1 showed no warning for this head.
- `content34.py` was deliberately NOT patched: the fr-en sibling
  keeps `head_chiffres` at 23 pt with the even longer
  `LES CHIFFRES DU SPORT　FIGURES`, and the Spanish
  `LES CHIFFRES DU SPORT　CIFRAS` is shorter; build 1 confirmed
  zero warnings.

## F3 — 3 boxtitle defects (independent round-1 proofread → fix, 2026-12-07)

Found by the independent round-1 proofreader (`proofread-round1-independent.md`
§7, `boxtitle_check.py`: 39 titles, 281 body lines, 3 DEFECT, 0 OBSERVE;
all three visually confirmed at 100%, all ink spilling past the cream box
onto white paper; the occlusion audit is blind to this class — the text
spills onto plain paper, not under any opaque element). All three are
explanation-layer only (`expl.py` / `content34.py` title sizes); no target
content changed. No exercise key depends on any of the three strings
(verified: zero hits for `CIFRAS` / `DEPORTE` / `gran éxito` /
`película de` in `content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`,
`checks.py`; post-fix registry byte-identical to the pre-fix build).

- **F3a — P3 [BODY], `LES MOTS DE LA FÊTE` word list, `expl.py:153`.**
  Old: `un blockbuster — una película de gran éxito` (fs 21.5, y 987.1) —
  ink ended 1888.5 vs box right edge 1862.0 → **+26.5 px over**.
  New: `un blockbuster — una película de éxito` — ink now ends 1836,
  **26.0 px inside** the box (PIL-measured on the rendered card).
  The `g3` golden-sentence gloss (`expl.py:51`,
  `un blockbuster: una película de gran éxito.`) is a different string
  and was deliberately NOT touched.
- **F3b — P4 [TITLE], `expl.py:70` `LES CHIFFRES DU SPORT　CIFRAS`.**
  Old: `content34.py:176` set at 23 pt bold — `CIFRAS` at x 1794.7 →
  **+24.7 px over**. New: 21 pt — `CIFRAS` now at x 1765.7, ink ends
  1849, **13.0 px inside** the box. This is the exact size the W50
  same-pair edition (2026-w50-fr-es) sets this title at.
- **F3c — P4 [TITLE], `expl.py:71` `LES MOTS DU SPORT　DEPORTE`.**
  Old: `content34.py:181` set at 23 pt — `DEPORTE` at x 1743.5 →
  **+2.5 px over** (final `E` straddling the edge). New: 21 pt, same
  treatment as F3b — `DEPORTE` now at x 1719.0, ink ends 1828,
  **34.0 px inside** the box.

Consequential update (not a fourth fix): the `.text.md` body export
carries the `mots_fetes` word list verbatim, so its line 425 was updated
with the same gloss change (`gran éxito` → `éxito`); diff old-vs-new
`.text.md` is exactly that one line (51,952 → 51,947 bytes). The `g3`
line (`.text.md:351`) is unchanged, as its source is unchanged.

Re-gate (all re-run after the fix; logs in
`hidden_files/w51/scratch-fix-fr-es-boxtitle-dec07/`): `run.py` rc=0,
zero warnings, TOTAL 150; `freeze.py` baseline 8/8 byte-identical;
freeze-diff adjudication PASS (470 literals, 431 pure-content,
0 count mismatches; digit runs core 1274 vs edition 1275, only diff
+1 `2` from the `PÁGINA 2` furniture heading; added CJK only
U+3000 ×18); `p8.py extract` 121/150, `p8.py compare` CLEAN
(`missing=[]`, `extra_count=0`, `keydiff=[150]` — translated writing
label); `occlusion_audit.py` 0 flags (selftest OK); `boxtitle_check.py`
**0 DEFECT** (35 titles, 285 body lines — the two 21 pt titles now
classify as body lines); `spill_sweep.py` 0 SPILL (32 boxes,
118 candidates); `checks.py` PASS; three-way key check PASS
(registry vs core 149/150, #150 translated label; registry vs printed
P8 keys 150/150; key-in-article clean; ex. 71 key `Dune`); print vs
web extracted text byte-identical (`-raw` 51,404 B each, default
52,189 B each); P8 min font 11.25 pt in both PDFs. Only `p3-culture`
and `p4-sport` SVGs changed (text-node diff confirms exactly the
three intended changes; p1/p2/p5/p6/p7/p8 byte-identical). F1, F2 and
the `head_budget3` 22 pt pre-patch verified still in place after the
fix. Render: lock claimed 20:03:30Z, released 20:06:13Z;
`render.py` rc=0, `webpdf.py` rc=0.

New products (measured 2026-12-07 20:06–20:11 UTC):
- Print PDF `La-Lucerna-VOL8-fr-es.pdf` — 14,716,406 bytes, SHA-256
  `e42b34d35c62ce7b7a3c0c95e06128174e7e4ebdb35092e21848f947fc2ba067`
  (same byte size as before the fix, different SHA).
- Web PDF `La-Lucerna-VOL8-fr-es.web.pdf` — 1,321,059 bytes, SHA-256
  `7becdc9075d88b5cb3a3c2bec753e6bee7769919eb6283e633d52ceca1ac4e41`.
- `.text.md` — 51,947 bytes, SHA-256
  `18443a099898721faebd6d8445af1ad6668be2bc8e8f0f7da1169f35b1848265`.
- `ABSTRACT.txt` — unchanged, 345 bytes, SHA-256
  `304ad1d80d3a55ecbb34936183d5d17ad746a7d809e6aa072650c1893befbfed`.

A fresh round-2 independent proofread follows this fix (per SOP §8).
