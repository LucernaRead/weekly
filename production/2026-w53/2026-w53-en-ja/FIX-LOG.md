# FIX LOG — 2026-w53-en-ja .text.md export (2026-12-22)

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
name, hex colours, `P2 col3 ends`, registry fragments after the
ANSWERS header), 37 content lines in total — the same
cluster already fixed in en-pt / en-nl. Deleting only the 8 named lines
would have left `MODEL words:` and the flow tags in the published file,
so the whole cluster was removed.

## Removed lines (old line number, verbatim)

17. `UnifrakturMaguntia`
27. `#cac8ba`
39. `P1-headline`
147. `#f0eee5`
205. `P1-clocks`
231. `P1-quiz`
265. `P1 saved, exercises so far:`
273. `P2-feature`
325. `#f0eee5`
329. `P2 col3 ends`
335. `#f0eee5`
369. `P2-ex`
559. `P2 saved, exercises so far:`
567. `P3-main`
819. `P3 saved, exercises so far:`
827. `P4-main`
1081. `P4 saved, exercises so far:`
1089. `P5-main`
1337. `P5 saved, exercises so far:`
1345. `P6-main`
1605. `P6 saved, exercises so far:`
1613. `P7-main`
1897. `P7 saved, exercises so far:`
1905. `P8-battery`
2253. `#f0eee5`
2263. `MODEL words:`
2267. `P8-keys`
2269. `page`
2271. `ページ —`
2273. `key`
2275. `note`
2277. `note`
2279. `type`
2281. `間違い直し`
2283. `グラフ読解`
2285. `note`
2287. `P8 saved, TOTAL exercises:`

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
37 content lines + 37 blank separators removed;
2,589 → 2,515 lines; 67,647 → 67,121 B
(−526 B). All other bytes unchanged.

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

- text: 67,121 B
  1279faa2cfa138cfa1de567941f1a08604c870758f284c261e88bd9bb1641152
  (was 67,647 B
  807e2f72253bc43822eba6a24c009ef2ba3db68c4a9a1d2a934653f3923161cb)
- print: 983,824 B
  eab567588af8bbb7a5e0c4267f1accecb78c9123d66bfbb5c67d53bfe7192dcf
  (unchanged, matches WEEKLY-KIT)
- web: 806,755 B
  9ddafa8c6ccd14b43d7dd0f501a627f1cfaca44b8c74ea29d416f8c6c5c6b484
  (unchanged, matches WEEKLY-KIT)
- ABSTRACT: 598 B
  cbe39e17a766c2d3d4ab9f6332faf01519cd0385cec98c0ad4357c5b8f4dbc10
  (unchanged, matches WEEKLY-KIT)

WEEKLY-KIT.md synced to the measured text bytes/SHA. No render was run.

## Correction fix2 2026-12-22 — independent NOT FINAL, 5 groups (coordinator: fix all)

Scope: fix + self-check only. No publish/insert/commit/push, index.json
untouched. Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w53/scratch-fix2-en-ja/` (text-before-fix2.md,
content8.py.before, p8-before.svg, svg-before.sha, run/render/gates
logs, print-raw/web-raw/print-q80, qc/contact-sheet.png +
qc/p8-keys-crop.png).

1. Residual flow tags P3-col3/P4-col3/P5-col3/P6-col3/P7-col3 deleted
   with blank separators (`^P\d+-[a-z0-9-]+$` now 0).
2. Header/answers internal semantics cleaned (en-pt/en-nl form):
   title `# The Lucerna — 英語週刊 VOL.10 (2026年12月28日–2027年1月3日)`; reader line `英語のテキスト、日本語の解説。レベル A2–B2。150問。`; exporter
   preamble (content*.py + registry wording) deleted; answers heading
   `## 答え（8ページ）`.
3. Golden-sentence bare page codes P1/P2/P3/P4/P5/P6/P1/P3 expanded to
   `——本号のNページより。` (N = 1,2,3,4,5,6,1,3, as printed); orphan split
   fragment `——本号の / ページより。` deleted.
4. Cloze standalone `. [` deleted; levels restored to `レベル：145–149 [A2]`.
5. Q150 key in content8.py + .text.md body + answers:
   `open question — see the writing box; model text in the box` →
   `自由記述 — ライティングの枠を参照。モデル文は枠の中です` (note `内容ポイントで採点` kept). Rebuilt (run.py TOTAL 150,
   MODEL 94, P8-keys 2552/2560; P1–P7 SVGs byte-identical, only
   P8 changed) and whole issue re-rendered print/web serially under
   the shared render lock (atomic mkdir + owner.txt self-verified, own
   lock released; 0 waits, available 1,158 MB ≥ 500 MB;
   render.py + webpdf.py + flate_to_jpeg q80 + font_dedup on print).

Text diff old vs new: exactly the five groups above (2,515 → 2,493
lines) — no other line changed.

Gates (self-run): freeze baseline 8/8 byte-identical, core integrity
unchanged; freeze diff reader-layer only (no core article/stem/key
removed); p8.py compare CLEAN, noted 73/150 = core 73, missing=[],
extra_count=0, uncertain=[], keydiff=[150] (the adjudicated
Japanese Q150; all other keys identical); occlusion_audit
selftest OK, 0 flags; boxtitle 29 titles/320 body lines
0 DEFECT/0 OBSERVE; spill 45 boxes/221 candidates 0 SPILL;
style_check rc=0 (8 pages, P8 min 11.25pt, paper #fbfaf6, badges 121
A2 42/B1 57/B2 22, mismatches none); pdf_edge_scan 0 TOUCH/0 NEAR;
pdftotext print vs web byte-identical, 53,681 B each, also
identical to raw print/web; pdfinfo 8 pages 1462.5x2025 pts.
.text.md internal-semantics grep all 0 (flow tags incl. col3, bare
P1–P6, saved,/exercises so far/TOTAL/MODEL words, standalone
serif/sans/middle/end/key/note/type, hex, font names,
registry/registro/реестра, content*.py/.py, 2026-w53/2026-W53,
export/manuscript/scratch/proofread/lint/SOP, Edition/Target:,
open question, `. [` fragment, double-blank runs); golden
attributions 8, numbered answers 150/150 in order, TO-FILL 8.
All 8 cards visually checked (contact sheet) + P8 keys crop: no
overflow/overlap/footer intrusion, Q150 Japanese fits above
the footer.

Four SHA after fix2:
- text: 66,896 B
  0d4bcfffc6405a49423db6e27d0807241b750b0f4137520d8878fd5dd9e7140d
  (was 67,121 B
  1279faa2cfa138cfa1de567941f1a08604c870758f284c261e88bd9bb1641152)
- print: 984,946 B
  3f95f049833eb1e6258ac662cd67d6a855dea0aaae0d0b1a1acab203fd4d5d23
  (was 983,824 B
  eab567588af8bbb7a5e0c4267f1accecb78c9123d66bfbb5c67d53bfe7192dcf)
- web: 808,410 B
  f715a3769f78c7da1a6c36b49e4c047abfde8f902ef45dd26b95796d4457fd79
  (was 806,755 B
  9ddafa8c6ccd14b43d7dd0f501a627f1cfaca44b8c74ea29d416f8c6c5c6b484)
- ABSTRACT: 598 B
  cbe39e17a766c2d3d4ab9f6332faf01519cd0385cec98c0ad4357c5b8f4dbc10
  (unchanged)

Fixer self-check only, not FINAL; a fresh full independent proofread
round is still required (SOP §8.4).
