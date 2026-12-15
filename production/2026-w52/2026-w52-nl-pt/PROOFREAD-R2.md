# Independent proofread R2 — 2026-w52-nl-pt

Verdict: FINAL — one complete round, zero problems.

Scope: SOP + AGENTS + proofreader brief + builder round1 read; 8 cards
viewed page by page; Portuguese explanation layer read in full against
the frozen Dutch core (freeze-diff added strings, 458, plus printed
text); all 150 exercises/keys checked against stems and core; band
headers, golden sentences, And-you boxes, preview, ABSTRACT, TO-FILL,
KIT counts, geometry and PDF text layer checked. The stray `--help`
file in the edition directory was ignored as instructed (not a source;
exclude at publish).

## Four SHA recomputed (match builder report and KIT exactly)
- text 2026-w52-nl-pt.text.md 53,507 B
  7143a83482f13c9dd0219eabe66b0e38c08851b3814017d4186ffe796c639158
- print De-Lucerna-VOL9.pdf 850,886 B
  91af9afbbba3a5d089dedaab1772bf6fb3af90f8426fd8e75dac712be879de99
- web De-Lucerna-VOL9-web.pdf 511,245 B
  6cd842b87d125f6504e72daab84b83ed477169a394ed3df60149fd32a35dc7f3
- ABSTRACT.txt 557 B
  717d48a7c8aa3d98967963d2c25279274343d56f9ac2fe38c4f535e6517de09a

## Checks, all clean
- Portuguese layer vs Dutch core: qualifiers kept — tot en met →
  «até 3 de jan. inclusive» (keys 12/24); entrada a partir das 16:00
  (66); F1 à venda a partir dos 12 anos (90); sem bilhete da noite a
  31 de dez. (81); proibição desde 1 de ago. de 2026 (88, cf. 128);
  lojas fecham às 19:00 na véspera de Natal (15/21). No shorten-drop
  of scope/denominator/modality/total/deadline anchors found.
- kerstvakantie = férias de Natal throughout; no «feriado prolongado»;
  feestdag = feriado only for public holiday. Ordinals PT-PT 23.ª vez,
  do 98.º para o 10.º, 28.ª; Câmara baixa (91), Senado (92/118).
  Portuguese number/date formats consistent (7h41, 76 a 74, 24 de dez.).
  Tense/inversion notes correct (109–112, perfectum 39–42, passado
  57–60, gaan + infinitivo 76–79).
- Golden sentences (P7, 8): translations keep their qualifiers
  (23.ª vez, dates/times, 6–5, só F1 o mais leve como…); And-you boxes
  (P2/P5) and VOL.10 preview band keep question, two-sentence task and
  destination; letters note keeps no-real-letters + promise to VOL.10.
- Band headers: Dutch titles frozen vs core, Portuguese subs native
  (Vida/Desporto/Jovens/A fundo/Língua/Teste e respostas, etc.);
  instruction right ends inside the page on all pages.
- Exercises: 150 numbered continuously, none missing/duplicated;
  levels A2 47 / B1 71 / B2 32 measured from text export; KIT type
  counts measured from sources (Completar 64, Escolha múltipla 45,
  Texto com lacunas 13, Ligar 8, Formar frases 8, Verdadeiro ou falso
  7, Traduzir 4, Escrever 1 = 150). Arithmetic keys rechecked
  (23: 41; 45: 88; 46: 1981; 83–87: 88/2/90/7/10). P8 note-set equal
  to core, keydiff [137,138] (sanctioned Portuguese translation keys;
  stems 139/140 Portuguese with Dutch keys, writing key 150 Portuguese).
- TO-FILL: 9 printed markers, verbatim vs core (T1, T2×2, T3×2, T4,
  T5, T6, T7), in text export and web PDF alike.
- ABSTRACT.txt: Portuguese, single line, 557 B, no ASCII double
  quotes; facts match issue (Glazen Huis closes 24 Dec, Top 2000 from
  Christmas midnight, Jolene 98.º→10.º, gourmetten/kerststol, shortest
  day, Eredivisie jornada 16, Thialf, Efteling at night, fireworks
  ban; A2–B2, 150 exercícios).
- Dates/weekdays rechecked with date -d, Europe/Amsterdam
  (21 Mon, 24 Thu, 25 Fri, 26 Sat, 27 Sun, 28 Mon, 31 Thu, 15 Tue,
  20 Sun, 23 Wed, 2027-01-03 Sun, 2027-01-04 Mon) — all match print.
- Cards P1–P8 viewed: no overflow, overlap, footer intrusion, box-title
  or band right-edge defects introduced by this edition; chart values
  (88/2/1/−2) match text and exercises. The P6 fireworks-box last line
  sits at the box bottom edge exactly as in the frozen core card
  (core-identical, spill sweep 0 SPILL) — not an edition defect.
- Mechanical gates re-run by this proofreader (venv python, no
  --selftest flag; tool selftest ran inside occlusion):
  occlusion_audit 0 flags, NEW vs core 0; p8 compare CLEAN,
  missing=[], extra=0, uncertain=[], keydiff=[137,138]; freeze diff
  added CJK 9 (all U+3000), added Latin 458 (Portuguese layer),
  removed = Chinese layer + reflow fragments only; boxtitle 25 titles,
  0 DEFECT/0 OBSERVE; spill 26 boxes, 0 SPILL.
- PDFs: both 8 pages, 1462.5×2025 pt; pdftotext print == web
  byte-identical, 52,184 B, text layer present in web PDF.

Zero problems. FINAL.
