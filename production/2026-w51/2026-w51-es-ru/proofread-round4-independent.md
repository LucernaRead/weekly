# Independent proofread — round 4 — 2026-w51-es-ru, build 6

Independent proofreader (did not build or fix this edition). Full SOP §8
round from scratch on the shipped build-6 artifacts, 2026-12-08.
Scratch: `hidden_files/w51/scratch-proof-es-ru-r4-dec08/` (run log,
freeze/p8/occlusion/boxtitle/spill/edge JSONs, text-layer extracts,
registry, three-way log, P8 baseline log).

## 1. SHAs and sizes — all match the task's expected values

| file | bytes | SHA-256 | verdict |
|---|---|---|---|
| `La-Lucerna-VOL8-es-ru.pdf` | 390,184 | `6a6f0695f69c3dda16617fd3e50a048c63202373b35907662c8b28a2cfbee2ff` | match |
| `La-Lucerna-VOL8-es-ru-web.pdf` | 429,685 | `bcc925e8750482924e2ebbde08057932f703e793702cfa41d721bde2d59a528b` | match |
| `2026-w51-es-ru.text.md` | 62,011 | `279d90fdce1627ef0b60ebc9fc5e024fa96110e6aed1dd3843558577873b71ed` | match |
| `ABSTRACT.txt` | 445 | `5d1eac786ab5df900e93875c4ef6cc19f662159cfc352a08984e19b8399c93d5` | match, unchanged |

SVG hashes vs KIT §9 — all 8 match (`edition-svg-r4.sha256` in my
scratch). Diff vs build 5 (`scratch-fix-es-ru-r2-dec08/edition-svg-build5.sha256`):
only `p8-ejercicios.svg` changed (`c55108e2…` → `c71520fd…`); p1–p7
byte-identical.

## 2. Note 14 (fix 6) — VERIFIED CORRECT

- `content12.py:264`: `«Навиденья» на Пласа-де-Эспанья — до 7 января` ✓
- `2026-w51-es-ru.text.md:1111`: same string ✓
- Registry Q14: key `7`, note `«Навиденья» на Пласа-де-Эспанья — до 7 января` ✓
- P8 SVG: the entry's runs all sit on ONE baseline, y=1791.56
  (`14. 7 — «` + `Навиденья` + `» на Пласа-де-Эспанья — до 7 января`) ✓
- Rendered P8 card viewed: entry is one line in the answers block ✓
- Rendered PDF text layer (`pdftotext -layout`, line 823): one line ✓
- P8 last baseline re-measured from PDF span origins (not the flow
  cursor): 1904.8 pt = SVG 2539.7, footer hline 2596 → 56.3 px clear,
  identical to build 5 (`measure_p8b-r4.log`) ✓
- Fact: La Navideña is at Plaza de España, 21 Nov – 7 Jan, with the
  600 m² ice rink — confirmed against 2026-12-08 sources
  (geocalia.com, madridlover.com, todoweekend.com).

### «Пласа-Майор» sweep — exactly the 2 legitimate market facts

- `content12.py:188` / `text.md:215`: Plaza Mayor market, 27 Nov–31 Dec,
  104 casetas ✓ (confirmed: Plaza Mayor market open 27 Nov–31 Dec 2026)
- `content12.py:282` / `text.md:1125` / registry Q21 note:
  `Пласа-Майор: 104 палатки` ✓
- `text.md:937`: `Ярмарка на Пласа-Майор работает с 27 ноября по 31 декабря.` ✓
- Registry: only Q21's note contains «Пласа-Майор»; only Q14's note
  contains «Пласа-де-Эспанья». No other occurrence anywhere in the note
  layer. ✓

### Notes 45 / 135 (build-5 copular fixes) — still correct

- Q45 (`content34.py:106`, registry, `text.md:1183`):
  `Подлежащее + глагол-связка + именная часть + время` ✓
- Q135 (`content8.py:65`, registry, `text.md:1373`):
  `Время + глагол-связка + подлежащее` ✓
- `дополнение`: 0 hits in registry and text.md ✓

## 3. Gates — all re-run myself from scratch (my own scratch dir)

