# Proofread round 4 (independent) — 2026-w52-ko-es
Verdict: FINAL (zero findings; round-3 three fix groups all verified in place)
Scope: SOP+AGENTS+brief read; Spanish layer read in full vs core-ko (text.md, all 150 P8 notes, ABSTRACT, golden phrases, And-you/teaser/PARA SEGUIR); 150 keys re-checked; 8 cards inspected; gates self-run. Read-only except this report; no insert/commit/push.
## Round-3 fixes verified
1. text.md line 1 «# Lucerna Semanario coreano VOL.9 — Navidad · Gayo
   Daejeon · Dongji»; 560 items (570 blocks − title/Slug/8 Page stubs,
   family-wide), TO-FILL 7, box titles/answers heading/exercise labels
   all Spanish (Ejercicios/Completar/Traducir/Respuestas…), no English
   residue beyond family Slug/Page stubs and song titles.
2. Q90 «7–12 años: tasa de sospechosos 125,9/1.000 pacientes
   ambulatorios, la más alta.» Same-class scan clean: Q89/Q95/Q127
   54,1/1.000 pacientes ambulatorios; Q96 trend, no figure; Q92 77,3 %,
   Q100 65,6 % < 77,3 %, Q88 68,4 % de los ingresados; gloss 접종률
   tasa de vacunación. Spanish formats (1.738/54,1/68,4 %/1.000 wones)
   throughout Spanish layer; Korean core keeps 1,738/54.1/68.4%.
3. KIT measured values all re-verified: boxtitle 974, spill 373, freeze
   CJK 139/Latin 483, pdftotext 52,717 B, P8 keys y=2502, raster diffs;
   old values 969/378/471/52,060/«54.1 por cada» absent from KIT;
   FIX-LOG round-3 record present and accurate.
## Verified clean (full zero-problem round)
- Four SHA recomputed = claim: text ed2c2dcc… 40,744 B; print
  50956c8d… 595,787 B; web q80 26f41aa8… 1,201,521 B; ABSTRACT
  903b7714… 530 B single-line Spanish, no ASCII quotes. Core-ko four
  SHA unchanged cd5d8747/13fff154/ac66fdc6/491789d0. Both PDFs 8 pp.
- Gates self-run: freeze added CJK 139 (P7 21+P8 118 Hangul quoted in
  Spanish notes) Han 0 Latin 483; p8 CLEAN 150/150 missing=[] extra=0
  uncertain=[] keydiff=[137,138,139] (Spanish keys, correct; Q140
  Korean key); occlusion selftest 6 classes, exit 0, 0 flags; boxtitle
  102/974 0/0/0; spill 52 boxes 0 SPILL/373 OBSERVE.
- pdftotext print=web byte-identical 52,717 B, TO-FILL 7 in both;
  pdffonts Newsreader+Unifraktur+Noto Serif/Sans CJK KR only, no SC.
- Spanish layer native, no contradiction/added fact, no dropped
  qualifier (scope/denominator/modality/total/deadline/month);
  연휴 = días libres seguidos everywhere incl. ABSTRACT/golden/Q140,
  no «puente»; 30주년 = 30.º aniversario; flu headline subject and
  «el mayor desde el pico de ene. de 2020» consistent; primera vez
  scoped to two nights; vacaciones de invierno; 시상식 gala de premios.
- P7 reader-letter disclosure complete (editorial example, no real
  letters, best p.8 writing not received, carried to VOL.10, new
  theme in VOL.10 teaser); tú consistent throughout (¿Y tú?/Consulta/
  busca/Lee/elige/Escríbenos; no usted forms).
- Cards p1–p8 individually: badge split around moth clean, footers
  «Página n de 8» + pairing correct, images/credits match, no
  overflow/overlap/footer strike/box-edge ink, Q90 note wraps 2 lines
  clear. Weekdays verified (12-22 Tue…12-25 Fri, 2027-01-01 Fri).
- Web q80 raster claim (mean 0.000067) is raw-vs-q80 within the web build, not reproducible from shipped files; print-vs-web raster spot-check mean 0.0034 (image/font-dedup chain), pages visually clean, text byte-identical — no defect.
FINAL: zero findings this round.
