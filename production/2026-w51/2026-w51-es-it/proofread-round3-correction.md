# Proofread round 3 — correction build 5 self-proofread — 2026-w51-es-it (2026-12-08)

Spanish target, Italian explanations. Build 5 = correction of the
PUBLISHED build 4 (remote HEAD 941f1021). This round verifies the three
§6 correction notes and re-runs every gate on the shipped build-5
artifacts; it does NOT re-do the full SOP §8 read (round 2 independent
did that on build 4, verdict FINAL, and build 5 changes three notes
only — p1–p7 SVGs byte-identical to build 4, freeze diff proves only
the three P8 strings differ). No git operations, no commits/pushes,
no other edition/week/core touched, no Discord. All scratch logs in
`hidden_files/w51/scratch-fix-es-it-correction-dec08/`.

## 0. Artifacts verified against disk (SHA-256)

| Artifact | On disk |
|---|---|
| Print PDF `La-Lucerna-VOL8-es-it.pdf` (252,348 B, slimmed) | `63a94ae2dbab87797c88b5a3fdc2a4ae1c6e805a34c9eb4d66b1fba2a6fbd690` |
| Web PDF `La-Lucerna-VOL8-es-it-web.pdf` (271,513 B, slimmed) | `5575802771b7af22d07677c91c16a7c41de3c253c638f88bb615911880c12246` |
| Text `2026-w51-es-it.text.md` (53,341 B) | `e08d096c333e762de99c234ce1f3a80d4ba7bb88e0e5bb398b14478bd042b05f` |
| `ABSTRACT.txt` (228 B, unchanged from build 4) | `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c` |

Edition SVGs: p1–p7 byte-identical to build 4 (hashes in KIT §10);
only p8 changed (`d442a556a5e666d518897a5358c0c56563c9dda236da8d95e0b83644fbf2722a`).

## 1. The three fixes — verified in source, SVG, PDF text and card

1. **Note 14 — wrong square, FIXED.** Source content12.py:264 now
   reads "La Navideña di Plaza de España dura fino al 7 gennaio".
   Consistent with this edition's own P2 article (content12.py:186:
   "La Navideña de la Plaza de España, en Madrid, abre hasta el 7
   de enero") and stem (content12.py:265). Fact: La Navideña
   2026–27 is at Plaza de España, 21 Nov–7 Jan (per the brief).
   Rendered P8 card crop: "14. 7 — La Navideña di Plaza de España
   dura fino al 7 gennaio", one line, clean.
2. **Note 135 — wrong grammar analysis, FIXED.** Source
   content8.py:65 now reads "Tempo + verbo + soggetto". "El sábado
   es la gala de los Forqué." is copular: no direct object; "el
   sábado" is a time adverbial, "la gala" the subject/predicative
   complement. Rendered P8 card crop: "135. El sábado es la gala
   de los Forqué. — Tempo + verbo + soggetto", one line, clean.
3. **Note 45 — wrong grammar analysis, FIXED.** Source
   content34.py:106 now reads "Soggetto + verbo + predicativo +
   tempo". "Granada será Capital Europea de la Cultura en 2031."
   is copular: "será" is the copula, "Capital…" the predicative
   complement (complemento predicativo), not a direct object.
   Rendered P8 card crop: two lines, "45. Granada será Capital
   Europea de la Cultura en 2031. — Soggetto + / verbo +
   predicativo + tempo", clean, no overlap.
- All three fixed strings present in the shipped P8 PDF text; both
  old strings ("La Navideña di Plaza Mayor dura",
  "Soggetto + verbo + oggetto") absent from the whole PDF, the
  shipped text.md and all SVGs.
- Article, stems and keys unchanged for all three items (verified:
  stem content12.py:265, content8.py:65 stem, content34.py:106 stem
  byte-identical to build 4; freeze diff shows no Spanish target
  string added/removed).
- Lengths: note 14 +4 chars, note 135 −1, note 45 +2; all keep their
  wrap line counts (14: 1, 135: 1, 45: 2), so the P8 flow did not
  grow — P8-keys cursor 2564/2560 and last baseline 2551.3 are
  identical to build 4 (see §3).

## 2. Whole-edition sweep for remaining occurrences

