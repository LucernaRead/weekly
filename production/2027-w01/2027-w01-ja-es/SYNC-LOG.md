# SYNC-LOG — 2027-w01-ja-es

- 2026-12-28: core-ja four SHA verified on disk against dispatch
  values (text 38,971 B 1848326c…, print 925,848 B 9f836cfc…,
  web 1,777,119 B cc4471b8…, ABSTRACT 313 B ee445ebe…) — exact
  match; round3 zero new findings, NOT FINAL only for 7 TO-FILL.
  Core not modified.
- Edition dir created; copied from core only sources/assets
  (bslib4.py svglib.py content12.py content34.py content56.py
  content7.py content8.py dump_reg.py ja-core-checks.py render.py
  run.py textmd.py + assets/; svg/ cards/ created empty). Core
  PDFs/text/ABSTRACT/proofread files not copied.
- Spanish layer via count-verified map (223 entries, 475
  replacements, 0 zero-count, two-phase verify-then-write).
  Conventions from W53 ja-es: exercise types completa / opción
  múltiple / relacionar / construye una frase / verdadero o falso /
  cloze / Traduce / Redacción; gloss prefix "Nota — "; footer
  "Lucerna SEMANARIO JAPONÉS VOL.11 Texto en japonés Explicaciones
  en español"; "Página {n} de {total}"; P8 headers "— Página {pg} —".
  Layer markers off (mark_reader/seg_* identity overrides appended
  in bslib4.py); svglib closing-bracket squeeze ported from W53.
- Fix cycles (each recopied sources + re-applied map): P4 FLOW
  OVERFLOW (gloss shortened, gap=0 ×2); strict-CJK +1 U+3000 on P7
  (ASCII separator in A2 gloss); boxtitle DEFECT P7 frame title
  +52.8 px (shortened to "Estructura"). Final gates all green.
- Render lock: three claim loops timed out under contention
  (holders fr-de, ja-de, ko-ja, de-es; no lock touched); final
  claim 2026-12-28T14:40:20Z with 0.25 s tight polling
  (MemAvailable 768 MB; before webpdf 1721 MB), released
  14:55:51Z, own lock only. One service restart interrupted a
  gate/diff run; re-run completed, no partial artifacts kept.
- 7 TO-FILL markers preserved verbatim, none filled.
- Not published: no insert, no commit, no push, no index.json
  change, no git operations. Ready for independent proofread;
  publication still blocked on post-event TO-FILL fill sweep.
