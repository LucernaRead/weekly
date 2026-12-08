# Self-Proofread — Round 4 — 2026-w51-es-de (build 5)

- Edition: 2026-w51-es-de (Spanish target text, German explanations)
- Build: 5 (Fix 5 copular notes + PDF slimming; build 4 was FINAL by
  independent round 3 but publish HELD until this fix landed)
- Proofreader: builder self-proofread, 2026-12-08 (NOT independent —
  an independent proofread of build 5 is still required before publish)
- Scratch (all logs, crops, scripts):
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-de-r3-dec08`
- Prior proofread: `proofread-round3-independent.md` (build 4, FINAL,
  0 issues — but see the held publish above)

## 1. The fix — verified in source, in the text export, and on the rendered card

- `content8.py:65`: note 135 now reads "Zeitangabe voran, Verb, dann
  Subjekt" (was "Subjekt + Verb + Objekt"). Correct: "El sábado es la
  gala de los Forqué." is copular — "el sábado" is a time adverbial,
  "la gala" is the subject/predicative complement; there is no direct
  object. The core (`core-es/content8.py:65`) was NOT touched.
- `content34.py:106`: note 45 now reads "Subjekt + Verb + Prädikativ +
  Zeit" (was "Subjekt + Verb + Objekt + Zeit"). Correct: "Granada será
  Capital Europea de la Cultura en 2031." — "será" is copular, "Capital
  Europea de la Cultura" is the predicative complement, "en 2031" the
  time adverbial. Found by the whole-edition sweep for the same error
  class (see §2).
- Stems, keys, article text untouched: text.md diff build 4 → build 5
  is exactly 2 lines (1175, 1355); registry keydiff vs core still
  [137, 138, 150] (reader-language keys, expected).
- Rendered P8 card, 2× detail crops: note 135 reads "135. El sábado es
  la gala de los Forqué. — Zeitangabe voran, Verb, dann Subjekt"
  (wraps after "Verb,"); note 45 reads "45. Granada será Capital
  Europea de la Cultura en 2031. — Subjekt + Verb + Prädikativ + Zeit"
  (wraps after "Subjekt"). Both legible, no overlap with neighbouring
  items (135/136, 45/46). Full P8 card viewed: no overflow, overlap, or
  footer intrusion anywhere.

## 2. Sweep for the same error class — whole edition

- `grep "Objekt" *.py` after the fix: 0 hits — no "Objekt" remains in any
  edition source.
- All four "Subjekt + Verb …" analyses in the edition checked:
  - 43. "Las nominaciones se anuncian el martes 15." — "Subjekt + Verb +
    Zeit": correct (passive "se anuncian", time adverbial, no object).
  - 44. "«Dune: Parte tres» llega el viernes 18." — "Subjekt + Verb +
    Zeit": correct (intransitive "llega", time adverbial, no object).
  - 45. fixed (see §1).
  - 135. fixed (see §1).
- Note 14 checked first, NOT changed: "14. 7 — La Navideña bis
  7. Januar" (text.md:1113, P8 SVG y=1791.56) names no square — correct
  as written.

## 3. SHAs verified against disk (build 5, slimmed PDFs)

| File | SHA-256 | Size |
|---|---|---|
| `La-Lucerna-VOL8-es-de.pdf` (print, slimmed) | `8a55f46bfc69968f51f719ef2602b432554738ecc7c2b41f7d88123d07189159` | 259,186 B |
| `La-Lucerna-VOL8-es-de-web.pdf` (web, slimmed) | `32ff8a58edfec8c031f16e340137fd1125729dfce356056d962b37cf965b763e` | 278,377 B |
| `2026-w51-es-de.text.md` | `e14ab61197d1ad95759885606368a7dac511a3fdab5c51f489de118f89018093` | 53,245 B |
| `ABSTRACT.txt` (unchanged from build 4) | `2665923b858ab828cc0b3636330ec77865a4cbdcb1e668e61161cd7ebb3c4cbe` | 378 B |

Fat builds kept in scratch (`fat-print-b5.pdf` 1,561,236 B,
`fat-web-b5.pdf` 415,051 B). Slimming: print jpeg_passthrough (3 images
swapped, A4 150 PPI q80) 302,409 B → font_dedup (3 CJK families merged,
5/8 pages remapped) 259,186 B; web flate_to_jpeg q80 (3 swapped)
278,377 B, no font_dedup on web. Text layer byte-identical fat vs slim
at each step (`cmp` on pdftotext output); print vs web pdftotext
byte-identical, 50,027 bytes (build 4: 50,005; +22 = the two notes).

## 4. Gates re-run on the shipped build-5 artifacts

| Gate | Result |
|---|---|
| run.py | TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / NOSPACE. By level: A2 48 / B1 74 / B2 28. By page: 10/18/18/18/18/18/12/38. MODELO 99 words. P8-keys flow 2518/2560 (build 4: 2502; +16 = one wrapped line). All other flow ends identical to build 4. |
| freeze baseline | 8/8 SVGs byte-identical, core integrity intact. |
| freeze diff | 446 added Latin strings, 14 added CJK (all U+3000). Only p8 page data changed vs build 4; p1–p7 byte-identical. New added strings are the two corrected notes (note 135 wraps to 2 strings) and the changed analysis fragment; all German explanation-layer text. Removed non-CJK: 389 entries / 730 multiplicity / 321 union-distinct — reproduces round 3's count exactly, so the KIT's 386/724 is corrected to 389/730/321 in build 5. |
| p8 extract | 150/150 noted. |
| p8 compare vs core | CLEAN, missing=[], extra_count=0, keydiff=[137, 138] (expected). |
| occlusion audit | Selftest OK (all 6 planted classes fired); 0 flags. |
| boxtitle | 34 titles, 291 body lines, 0 DEFECT, 1 OBSERVE, 1 marginal (same P2 "Märkte" +58.0 px observation as build 4; core +112.0 px). |
| spill sweep | 30 boxes, 77 candidates, 0 SPILL, 77 OBSERVE. Build-4 BREVES fix holds ("bajo la lluvia." inside the box). |
| style check | PASS on the slimmed print PDF — paper #fbfaf6 present; VOL.4/5 counts 0; CJK in visible text 0; badges 138 (A2 42 / B1 71 / B2 25), no mismatches; fills outside palette are raster-image colours. Font minima identical to build 4 (min 10.12 pt on p8, floor 9.75 pt). |
| print vs web PDF text | Byte-identical, 50,027 bytes. |
| checks | `checks_esde_fix5.py` (my run of the es-en adaptation): CHECKS PASS, rc=0. |
| keycheck | `keycheck_esde_fix5.py` (my run, scratch copy): REG 150; printed answers 150, pages 1–8; KEY DIFFS 0; REG vs CORE keys 147/150, diff=[137, 138, 150]; quotes census 0 defective. |
| P8 last baseline | MEASURED from PDF span origins (not flow cursor): item 150 SVG y=2501.56 (build 4: 2485.9), PDF span origin (1111.58, 1876.17) at 10.125 pt (2501.56 × 2025/2700 = 1876.17, consistent). Lowest keys text overall is item 74 at SVG y=2553.7 / PDF 1915.27 pt — 42.3 SVG units (31.7 pt) above the footer rule (SVG 2596 / PDF 1947). Footer text baseline PDF y=1968.0. Visually confirmed on the keys-bottom crop. |
| SVG hashes after gates | Unchanged from post-render build-5 hashes (only p8 differs from build 4: `aeaafdab…`). |
| TO-FILL | 19 occurrences in text.md, verbatim (unchanged). |

## 5. What changed vs build 4 — complete list

- `content8.py:65` — note 135 analysis corrected.
- `content34.py:106` — note 45 analysis corrected.
- `svg/p8-ejercicios.svg` — only SVG changed (all other 7 byte-identical
  to build 4).
- `2026-w51-es-de.text.md` — exactly 2 lines changed (1175, 1355).
- Both PDFs — re-rendered + slimmed (new SHAs, new sizes).
- `WEEKLY-KIT.md` — build 5 measurements, SHAs, SVG hashes, proofread
  record, build-5 scratch listing; removed-string counts corrected to
  389/730/321 (round-3 O1).
- `FIX-LOG.md` — Fix 5 entry.
- Core untouched; no other edition touched; no git commands run; no
  commit, no push, no lint --write, no Discord.

## 6. Incidents

- The build-5 render driver's trap-release failed: its `release()`
  case pattern was written with literal backslash-quotes (`*\"$$\"*`)
  so it never matched the owner pid, and the lock stayed held after a
  clean render (claimed 10:28:06Z, render OK 10:29:25Z, driver rc=0).
  The lock was removed by hand immediately after: owner.txt named the
  driver's own pid 27564, verified dead, no render process running
  anywhere. Noted in WEEKLY-KIT.md so the next driver script writes the
  pattern as `*$$*` (unquoted).
- The first freeze.py runs in the gates script failed with a path error
  (`../production/...` resolved outside the repo from the `weekly-git`
  cwd); re-run with correct absolute paths — baseline 8/8, diff 446/14.
  The failed runs wrote no files and did not affect any gate result.

No git commands were run. No edition file was modified outside the two
source lines, the regenerated SVG/text/PDFs, KIT, FIX-LOG, and this file.

**Verdict: 0 issues (self-proofread — independent proofread of build 5 still required before publish).**
