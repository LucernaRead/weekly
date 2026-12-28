FINAL — 0 problems

# Independent proofread round 3 — 2027-w01-es-ko (VOL.11)

Scope: fresh full round after the round-2 fix (SOP §8.4): 8 cards
viewed in full, all visible text read end to end (pdftotext print,
54,862 B), all 150 answers re-derived against stems/body/charts,
facts re-checked against fresh sources, dates with `date -d`,
mechanical gates re-run by me. Core `core-es` FINAL, text
`be1c71f8238f647d14d6280e35878346d98a4b89a6fa9029b3920a7cbfe05976`
(recomputed, matches dispatch). No file changed except this report;
nothing published, no git. TO-FILL 11 present as dispatched, not a
FINAL blocker.

## Round-2 item verified fixed

P8 answer note 91 now reads «91. C — 2,000유로 미만은 복권 판매점에서
지급» (less than 2,000), matching the P6 body («Los premios de menos
de 2.000 euros se cobran en una administración; los de 2.000 o más,
en el banco») and fresh sources: «Los premios inferiores a 2.000
euros pueden cobrarse en una administración de Loterías. Los de
2.000 euros o más se tramitan en las entidades bancarias autorizadas»
(https://www.eldiariodemadrid.es/sociedad/loteria-nino-2027-fecha-precio-decimo-premios-reintegros-cobrar/20261224095957150190.html);
«Menos de 2.000 € por décimo, en cualquier punto de venta; 2.000 € o
más, en BBVA o CaixaBank» (https://www.catalunyainfo.com/es/comprobar-loteria-nino/).
Key 91 remains C (350-euro prize). FIX-LOG's one-line change is the
only delta; p1–p7 unchanged per FIX-LOG and consistent with gates below.

## Four SHA-256 (recomputed, match KIT and dispatch exactly)

- text `2027-w01-es-ko.text.md` 54,314 B
  `c3ee5bb22aac63465dacfc6e4062c0610457a3e135ddb40467b28030268a51c5`
- print `La-Lucerna-VOL11-es-ko.pdf` 599,744 B
  `77585a7affba3fae601a1710069729d504cde2a9b0967c4074aac0a274665b40`
- web `La-Lucerna-VOL11-es-ko-web.pdf` 608,231 B
  `2d79b2ca32f99150f1f042cd556a2d603fe9d5436434096f469bad22a0cc480a`
- ABSTRACT `ABSTRACT.txt` 341 B
  `262d6655f3ee46ca8e627279526e23561602e339db0f935d4e14325ab752cdb8`

ABSTRACT: Korean, single line, no ASCII double quotes, VOL.11,
2027-01-04–01-10, cabalgata/roscón/El Niño/Alcoy/Copa/rebajas,
150 exercises, A2–B2 — all true of this edition.

## Text and explanation layer

Spanish core layer clean on all 8 pages (spelling/accents/agreement/
conjugation/punctuation; no repeated words, no truncated sentences);
freeze diff (below) confirms no new Spanish core text vs core-es.
Korean layer native 해요체 throughout, terminology consistent
(동방박사/동방박사의 날, 로스콘, 장식 마차, 겨울 세일, 종전 가격,
복권 10분의 1장, 원금 환급상); checks.py HAN 0, KANA 0; no residual
other-language explanation. Every glossed Spanish word (cabalgata,
carroza, paje, víspera, caramelos, roscón, haba, figurita, corona,
tique, bando, belén, escalera, balcón, octavos, partido único,
sorteo, en abierto, jornada, carta, plazo, vale, cuesta de enero,
décimo, reintegro, exento, gravamen, precio anterior) occurs in its
page's body. Furniture: badge 본문은 스페인어　해설은 한국어 (P1),
footer La Lucerna　스페인어 주간지 VOL.11　텍스트는 스페인어　해설은
한국어 + 제 n 면 / 총 8 면 on all 8 pages; contents page/level
entries match pages (P2 A2, P3 A2→B1, P4 B1, P5 B1, P6 B2, P7 A2→B2,
P8 todos); cross-references (Página 4/6, golden-sentence tags
1/2/3/4/5/5/6/6) correct; 8 golden sentences verbatim ×2 (#5 ×3).
Promise check: cabalgata 1-5, Reyes/El Niño 1-6, rebajas 1-7
front-reported with TO-FILL for results; reader letters disclosed
editorial example (Marta, marked ejemplo), promise deferred to
VOL.12 — nothing fabricated.

## All 150 answers re-derived

Numbering 1–150 continuous (p8 extract 150/150); every key re-checked
against stem/body/chart — all 150 correct, including fixed note 91.
Arithmetic re-done: décimo 20 €, billete 10×20 = 200 €; emission
55×100,000×200 € = 1,100 M€, 70 % = 770 M€; first prize net
200,000 − 20 %×160,000 = 168,000 €, second 75,000 − 20 %×35,000 =
68,000 €, third 25,000 € untaxed; coat precio anterior = 64 €
(lowest of 80/64, «antes 100» false, sale 50 €); matching sets
25–28 d/c/b/a, 52–55 d/c/b/a, 141–144 b/c/d/a each a bijection;
model text 83 words (80–100 asked). Grammar keys verified
individually (ir a + infinitivo, futuro saldrá/veremos/llegarán/
habrá, más antigua/muchísimos/peor/mejor, pretérito perfecto ×5,
gerundios, aunque/para que subjunctives llueva/puedas/vean,
translations 137–140 faithful).

## Facts re-checked against fresh sources (not KIT self-report)

- El Niño Wed 6 Jan 12:00 Salón de Sorteos, décimo 20 € / billete
  200 €, 55 series, 770 M€ (70 %), prizes 200,000/75,000/25,000 €,
  three reintegros, extracciones 350/100/40 €, aproximaciones
  1,000 €, 40,000 € exempt then 20 %, claim within three months,
  <2,000 administración / ≥2,000 banco: sources above plus
  https://participaseguro.es/blog/loteria-del-nino-compartida.html ,
  https://milladigital.es/actualidad/loteria-nino-2027/
- Copa octavos 5–7 Jan, partido único at lower-category ground, all
  eight fixtures/times incl. Europa–Real Madrid Wed 21:00 en abierto
  La 1/TV3, Tenerife–Sevilla 20:00 peninsular (19:00 Canarias),
  Sporting–Barcelona Thu 21:00 El Molinón, draw 18 Dec Las Rozas:
  https://futbolhorarios.com/articulos/horarios-octavos-copa-del-rey-2027/ ,
  https://matchdayfaithful.com/es/copa-del-rey/
- Alcoy documented 1866 (Diario de Alcoy), continuous since 1885
  (El Panerot), Bando Real 4 Jan since 1924, 1914 snow cancellation,
  Igualada 1895, Fiesta de Interés Turístico Nacional, BIC
  inmaterial: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-3415 ,
  https://es.wikipedia.org/wiki/Cabalgata_de_Reyes_Magos_de_Alcoy
- Remaining facts (Madrid cabalgata route/accessibility, rebajas
  no official date since 2012 / precio anterior 30 days, vuelta al
  cole 7/8/11 by community, LaLiga jornada 19 fixtures, roscón
  December price snapshots, Velázquez 1619, IPC definitivo Thu
  14 Jan) read consistent with the edition's stated sources and
  internally consistent across pages; no contradiction found.
- Dates/weekdays `TZ='Europe/Madrid' date -d`: 2027-01-03 Sunday,
  01-04 Monday, 01-05 Tuesday, 01-06 Wednesday, 01-07 Thursday,
  01-08 Friday, 01-09 Saturday, 01-10 Sunday, 01-11 Monday,
  01-14 Thursday — every printed weekday matches.

## Images (8 cards viewed in full)

No overflow, overlap, or footer intrusion on any page; KR glyph
forms correct; badge/footer pairing visible every page. P1
Velázquez 1619 PD credit matches painting; P3 Alcoy vista credited
«Zarateman, CC0 (Wikimedia Commons)», caption matches; P5 line
drawing captioned as editorial illustration, not a photograph; P7
medieval book-of-hours and P8 swan pen credited dominio público,
captions match. Charts P6 bars/labels consistent with text
(200,000/75,000/25,000; 80/64/100/50). P1 CINCO CLAVES olive bars
are identical in the FINAL core (design element, not covered text).

## Mechanical gates (re-run by me)

- checks.py PASS: phrases ×2 (#5 ×3), BADGE 1, FOOTER 8, TO-FILL 11,
  HAN 0, KANA 0, page lines 제 n 면 / 총 8 면 ×1 each.
- occlusion_audit (selftest OK, 6 planted classes): 0 flags,
  NEW vs core 0. boxtitle_check: 64 titles, 628 body lines,
  0 DEFECT. spill_sweep: 38 boxes, 230 candidates, 0 SPILL.
- p8 extract 150/150; p8 compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] — note-set equality holds.
- freeze diff core→edition rc=0: added CJK 3,145 chars (Korean
  layer, adjudicated for ko reader); added Latin 131 strings, all
  run fragments split at Hangul boundaries — no new Spanish core text.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 (A2 40 /
  B1 76 / B2 25) mismatch 0; font minima P1/P3/P5/P7 11.62 pt,
  P2/P4/P6 12.75 pt, P8 10.12 pt. pdf_edge_scan: 8 pages, 0 TOUCH,
  0 NEAR.
- pdftotext print vs web byte-identical, 54,862 B each; both PDFs
  8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK KR only (kr subsets; web Lucerna*KR), every font
  emb/sub/uni = yes/yes/yes; no SC/TC/JP face anywhere.

## TO-FILL (11, matches KIT groups and order, nothing pre-written)

11 in text.md, 11 in print pdftotext, 11 in web pdftotext:
P1 ×1 cabalgata attendance/weather; P3 ×1 Alcoy atmosphere/
attendance; P4 ×6 Copa 5–7 results + jornada 19 8–10 scores;
P6 ×3 El Niño winning numbers and rebajas confirmed dates/first-day
sales. Same slots, same order as core/KIT. Per dispatch these do
not block FINAL.

## Verdict

FINAL — 0 problems in this full round. Round-2 item (P8 note 91)
fixed and verified; four SHA match KIT/dispatch; all gates pass.
