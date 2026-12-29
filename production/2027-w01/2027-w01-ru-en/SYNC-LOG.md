# SYNC-LOG — 2027-w01 ru-en (VOL.11)

Builder sync log. Not published: no insert, commit, push, or index.json change.
Core, other editions, other weeks and weekly-direct untouched.

## Method

- Core copied to edition directory by the first builder; core itself unmodified
  (four SHA re-verified on resume, matched dispatch/core KIT).
- Explanation layer translated to English throughout; Russian articles, headlines,
  stems, options, match lefts/rights, keys, side-box bodies/titles, TO-FILL markers,
  model text and golden quotes frozen verbatim.
- Translation applied by scratch map, not hand-edited sources:
  scratch-fanout-ru-en/gen_map.py -> map.json -> apply_map.py (two-phase: verify
  every entry on in-memory copies, abort writing nothing on mismatch, then write).
  Final map: 274 entries, 459 replacements.
- Source diff vs core (changed diff lines): content12 140, content34 144,
  content56 170, content7 90, content8 110, bslib4 9, svglib 2, render 4,
  ru_textmd 0.
- Trend file hidden_files/w01/trend-ru.md already existed from the core build;
  reused as-is, not rewritten.

## Resume (2026-12-28)

First builder finished translation/build/gates/text.md/ABSTRACT but hit
LOCK TIMEOUT on three render attempts (render2/3.log), leaving no PDFs, KIT,
SYNC-LOG or proofread file, and stale core cards. Resume builder:
re-ran run.py (TOTAL 150, zero warnings), dump_reg, ru_textmd export and all
SVG gates (check_core, occlusion, boxtitle, spill, p8 compare, freeze diff)
on the final sources — all clean, identical results — then rendered.

## Fixes during build

1. Occlusion LINEX on P1 («Christmas.») in the first builder's run: word-box
   English line shortened to «Not to confuse: Святки come after Christmas.»;
   occlusion re-run: 0 flags.
2. Web flate q80 render diff max 0.000533 exceeded the 0.0005 gate; re-flated
   the same web-raw.pdf at q88 under the render lock: max 0.000274,
   pdftotext byte-identical to print (61,281 B).

## Render lock

- Chain: atomic mkdir /home/hatch/workspace/weekly-git/tools/render.lock.d,
  owner.txt written and self-verified, memory gate >= 500 MB, trap releases
  only own lock (owner re-checked before removal). render.py -> cards + raw
  print; jpeg_passthrough; font_dedup; webpdf; flate_to_jpeg.
- Claimed 2026-12-28T15:29:39Z avail=1474MB after tight 0.2 s polling
  (2 s polling lost repeatedly to other waiters); chain rc 0, own lock released.
  Re-flate claimed separately 15:34:12Z avail=2350MB, own lock released.
  No other lock was touched.

## Gate logs (scratch-fanout-ru-en/)

run-final.log, textmd-final.log, registry-final.txt, registry-core.txt,
check-final.log, occlusion-final.log, boxtitle-final.log, spill-final.log,
p8-final.log, freeze-baseline.log, freeze-diff-final.log, render-final.log.

## Result

Final four files and SHA/bytes in WEEKLY-KIT.md. TO-FILL 6 carried verbatim.
Builder self-check only (proofread-round1.md); independent proofread still required.