- `grep "+ oggetto"` over all edition sources: 0 matches.
- `grep "Navideña di Plaza"` over all edition sources: only the
  fixed note 14 (Plaza de España). No other "Plaza Mayor" in a
  La Navideña context.
- The one remaining "Plaza Mayor dura" line (text.md:937, P7 golden
  sentence "Il mercatino di Plaza Mayor dura dal 27 novembre al
  31 dicembre. (Página 2)") is the CORRECT Plaza Mayor market fact
  (27 Nov–31 Dec, 104 casetas) — a different market, left untouched
  as briefed.
- Core NOT touched: core-es/content8.py:65 still carries the Chinese
  "主语 + 动词 + 宾语"; the fix is in this edition only, per the
  settled rule.

## 3. Tools actually run (no `checks.py` exists)

There is **no file named `checks.py` in `tools/`** (verified: `ls
tools/checks.py` → No such file or directory). No "checks.py PASS"
line is claimed or repeated here. Every gate below was run by me
with `tools/venv/bin/python`:

| Tool / check | Result |
|---|---|
| `run.py` (build 5) | **TOTAL 150**, 0 FLOW OVERFLOW / HEAD TOO WIDE; by level A2 48 / B1 74 / B2 28; by page 10/18/18/18/18/18/12/38; MODELO 99 words |
| `freeze.py baseline` (core-es) | **8/8 byte-identical**; core SVGs unchanged by the run |
| `freeze.py diff` core vs edition | Added CJK **13, all U+3000**; added Latin **447**; diff-vs-build-4 shows ONLY the three fixed P8 strings changed |
| `p8.py extract` | **150/150 noted** |
| `p8.py compare` core vs edition | **CLEAN**, missing=[], extra=0, keydiff=[137, 138] |
| `occlusion_audit.py` (selftest OK, all 6 classes fired) | **0 flags** (core 0, NEW 0) |
| `spill_sweep.py` | **0 SPILL**, 78 OBSERVE (P1 BREVES box height 432 intact) |
| `boxtitle_check.py` | **0 DEFECT, 2 OBSERVE** (same inherited pair as build 4) |
| `style_check.py` (slimmed print PDF + svg/) | badges **138, no mismatches**; CJK in visible text **0**; P8 min font **10.12 pt** (≥ 9.75); paper `#fbfaf6` present |
| `pdf_edge_scan.py` (delivered slimmed print PDF, 200 dpi) | **0 TOUCH, 0 NEAR** on all 8 pages |
| `pdftotext` print vs web | **byte-identical, 115,954 bytes each** (`-layout`; default extraction also identical, 50,459 bytes) |
| `three_way_check.py` (build-5 registry) | (a) registry vs core **147/150**, diffs only 137/138/150; (b) printed keys **150/150**, registry vs printed **150/150**; (c) key-in-article **150 checked, 0 missing** |
| Slimming | print jpeg_passthrough 1,554,400 → 295,573 B + font_dedup → **252,348 B (< 1 MB)**; web flate_to_jpeg 408,187 → **271,513 B**; text layers **byte-identical** through slimming (default + `-layout`, print + web) |
| `gates.py` / `keycheck_ed.py` | **Not run — not applicable**: both are hard-coded to W47. No W51 equivalent exists in tools/. |

## 4. P8 last baseline — MEASURED (not flow cursor)

PyMuPDF spans on the shipped slimmed print-PDF page 8: last
answer-key span origin **1913.5 pt**
(`38. 15 — Le candidature ai Goya si annunciano il 15 dicembre`)
= SVG y **2551.3**. Footer hline confirmed in the PDF (drawing at
1947.0 pt = SVG 2596). Gap **44.7 px** — identical to build 4.
The flow cursor 2564 (4 px past the 2560 bottom) prints nothing —
the last printed baseline is inside. No fix needed.

## 5. Cards viewed

Rendered P8 card (`cards/p8-ejercicios.png`, re-rendered 10:38Z):
crops around notes 14, 45 and 135 viewed — all three read
correctly, correct line counts, no overlap, no clip, no footer
intrusion. P1–P7 cards unchanged from build 4 (SVGs byte-identical)
and were verified end to end in round 2.

**Verdict: READY — 3/3 fixes verified in source, SVG, PDF text and rendered card; all gates green; no other issues found. Awaiting the coordinator's fresh independent proofread and correction publish.**
