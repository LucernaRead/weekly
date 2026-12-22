# FIX LOG — 2026-w53-en-ru .text.md export (2026-12-22)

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
2287. `— Страница`
2289. `key`
2291. `note`
2293. `note`
2295. `type`
2297. `Исправьте ошибку`
2299. `Чтение таблицы`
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
2,605 → 2,515 lines; 74,495 → 73,896 B
(−599 B). All other bytes unchanged.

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

- text: 73,896 B
  adc747804e878df048b5b76c8f6ead8587416947fcbb30c13502f6794f3bfa80
  (was 74,495 B
  d233e841887413b1e75897573d4f7f11af96b5a0c843ac03a5ebbb9a76a3851a)
- print: 988,567 B
  e797753f8e69e20a0d04fc9993373d7949c2cf120c8d65d6a8ae0e5dc8474e84
  (unchanged, matches WEEKLY-KIT)
- web: 610,443 B
  f47fb58ad6b31997119c747abe26be313053224fd93cc074f81a666422242d0d
  (unchanged, matches WEEKLY-KIT)
- ABSTRACT: 879 B
  192558eb920ddb53bb7bdc9bf5486fed150c21908bed8b77a71fee096dca1453
  (unchanged, matches WEEKLY-KIT)

WEEKLY-KIT.md synced to the measured text bytes/SHA. No render was run.

## Correction fix2 2026-12-22 — independent NOT FINAL, 5 groups (coordinator: fix all)

Scope: fix + self-check only. No publish/insert/commit/push, index.json
untouched. Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-en-ru/` (text-before-fix2.md,
content8.py.before, p8-before.svg, svg-before.sha, run/render/gates
logs, print-raw/web-raw/print-q80, qc/contact-sheet.png +
qc/p8-keys-crop.png).

1. Residual flow tags P3-col3/P4-col3/P5-col3/P6-col3/P7-col3 deleted
   with blank separators (`^P\d+-[a-z0-9-]+$` now 0).
2. Header/answers internal semantics cleaned (en-pt/en-nl form):
   title `# The Lucerna — Английский еженедельник VOL.10 (28 декабря 2026 — 3 января 2027)`; reader line `Тексты на английском, пояснения на русском. Уровни A2–B2. 150 упражнений.`; exporter
   preamble (content*.py + registry wording) deleted; answers heading
   `## Ответы (страница 8)`.
3. Golden-sentence bare page codes P1/P2/P3/P4/P5/P6/P1/P3 expanded to
   `—— Со страницы N этого выпуска.` (N = 1,2,3,4,5,6,1,3, as printed); orphan split
   fragment `—— Со страницы / этого выпуска.` deleted.
4. Cloze standalone `. [` deleted; levels restored to `Уровни: 145–149 [A2]`.
5. Q150 key in content8.py + .text.md body + answers:
   `open question — see the writing box; model text in the box` →
   `открытый вопрос — см. блок письменной работы; модельный текст в блоке` (note `по содержанию` kept). Rebuilt (run.py TOTAL 150,
   MODEL 94, P8-keys 2532/2560; P1–P7 SVGs byte-identical, only
   P8 changed) and whole issue re-rendered print/web serially under
   the shared render lock (atomic mkdir + owner.txt self-verified, own
   lock released; 0 waits, available 1,044 MB ≥ 500 MB;
   render.py + webpdf.py + flate_to_jpeg q80 + font_dedup on print).

Text diff old vs new: exactly the five groups above (2,515 → 2,495
lines) — no other line changed.

Gates (self-run): freeze baseline 8/8 byte-identical, core integrity
unchanged; freeze diff reader-layer only (no core article/stem/key
removed); p8.py compare CLEAN, noted 73/150 = core 73, missing=[],
extra_count=0, uncertain=[], keydiff=[150] (the adjudicated
Russian Q150; all other keys identical); occlusion_audit
selftest OK, 0 flags; boxtitle 29 titles/285 body lines
0 DEFECT/0 OBSERVE; spill 45 boxes/209 candidates 0 SPILL;
style_check rc=0 (8 pages, P8 min 11.25pt, paper #fbfaf6, badges 121
A2 42/B1 57/B2 22, mismatches none); pdf_edge_scan 0 TOUCH/0 NEAR;
pdftotext print vs web byte-identical, 56,455 B each, also
identical to raw print/web; pdfinfo 8 pages 1462.5x2025 pts.
.text.md internal-semantics grep all 0 (flow tags incl. col3, bare
P1–P6, saved,/exercises so far/TOTAL/MODEL words, standalone
serif/sans/middle/end/key/note/type, hex, font names,
registry/registro/реестра, content*.py/.py, 2026-w53/2026-W53,
export/manuscript/scratch/proofread/lint/SOP, Edition/Target:,
open question, `. [` fragment, double-blank runs); golden
attributions 8, numbered answers 150/150 in order, TO-FILL 8.
All 8 cards visually checked (contact sheet) + P8 keys crop: no
overflow/overlap/footer intrusion, Q150 Russian fits above
the footer.

Four SHA after fix2:
- text: 73,849 B
  4d1e37ea7c8dba308a22100a8ecaf5cd804a68ac3577431e4ac05ffdb393e856
  (was 73,896 B
  adc747804e878df048b5b76c8f6ead8587416947fcbb30c13502f6794f3bfa80)
- print: 988,474 B
  8b83783a935620473c7c6ea750dc6469b8d2c2d7747d53ef05ac8f19fa1a5bf0
  (was 988,567 B
  e797753f8e69e20a0d04fc9993373d7949c2cf120c8d65d6a8ae0e5dc8474e84)
- web: 610,373 B
  3e3487e2fc7487a55b870ba41b5908344743597717a5aacf59b47eba64ff5481
  (was 610,443 B
  f47fb58ad6b31997119c747abe26be313053224fd93cc074f81a666422242d0d)
- ABSTRACT: 879 B
  192558eb920ddb53bb7bdc9bf5486fed150c21908bed8b77a71fee096dca1453
  (unchanged)

Fixer self-check only, not FINAL; a fresh full independent proofread
round is still required (SOP §8.4).
