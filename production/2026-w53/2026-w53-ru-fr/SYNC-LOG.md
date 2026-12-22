# SYNC-LOG — 2026-w53 ru-fr (VOL.10)

Builder sync log. Not published: no insert, commit, push, or index.json change.
Core, other editions, other weeks and weekly-direct untouched.

## Method

- Core copied to edition directory; in the copy only, core proofread files, core
  text files, core PDFs, ru-p8.json and __pycache__ removed. Core itself unmodified.
- Explanation layer inventoried from the ru-en core-vs-edition diff; French written
  natively from the Russian explanation layer / W52 ru-fr precedent, not via English.
- Translation applied by scratch map, not hand-edited sources:
  scratch-fanout-ru-fr/gen_map.py -> map.json -> apply_map.py (two-phase: verify
  every [file, old, new, count] sequentially on in-memory copies, abort writing
  nothing on mismatch, then write). Final map: 255 entries, 321 replacements.
- Source diff vs core (changed diff lines): content12 141, content34 144,
  content56 170, content7 90, content8 110, bslib4 9, svglib 2, render 4
  (measured before final wording fixes; essentially unchanged).
- Russian articles, headlines, stems, options, match lefts/rights, keys, side-box
  bodies/titles, TO-FILL markers, model text and golden quotes frozen verbatim.
  Matching/cloze stems stay Russian; dates in stems not translated.

## Fixes during build

1. Occlusion LINEX on P7 (': VOL.11.'): French error-clinic/disclosure wrapping
   pushed P7 col3 to y=1843.38 across the phrases rule. Clinic notes shortened,
   disclosure to «Aucune vraie lettre : exemples de la rédaction. VOL.11.»;
   col3 then ended y=1759.84. Occlusion re-run: 0 flags.
2. Boxtitle overflows: EN CHIFFRES (over 7.4 px) -> CHIFFRES;
   DANS LA PRESSE (over 19.7 px) -> LA PRESSE;
   CLINIQUE DES ERREURS (over 37.6 px) -> CLINIQUE.
3. .text.md internal grep: standalone French «sans» in «un jour sans travail» x3
   reworded to «un jour chômé»; sources restored from core, map reapplied, rebuilt.
4. P1 badge line at y=452 removed: moth icon overlapped «L'ÉDITION» on the rendered
   card. Top badge and footer already carry TEXTES EN RUSSE / EXPLICATIONS EN FRANÇAIS.
5. French colon/semicolon-before-Cyrillic seams reworded (tight ink on rendered
   cards): «Ne confondez pas — полдень», P5 queries colon -> em dash,
   clinic «Полдень : 12:00, midi. Полночь : 00:00, minuit.»,
   «Le verbe — обещать». Sources restored from core, map reapplied, rebuilt,
   re-rendered; all gates re-run on final SVG.

## Render lock

- Chain: atomic mkdir /home/hatch/workspace/weekly-git/tools/render.lock.d,
  owner.txt written and self-verified, memory gate >= 500 MB, trap releases only
  own lock. render.py -> cards + raw print; jpeg_passthrough; font_dedup;
  webpdf; flate_to_jpeg --quality 80.
- First successful render: claimed 2026-12-22T15:10:57Z avail=2192MB,
  released 15:12:40Z. Second (final, after fixes 4-5): claimed
  2026-12-22T15:22:03Z avail=1752MB, released 15:24:45Z.
- Earlier waits timed out under contention; other owners' locks never touched,
  no stale lock removed (owners had live pids).

## Gate logs (scratch-fanout-ru-fr/)

run5.log, textmd.log, registry.txt, check_core.log, occlusion.log, boxtitle.log,
spill.log, p8.log, freeze-baseline.log, freeze-diff.log, seam.log, render2.log;
QC crops in qc/ (qc-p1-masthead.png, qc-p1-word.png, qc-p5-queries.png,
qc-p7-clinic.png, qc-p8-matchnotes.png; no f-prefix names).

## Result

Final four files and SHA/bytes in WEEKLY-KIT.md. TO-FILL 10 carried verbatim.
Builder self-check only (proofread-round1.md); independent proofread still required.
