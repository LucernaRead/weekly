# Fix round 3 — 2026-w53-de-es (Die Lucerna VOL.10)

Fixer round, 2026-12-21. Input: proofread-round2-independent.md
(NOT FINAL, 1 defect class / 21 places) + coordinator adjudication.
Four pre-fix SHA recomputed before touching anything, all matched the
dispatch exactly (text 45,274 B d49b4320…, print 648,123 B
03e2242c…, web 334,366 B e346126f…, ABSTRACT 434 B dd20359c…).

## Changes (22 replacements, count-asserted Python replace, verify-then-write)

Spanish register unified to tú; German core layer untouched.

19 exercise-block instructions usted→tú:
- content12.py (4): P1 BLITZQUIZ "Lea la portada y elija…" →
  "Lee la portada y elige…"; P2 A "Complete las fechas…" →
  "Completa…"; P2 B "Calcule con las cifras…" → "Calcula…";
  P2 C "Elija la respuesta correcta." → "Elige…".
- content34.py (7): P3 A "Decida:" → "Decide:"; P3 B "Complete con
  las palabras del recuadro." → "Completa…"; P3 C "Elija…" →
  "Elige…"; P3 D "¡Ordene las palabras!" → "¡Ordena…!"; P4 A "Lea el
  artículo de la página 4 y elija…" → "Lee… y elige…"; P4 C
  "Complete con el comparativo…" → "Completa…"; P4 D "Lea el
  calendario de arriba y elija…" → "Lee… y elige…".
- content56.py (8): P5 A "Lea otra vez con calma… elija después…" →
  "Lee… elige después…"; P5 B + P6 D "Complete con las palabras del
  recuadro." → "Completa…" (×2); P5 C "Reescriba las frases con
  „nicht“. Fíjese en la posición…" → "Reescribe… Fíjate…"; P5 D
  "Decida:" → "Decide:"; P6 A "Lea el gráfico de arriba y elija…" →
  "Lee… y elige…"; P6 B "Lea el artículo de la página 6 y elija…" →
  "Lee… y elige…"; P6 C "Complete con la forma correcta…" →
  "Completa…".

Plus:
- content7.py P7 FEHLERKLINIK intro: "corríjalos primero usted y
  compare después" → "corrígelos primero tú y luego compara".
- ABSTRACT.txt: "aprenda alemán leyendo" → "aprende alemán leyendo".
- content7.py P7 DER WERKZEUGKASTEN: "zwischen den Jahren = los días
  después de Navidad" → "zwischen den Jahren = los días entre
  Navidad y Año Nuevo". Same 2-line wrap; P7 col3 still ends
  y=1484.0, no layout give-back needed, German core untouched.

Kept unchanged per adjudication:
- Four "¿Y usted? … ¡Escriba dos frases en alemán!" boxes (P2/P3/P4/P5,
  mirror German UND SIE? Sie-form).
- P3 "die Kreide — se escribe con ella en la puerta".
- P7 clinic "sinken significa: bajar. steigen significa: subir."
- Nothing else changed.

## Rebuild

run.py (TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE / BOX warnings;
P7 col3 ends 1484.0) → dump_reg.py (REG 150, text.md 45,276 B) →
render.py under render.lock.d (atomic mkdir, owner w53-de-es-fix3,
claimed 2026-12-21T16:57:52Z, MemAvailable 778,220 kB ≥500 MB gate,
released after own-marker check 16:58:55Z) → webpdf.py →
flate_to_jpeg.py --quality 80 on both PDFs (print fat 3,523,306 →
648,113 B; web raw 944,075 → 334,347 B). One edition per process.
Logs: scratch gates-round3/.

## New four SHA-256

- `2026-w53-de-es.text.md` — 45,276 B —
  `5083bff3322fb60feb627d52781e768a1b091887c2f05ad16b4d37623fa222c0`
- `Die-Lucerna-VOL10-de-es.pdf` (print, q80) — 648,113 B —
  `bb08be93ee00f3640f14ed56e0d5fb03157341d914e8bf153b7ef3bcce1d5bd9`
- `Die-Lucerna-VOL10-de-es.web.pdf` (web, q80) — 334,347 B —
  `0cea61773934e2b3c6eb2660826c2a0546b7e4d767456cb2a47be38b81f30672`
- `ABSTRACT.txt` — 434 B —
  `e5a03a6366837126bdf06b617169dac505bb285d742e0d4dd1852d578a6e6ad6`

WEEKLY-KIT.md updated (SHA block, measurements, fix record).
No git, no publish, index.json untouched, no other edition/core touched.
Not FINAL: fresh full independent proofread round still required (SOP §8.4).
