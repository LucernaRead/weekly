# Proofread round 1 (builder self-pass) — W52 es-de, VOL.9

Full read of the exported text (2,018 lines, P1–P8 incl. all 150
answer notes) + all 8 rendered cards viewed full size + dates and
weekdays re-verified with date -d (Europe/Madrid): 21 Mon, 22 Tue,
23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu;
2027-01-01 Fri, 01-05 Tue, 01-06 Wed, 03-22 Mon — all match the
printed weekdays and the German notes (Di./Mi./Do./Fr./Sa./So.).

Checks:
- Spanish core unchanged: core four SHA re-verified against the
  brief; freeze diff added CJK 15 (all U+3000), added Latin strings
  450 (German layer + re-wrapped Spanish); p8 compare CLEAN
  keydiff=[137, 138]; sentences of the week 8/8 (body + P7).
- German layer: glosses match words present in the articles
  (compartir/décimo/corazonada/tocar P1; Nochebuena/pularda/almejas/
  roscón/cabalgata P2; corazonada/presentimiento/trasplantado/
  caseta/musgo P3; parón/jornada/dorsal/agotado/disfrazado P4;
  segunda mano/encuesta/presupuesto/ilusión/colapsar P5; sesión
  constitutiva/mesa de edad/acatar/investidura P6). German number
  formats correct (400.000, 2,87 Mrd., 8,6 %, 42,7 %, 328.000);
  Spanish core formats untouched. Survey figures keep their
  institutions (Milanuncios/Appinio 56 %/70,4 %; Shopfully/YouGov
  42,7 %/177 Euro; OBS 31 %/73 %; OCU +8,6 %).
- Tense/modality sweep of the whole German layer (same class as
  independent round 2 findings 3–4): future kept in 16–20
  (ir a + Infinitiv = ich/du/wir/sie werde(n)), 101 wird gezogen,
  102 ich werde essen, 103 wir werden schreiben; conditional kept
  in 106 me gustaría = ich hätte gern; subjunctive kept in
  109/110 cuando + Subjuntivo, 111 es probable que + Subjuntivo,
  P7 bridge "es probable que / quizá + Subjuntivo = unsicher";
  obligation kept in 140 hay que = man muss; considering modality
  kept in P5 chart and answers 65/128 "56 % erwägen Gebrauchtes"
  (se plantea regalar de segunda mano). No other tense flattening
  or modality strengthening found in answer notes 1–150, glosses,
  bridges, chart labels or furniture.
- TO-FILL 10 spots verbatim (P1×1 P2×2 P3×1 P4×4 P6×2); 29-N
  wording verbatim (proclamation not complete at 14 Dec close, no
  party seats printed as official results, investiture procedure
  only, no official date; answer 91 "14.12.: Proklamation offen").
- Cards P1–P8: no overflow, overlap, footer intrusion or clipped
  German; masthead badge and footers correct (SPANISCHE
  WOCHENZEITUNG VOL.9 / Seite N von 8); images + credits present;
  P8 lowest answer baseline y=2550.38 px, 45.62 px above the
  footer rule.
- Gates: run.py zero warnings TOTAL 150 MODELO 89; occlusion
  0 flags (NEW vs core 0); boxtitle 47 titles / 323 body lines /
  0 DEFECT; spill 38 boxes / 0 SPILL; p8 extract 150/150, compare
  CLEAN keydiff=[137, 138]; style rc=0 (8 pages, badges 138
  mismatch 0, CJK visible 0, P8 min 10.12 pt); pdf_edge_scan
  0 TOUCH / 0 NEAR; pdftotext print = web 52,911 B identical;
  both PDFs 8 pages.

Findings fixed before this pass (see FIX-LOG.md): independent
round 2 findings 1–4 (missing self-proof report, core-copy KIT,
answer 103 tense, answers 65/128 + P5 chart modality) and the
SYNC-LOG keydiff minor. After fixes, source re-run (8/8 SVG
byte-identical), text re-export identical, full re-render, all
gates re-run green and cards re-viewed.

Conclusion: builder self-pass zero remaining findings. Not FINAL —
a fresh full independent proofread round is required.
