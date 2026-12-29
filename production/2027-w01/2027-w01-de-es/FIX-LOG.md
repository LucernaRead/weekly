# FIX-LOG — 2027-w01-de-es (round2 independent NOT FINAL, 4 issues)

Core layer untouched (core-de text 1da8cb8ec410f05b2cb570114b047eb148cfd18da2f470ed91324ae9fb4e0b90 re-verified).
Spanish layer only; same-class sweep across all content*.py + ABSTRACT + verify.py.

1. ABSTRACT: «el nueve dardos perfecto» → «el nueve perfecto de Schindler».
   Sweep: remaining «nueve dardos perfectos» (P4/P8 answer notes) is correct plural, kept.
2. P1 strap «TRES PAÍSES TIENEN FIESTA» → «EN TRES LÄNDER ES FESTIVO» (verify.py synced).
   P1 word-of-week + P7 NOCH EIN WORT: «en todos los países» → «en los dieciséis Länder».
   Sweep: no other países/fiesta mistranslation (fiesta only in «víspera de una fiesta», correct).
3. P7 intro rewritten: «Las lecciones, los ejemplos, los ejercicios y las cartas están en
   alemán; las explicaciones, en español, breves y sencillas, al nivel de cada columna.»
4. Register unified to tú (instruction layer already tú: Completa/Lee/Decide/corrígelos…):
   all four boxes P2/P3/P4/P5 «¿Y usted?» → «¿Y tú?» with verb/possessive agreement
   (Participas/Tienes/Comes/vas/Verás/Viste/Aguantas, tu escuela/tu propósito/tu plan,
   ¡Escribe dos frases en alemán!). Sweep: no usted/Escriba/usted-imperative left in the
   Spanish layer; German core «UND SIE?» heads and P8 «Beginnen Sie…» stems are core, untouched.

## Rebuild + gates (all pass)
- run.py TOTAL 150, zero FLOW OVERFLOW/HEAD TOO WIDE/warnings; dump_reg.py text 45,133 B.
- verify.py rc=0: numbering 1–150 continuous, SVGs deterministic, verbatim 8/8 ≥2×,
  no real CJK, footer/pageline 8/8, P1 edition line width 1153.1 ≤ 1774, MUSTER 100,
  P8 min font 9.75 pt, TO-FILL 18.
- occlusion_audit svg/: selftest OK, 0 flags. boxtitle_check: 28 titles, 225 lines, 0/0/0.
  spill_sweep: 32 boxes, 0 SPILL / 81 OBSERVE. p8 compare: CLEAN 150/150, missing=[],
  extra=0, keydiff=[150]. freeze diff: added CJK 4× U+3000 only, 371 added Latin strings.
- Render under tools/render.lock.d (avail 2,045,696 kB ≥ 500 MB at claim, own lock released):
  render.py → webpdf.py → flate_to_jpeg q80 both PDFs.
- pdftotext print vs web byte-identical (46,202 B), TO-FILL 18 in print text; both PDFs
  8 pages, 1462.5×2025 pt; web fonts embedded/subset/unicode. Cards P1/P5/P7 viewed:
  strap, gloss, tú box and P7 intro clean, no overflow/overlap/footer intrusion.

## New four SHA256 (supersede KIT/dispatch)
- 2027-w01-de-es.text.md — 45,133 B — aac70041d4e70530f406d1c49915209dc97a0edf6cba86ada942c6ca5374cabb
- Die-Lucerna-VOL11-de-es.pdf — 644,440 B — aead5d8cc555d3fef1c24580f6e3284200f8eb7257b026a2b39d6cb20a864127
- Die-Lucerna-VOL11-de-es.web.pdf — 357,693 B — 68e31443a3d0712d98ae74bf8ca20bfd7561f38e350db460b77b456314e06b82
- ABSTRACT.txt — 486 B — b4d64786044448d41fc0017e5e02539372745a9c9e5b6554b39c01bc1f25c6fc

Not published: no insert/commit/push, index.json untouched. Awaiting independent re-proofread.
