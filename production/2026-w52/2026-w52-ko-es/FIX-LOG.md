# FIX-LOG — W52 ko-es, proofread-round2 findings (2026-12-14/15)

Scope: exactly the 11 defect groups in proofread-round2.md plus
same-class full-edition scan; Spanish explanation layer + ABSTRACT
only. Korean core frozen byte-for-byte; core-ko untouched (four SHA
re-verified unchanged at end). TO-FILL 7 verbatim; Han River market
13:00 unchanged. Not inserted/committed/pushed; weekly-direct
untouched; append_answers.py not run.

Takeover note: the predecessor fixer was killed by a restart drain,
but had already applied the source fixes before dying
(content12/34/56/7/8.py edited 2026-12-14 16:35–16:37 UTC, ABSTRACT
16:33, text.md regenerated 16:38, SVGs 16:37–16:38; PDFs/cards still
pre-fix, no FIX log). This takeover verified all 11 fixes in source
item by item (grep + P8 notes + cards), re-ran run.py and all gates,
re-rendered print under the render lock (2026-12-14 16:58 UTC,
MemAvailable 1,607,336 kB ≥ 500 MB), and — after the first webpdf
attempt was killed mid-run by a service restart and a long lock
queue — rebuilt the web PDF under the lock on 2026-12-15 18:26 UTC
(MemAvailable 1,779,296 kB; webpdf.py → flate_to_jpeg q80, own lock
released via trap both times).

## Fixes (final wordings)

1. 연휴 no longer «puente»: P1 Nota «연휴 días libres seguidos ·
   공휴일 día festivo oficial», word box «연휴 = periodo de días
   libres seguidos», «tres días libres seguidos» (Q23/Q106/Q117/
   Q140/Q149), «días libres de Navidad» (P2/P5). No «puente»
   anywhere in content*.py / text.md / ABSTRACT.
2. 마감 explicit: P2 gloss «마감 fecha límite, cierre»; Q15 note
   «Lista de espera para salir el 25 dic.: cierra el 23 dic.»
   (close 12-23, departure 12-25).
3. 의사환자 rate + denominator: Q89/Q95/Q127 «Tasa de sospechosos:
   54,1/1.000 pacientes ambulatorios»; Q96 «Tasa de sospechosos al
   alza 7 semanas seguidas»; gloss «접종률 tasa de vacunación»;
   Q92 «Tasa de vacunación, mayores de 65: 77,3 %».
4. Q74 «지수: primera gala musical de fin de año (SBS 가요대전)»;
   Q112 «지수 presenta su primera gala musical de fin de año
   (SBS 가요대전)» — 가요 restored.
5. P3 confirm box completed: «Contaremos las dos noches del SBS
   Gayo Daejeon tras la actuación. Consulta la hora de emisión en
   la programación oficial de SBS.»
6. P8 notes: Q48/Q62 «min. 3 de la 1.ª parte de la prórroga»
   (연장 전반); Q50 «무주덕유산 cerrado temporalmente desde el
   6 dic.» (임시); Q98 «Más del doble del pico de la temporada
   pasada, 708» (지난 절기); Q24 «KTX: la venta abre dos meses
   antes de la salida» (departure/sales-open).
7. Glosses: 진행 «conducción del programa» (hosting sense),
   생방송 «en directo», 열기 «fervor, entusiasmo», 공개
   «publicación, lanzamiento» (not narrowed), 당부 «llamamiento
   urgente» (modality kept), 고향 «lugar de origen» (not
   narrowed), 챙기다 «llevar consigo».
8. P7/Q138 «Este año es el año de comer gachas de judía roja
   (팥죽)» (article + 팥죽 glossed); «El Gwangju FC (광주FC) se
   quedó en la K League 1 (K리그1)»; P4 title «Deporte invernal y
   permanencia de Gwangju» (잔류 restored).
9. Q69/Q128 «안유진 presenta el Gayo Daejeon por quinto año».
10. Q110/Q111 «el mayor desde el pico de ene. de 2020» (이후
    precision restored; Q97 note «1.738 (sem. 49) < 1.956
    (ene. 2020, sem. 2)», no contradiction); P6 band «Gripe: el
    mayor desde el pico de ene. de 2020».
11. Spanish-layer numbers in Spanish format (1.738 / 1.361 /
    1.297 / 1.000 wones, 54,1, 125,9, 68,4 %, 77,3 %, 65,6 %),
    incl. ABSTRACT; Korean frozen stems/prose/chart keep core
    format (1,738 / 54.1 / 68.4%). ABSTRACT grammar fixed:
    «la Navidad cae en viernes, con tres días libres seguidos,
    … la gripe con 1.738 ingresados, el mayor desde el pico de
    enero de 2020».

## Gates re-run (logs *-fix2.log in this directory)

- run.py: TOTAL 150 (A2 50 / B1 73 / B2 27; pages 1:10, 2–6:18,
  7:12, 8:38), model 158 chars, zero FLOW OVERFLOW / HEAD TOO
  WIDE / NOSPACE.
- textmd.py re-export: 560 items.
- p8 compare vs core-ko: CLEAN, 150/150 noted both, missing=[]
  extra=0 uncertain=[], keydiff=[137,138,139] (Spanish translation
  keys, expected).
- occlusion_audit --selftest svg: exit 0, selftest fired all 6
  classes, 0 flags.
