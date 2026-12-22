# FIX LOG — 2026-w53-en-es .text.md export (2026-12-22)

Scope: export layer only. No print layout change, no PDF re-render, no
publish/insert/commit/push, index.json untouched. Fixer self-check only,
not FINAL; a fresh independent proofread round over the changed .text.md
is still required before FINAL (SOP §8.4).

## Defect

The published .text.md carried the en-family build-log / internal
fragment cluster from the scratch exporter collecting every string
literal. The brief named the 8 build-log lines (`P1`–`P7 saved,
exercises so far:`, `P8 saved, TOTAL exercises:`); the same file also
carried `MODEL words:` and the associated fragments (flow tags, font
name, standalone middle/end, `P2 col3 ends`, registry fragments after the
ANSWERS header), 45 content lines in total — the same
cluster already fixed in en-pt / en-nl. Deleting only the 8 named lines
would have left `MODEL words:` and the flow tags in the published file,
so the whole cluster was removed.

## Removed lines (old line number, verbatim)

11. `middle`
15. `end`
19. `UnifrakturMaguntia`
21. `middle`
25. `middle`
29. `middle`
37. `end`
41. `end`
49. `P1-headline`
201. `end`
215. `P1-clocks`
241. `end`
243. `P1-quiz`
277. `P1 saved, exercises so far:`
285. `P2-feature`
339. `P2 col3 ends`
345. `end`
347. `middle`
349. `middle`
383. `end`
385. `P2-ex`
575. `P2 saved, exercises so far:`
583. `P3-main`
835. `P3 saved, exercises so far:`
843. `P4-main`
1097. `P4 saved, exercises so far:`
1105. `P5-main`
1353. `P5 saved, exercises so far:`
1361. `P6-main`
1621. `P6 saved, exercises so far:`
1629. `P7-main`
1913. `P7 saved, exercises so far:`
1921. `P8-battery`
2279. `MODEL words:`
2283. `P8-keys`
2285. `page`
2287. `— PÁGINA`
2289. `key`
2291. `note`
2293. `note`
2295. `type`
2297. `Corregir el error`
2299. `Lectura de gráfico`
2301. `note`
2303. `P8 saved, TOTAL exercises:`

Each removed line was deleted together with its following blank
separator. Legitimate standalone lines preserved: `page` ×1 (golden
word), the exercise-type labels elsewhere in the file, golden-sentence
source attributions `P1`/`P3` ×2 each, TOC `p.2`–`p.8`.

## Method

Surgical deletions only on the published .text.md (no re-export, no
re-render). The exporter is not in the edition directory (scratch
export_text_fanout.py, since cleaned), so no exporter file was edited;
any regeneration must use AST-context filtering (en-pt/en-nl precedent):
exclude print() literals, registry subscript keys, condition literals and
the P8 answers-printing loop literals, plus flow-tag/font/colour value
filters — otherwise the leak regenerates.

## Diff old vs new

Deletions only, zero additions/changes (verified by sequence diff):
45 content lines + 45 blank separators removed;
2,605 → 2,515 lines; 64,897 → 64,329 B
(−568 B). All other bytes unchanged.

## Whole-file rescan (all 0)

saved, / exercises so far / TOTAL exercises / MODEL words /
FLOW OVERFLOW / TOO WIDE / font names (UnifrakturMaguntia/Newsreader/
Noto Serif/Noto Sans) / hex colours / standalone
serif/sans/middle/end/key/note/type / flow tags
(^P[0-9]-[a-z-]+, ^P[0-9] .*ends).

## No-loss checks (old vs new counts identical)

TO-FILL 8/8; TOC IN THIS ISSUE with p.2–p.8 each ×1; level badges
standalone [A2] 52 / [B1] 64 / [B2] 23; golden attributions P1 ×2,
P3 ×2; numbered answers 150/150; cloze/dialogue stems untouched
(deletions-only diff). ANSWERS header now followed directly by the
answers heading/list.

## Four SHA (recomputed after fix)

- text: 64,329 B
  42d34750ff52cfdab0626305b267520e9775e16d94e2b0f12d639abdb8bdf8f6
  (was 64,897 B
  b244088989b4004b089e63a0cff8533b6cbeb176c581807d85291127b25f0db6)
- print: 814,971 B
  9d6b25584530ab548b202f44438e8fc7f00e76888e45067dab51bc4416e687eb
  (unchanged, matches WEEKLY-KIT)
- web: 365,036 B
  97ec7cf702c746b939b15ce0c591ab1ff9b7b915f9c553720878cd46920f0468
  (unchanged, matches WEEKLY-KIT)
