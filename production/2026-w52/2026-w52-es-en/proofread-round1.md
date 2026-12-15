# Proofread round 1 (builder self-pass) — W52 es-en, VOL.9

Full read of the exported text (2,033 lines) + all 8 rendered cards
viewed + 150 answer notes checked against stems/articles + dates and
weekdays re-verified with date -d (Europe/Madrid): 21 Mon, 22 Tue,
23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu; 5 Jan Tue,
6 Jan Wed, 22 Mar 2027 Mon — all match the English notes.

Checks:
- Spanish core unchanged: freeze diff added CJK 9 (all U+3000);
  registry level+key diffs only 137/138/150 (translation layer);
  p8 compare CLEAN keydiff=[137,138]; quotes 8/8 body+P7.
- English layer: glosses match words present in the articles
  (compartir/décimo/corazonada/tocar P1; Nochebuena/pularda/almejas/
  roscón/cabalgata P2; corazonada/presentimiento/trasplantado/caseta/
  musgo P3; parón/jornada/dorsal/agotado/disfrazado P4; segunda mano/
  encuesta/presupuesto/ilusión/colapsar P5; sesión constitutiva/mesa
  de edad/acatar/investidura P6). Numbers in English glosses match the
  Spanish figures (400,000/125,000/50,000; 2.87 billion; +8.6/+72/+27/
  −27/−20; 56/42.7/31/73/177/70.4 with survey names kept; 176/350;
  328,000 = 400,000 − 20% of 360,000; 108,000 second prize).
- TO-FILL 10 spots verbatim; 29-N wording verbatim (proclamation not
  complete at 14 Dec close, no party seats as official results,
  investiture procedure only, no official date).
- Cards P1–P8: no overflow, overlap, footer intrusion or clipped
  English; masthead badge and footers correct; P8 entry 150 clear of
  the footer rule. P3 matching line a. ends close to the Q42 chip but
  does not touch it (occlusion 0 flags).
- Gates: run.py zero warnings TOTAL 150; occlusion 0; boxtitle
  0 DEFECT; spill 0; style rc=0; edge 0 TOUCH/NEAR; pdftotext
  print=web 54,956 B identical; checks.py PASS.

Findings fixed during build (see FIX-LOG.md): P1 FLOW OVERFLOW from
longer English glosses; five boxtitle DEFECTs from wider English box
titles. After fixes, full gate set re-run green and cards re-viewed.

Conclusion: builder self-pass zero remaining findings. Not FINAL —
independent proofread required.