No `checks.py` exists for es-ru; I did not claim one. Tools actually run
(all with `tools/venv/bin/python` unless noted):

- `run.py` (in a scratch copy of the sources, shipped files untouched):
  rc=0, `TOTAL 150`, 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; by page
  P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38; by level
  A2 48 / B1 74 / B2 28. Regenerated SVGs byte-identical to shipped
  (`rerun-svg.sha256` == `edition-svg-r4.sha256`). ✓
- `freeze.py baseline` (core): 8/8 byte-identical, core integrity confirmed. ✓
- `freeze.py diff` core vs edition, measured myself: added CJK chars 13,
  all U+3000; **added Latin strings 137** (p1 10, p2 10, p3 5, p4 7, p5 11,
  p6 1, p7 25, p8 68); p8 strings +1005. The count does NOT move to 138 —
  the note change is Cyrillic-only, so 137 is the true measured number. ✓
- `p8.py extract --total 150`: edition 150/150, core 150/150. ✓
- `p8.py compare --core-dir … --edition-dir … --target es --total 150`:
  rc=0, **CLEAN**, missing=[], extra=0, keydiff=[137, 138] (the two A2
  Перевести items — keys legitimately Russian, informational per
  `tools/p8.py`). Re-run WITH `--total 150` as required; rc=0. ✓
- `occlusion_audit.py --selftest`: OK; edition+core: **0 flags** (core 0). ✓
- `boxtitle_check.py`: **0 DEFECT, 2 OBSERVE** — P2 `Рождественские`
  +175.0 px (core +112.0) and P5 `Цифры` +58.7 px (core +17.7); both
  inherited in class from the core, overhang into empty column space,
  no overlap, no clip. ✓
- `spill_sweep.py`: **0 SPILL, 136 OBSERVE**. ✓
- `style_check.py` (slimmed print PDF): rc=0; badges 138, no mismatches;
  CJK chars in visible text: 0; P8 min font 10.12 pt. ✓
- `pdf_edge_scan.py` (D2 junction scan, delivered print PDF, 200 dpi):
  8 pages, **0 TOUCH, 0 NEAR**; min ink distance top ~54 pt, bottom
  53.6 pt, left ~66 pt, right ~64–66 pt. No sub-1.0 pt junction to
  adjudicate — nothing below threshold. ✓
- `pdftotext` 4-way identity (print/web × slim/fat, plain + `-layout`):
  all four byte-identical; 57,585 bytes plain, 120,574 bytes `-layout`. ✓
- `three_way_check.py` (corrected checker, adapted to my own registry
  dumped from the build-6 sources): (a) registry vs core 147/150 —
  diffs only 137, 138 (Russian Перевести keys) + 150 (Сочинение
  explanation-layer label); (b) registry vs printed P8 keys 150/150;
  (c) Дополнить предложения 47 items, 32 alpha first word, 0 missing;
  all types 133 alpha first words, 0 missing. rc=0. ✓

Side note (process, not a defect): `dump_reg.py` hardcodes its output
path to the build-1 fanout scratch (`scratch-fanout-es-ru-dec08/registry.json`);
running it overwrote that file. The resulting file is byte-identical to
the build-6 registry (`scratch-fix-es-ru-note14-dec08/registry.json`),
so no content diverged; the build-6 registry itself was untouched.

## 4. ISSUE F1 — STRANGER THINGS presented as arriving in December 2026

The P5 «Stranger Things» item presents the season-5 release as a
December 2026 event. It aired in 2025.

Evidence in THIS edition:

- Article, `content56.py:24` / `text.md:603`: «el viernes 25 de
  diciembre llega a Netflix el volumen 2 de la temporada final de
  «Stranger Things»… El volumen 1 se estrenó el 26 de noviembre…
  El capítulo final, el jueves 31 de diciembre, también en cines en
  Estados Unidos.»
- Fact box, `content56.py:29` / `text.md:613`: «25 — de diciembre,
  viernes: «Stranger Things», volumen 2»
- shb, `content56.py:39` / `text.md:623`: «el viernes 25 llega
  «Stranger Things»»