- boxtitle_check: 102 titles, 974 body lines, 0 DEFECT / 0 OBSERVE
  / 0 marginal.
- spill_sweep: 52 boxes, 373 candidates, 0 SPILL / 373 OBSERVE.
- freeze diff core vs edition: added CJK 139 (P7 21, P8 118; +6 vs
  pre-fix from new Hangul quotations 광주FC / K리그1 / SBS 가요대전 /
  팥죽 in the Spanish layer), added Latin strings 482. Han
  ideographs in printed text 0 (3 Han chars in P1 SVG are the moth
  <title> metadata, pre-existing).
- check_core.py exit 0, orphan 0, dates verified; check_gloss.py
  11 fails = known false positives (Korean instruction glosslines
  P2–P6; -부터/-까지/-이래 attached in prose), same adjudication
  as round 2.
- pdftotext print vs web: byte-identical, 52,663 B each (>0),
  7 TO-FILL in both. Both PDFs 8 pages, 1462.5 x 2025 pts.
  Fonts: Newsreader + Noto Serif/Sans CJK KR + UnifrakturMaguntia,
  no SC face (pdffonts both).
- Raster mean-abs diff at 100 dpi (gray): web raw vs final q80
  mean 0.000067, max page 0.000197 (≤ 0.0005, q85 not needed);
  print raw vs flate-q80 mean 0.0000021, max page 0.000014. The
  font_dedup step (merged CJK subsets) shifts glyph rasterization
  (q80 vs final print mean 0.0039) with text byte-identical and
  pages visually clean — same chain as core/pre-fix build.
- Cards p1–p8 visually inspected after re-render: clean, no
  overflow/overlap; P3 confirm box complete, P4 title permanencia,
  P8 notes in fixed forms, badge split around moth OK, footers
  «Página n de 8» OK. Final print P1/P6 re-checked visually
  2026-12-15.

## New deliverables (four SHA-256 / bytes)

- text 2026-w52-ko-es.text.md: 40,729 B,
  sha256 3b7e6d4af1da3428dac6099f6b257b46de5090ba34d70a8aa45775ff19c5c69c
  (was 40,433 B / a6fbc6c1…)
- print Lucerna-VOL9.pdf: 595,736 B,
  sha256 2a90063d78597de3646b5723297e7fa842886965f05ceb03280ab8f2c3b56c2a
  (was 595,065 B / a0aa706f…)
- web Lucerna-VOL9-web.pdf: 1,201,468 B,
  sha256 dc703f1f7ee3dca25d841e7478e42b9f2deab4f3905c181f98a5be8e329b50d4
  (was 1,200,795 B / 7e584201…)
- ABSTRACT.txt: 530 B,
  sha256 903b77142cfa1aeb8267cee13f862c4cdbc16716132ab78d8cda08e7a0b73e16
  (was 479 B / e7036d65…)

Core-ko four SHA unchanged: text cd5d8747… 39,888 B; print
13fff154… 725,160 B; web ac66fdc6… 1,494,217 B; ABSTRACT
491789d0… 320 B. WEEKLY-KIT.md updated with the new hashes.
Next: fresh independent proofread round before FINAL; TO-FILL fills
per KIT due dates.

## Round-3 fix (2026-12-15, proofread-round3-independent 3 groups)
1. text.md line 1 now «# Lucerna Semanario coreano VOL.9 — Navidad ·
   Gayo Daejeon · Dongji» via textmd.py title argument, re-exported
   (560 items, 7 TO-FILL).
2. Q90 note: «7–12 años: tasa de sospechosos 125,9/1.000 pacientes
   ambulatorios, la más alta.» Same-class scan of all tasa/분율 notes:
   Q89/Q95/Q127 already 54,1/1.000 pacientes ambulatorios; Q96 trend
   (no figure); Q92/Q100 vaccination %; Q88 68,4 % de los ingresados;
   gloss 접종률 tasa de vacunación — no other denominator missing.
3. WEEKLY-KIT.md gates/build-method updated to measured values:
   boxtitle 974 body lines, spill 373, freeze CJK 139 / Latin 483,
   pdftotext 52,717 B, Spanish number formats, P8 keys y=2502,
   raster diffs, new four SHA.
Re-rendered print+web+8 cards under render.lock.d (avail 1,427 MB,
own lock released). Gates: run TOTAL 150 zero warnings; p8 CLEAN
150/150 keydiff=[137,138,139]; occlusion 0 flags (6-class selftest);
boxtitle 102/974 0/0/0; spill 52 boxes 0 SPILL/373 OBSERVE; freeze
added CJK 139 (P7 21+P8 118) Han 0 Latin 483; pdftotext print=web
byte-identical 52,717 B, 7 TO-FILL, 8 pp; pdffonts Newsreader+
Unifraktur+Noto Serif/Sans CJK KR only; web q80 raster mean 0.000067
max 0.000197 ≤0.0005 (q85 not needed); cards p1–p8 inspected clean,
Q90 note wraps 2 lines clear of footer. ABSTRACT unchanged 530 B
single-line Spanish, no ASCII quotes. New SHA: text ed2c2dcc…
40,744 B; print 50956c8d… 595,787 B; web 26f41aa8… 1,201,521 B;
ABSTRACT 903b7714… 530 B. Not inserted/committed/pushed; fresh
independent proofread still required.
