FINAL

# Independent proofread round 2 — 2027-w01-es-ja (VOL.11)

Independent proofreader, fresh round on the rendered edition. No files
modified except this report; not published, no git. Scratch:
`hidden_files/w01/scratch-proof-es-ja-r2/` (logs, registry TSVs, build
copies). Zero findings.

## Scope completed
- Read SOP (`weekly-direct/SOP.md`) and proofreader brief in full;
  edition WEEKLY-KIT, proofread-round1, SYNC-LOG, trend-es, W53 promises.
- Full close read of all visible text (text export 2,524 lines): Spanish
  spelling/accents/agreement/conjugation/punctuation, no repeated words,
  no truncated sentences; Japanese explanation layer checked item by
  item against the body — gloss headwords all present in the core
  Spanish text, explanation layer entirely Japanese (non-euc_jp kanji:
  none; U+FFFD: none), no residual Chinese explanation.
- All 150 answers re-derived against stems/body/charts (see below).
- All 8 cards viewed in full: no overflow, overlap, footer intrusion;
  images match captions/credits (Velázquez 1619 PD; Alcoy Zarateman CC0;
  P5 editorial illustration labelled not a photograph; P7 medieval
  manuscript PD; P8 swan-pen PD). Japanese↔Latin/digit seams clean on
  the cards (tight quarter-space style, no gluing, no excess space);
  no kinsoku line-start violations observed.
- ABSTRACT: Japanese single line, no ASCII double quotes, VOL.11,
  150 exercises, A2–B2, real topics (cabalgata 5th, roscón/El Niño 6th,
  rebajas 7th, Alcoy, Copa).

## Four SHA-256 (recomputed, match dispatch and KIT exactly)
- text `2027-w01-es-ja.text.md` 55,026 B
  `c009c65ba8b19f08497131b31b35c1bcc643686c4cd3304fa348937e304fa41f`
- print `La-Lucerna-VOL11-es-ja.pdf` 790,118 B
  `d302c898d472339064230127b8db349983a11aa56d8803aebdb5278ff2a3ca73`
- web `La-Lucerna-VOL11-es-ja-web.pdf` 729,089 B
  `d7e43b860c9ef2d1d88e31f4fc6dac7f2261642603241140a1317d434d38ee8f`
- ABSTRACT `ABSTRACT.txt` 343 B
  `15b71fff29734d0e857d8efe5a6cb151350bf45b3064e350ce16ba3b4578dfa8`
- Core-es four SHA also recomputed and match KIT (text be1c71f8…,
  print 7d568f06…, web ae987e3e…, ABSTRACT e0fb7a23…).

## Answers (150/150 re-derived)
Registry dumped independently from scratch copies of both edition and
core (OUT redirected to scratch; run.py never run in the edition dir):
n/page/level identical to core 150/150; key diffs exactly 137/138/150
(reader-language translation/writing keys, verified correct in
Japanese); notes identical 11 (pure formula/Spanish-term), rest
Japanese. Distribution A2 43 / B1 79 / B2 28; pages 10/18/18/18/18/18/
12/38; numbering continuous 1–150; contents page, cross-references
(Página 4/6), level badges all match. Model text 83 words (80–100
asked). Arithmetic re-checked: 200,000−40,000=160,000, 20%=32,000,
net 168,000; second 75,000→68,000; 55×100,000×200=1,100M, 70%=770M;
precio-anterior example 80/64/100/50 → 64 correct. P7 FRASES quotes
verified verbatim against body (each occurs in body + quote list).

## Facts and dates (fresh sources, not KIT)
Weekdays `date -d` Europe/Madrid: 2027-01-04 Mon, 05 Tue, 06 Wed,
07 Thu, 08 Fri, 09 Sat, 10 Sun, 11 Mon, 14 Thu — all as printed.
- Madrid cabalgata Tue 5 Jan 18:00 San Juan de la Cruz → Castellana/
  Recoletos → Cibeles ~21:00, accessibility (sign language,
  audiodescription, magnetic loop, vibrating backpacks), Latina 17:00
  Paseo de Extremadura: https://bagintravel.com/guias/lugares/cabalgata-de-reyes-madrid
- Alcoy documented 1866 (Diario de Alcoy), continuous since 1885
  (El Panerot), Bando 1924, 1914 snow cancellation, Igualada 1895,
  Granada 1912, BIC inmaterial / Fiesta de Interés Turístico Nacional:
  https://boe.es/boe/dias/2011/02/21/pdfs/BOE-A-2011-3415.pdf and
  https://es.wikipedia.org/wiki/Cabalgata_de_Reyes_Magos_de_Alcoy
