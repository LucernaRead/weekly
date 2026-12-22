# FIX LOG — 2026-w53-en-pt .text.md export (2026-12-22)

Scope: export layer only. No print layout change, no PDF re-render, no
publish/insert/commit. Fixes the 2 defect clusters in
proofread-round2-independent.md (NOT FINAL).

## Defects closed
1. Old .text.md line 307: standalone `P2 col3 ends` (print() literal,
   content12.py:204) between "AND YOU?" and "SAY IT: HAPPY NEW YEAR!".
   Deleted by re-export; context now reads AND YOU? → SAY IT directly.
2. Old .text.md lines 2205–2221: registry fragments after the ANSWERS
   header, standalone in order: `page`, `— Página`, `key`, `note`,
   `note`, `type`, `Corrigir o erro`, `Leitura de gráfico`, `note`
   (P8 answer-printing condition, content8.py:143–149). Deleted by
   re-export; ANSWERS header now followed directly by "## Respostas".

## Method
Extended the scratch exporter
(/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fanout-en-pt/export_text.py;
pre-fix copy export_text.py.before-fix, pre-fix text text-before-fix.md)
with AST-context filtering instead of value filtering, because `page`,
`Corrigir o erro` and `Leitura de gráfico` also occur as legitimate
standalone reader lines (golden-sentence word; exercise type labels):
- all string literals inside print() calls excluded (build log);
- registry subscript keys e["page"]/e["key"]/e["note"]/e["type"] excluded;
- condition (If/While/IfExp test) string literals excluded;
- every literal in the P8 answers-printing `for … in groupby(REG)` loop
  excluded (printed answers export from registry.json instead);
- flow-tag regex extended: `^P\d+ (col\d+ )?ends$`, `^P\d+ .*ends$`.
Then clean re-export with the tools venv python. Exporter output:
bytes 63723, registry 150, 8 golden sentences ×2, TO-FILL markers 8,
answers list 150 lines.

## Diff old vs new (line by line)
Exactly two hunks, deletions only, no additions or changes:
- @@ -304,8 +304,6 @@: `-P2 col3 ends` + its blank separator.
- @@ -2202,24 +2200,6 @@: the 9 registry fragment lines above, each +
  its blank separator.
Total: 10 content lines + 10 blank lines removed; 2,523 → 2,503 lines;
63,823 → 63,723 B (−100 B). Legitimate standalone lines preserved:
`page` ×1 (line 1679), `Corrigir o erro` ×4, `Leitura de gráfico` ×6.

## Whole-file rescan (all 0)
flow variants (col3 ends / ^P[0-9]+ .*ends$ / ^P[0-9]+-[a-z] /
^middle$ / ^end$); registry field standalone (^key$ / ^note$ / ^type$ /
^— Página$); print-literal leaks (every print() literal in
content*.py/bslib4.py/run.py: standalone and substring counts 0,
incl. P2 col3 ends, saved…/TOTAL/MODEL words:/ALL DONE);
internal semantics (saved, / exercises so far / TOTAL exercises /
MODEL words / FLOW OVERFLOW / TOO WIDE / content*.py / any .py /
font names Newsreader/Unifraktur/Noto Serif/Noto Sans / hex colours
#[0-9a-fA-F]{6} / ^serif$ / ^sans$ / SOP/proofread/lint/scratch).
Note: `page`/`Corrigir o erro`/`Leitura de gráfico` standalone counts
are 1/4/6 — the legitimate reader lines above, not registry fragments
(before fix: 2/5/7).

## Four SHA (recomputed after fix)
- text: 63,723 B
  a7525717afd5a37b614f6944fd4a46a5fe27cc4dcf4de2128039f3473aa9c413
  (was 63,823 B
  2e4f991610b1344054e6a6b1893d90e7ad7596bd773c38a3be52eb3c2cfa1993)
- print: 817,366 B
  9438f20fd1e65a7eb6b6e493ded88c788f8885baab616a946217cd16653fd720
  (unchanged)
- web: 367,403 B
  c9156d44b96217abc7a6cd05149841ac300368d30cb9bbfee8ae42da5dff8cd8
  (unchanged)
- ABSTRACT: 628 B
  fefe8addf33dfbe12a44c48abcd3a0d2556d8d65e43d85810a65eaa89c1296ad
  (unchanged)

WEEKLY-KIT.md synced to the measured text bytes/SHA and the corrected
export-cleanliness record. A fresh independent proofread round over the
changed .text.md is still required before FINAL; nothing published.