- ABSTRACT: 534 B
  36499f869f640a65cb5d40c6ba76a56ea6007c2427ffd2cf0159087592a7016b
  (unchanged, matches WEEKLY-KIT)

WEEKLY-KIT.md synced to the measured text bytes/SHA. No render was run.

## Fix2 round (2026-12-22, independent correction proofread NOT FINAL, 3 groups)

Scope: fix + self-check only. No insert/commit/push, index.json
untouched. English body frozen. Scratch:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-en-es/`
(text-before-fix2.md, content8.py.before, svg-before.sha, run/render/
webpdf/flate/gate logs, qc/ contact sheet + P8 crop + pdftotext).

1. Flow tags: `P3-col3`/`P4-col3`/`P5-col3`/`P6-col3`/`P7-col3` lines +
   blank separators deleted (pattern `^P\d+-[a-z0-9-]+$`; the earlier
   rescan pattern missed digit-bearing tags).
2. Header/answers preamble cleaned to en-pt/en-nl form: title dropped
   `(2026-W53, …)`; edition-slug line → `Textos en inglés, explicaciones en español. Niveles A2–B2. 150 ejercicios.`; exporter preamble
   deleted with blank separator; answers heading → `## Respuestas (página 8)`.
3. Fragments: standalone `. [` deleted; levels restored to
   `Niveles: 145–149 [A2]` (pdftotext-verified against print); golden tags
   P1/P2/P3/P4/P5/P6/P1/P3 expanded to `—— De la página N de este número.`, orphan pair
   `—— De la página / de este número.` deleted; Q150 key → `sin respuesta única — mira el recuadro; texto modelo en él` in content8.py
   (note kept) and .text.md body + answer 150. Rebuilt (run.py TOTAL
   150, MODEL 94, P8-keys 2552/2560; P1–P7 SVGs byte-identical, only
   P8 changed) and re-rendered serially under the shared render lock
   (atomic mkdir + owner.txt self-verified, available 971 MB
   ≥ 500 MB, own lock released; cards + print raw + webpdf +
   flate_to_jpeg q80 on both PDFs).

Text diff old vs new: exactly the three groups above — no other line
changed (2,515 → 2,495 lines).

Gates (self-run): freeze baseline 8/8 byte-identical, diff
added Latin 329 / added CJK 11 (all U+3000); p8.py compare CLEAN, noted 73/150 = core 73,
missing=[], extra_count=0, uncertain=[], keydiff=[150] (adjudicated
Spanish Q150; all other keys identical); occlusion_audit selftest
OK, 0 flags; boxtitle 29 titles, 237 body lines, 0 DEFECT/0 OBSERVE; spill
45 boxes, 202 candidates, 0 SPILL; pdftotext print vs web byte-identical 51,622 B
each, both PDFs 8 pages 1462.5 x 2025 pts; .text.md
internal-semantics grep all 0 (flow tags incl. col3, saved,/exercises
so far/TOTAL/MODEL words, standalone serif/sans/middle/end/key/note/
type, hex, font names, registry/export/manuscript/proofread/lint/
scratch/content*.py/build source/2026-w53/Edition/Target:/SOP, open
question, `. [` fragment); TO-FILL 8, answers 1–150 complete, golden
attributions 8, TOC p.2–p.8, legitimate standalone `page` ×1, `Corregir el error` ×4, `Lectura de gráfico` ×6,
level badges [A2] 61 / [B1] 69 / [B2] 22; all 8 cards visually
checked, Q150 fits above the footer.

Four SHA after fix2:
- text: 64,214 B
  772222c446ef5bc68fd237ebe5a74ba92400957b91a3d591fd4fbaf7d3eab741
  (was 64,329 B
  42d34750ff52cfdab0626305b267520e9775e16d94e2b0f12d639abdb8bdf8f6)
- print: 815,019 B
  edd1a5f8203e70afca1c9104de65f8094ffdd9f80379c2cbe03760d0130a561c
  (was 814,971 B
  9d6b25584530ab548b202f44438e8fc7f00e76888e45067dab51bc4416e687eb)
- web: 365,073 B
  081646338d043a14827f56d8d53cd9afc78f69dda57bd39cf3e3b51bcc06a70d
  (was 365,036 B
  97ec7cf702c746b939b15ce0c591ab1ff9b7b915f9c553720878cd46920f0468)
- ABSTRACT: 534 B
  36499f869f640a65cb5d40c6ba76a56ea6007c2427ffd2cf0159087592a7016b
  (unchanged)

WEEKLY-KIT.md synced to the measured bytes/SHA. Fixer self-check only,
not FINAL; a fresh full independent proofread round is still required
(SOP §8.4).
