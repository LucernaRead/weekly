# Proofread round 3 (independent) — 2026-w52-ko-es
Verdict: NOT FINAL (3 defect groups; 11 round-2 fixes all verified in place)
Scope: SOP+AGENTS+brief read; Spanish layer read in full vs core-ko (text.md,
all P8 notes, ABSTRACT); 150 keys re-checked; 8 cards inspected; gates re-run.
No file modified except this report; no insert/commit/push.
## Defects
1. text.md line 1 lacks masthead+theme: «# VOL.9 · Texto en coreano ·
   Explicaciones en español» — no «Lucerna», no «Semanario coreano», no
   theme (Navidad · Gayo Daejeon · Dongji); every ko sibling carries
   «# Lucerna <semanario> VOL.9 — <theme>». (English Slug stub line 3 is
   family-wide incl. core; not counted.) Fix line 1 in textmd source, re-export.
2. Q90 note denominator dropped (same class as round-2 #3, missed by fix scan):
   «7-12 años: tasa de 125,9, la más alta.» Core: 7~12세 의사환자 분율
   125.9 per 1,000 outpatients (P6 prose). Should be e.g. «7–12 años: tasa
   de sospechosos 125,9/1.000 pacientes ambulatorios, la más alta.»
3. WEEKLY-KIT.md stale vs shipped edition: gates still pre-fix numbers
   (boxtitle 969 body lines, spill 378, freeze added CJK 133/Latin 471,
   pdftotext 52,060 B) and build-method still claims core number formats
   retained («54.1 por cada 1,000»); measured now 974 / 373 / 139 / 482 /
   52,663 B and Spanish formats. Update KIT to FIX-LOG values.
## Verified clean
- Four SHA recomputed = dispatch/KIT: text 3b7e6d4a… 40,729 B; print
  2a90063d… 595,736 B; web dc703f1f… 1,201,468 B; ABSTRACT 903b7714… 530 B.
  Core-ko four SHA unchanged (cd5d8747/13fff154/ac66fdc6/491789d0).
- Round-2 fixes 1–11 all present: no «puente» anywhere (días libres seguidos
  incl. ABSTRACT/golden phrases/Q140/Q141/Q149); 마감 fecha límite/cierre,
  Q15 cierra 23/sale 25; tasa+denominator Q89/Q95/Q127, 접종률 tasa de
  vacunación Q92; 지수 primera gala musical (SBS 가요대전) Q74/Q112; P3
  confirm box complete with Consulta instruction; P8 scope notes Q24/Q48/
  Q50/Q62/Q98; gloss group (conducción/en directo/fervor/publicación/
  llamamiento urgente/lugar de origen/llevar consigo); 팥죽 gachas + article,
  Gwangju FC/K League 1, P4 permanencia; quinto año Q69/Q128; 1.738 mayor
  desde el pico de ene. 2020 (Q97/Q110/Q111/P6 band/ABSTRACT, no
  contradiction); Spanish number formats throughout Spanish layer.
- 150 exercises continuous; keys = core except keydiff [137,138,139]
  Spanish translations (correct), Q140 Korean key, Q150 model; chart math
  441→1.738 (+1.297), >2×708, <1.956, 68,4/54,1/125,9/86 vs 47 consistent.
- Gates self-run: p8 compare CLEAN 150/150 missing=[] extra=0 uncertain=[]
  keydiff=[137,138,139]; occlusion selftest 6 classes, 0 flags; boxtitle
  102/974 0/0/0; spill 52 boxes 0 SPILL/373 OBSERVE; freeze added CJK 139
  (P7 21+P8 118, Hangul quoted in Spanish notes), Han 0, Latin 482.
- TO-FILL 7 identical to core (dates/order); ABSTRACT single-line Spanish,
  no ASCII quotes; pdftotext print=web byte-identical 52,663 B, 8 pp both;
  pdffonts Newsreader+Unifraktur+Noto Serif/Sans CJK KR only, no SC.
- Cards p1–p8: badge split around moth clean, footers «Página n de 8» +
  pairing correct, no right-edge touch/overflow, Hangul↔Latin spaced,
  VOL.9/VOL.10 unbroken; tú forms consistent (¿Y tú?×3, Consulta, busca);
  weekdays verified date -d (12-22 Tue, 12-24 Thu, 12-25 Fri, 12-26 Sat).
NOT FINAL: fix 1–3, re-render/re-export as needed, full re-proofread.
