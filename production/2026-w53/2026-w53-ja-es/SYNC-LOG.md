# SYNC-LOG — 2026-w53-ja-es

- 2026-12-21: core-ja four SHA verified on disk against dispatch values
  (text 37,106 B 17b32f17…, print 916,662 B bbc51212…, web 1,764,869 B
  9ca82918…, ABSTRACT 302 B 64f5c5a1…) — exact match. Core not modified.
- Edition dir created; copied from core only sources/assets/cards/svg
  (bslib4.py svglib.py content12.py content34.py content56.py content7.py
  content8.py dump_reg.py ja-core-checks.py render.py run.py textmd.py +
  assets/ cards/ svg/). Core PDFs/text/ABSTRACT/proofread files not copied.
- Spanish layer via count-verified map (231 entries, 472 replacements,
  0 zero-count, two-phase verify-then-write). Conventions from W52 ja-es:
  exercise types completa / opción múltiple / relacionar / construye una
  frase / verdadero o falso / cloze / Traduce / Redacción; gloss prefix
  "Nota — "; footer "Lucerna SEMANARIO JAPONÉS VOL.10 Texto en japonés
  Explicaciones en español" (first separator ASCII space so added CJK = 0;
  W52 used U+3000 there); "Página {n} de {total}"; P8 headers "— Página {pg} —".
- Strict-CJK fixes: footer separator count, P3 note without 「天城越え」,
  P7 note "Yosoku: estimación de futuro". Result: added CJK = 0.
- Numerals in Spanish notes kept exactly as printed in core to match keys.
- Gloss wrap fixes after viewing cards: P2 参拝者 visitante → fieles
  (初売り no longer split); P5 相場 referencia → cantidad habitual
  (忌み数/使い道 no longer split).
- Render lock: first render claimed 2026-12-21T13:45:27Z, released
  13:49:10Z (MemAvailable 2843 MB). Final render claimed 14:43:16Z,
  released 14:52:43Z (MemAvailable 1547 MB; before webpdf 1728 MB).
  Atomic mkdir claim, owner.txt verified self before rendering, only own
  lock released. One claim loop was killed by a service restart before
  claiming; restarted and completed.
- 6 TO-FILL markers preserved verbatim, none filled.
- Not published: no insert, no commit, no push, no index.json change,
  no git operations. Ready for independent proofread; publication still
  blocked on post-event TO-FILL fill sweep.