- etvous, `content56.py:51` / `text.md:631,633`: «¿Ves «Stranger Things»
  el 25 o esperas al final?»
- Exercises: `text.md:649` (Q68 stem), `text.md:675` (Q76 stem),
  `text.md:987` (Q120 stem)
- Keys: Q68 note «2-й том «Очень странных дел» выходит 25 декабря»
  (`text.md:1206`); Q69 note «Финал — в четверг, 31 декабря, и в кино
  США» (`text.md:1207`); Q76 key `viendo` / Q78 key `esperando`
  (watching/waiting for the 25th / the finale, `text.md:1214,1216`);
  Q81 note «1-й том вышел 26 ноября, платформа рухнула»
  (`text.md:1219`); Q120 note ««Очень странные дела» возвращаются
  25 декабря» (`text.md:1358`).
- Rendered P5 card viewed: the item reads as a coming attraction for
  the issue week (14–20 Dec 2026), with «llega» in the present tense.

Real dates (fresh-checked 2026-12-08, en.wikipedia.org/wiki/Stranger_Things_season_5
and corroborating trade coverage): Volume 1 (4 episodes) premiered
**Wednesday, November 26, 2025**; Volume 2 (3 episodes, «Shock Jock»,
«Escape from Camazotz», «The Bridge») **Thursday, December 25, 2025**;
the finale **Wednesday, December 31, 2025**, with the limited US
theatrical release that same evening. The edition's weekdays
(Friday 25, Thursday 31) match **2026**, not the real 2025 dates
(`date -d`: 2025-12-25 Thursday, 2025-12-31 Wednesday;
2026-12-25 Friday, 2026-12-31 Thursday). The episode titles, the
4+3 episode counts, the platform-crash detail and the US theatrical
release are all correct — only the year (and therefore the weekdays)
is wrong: the whole item is framed as still to come in December 2026,
a year after it aired.

This is a core-inherited factual defect, present in this edition's
article, fact box, shb, etvous, exercises and six keys. Per the task
brief it blocks FINAL; the anniversary reframe fix follows separately.

## 5. Full end-to-end read — everything else verified

- Read all 1,383 lines of `2026-w51-es-ru.text.md` (P1–P8 + answers).
  All 150 keys match the registry (three-way check (b) 150/150) and
  each key matches its exercise stem.
- Arithmetic: 176 + 174 = 350 ✓; Nov 29 → Dec 23 = 24 days ✓;
  Nov 29 → Jan 15–20 = 47–52 days ✓; escrutinio general 4–7 Dec =
  4 days ✓. Model text counted 99 words ✓.
- Weekday pairs checked with `date -d` (Europe/Madrid): jueves 3,
  domingo 6, jueves 10, viernes 11, lunes 14, martes 15, miércoles 16,
  jueves 17, viernes 18, sábado 19, domingo 20, lunes 21, martes 22,
  miércoles 23 Dec 2026; martes 26 / jueves 28 / sábado 30 Jan 2027;
  sábado 6 Feb 2027 — all correct. (The only wrong weekday pairs in
  the edition are the Stranger Things ones, F1.)
