# SYNC-LOG — 2027-w01 ru-fr (VOL.11)

Builder sync log. Not published: no insert, commit, push, or index.json change.
Core, other editions, other weeks and weekly-direct untouched.

## Method

- Core copied to edition directory; in the copy only, core proofread files, core
  text files, core PDFs and __pycache__ removed. Core itself unmodified
  (four SHA re-verified at start and end).
- Explanation layer inventoried from the W53 core-ru vs ru-fr diff; French written
  natively from the Russian explanation layer / W53 ru-fr precedent, not via English.
- Translation applied by scratch map, not hand-edited sources:
  scratch-fanout-ru-fr/gen_map.py -> map.json -> apply_map.py (two-phase: verify
  every [file, old, new, count] sequentially on in-memory copies, abort writing
  nothing on mismatch, then write). Final map: 270 entries, 342 replacements.
- Source diff vs core (changed diff lines): content12 140, content34 142,
  content56 160, content7 90, content8 110, bslib4 10, svglib 2, render 4.
- Russian articles, headlines, stems, options, match lefts/rights, keys, side-box
  bodies/titles, TO-FILL markers, model text and golden quotes frozen verbatim.
  Matching/cloze stems stay Russian; dates in stems not translated.
- Trend file hidden_files/w01/trend-ru.md already existed from the core build;
  reused as-is, not rewritten.

## Fixes during build

1. Occlusion LINEX on P1 («après Noël.»): the French word-box line
   «Ne confondez pas — Святки, ce sont les jours après Noël.» wrapped onto the
   rule at y=1856. Shortened to «Ne confondez pas — Святки : après Noël.»;
   sources restored from core, map regenerated and reapplied, rebuilt;
   occlusion re-run: 0 flags.

## Render lock

- Chain: atomic mkdir /home/hatch/workspace/weekly-git/tools/render.lock.d,
  owner.txt written and self-verified, memory gate >= 500 MB, trap releases only
  own lock. render.py -> cards + raw print; jpeg_passthrough; font_dedup;
  webpdf; flate_to_jpeg --quality 80.
- Long contention: several live holders in turn, then a dead-owner lock
  (fr-de-52466, owner file 2026-12-28T13:01:23Z, pid dead) held the pool until
  the 30-minute stale rule cleared it at ~13:31Z. This builder claimed the lock
  13:31:59Z avail=541MB and rendered rc 0. During rendering another waiter
  changed the lock owner file; this builder's trap saw the owner change and
  correctly did not release a lock it no longer owned. No other lock was
  removed by this builder before the stale rule applied.

Note: during the render-lock wait the edition copy's ru_textmd.py exporter
headings were localized («Diagramme (roubles par mois)», «Corrigé», as in
sibling editions); text.md was re-exported afterwards so source and
deliverable match (66,620 B, SHA in WEEKLY-KIT.md).

## Gate logs (scratch-fanout-ru-fr/)

run2.log, textmd.log, registry.txt, registry-core.txt, check_core.log,
occlusion.log, boxtitle.log, spill.log, p8.log, freeze-baseline.log,
freeze-diff.log, seam.log, render.log; QC crops in qc/ (qc-p1-masthead.png,
qc-p7-clinic.png, qc-p8-seam.png; no f-prefix names).

## Result

Final four files and SHA/bytes in WEEKLY-KIT.md. TO-FILL 6 carried verbatim.
Builder self-check only (proofread-round1.md); independent proofread still required.
