NOT FINAL — 1 problem

# Independent proofread round 2 — 2027-w01-es-ko (VOL.11)

Scope: full round on the rendered edition (8 cards viewed in full,
`.text.md` read end to end, all 150 answers re-derived against stems /
body / charts, facts re-checked against fresh sources, dates with
`date -d`, mechanical gates re-run by me; build re-run only in a scratch
copy with OUT redirected to `svg-proof/`, never in the edition dir).
Core: `core-es` FINAL (round3-independent). No file changed except this
report; nothing published, no git.

## Problem (1)

1. **P8, answer note 91 — wrong boundary at 2,000 euros.**
   Printed note: «91. C — 2,000유로 이하는 복권 판매점에서 지급»
   ("2,000 euros **or less** are paid at a lottery administration").
   The edition's own P6 body says the opposite at the boundary:
   «Los premios de **menos de 2.000** euros se cobran en una
   administración; los de **2.000 o más**, en el banco.»
   Fresh sources agree with the body, not the note: «Los premios
   **inferiores a 2.000 euros** pueden cobrarse en una administración
   de Loterías. Los de **2.000 euros o más** se tramitan en las
   entidades bancarias autorizadas»
   (https://www.eldiariodemadrid.es/sociedad/loteria-nino-2027-fecha-precio-decimo-premios-reintegros-cobrar/20261224095957150190.html);
   likewise «Menos de 2.000 € por décimo: en cualquier punto de venta…
   2.000 € o más por décimo… en BBVA o CaixaBank»
   (https://participaseguro.es/blog/loteria-del-nino-compartida.html).
   The key itself (C, for a 350-euro prize) is correct; only the Korean
   explanation misstates the threshold. Should read e.g.
   «2,000유로 미만은 복권 판매점에서 지급». Fixing it changes the P8
   note, so per SOP §8.4 the edition needs a rebuild/re-render and a
   fresh full zero-problem round before FINAL.

## Four SHA-256 (recomputed, match KIT and dispatch exactly)

- text `2027-w01-es-ko.text.md` 54,314 B
  `820083601220aae8f63406d5e3b14a79c03f5d9d2d85dde2c44d5c1b89a17dad`
- print `La-Lucerna-VOL11-es-ko.pdf` 599,744 B
  `43ddd2ab10d3656661f3630c2bd0afc92f71867d483cbabcba02d11373b7be16`
- web `La-Lucerna-VOL11-es-ko-web.pdf` 608,240 B
  `16f64f6dc876168d17fa135af88825fe400c47a126608fbd758dc783e0c584c5`
- ABSTRACT `ABSTRACT.txt` 341 B
  `262d6655f3ee46ca8e627279526e23561602e339db0f935d4e14325ab752cdb8`

ABSTRACT checked: Korean, single line, no ASCII double quotes, names
VOL.11, 2027-01-04–01-10, cabalgata/roscón/El Niño/Alcoy/Copa/rebajas,
150 exercises, A2–B2 — all true of this edition.

## Text and explanation layer

- Spanish core layer frozen: source diff core→edition shows every
  changed line in `content12/34/56/7/8.py` + `bslib4.py` contains
  Hangul (0 changed edition lines without Hangul); the only Spanish-side
  deltas are the intended reader-language ones (keys 137/138, stems
  139/140, registry key 150). Spanish spelling/accents/agreement/
  conjugation/punctuation read clean on all 8 pages; no repeated words,
  no truncated sentences.
- Korean layer native 해요체 throughout, terminology consistent
  (동방박사/동방박사의 날, 로스콘, 장식 마차, 겨울 세일, 종전 가격,
  복권 10분의 1장, 원금 환급상); Han 0, kana 0; no residual Chinese
  explanation. Every glossed Spanish word (cabalgata, carroza, paje,
  víspera, caramelos, roscón, haba, figurita, corona, tique, bando,
  belén, escalera, balcón, octavos, partido único, sorteo, en abierto,
  jornada, carta, plazo, vale, cuesta de enero, décimo, reintegro,
  exento, gravamen, precio anterior) occurs in its page's body text.
  «el roscón 왕관 모양 케이크» checked and retained (ring/crown-shaped
  is an attested description; body itself says «en forma de anillo»).
- Furniture: badge 본문은 스페인어　해설은 한국어 on P1, footer
  La Lucerna　스페인어 주간지 VOL.11　텍스트는 스페인어　해설은 한국어
  + 제 n 면 / 총 8 면 on all 8 pages; contents box page/level entries
  match the pages (P2 A2, P3 A2→B1, P4 B1, P5 B1, P6 B2, P7 A2→B2,
  P8 todos); cross-references (Página 4/6, golden-sentence page tags
  1/2/3/4/5/5/6/6) all correct. 8 golden sentences verbatim ×2
  (body + P7; #5 ×3 with the P8 stem) per checks.py and my reading.
- Promise check (w53-promises, es): cabalgata 1-5, Reyes/El Niño 1-6,
  rebajas 1-7 all front-reported with TO-FILL for results; reader
  letters: no real mail, P7 prints a disclosed editorial example
  (Marta, marked ejemplo) and defers the promise to VOL.12 — as
  required, nothing fabricated.

## All 150 answers re-derived

Registry rebuilt in scratch: TOTAL 150, by page 10/18/18/18/18/18/12/38,
by level A2 43 / B1 79 / B2 28, numbering 1–150 continuous; vs a fresh
core registry: n/page/level diffs 0, key diffs exactly [137, 138, 150]
(reader language), notes changed 141/150. Every key re-checked against
its stem/body/chart; all 150 keys correct (the sole defect is note 91's
wording, above). Spot arithmetic re-done: décimo 20 €, billete
10×20 = 200 €; emission 55×100,000×200 € = 1,100 M€, 70 % = 770 M€;
first prize net 200,000 − 20 %×(200,000−40,000) = 168,000 € (tax
32,000 €), second 75,000 − 20 %×35,000 = 68,000 €, third 25,000 €
untaxed; coat example precio anterior = 64 € (lowest of 80/64, «antes
100» false, sale 50 €); matching sets 25–28 d/c/b/a, 52–55 d/c/b/a,
141–144 b/c/d/a each a bijection; model text 83 words (80–100 asked).
Grammar keys verified individually (ir a + infinitivo, futuro
saldrá/veremos/llegarán/habrá, comparatives más antigua/muchísimos/
peor/mejor, pretérito perfecto ×5, gerundios, aunque/para que
subjunctives llueva/puedas/vean, translations 137–140 faithful).

## Facts re-checked against fresh sources (not KIT self-report)

- Madrid cabalgata Tue 5 Jan 18:00, plaza de San Juan de la Cruz →
  Castellana/Recoletos → Cibeles ~21:00, accessibility (lengua de
  signos, audiodescripción, bucle magnético, mochilas vibratorias),
  Latina 17:00 from paseo de Extremadura, district parades 3–4 Jan,
  metro Nuevos Ministerios/Gregorio Marañón/Banco de España/Colón:
  https://bagintravel.com/guias/lugares/cabalgata-de-reyes-madrid ,
  https://guiadelocio.es/madrid/plan/cabalgata-de-reyes-en-madrid-ubicacion-horarios/
- Alcoy: documented 1866 (Diario de Alcoy), continuous since 1885
  (El Panerot), Bando Real 4 Jan since 1924, 1914 snow cancellation,
  Igualada 1895, Granada 1912, Fiesta de Interés Turístico Nacional,
  BIC inmaterial; route 18:00 zona alta → El Camí/Sant Nicolau →
  plaza de España ~20:00 Adoración → ends ~22:00, >1,000 participants,
  pajes with ladders to balconies:
  https://www.boe.es/diario_boe/txt.php?id=BOE-A-2011-3415 ,
  https://www.alcoi.org/es/cabalgata/cabalgata.html ,
  https://es.wikipedia.org/wiki/Cabalgata_de_Reyes_Magos_de_Alcoy
- El Niño Wed 6 Jan 12:00 (11:00 Canarias), Salón de Sorteos, décimo
  20 € / billete 200 €, 55 series × 100,000, 770 M€ (70 %), prizes
  200,000/75,000/25,000 € per décimo, 37,922 prizes/series, three
  reintegros, aproximaciones 1,000 €, extracciones 350/100/40 €,
  40,000 € exempt then 20 %, claim within three months, sale closes
  10:00 on 6 Jan: sources in Problem 1 plus
  https://milladigital.es/actualidad/loteria-nino-2027/
- Rebajas: no official date since 2012 (art. 25 Ley 7/1996, RD-ley
  20/2012, «según el criterio de cada comerciante»), custom web 6 Jan
  afternoon / shops 7 Jan, precio anterior = lowest of previous
  30 days: https://catinfog.com/rebajas-enero-2027/ ,
  https://consultoriaehero.com/rebajas-enero-2027/
- Vuelta al cole Thu 7 (Aragón, Baleares, Comunitat Valenciana,
  La Rioja), Fri 8 (Cataluña, Galicia, Extremadura), Mon 11 (Madrid,
  Asturias, Canarias, Castilla y León, Castilla-La Mancha, Navarra,
  Cantabria), País Vasco per centre:
  https://doblelectura.es/guia/vacaciones-navidad-colegios-2026
- Copa octavos 5–7 Jan, single leg at lower-category ground, 10
  Primera / 3 Segunda / 3 Primera Federación, all eight fixtures and
  times incl. Europa–Real Madrid Wed 21:00 en abierto La 1/TV3 and
  Tenerife–Sevilla 20:00 peninsular (19:00 Canarias):
  https://rfef.es/es/noticias/la-copa-del-rey-mapfre-pone-fecha-y-hora-sus-octavos-de-final
- LaLiga jornada 19 (last of first half) Fri 8 Elche–Getafe 21:00,
  Sat Atlético–Racing / Real Madrid–Levante, Sun Athletic–Villarreal /
  Osasuna–Barcelona (El Sadar), Mon 11 Sevilla–Celta:
  https://futbolhorarios.com/articulos/laliga-partidos-enero-2027-horarios/
- Roscón prices as December snapshots: barrio mediano 400–650 g at
  11–16,50 € (https://panaderiajuanlopez.com/roscon-de-reyes/),
  Barcelona autor 40 € clásico / 53 € con relleno
  (https://celebworld.es/es-es/post/2026/12/22/hofmann-amplia-la-tradicion-de-reyes-en-barcelona-con-roscones-clasicos-versiones-rellenas-y-una-galette-des-rois/);
  haba/figurita/corona tradition as printed.
- Velázquez, Adoración de los Reyes Magos, 1619:
  https://www.museodelprado.es/coleccion/obra-de-arte/adoracion-de-los-reyes-magos/7c00aa01-3162-49a7-9e75-4f885a4a2c83?searchMeta=velazquez+adoracio
- Next-week preview: IPC definitivo Thu 14 Jan 2027
  (https://www.baremus.com/noticias/ipc-definitivo-diciembre-2026-ine-14-enero-cuando-sale-que-esperar/);
  vuelta al cole Madrid + jornada 19 close Mon 11 as above.
- Dates/weekdays `TZ='Europe/Madrid' date -d`: 2027-01-03 Sunday,
  01-04 Monday, 01-05 Tuesday, 01-06 Wednesday, 01-07 Thursday,
  01-08 Friday, 01-09 Saturday, 01-10 Sunday, 01-11 Monday,
  01-14 Thursday — every printed weekday matches.

## Images (8 cards viewed in full)

No overflow, overlap, or footer intrusion on any page; KR glyph forms
correct; badge/footer pairing visible every page. P1 Velázquez 1619
PD credit matches the painting shown; P3 Alcoy vista credited
«Zarateman, CC0 (Wikimedia Commons)» and matches caption; P5 line
drawing captioned as editorial illustration, not a photograph; P7
medieval book-of-hours and P8 swan pen both credited dominio público,
captions match images. Charts P1/P6 bars and labels consistent with
the numbers in the text (200,000/75,000/25,000; 80/64/100/50).

## Mechanical gates (re-run by me)

- Scratch rebuild (copy, OUT → `svg-proof/`): run.py rc=0, no FLOW
  OVERFLOW / HEAD TOO WIDE / BOX warnings, TOTAL 150, MODELO 83;
  all 8 rebuilt SVGs byte-identical to the edition's `svg/`.
- checks.py (scratch): PASS — phrases ×2 (#5 ×3), BADGE 1, FOOTER 8,
  TO-FILL 11, HAN 0, KANA 0, page lines 제 n 면 / 총 8 면 ×1 each.
- occlusion_audit (selftest OK, 6 planted classes): 0 flags,
  NEW vs core 0. boxtitle_check: 64 titles, 628 body lines, 0 DEFECT.
  spill_sweep: 38 boxes, 230 candidates, 0 SPILL.
- p8 extract 150/150; p8 compare CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[137, 138] — note-set equality holds.
- freeze diff core→edition rc=0: added CJK 3,145 chars (Korean layer,
  adjudicated for ko reader); added Latin 131 strings, all run
  fragments split at Hangul boundaries (Spanish headwords in glosses,
  digits, quoted phrases) — no new Spanish core text, consistent with
  the source diff above.
- style_check rc=0: 8 pages, paper #fbfaf6, badges 141 (A2 40 /
  B1 76 / B2 25) mismatch 0; font minima P1/P3/P5/P7 11.62 pt,
  P2/P4/P6 12.75 pt, P8 10.12 pt. pdf_edge_scan: 8 pages, 0 TOUCH,
  0 NEAR.
- pdftotext print vs web byte-identical, 54,862 B each; both PDFs
  8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto
  Serif/Sans CJK **KR only** (kr subsets; web Lucerna*KR), every font
  emb/sub/uni = yes/yes/yes; no SC/TC/JP face anywhere.

## TO-FILL (11, matches KIT groups and order, nothing pre-written)

Counted 11 in text.md, 11 in print pdftotext, 11 in web pdftotext:
P1 ×1 cabalgata attendance/weather; P3 ×1 Alcoy atmosphere/attendance;
P4 ×6 Copa 5–7 results + jornada 19 8–10 scores (body ×2, sidebars ×2,
schedule table, table note); P6 ×3 El Niño winning numbers (body +
timeline) and rebajas confirmed dates/first-day sales. Same slots,
same order as core/KIT.

## Verdict

NOT FINAL — 1 problem (P8 note 91 boundary wording). Everything else
in this full round is clean; after the one-line fix and re-render, a
fresh full independent round with zero findings is required (SOP §8.4).