- Facts fresh-checked against 2026-12-08 sources, all correct:
  El Gordo (Tue 22 Dec, 9:00, Teatro Real; 2,870 M, +98 M; 205 series;
  100,000 numbers; 1,807 prize balls; 400,000 / 125,000 / 50,000 per
  décimo; €20); «Corazonada» campaign (organ-donor tribute);
  tourists Jan–Oct 2026 ≈90 M, spend 127,524 M (INE, 2 Dec 2026);
  Fira de Santa Llúcia since 1786, 27 Nov–23 Dec; La Navideña /
  Plaza Mayor markets (see §2); Goya nominations Tue 15 Dec 11:00,
  Irene Escolar + Ricardo Gómez, YouTube, 232 films, gala Sat 6 Feb
  2027 Navarra Arena Pamplona; «La bola negra» 10 Feroz nominations,
  Spanish Oscar candidate; Forqué Sat 19 Dec, 32nd, IFEMA, Gorka Otxoa
  + Rocío Muñoz, «La bola negra» 5 nominations, César Benítez Medalla
  de Oro, series nominees as listed; Benidorm Fest songs Thu 17 Dec,
  896 submissions, artists presented 14 Oct, semis Tue 26 / Thu 28
  Jan 2027, final Sat 30 Jan, Palau d'Esports l'Illa, Eurovision
  participation undecided; «Vengadores: Doomsday» Thu 17 Dec (Spain),
  «Dune: Parte tres» Fri 18 Dec, «Puedes verlo todo» Fri 25 Dec,
  Dune re-releases from 4 Dec; words of the year — Oxford
  «slopaganda» 1 Dec, +1,300%, Cambridge «human» 18 Nov, Collins
  «mogging» 3 Nov, Dictionary.com «maxxing» 25 Oct, Fundéu 2025
  «arancel» 17 Dec 2025; OCU cesta +8.6% (17 foods, highest since
  2018), Nov CPI 4.1%; Randstad 588,365 contracts, +9.1%; paro −4,234
  to 2,418,399 (≈2.4 M); pensions +3.5% from Jan 2027, definitive
  figure Tue 15 Dec; retirement age 67 from 1 Jan 2027; RAE second
  vote Thu 10 Dec (Fernández-Ordóñez vs Cebrián); DANA Sun 6 Dec
  (Valencia city 81.2 l/m², >100 l/m² at points in the province;
  Valencia Marathon ran in rain); Granada Capital Europea de la
  Cultura 2031, announced Thu 3 Dec, Museo Arqueológico Nacional,
  Tanja Mlaker, beat Cáceres / Las Palmas de Gran Canaria / Oviedo,
  shares title with Victoria (Gozo, Malta); LaLiga J16 11–14 Dec
  closing Espanyol–Celta Mon 14 21:00; J17 19–21 Dec — every fixture
  and time matches the official schedule (Barça–Real Sociedad Sat 19
  21:00, Deportivo–Real Madrid Sun 20 21:00 Riazor, Athletic–Betis
  Mon 21 21:00, Getafe–Levante unprogrammed); Champions J6 Tue 8 /
  Wed 9 Dec — Villarreal–Sabah 18:45, Barça–City 21:00, Betis–Como
  18:45, Arsenal–Real Madrid 21:00, PSV–Atlético 21:00, five Spanish
  teams, J7 19–20 Jan 2027; Champions after MD5 — Real Madrid 15/15,
  only perfect record, 1st; Barcelona 4th with 12; Copa del Rey
  round of 32, 15–17 Dec — every tie, day and time matches RFEF
  (Zaragoza–Barça Tue 15 21:00, Zamora–Betis Tue 19:00,
  Cartagena–Sevilla Tue 21:00, Reus–Real Sociedad Wed 16 19:00,
  Arosa–Atlético Wed 21:00, Sant Andreu–Valencia Wed 21:00,
  Granada–Athletic Thu 17 21:00, Real Ávila–Real Madrid Thu 21:00).
- The 29-N election / investidura / gestora scenario on P6 is the
  edition's own premise (core-inherited) and is internally consistent;
  the 19 TO-FILL spots are verbatim and unfilled, as required.
- All 8 rendered cards viewed in full (P1–P8): no overlaps, no
  clipping, no cut text; TO-FILL boxes legible; P7 full-width parens
  render correctly after font_dedup; P8 answers end well above the
  footer (56.3 px clear, measured). The two boxtitle OBSERVE items
  are visible as overhang into empty column space only.

## 6. Systemic observation (NOT a defect, does not block)

The `.text.md` export header (week slug, «production source
manuscript», «## Page PN» headings) is the shared export template,
byte-identical in every sibling — a systemic observation, not an
edition defect. Recorded only; not fixed here.

## Issues list

- **F1 — Stranger Things year wrong (P5, §4 above).** Season 5
  presented as arriving in December 2026; it aired in 2025
  (Vol 2 Thu 25 Dec 2025, finale Wed 31 Dec 2025). Touches the
  article, fact box, shb, etvous, exercises and keys Q68/Q69/Q76/
  Q78/Q81/Q120. Blocks FINAL.

**Verdict: NOT FINAL — 1 issue.**