- El Niño Wed 6 Jan 12:00 (11:00 Canarias), décimo 20 €, billete 200 €,
  55 series, 770M€ = 70%, 37,922 prizes/series, 200,000/75,000/25,000
  per décimo, net 168,000/68,000, 40,000 exempt then 20%, three
  reintegros, sale closes 10:00, claim 3 months:
  https://www.eldiariodemadrid.es/sociedad/loteria-nino-2027-fecha-precio-decimo-premios-reintegros-cobrar/20261224095957150190.html
- Rebajas: art. 25 Ley 7/1996 (2012) each merchant decides; precio
  anterior = lowest in previous 30 days:
  https://www2.melilla.es/melillaportal/RecursosWeb/DOCUMENTOS/1/12_5590_1.pdf
- Vuelta al cole 7 (Aragón, Baleares, Comunitat Valenciana, La Rioja),
  8 (Cataluña, Galicia, Extremadura), 11 (Madrid, Asturias, Canarias,
  Castilla y León, Castilla-La Mancha, Navarra, Cantabria; Canarias
  vacation through 8 Jan, return Mon 11, per corrected calendar):
  https://www.catalunyainfo.com/es/actualidad/vacaciones-navidad-2026-ultimo-dia-clase-vuelta-comunidades/
  and https://www3.gobiernodecanarias.org/medusa/edublog/ceiplosllanos/calendario-escolar/
- Copa octavos 5–7 Jan single leg, all eight fixtures/times, Europa–
  Real Madrid Wed 21:00 La 1/TV3 open, Sporting–Barcelona Thu 21:00
  El Molinón, 10 Primera/3 Segunda/3 Primera Federación, draw 18 Dec
  Las Rozas: https://futbolhorarios.com/articulos/horarios-octavos-copa-del-rey-2027/
- LaLiga J19 8–11 Jan, Elche–Getafe Fri 21:00, Atlético–Racing and
  Real Madrid–Levante Sat, Athletic–Villarreal and Osasuna–Barcelona
  Sun, Sevilla–Celta Mon 11:
  https://futbolhorarios.com/articulos/donde-ver-laliga-jornada-19-2026-27/
- Roscón December price snapshot 11–16.50 € (400–650 g) and Barcelona
  autor 40 € classic / 53 € filled, labelled as snapshot not one price:
  https://panaderiajuanlopez.com/roscon-de-reyes/ and
  https://celebworld.es/es-es/post/2026/12/22/hofmann-amplia-la-tradicion-de-reyes-en-barcelona-con-roscones-clasicos-versiones-rellenas-y-una-galette-des-rois/
- Next-week preview: IPC definitivo Thu 14 Jan 2027:
  https://www.baremus.com/noticias/ipc-definitivo-diciembre-2026-ine-14-enero-cuando-sale-que-esperar/

## Mechanical gates (re-run by proofreader)
- Scratch rebuild (copy, OUT patched to scratch): run.py RC 0, TOTAL
  150, zero FLOW OVERFLOW / HEAD TOO WIDE warnings, MODELO 83 words;
  8/8 rebuilt SVGs byte-identical to shipped edition SVGs. Core scratch
  copy likewise 8/8 identical to core SVGs (freeze baseline equivalent).
- freeze diff core→edition: added CJK 2,991 chars (Japanese layer),
  added Latin 202 strings (run fragments/reflow at CJK boundaries,
  adjudicated; Spanish core untouched per registry/key check above).
- p8 compare: CLEAN, 150/150 noted both, missing=[], keydiff=[137,138].
- occlusion_audit: selftest OK, 0 flags.
- boxtitle_check: 48 titles, 413 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep: 38 boxes, 0 SPILL (160 OBSERVE).
- pdftotext print vs web byte-identical (55,720 B each); both PDFs
  8 pages, 1462.5×2025 pt.
- pdffonts print/web: Newsreader + UnifrakturMaguntia + Noto Serif/Sans
  CJK JP faces only; no SC/TC/KR faces.

## TO-FILL and promises
TO-FILL 11 in text/SVG/print/web, same order and wording as core
(diff-verified), matching KIT's 4 groups (P1 cabalgata attendance/
weather; P3 Alcoy atmosphere/attendance; P4 Copa + J19 scores ×6;
P6 El Niño numbers + rebajas dates/sales ×3); nothing pre-written.
W53 es promises fulfilled: cabalgata 5th, Reyes/El Niño 6th, rebajas
7th reported head-on with results as TO-FILL; reader letters — no real
letters, editorial example (Marta) labelled as such with disclosure,
promise carried to VOL.12; no invented letters, polls, quotes or
accounts. Editorial red lines respected (no international politics).

Verdict: FINAL — one full independent round, zero findings.
