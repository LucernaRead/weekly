# Independent proofread — round 5 — 2026-w51-es-ru, build 7

Independent proofreader (did not build or fix this edition). Full SOP §8
round from scratch on the shipped build-7 artifacts, 2026-12-08.
Scratch: `hidden_files/w51/scratch-proof-es-ru-r5-dec08/` (run log,
rerun SVGs, my own registry dump, freeze/p8/occlusion/boxtitle/spill/
edge JSONs, text-layer extracts, three-way log, P8 baseline log).

Round 4 was NOT FINAL on Stranger Things only (F1: the item presented
the season-5 release as a December 2026 event). This round re-verifies
the build-7 anniversary reframe and re-runs every gate from scratch.

## 1. SHAs and sizes — all match the task's expected values

| file | bytes | SHA-256 | verdict |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ru.pdf` | 390,245 | `32431621ad6b6b553cd16d7e54a56018ea1965ab1fba8767c3a639065538d2a1` | match |
| `La-Lucerna-VOL8-es-ru-web.pdf` | 429,890 | `2458196e8c6c92cc8b8ec4e28bb302c12f2a246aaeafa9f5e6f05a4ec90d4df7` | match |
| `2026-w51-es-ru.text.md` | 62,118 | `e02fb1bd320da3c34278913629f0edac23c6f10e5bb3931e0f4dba8c7902dc67` | match |
| `ABSTRACT.txt` | 445 | `5d1eac786ab5df900e93875c4ef6cc19f662159cfc352a08984e19b8399c93d5` | match, unchanged |

SVG hashes vs KIT §9 — all 8 match (`edition-svg-r5.sha256` in my
scratch). Diff vs build 6
(`scratch-fix-es-ru-note14-dec08/edition-svg-build6.sha256`): only
`p5-juventud.svg` (`fc70e403…` → `ec9f11de…`) and `p8-ejercicios.svg`
(`c71520fd…` → `dd1fb867…`) changed; p1–p4, p6, p7 byte-identical.

## 2. The seven-item Stranger Things reframe — VERIFIED CORRECT

Real dates fresh-checked 2026-12-08 (TV Guide, Tom's Guide,
Bleeding Cool, Netflix/Tudum schedule): Volume 1 (4 episodes)
premiered Wednesday, November 26, 2025; Volume 2 (3 episodes:
«Shock Jock», «Escape from Camazotz», «The Bridge») Thursday,
December 25, 2025; the finale Wednesday, December 31, 2025, with
the limited US theatrical release the same evening.
`date -d` (Europe/Madrid): 2025-12-25 Thursday, 2025-12-31
Wednesday; 2026-12-25 Friday, 2026-12-31 Thursday; 2026-12-17
Thursday. Every reframe string below is verified in source +
text.md + registry (where applicable) + rendered card + BOTH PDF
text layers (plain extracts 57,690 B, byte-identical print/web).

- Article, `content56.py:24` / `text.md:603`: «hace un año, el
  jueves 25 de diciembre de 2025, llegó a Netflix el volumen 2 de
  la temporada final de «Stranger Things»: tres episodios —«Shock
  Jock», «Escape from Camazotz» y «The Bridge»—. El volumen 1 se
  había estrenado el 26 de noviembre, con cuatro episodios, y llegó
  a colapsar temporalmente la plataforma. El capítulo final, el
  miércoles 31 de diciembre, también en cines en Estados Unidos.
  La pregunta de la semana: ¿qué pasó con Once y con Vecna?» ✓
  («se había estrenado» spans a line break in the plain extract —
  `plain-print.txt:1161/1180` — but the SVG runs are consecutive:
  «se había» / «estrenado el 26 de noviembre, con».)
- Fact box, `content56.py:29` / `text.md:613`: «25 — de diciembre,
  jueves: «Stranger Things», volumen 2, hace un año (четверг,
  25 декабря: «Очень странные дела», 2-й том, год назад)» ✓
  (Russian weekday «четверг» matches 2025-12-25.)
- shb, `content56.py:39` / `text.md:623`: «el viernes 25 vuelve
  «Stranger Things», un año después.» ✓ — Dec 25, 2026 IS a
  Friday, so the rewatch framing is correct; gloss
  `content56.py:58` / `text.md:633`: ««Очень странные дела» ты
  пересматриваешь 25-го или ждёшь финала?» ✓
- etvous, `content56.py:51` / `text.md:631`: «¿Vuelves a ver
  «Stranger Things» el 25 o esperas al final?» ✓
- Q68 stem, `content56.py:76` / `text.md:649`: «El volumen 2 de
  «Stranger Things» se estrenó el... A. 26 de noviembre · B. 25 de
  diciembre · C. 31 de diciembre», key B UNCHANGED (registry Q68,
  `text.md:1219`: «2-й том «Очень странных дел» вышел 25
  декабря») ✓
- Q69 note, registry Q69 / `text.md:1221`: «Финал — в среду,
  31 декабря, и в кино США» ✓ — finale was Wednesday (2025-12-31).
  Q69 options/key C UNCHANGED (`content56.py:78` / `text.md:651`:
  «El capítulo final es el... A. 25 de diciembre · B. 30 de enero ·
  C. 31 de diciembre»).
- Q78 stem, `content56.py:101` / `text.md:679`: «Todos estaban ___
  el capítulo final. (esperar)» — past progressive; key
  «esperando» UNCHANGED (registry Q78, `text.md:1239`) ✓
- Old strings 0× in source, text.md, SVG, registry, and BOTH PDF
  text layers: «Todos están ___ el capítulo final», «el viernes 25
  de diciembre llega», «el jueves 31 de diciembre, también»,
  «¿qué pasará con Once», «Финал — в четверг, 31 декабря»,
  «выходит 25 декабря», «Ves «Stranger» ✓
- UNCHANGED items verified: Q76 gerund «viendo» (registry Q76,
  `text.md:1235`); D V/F Vol 1 Verdadero (`content56.py:107–108`,
  registry Q81 / `text.md:1245`: «1-й том вышел 26 ноября,
  платформа рухнула»); P8 Q120 key B «vuelve»
  (`content8.py:32`, registry Q120 / `text.md:1323`: ««Очень
  странные дела» возвращаются 25 декабря»); note 14
  ««Навиденья» на Пласа-де-Эспанья — до 7 января» (registry Q14,
  `text.md:1111`); notes 45/135 intact (registry Q45/Q135,
  `text.md:1173/1353`); «дополнение» 0× everywhere ✓

### Russian Dec 25/31 weekday sweep — no stragglers

Every registry note mentioning December was listed (36 notes).
The only Dec 25/31 weekday claims are the reframed ones above
(Q68 note: no weekday; Q69 note: «в среду» = 2025-12-31 ✓;
Q120 note: no weekday). Benidorm Fest Thursday lines are
UNCHANGED and correct for 2026-12-17 (Thursday): Q32 note
««Мстители» выходят в четверг, 17 декабря», Q79 «18 песен объявят
в четверг, 17-го», Q117 «Песни «Бенидорм Феста» прозвучат в
четверг», Q130 «Диего слушает «Бенидорм Фест» в четверг», Q138
key «В четверг прозвучат песни.», P7 quote gloss «В четверг,
17 декабря, объявят 18 песен-участниц «Бенидорм Феста 2027»» ✓

### Fact-box row wraps to 2 lines — adjudicated acceptable

The gloss row runs on two SVG baselines (p5 y=997.9 «(четверг, 25
декабря: «Очень» / y=1026.5 «странные дела», 2-й том, год
назад)») with «год назад)» on line 2. The box auto-sizes (fact-box
box starts y=1085.0, below the gloss); on the rendered P5 card the
row sits fully inside the box, nothing overflows or clips, and the
gloss block below is clear. The shipped es-pt sibling's row also
wraps to 2 lines. Not a defect.

## 3. Gates — all re-run myself from scratch (my own scratch dir)

No `checks.py` exists for es-ru; I did not claim one. Tools actually
run (all with `tools/venv/bin/python` unless noted):

- `run.py` (in a scratch copy of the sources, shipped files
  untouched): rc=0, `TOTAL 150`, 0 `FLOW OVERFLOW` / `HEAD TOO
  WIDE`; by page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 /
  P7 12 / P8 38; by level A2 48 / B1 74 / B2 28; by type
  Дополнить предложения 47, Выбрать ответ 52, Подобрать пары 16,
  Составить предложения 7, Преобразовать предложения 6, Верно или
  неверно 4, Заполнить пропуски 13, Перевести 4, Сочинение 1;
  MODELO words 99. Flow ends: P5-main 1302/1560, P5 col3 1520.28,
  P8-keys 2550/2560. Regenerated SVGs byte-identical to shipped
  (`rerun-svg.sha256` == `edition-svg-r5.sha256`). ✓
- `freeze.py baseline` (core): 8/8 byte-identical, core integrity
  confirmed. ✓
- `freeze.py diff` core vs edition, measured myself: added CJK
  chars 13, all U+3000; **added Latin strings 155** (p1 10, p2 10,
  p3 5, p4 7, p5 29, p6 1, p7 25, p8 68); p8 strings +1005.
  My freeze-diff JSON is byte-identical to the builder's
  (`freeze-diff7.json` == `freeze-diff-r5.json`). Diff vs build 6:
  pages 1–4, 6, 7 identical added/removed sets; p5's new added
  strings are reflow fragments of the 7 reframed strings only and
  its new removed strings are the old fragments («llega»,
  «jueves 31», «Ves», «están», «viernes 25 llega», «¿qué pasará
  con Once»); p8 changes by exactly two words (+ADD «среду»,
  −ADD «выходит»). No Spanish target word lost outside the
  reframe. ✓
- `p8.py extract --total 150`: edition 150/150, core 150/150. ✓
- `p8.py compare --core-dir … --edition-dir … --target es --total 150`:
  rc=0, **CLEAN**, missing=[], extra=0, keydiff=[137, 138] (the two
  A2 Перевести items — keys legitimately Russian, informational
  per `tools/p8.py`). ✓
- `occlusion_audit.py --selftest`: OK; edition+core: **0 flags**
  (core 0). ✓
- `boxtitle_check.py`: **0 DEFECT, 2 OBSERVE** — P2
  `Рождественские` +175.0 px (core +112.0) and P5 `Цифры` +58.7 px
  (core +17.7); both inherited in class from the core, overhang
  into empty column space, no overlap, no clip. ✓
- `spill_sweep.py`: **0 SPILL, 141 OBSERVE**. The +5 vs build 6
  (136) verified by diffing the OBSERVE JSONs myself: 14 new
  entries vs 9 removed, ALL on P5 — the 2-line fact-box gloss row
  re-split into 9 runs (was 4, net +5: «странные», «дела»,
  «», 2-», «й», «том», «, », «год», «назад», «)») plus y-shifts
  of the same items («Vecna?» 479.4→515.8, «Пояснение — la
  escucha,» 1087.1→1123.5, «redes.», «Ilustración…»). No new box,
  no real spill. ✓
- `style_check.py` (slimmed print PDF): rc=0; badges 138, no
  mismatches; CJK chars in visible text: 0; P8 min font 10.12 pt. ✓
- `pdf_edge_scan.py` (D2 junction scan, delivered print PDF,
  200 dpi): 8 pages, **0 TOUCH, 0 NEAR**; min ink distance top
  ~54 pt, bottom 53.6 pt, left ~66 pt, right ~64–66 pt. ✓
- `pdftotext` 4-way identity (print/web × slim/fat, plain +
  `-layout`): all four byte-identical; 57,690 bytes plain,
  120,856 bytes `-layout` (build 6: 57,585 / 120,574; the +105/+282
  is the reframed text). ✓
- `three_way_check.py` (CORRECTED checker, re-run myself from the
  build-7 builder scratch, adapted to MY OWN registry dumped from
  my rerun copy — byte-identical to the builder's build-7
  registry): (a) registry vs core 147/150 — diffs only 137, 138
  (Russian Перевести keys) + 150 (Сочинение explanation-layer
  label); (b) registry vs printed P8 keys 150/150, missing=[];
  Q150 prints «✓ См. образец в разделе H на этой странице
  (99 слов)»; (c) key-in-article genuinely checks the Russian
  type: Дополнить предложения 47 items, 32 with alpha first word,
  0 missing; all types 133 alpha first words, 0 missing. rc=0. ✓
- P8 last baseline MEASURED from PDF span origins (not the flow
  cursor), re-run myself with the builder's `measure_p8b7.py` on
  the shipped slimmed print PDF: **1904.8 pt = SVG y 2539.7**,
  footer hline 2596 → **56.3 px clear**; SVG-side last baseline
  also 2539.7 («73. favorito — favorito = фаворит»). Identical to
  builds 5–6. Q68/Q69 entries each sit on ONE baseline
  (y=2391.4 / 2421.06; next entry 2450.72). ✓
- Registry diff build 6 → build 7, measured myself: exactly two
  entries differ, both notes only (Q68 «выходит»→«вышел», Q69
  «четверг»→«среду»); no key differs. ✓

## 4. Full end-to-end read — everything verified

- Read all 1,384 lines of `2026-w51-es-ru.text.md` (P1–P8 +
  answers). All 150 answer lines match my own registry dump
  (programmatic check: 150/150, no mismatches) and each key
  matches its exercise stem (three-way check (b) 150/150).
- Arithmetic: 176 + 174 = 350 ✓; Nov 29 → Dec 23 = 24 days ✓;
  Nov 29 → Jan 15–20 = 47–52 days ✓; escrutinio general 4–7 Dec =
  4 days ✓. Model text counted 99 words by hand ✓.
- Weekday pairs checked with `date -d` (Europe/Madrid): jueves 3,
  domingo 6, jueves 10, lunes 14, martes 15, miércoles 16,
  jueves 17, viernes 18, sábado 19, domingo 20, lunes 21, martes 22,
  miércoles 23 Dec 2026; martes 26 / jueves 28 / sábado 30 Jan 2027;
  sábado 6 Feb 2027; miércoles 26 Nov 2025 — all correct. The only
  weekday claims in the edition are the ones above; no wrong pair
  remains (round 4's F1 is fully resolved).
- Facts (round 4's full sweep re-confirmed for the changed item;
  unchanged facts re-read in the text): El Gordo (Tue 22 Dec, 9:00,
  Teatro Real; 2,870 M, +98 M; 205 series; 100,000 numbers; 1,807
  prize balls; 400,000 / 125,000 / 50,000 per décimo; €20);
  «Corazonada» campaign; tourists Jan–Oct 2026 ≈90 M, spend
  127,524 M; Fira de Santa Llúcia since 1786, 27 Nov–23 Dec;
  La Navideña / Plaza Mayor markets; Goya nominations Tue 15 Dec
  11:00, 232 films, gala Sat 6 Feb 2027 Navarra Arena Pamplona;
  Forqué Sat 19 Dec, 32nd, IFEMA; Benidorm Fest songs Thu 17 Dec,
  896 submissions, artists presented 14 Oct, semis Tue 26 / Thu 28
  Jan 2027, final Sat 30 Jan; «Vengadores: Doomsday» Thu 17 Dec,
  «Dune: Parte tres» Fri 18 Dec, «Puedes verlo todo» Fri 25 Dec;
  words of the year — Oxford «slopaganda» 1 Dec, +1,300%,
  Cambridge «human» 18 Nov, Collins «mogging» 3 Nov,
  Dictionary.com «maxxing» 25 Oct, Fundéu 2025 «arancel» 17 Dec
  2025; OCU cesta +8.6% (17 foods), Nov CPI 4.1%; Randstad 588,365
  contracts, +9.1%; paro −4,234 to ≈2.4 M; pensions +3.5% from Jan
  2027; retirement age 67 from 1 Jan 2027; RAE second vote Thu 10
  Dec; DANA Sun 6 Dec; Granada Capital Europea de la Cultura 2031,
  announced Thu 3 Dec; LaLiga J16 11–14 Dec / J17 19–21 Dec
  fixtures; Champions J6 Tue 8 / Wed 9 Dec; Copa del Rey round of
  32, 15–17 Dec.
- The 29-N election / investidura / gestora scenario on P6 is the
  edition's own premise (core-inherited) and is internally
  consistent; the 19 TO-FILL spots are verbatim and unfilled, as
  required.
- All 8 rendered cards viewed in full (P1–P8): no overlaps, no
  clipping, no cut text. P5 verified in detail: article, fact box
  (2-line gloss row inside the box), shb, etvous + gloss, Q68/Q69/
  Q76/Q78 all render as specified. The two boxtitle OBSERVE items
  are visible as overhang into empty column space only. P8 answers
  end well above the footer (56.3 px clear, measured).

## 5. Systemic observation (NOT a defect, does not block)

The `.text.md` export header (week slug, «production source
manuscript», «## Page PN» headings) is the shared export template,
byte-identical in structure across siblings (checked es-it, es-de,
es-fr headers — same template, same wording). Per the coordinator's
adjudication recorded in the run-log, this is a systemic template
observation, not an edition defect. It does not block the verdict.

**Verdict: FINAL — 0 issues.**
