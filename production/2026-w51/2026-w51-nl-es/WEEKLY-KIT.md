# WEEKLY-KIT — De Lucerna, Nederlands (nl) · VOL.8 · week 14–20 december 2026

Fan-out edition (target=nl, native=es). Build date: 2026-12-08/09.
Builder: W51 fan-out builder (nl-es).
Core: `core-nl` (round-3 FINAL, proofread-round3.md: "Verdict: FINAL —
0 issues."). Only the Spanish explanation layer was translated; Dutch
core text (articles, titles, exercise stems) is byte-identical —
verified by verify_map.py PASS (0 unexpected / 0 missing).
Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-es/`
Scratch (scripts, logs, map, intermediates):
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-es-dec08/`

Core SHAs (measured 2026-12-08, before the fan-out):
- print `De-Lucerna-VOL8.pdf` `d6ae187025557be021eef2a042a2498ac1f2160ca4b8a0f3033dcb733823cf43` (21,727,863 B)
- web `De-Lucerna-VOL8-web.pdf` `85b62728126e8d6a0b2bbd7ed3cc46d578187153656b28d1af96403859f331fc` (1,926,453 B)
- `.text.md` `2026-w51-nl-nl.text.md` `aca27485d4ba2f5f6c7c9a3f719fb9c117944285b504d6d316c996e901de1bec` (52,361 B)
- `ABSTRACT.txt` `ecbe357b6c47e5b7ee698996ee55c1c76cc3201b7153a24b1d756a67a791c296` (452 B)

Own SHAs (final, build 5 + final render 2026-12-09 01:02–01:05Z):
- print `Lucerna-VOL8.pdf` `6046c529a2d6267129d3bff6e2ae78fad3f540718b0789e4970d3a1dda1ee246` (20,274,387 B)
- web `Lucerna-VOL8.web.pdf` `3b40ba8c8d873ecfbfa2b9344bfe831d2644731c15898af372b0491b925581b8` (1,560,963 B)
- `.text.md` `2026-w51-nl-es.text.md` `1eaa14f287a06508f915398df20020518b77855bb32cd14ea1be0f8d87ccdc6b` (56,137 B)
- `ABSTRACT.txt` `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7` (228 B)

## 1. Specificatie

- Week: 2026-W51, 14–20 december 2026 (ma–zo). VOL.8
  (`production/volumes.json`: `"2026-W51": 8`, verified via
  `tools/tables.py vol 2026-w51`).
- 8 pagina's, 1950×2700, 4 kolommen. Structuur per SOP §4.
- 150 oefeningen, genummerd 1–150, registry-generated antwoorden (zie §6).
- Niveaus: A2 47 · B1 71 · B2 32. Per pagina: P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- Model essay P8-H: 98 woorden (opgave: 80–100).
- Masthead: VOL.8. Furniture: W50-template (Spanish explanation layer,
  per W50 same-pair precedent `2026-w50-nl-es`, FINAL after 4 rounds).
  Kicker: `ELKE WEEK IN HET NEDERLANDS　CADA SEMANA`. Masthead:
  `SEMANARIO NEERLANDÉS　VOL.8　BUMA　TOP 2000`. Footer (W50 form):
  `De Lucerna　VOL.8　Texto en neerlandés　Explicaciones en español
  LUCERNA DUTCH WEEKLY`; page line `Página {n} de 8`; gloss prefix
  `Nota — `; P8 separator `— PÁGINA {pg} —`.
- ABSTRACT.txt: Spanish, één regel, geen ASCII double quotes.
- Map: 250 entries, 494 replacements; 82 entries TM-sourced from the
  W50 core-nl → nl-es literal alignment (252 entries, only 3 conflicts),
  the rest freshly translated in W50 style. Only uncovered CJK literal
  is the svglib.py illustration docstring (`Mountains, sun, two stick
  climbers, chrysanthemums — for 重阳.`) — not rendered, correctly
  excluded. Conflict literals (map holds TYPE translation; apply_map.py
  phase 3 post-fixes instr lines with count assertions): `造句` ×16 →
  `Formar frases` ×8 + `Forma la frase` ×8; `翻译` ×8 → `Traducción` ×4
  + `Traducir al español` ×2 + `Traducir al neerlandés` ×2; `写作` ×3 →
  `Escritura` ×2 + `Escribir` ×1.
- E Traducción exercises (P8, Q137–Q140): NL-stem items (Q137, Q138)
  have keys redirected to Spanish; ZH-stem items (Q139, Q140) have
  stems translated to Spanish with instr `Traducir al neerlandés`,
  keys stay Dutch. Q150 key translated:
  `(ejercicio abierto, texto modelo abajo)`; printed Q150 shows
  `✓ Ver el texto modelo en la sección H (98 palabras)`.
- D2 fix ported verbatim from core-ko svglib.py (verified byte-identical
  block after insertion); `_D5_READER` set to `"latin"`; render.py
  print PDF renamed to `Lucerna-VOL8.pdf` per brief §13. All via
  scratch script `patch_sources.py` with exact-match assertions; diff
  vs core shows only those three changes.

## 2. Inhoud per pagina

Contents identical to the core (core-nl WEEKLY-KIT §2). Summary:

- **P1 (A2) — Voorpagina.** Lead: Buma haalt de deadline van donderdag
  17 december niet; advies pas rond 15 januari 2027. Agenda MA 14–VR 18,
  HET WOORD VAN DE WEEK «het minderheidskabinet», Binnenhof-foto (1934),
  WAT IS DE RAAD VAN STATE?, IN HET KORT (Top 2000 / Belastingplan /
  voetbal), BLIKSEMQUIZ (4 MC). 10 oefeningen.
- **P2 (A2) — Leven.** Kerstmarkten (Leiden 17–20 dec; Magisch Maastricht
  tot 27 dec; Valkenburg grotten tot 30 dec) + Dickens Festijn Deventer
  12–13 dec + Amsterdam Light Festival + NS nieuwe dienstregeling zo 13
  dec + schoonmaakstaking + kerstvakantie za 19 dec–zo 3 jan.
  18 oefeningen.
- **P3 (A2→B1) — Cultuur.** Top 2000: stembus sloot ma 7 dec 16:00;
  top 10 ma 7 dec 17:00–18:00 (zie §8 TO-FILL); hele lijst ma 14 dec;
  28e editie; uitzending do 24 dec 23:00. Light Festival + Dickens /
  A Christmas Carol (1843) + afscheid Jeroen Kramer (vr 4 dec, 70 jaar).
  18 oefeningen.
- **P4 (B1) — Sport.** Eredivisie speelronde 15 + stand na 15 ronden
  (PSV 35, Ajax 32, Twente 30, Heerenveen 30, AZ 27, Feyenoord 26) +
  speelronde 16 programma (12–13 dec; uitslagen TO-FILL → VOL.9) +
  speelronde 17 programma (18–20 dec) + KNVB-beker R2 (16–17 dec) +
  WK Darts (11 dec–3 jan) + F1 Abu Dhabi (Verstappen won, 76e GP-zege;
  Antonelli kampioen 442 ptn) + Thialf World Cup 3. 18 oefeningen.
- **P5 (B1) — Jongeren.** 3FM Serious Request (Glazen Huis Markt
  Arnhem, vanaf vr 18 dec) + Spotify Wrapped 2026 (sinds wo 2 dec:
  Lil Kleine #1) + Expeditie Robinson (afl. 7 zo 13 dec, afl. 8 zo 20
  dec) + Winter Vol Liefde seizoen 4 vanaf ma 4 jan 2027.
  18 oefeningen.
- **P6 (B2) — Verdieping.** Fatbike minimumleeftijd 14 (besluit vr 4
  dec) + Intersolve-hack (ontdekt wo 2 dec ~22:00) + Belastingplan
  Eerste Kamer di 15 dec. OEFENDATA-grafiek (verzonnen cijfers,
  gelabeld). 18 oefeningen.
- **P7 (A2/B1/B2) — Taal.** A2 Decemberwoorden + Woorden van het Jaar
  (Cambridge human, Collins mogging, Oxford slopaganda) + B1 zullen +
  infinitief + B2 als-zinnen + PAS OP clinic (3 fouten) + HET WOORD
  «de fatbike» + BRIEVEN VAN LEZERS (voorbeeldbrief van Joris +
  disclosure + belofte VOL.9; geen echte brieven binnen per ter perse)
  + 8 gouden zinnen, verbatim uit dit nummer (P1×2, P2×2, P3, P4, P5,
  P6) + VOLGENDE WEEK (VOL.9). 12 oefeningen.
- **P8 — Toets.** A kroniek-cloze (8) · B algemene MC (8) · C leestekst
  «Lisa» + 4 MC · D zinnen maken (4) · E vertalen (4) · F woorden
  matchen (4) · G dialoog Glazen Huis (5) · H schrijven + model essay
  (98 woorden). Alle antwoorden per pagina, met Spanish toelichting.
  38 oefeningen.

## 3. Bronnen

Same as the core (core-nl WEEKLY-KIT §3, all verified 2026-12-07):
Buma (raadvanstate.nl + ANP via ND), Eredivisie MD15/MD16/MD17
(fr12.nl, fr-fans.nl, topscorersfootball.com, vavel.it), 3voor12 Song
van het Jaar 2026 (IJSLAND «TIJDSGEEST»), F1 Abu Dhabi (zo 6 dec),
Oxford/Cambridge/Collins Word of the Year 2026, Thialf World Cup 3
(4–6 dec), Intersolve, KNVB-beker R2, WK Darts 2026/27, Robinson 2026,
trend pool `hidden_files/w51/trend-nl.md` (15 items, onderzocht
ma 2026-12-07). Weekdagen geverifieerd via `date -d`
(Europe/Amsterdam): ma 14 … zo 20 dec 2026.

## 4. Afbeeldingen (alleen publiek domein / CC0)

Same as the core (core-nl WEEKLY-KIT §4): P1 binnenhof.jpg (Berit
Wallenberg 1934, PD-1996) · P2 westertoren.jpg (Wim van Rossem / Anefo,
CC0) · P3 gracht.jpg (W. Punt / Anefo, CC0) · P4 elftal1912.jpg
(Spaarnestad Photo, PD) · P5 strand.jpg (Elise Iovenko / Unsplash, CC0)
· P6 fietsen.jpg (Dersh, PD) · P7 boeken.jpg (Cristina Gottardi /
Unsplash, CC0) · P8 pen.jpg (Aaron Burden / Unsplash, CC0) · all
lucerna-moth.svg (vereist door svglib.py). Bijschriften: NL.

## 5. Build / reproduce

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-es
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # bouwt svg/*.svg, registry 150
# render (alleen met render lock + free -m available >= 500 MB):
# waiter: scratch-fanout-nl-es-dec08/render_driver.sh (polls every 5s, claims lock, runs render.py + webpdf.py, releases)
# gates (vanuit repo root):
tools/venv/bin/python tools/freeze.py baseline  # + diff
tools/venv/bin/python tools/p8.py compare
tools/venv/bin/python tools/occlusion_audit.py
tools/venv/bin/python tools/boxtitle_check.py
tools/venv/bin/python tools/spill_sweep.py
# edition self-checks + three-way (scratch):
/home/hatch/workspace/weekly-git/tools/venv/bin/python scratch-fanout-nl-es-dec08/checks.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python scratch-fanout-nl-es-dec08/three_way_check.py
# .text.md export (from SVG <text> elements, never from PDF):
/home/hatch/workspace/weekly-git/tools/venv/bin/python scratch-fanout-nl-es-dec08/export_text_fanout.py <edition-dir>
```

Map / apply flow (two-phase, counts asserted, abort on any mismatch):
`map.json` + `apply_map.py` in the scratch dir; `verify_map.py`
checks 0 unexpected / 0 missing literals and a byte-identical core
layer. Edition `.py` sources are never edited with write/edit tools —
only via exec-run Python replacement scripts with count assertions
(fix_build2.py / fix_build4.py / fix_build5.py pattern).

## 6. Metingen

- Registry: TOTAL 150 — A2 47 · B1 71 · B2 32; per pagina
  10/18/18/18/18/18/12/38; types (core): 完成句子 64 · 单选 45 ·
  词汇配对 8 · 判断对错 7 · 造句 8 · 完形单选 13 · 翻译 4 · 写作 1
  (type string in this edition: `Completar frases`).
- Flows (final, build 5, zero `!!`): P1-headline 1408 (bottom 1828),
  P1-extra 2229 (2300), P1-quiz 2521 (2560), P2-feature 1158 (1540),
  P2-ex 2473, P3-feature 1172 (1540), P3-ex 2526, P4-feature 1511
  (1560), P4-ex 2435, P5-main 960 (1560), P5-ex 2524, P6-main 1544
  (1560), P6-ex 1926, P7-a2 1509 / b1 1312 / b2 1279 (1560), P7 col3
  1830.0, P8-ex 940 (1252; photo placed at 1439.5, 956.3, ends 1253.8
  — caption ends 10.2px above the answers rule at 1264; no
  collision), P8-keys 2460 (2560).
- Render (final): lock claimed after 457 attempts (~38 min queue),
  RENDER-CHAIN-OK 2026-12-09T01:05:04Z, lock released cleanly.
  Print `Lucerna-VOL8.pdf` 20,274,387 B, sha256
  `6046c529a2d6267129d3bff6e2ae78fad3f540718b0789e4970d3a1dda1ee246`.
  Web `Lucerna-VOL8.web.pdf` 1,560,963 B, sha256
  `3b40ba8c8d873ecfbfa2b9344bfe831d2644731c15898af372b0491b925581b8`.
  8 pages, 1462.5 × 2025 pts. pdftotext -raw: print vs web
  **byte-identical**, 53,302 bytes each.
- `.text.md` `2026-w51-nl-es.text.md`: 56,137 B, 4,180 lines, sha256
  `1eaa14f287a06508f915398df20020518b77855bb32cd14ea1be0f8d87ccdc6b`
  (exported from the build-5 SVGs after the final render; the P1 box
  title change `EN CIFRAS` → `CIFRAS` is in).
- ABSTRACT.txt: 228 B, sha256
  `84f6dd9e7b7b75cf86e6f5ef450f67bd7417a69f93d48d5625de40be7d894ce7`.
- SVG hashes (build 5, final):
  - p1-voorpagina `6de42081199bbdde5fbaf1a44bf3e67d8f6a8397770db578a8abb17c02a2e731`
  - p2-leven `8b7a41000aa104a081d6e1fd7ffa049feabbbe446e741bb36eccdf6818f6eb3d`
  - p3-cultuur `9250055e113434715ee1ac891ab2ff4107394dd13b7ae55e6113fbf2d9b6385c`
  - p4-sport `8cc7dac82ebb4f52ef67afe6162bb6dd5d8b2224979903fd08a2e8c0cd71efea`
  - p5-jongeren `74c3a060019459a3e43b7d5193529828f02698e40f29a730017c4bc3e64f42b5`
  - p6-verdieping `8386ef03531a4fa460348d830589865bbb91cbf817f6d42758c99b08cc198e75`
  - p7-taal `206d1e5bbc3e42587ac9c149d4a8b01761676a434b6765769b4f3680c43ccd3d`
  - p8-toets `d7e083f79a33deec614bef3b6227670f67a5bc33cac8365875a9e7bb366f4efe`
- Gates (final, build 5 + final render; logs in the scratch dir):
  freeze baseline **8/8 byte-identical**; freeze-diff adjudication
  **PASS**; p8 extract **150/150**, compare **CLEAN**
  (missing=[], extra_count=0, keydiff=[137, 138]); occlusion audit
  **0 flags**; boxtitle_check **0 DEFECT, 1 OBSERVE** (P4, inherited);
  spill_sweep **1 SPILL, 74 OBSERVE** (the SPILL inherited from core);
  checks.py **PASS**; three-way check **THREE_WAY PASS** (final run
  on the final render).
- P8 minimum font size: **10.12pt ≥ 9.75pt**, identical to core.
  P8 true last-line baseline (SVG text-node max y): **2624.0**,
  identical to core (answers last line 2551.3, identical to core).
- D2 junction re-test (crops from the final cards): P1 kicker, P1
  masthead + moth, P1 box title, P2 box title, P7 HET WOORD title,
  P8 title band, P8 photo + caption — all clean. P1 masthead ink
  bottom ~341 vs moth top 384.5 (43px clear); kicker at y=92 vs
  moth at y=384.5 — no collision (measured from the SVG, confirmed
  on the card).
- Occlusion-audit blind spot (carried from core KIT §6): the audit
  sees text-vs-later-drawn-filled-rect as 0 flags — visual check
  still required. Done here: P7 golden sentences fully visible, no
  overlap with the VOLGENDE WEEK box (see proofread-round1-self.md).

## 7. Proofread

- proofread-round1-self.md (eigen ronde, in edition dir): full read
  of the final render, all 8 cards in halves + D2 crops. **CLEAN** —
  no new findings. The only anomalies are the two inherited core
  items (P2 spill, P4 boxtitle OBSERVE), both also present in the
  round-3 FINAL core. This round does NOT self-certify FINAL.
- Onafhankelijke proofreader volgt (niet mijn taak).

## 8. TO-FILL / beloftes naar VOL.9 + pers-tijd-notitie

Inherited verbatim from the core (core-nl WEEKLY-KIT §8).

**Pers-tijd:** deze core is gebouwd op 2026-12-07 (ochtend EST),
spiegelend aan W50 (gebouwd 30 nov → final 5 dec voor week 7–13 dec).
Gebeurtenissen van 14–15 dec vallen NA de pers-tijd en staan er
daarom als preview in, met resultaat-belofte naar VOL.9 — dezelfde
behandeling die W50 gaf aan de top-10-aankondiging van 7 dec.

- **Top 2000 top 10 (2026):** wordt pas ma 7 dec 17:00–18:00 CET
  bekendgemaakt (na deze build). P3 staat als preview («De top 10
  zelf stond bij het ter perse gaan nog niet vast — je leest hem in
  VOL.9») + P1 IN HET KORT noemt alleen het tijdstip. De in
  zoekresultaten circulerende top 10 is die van **2025** — niet
  gebruiken.
- **Volledige Top 2000-lijst (ma 14 dec, verwacht 13:00–14:00):**
  preview in P3 + P7 VOLGENDE WEEK; resultaat naar VOL.9
  (W50-belofte 2).
- **Belastingplan-stemming Eerste Kamer (di 15 dec):** preview in
  P1/P6; uitslag naar VOL.9 (W50-belofte 3).
- **Speelronde 16-uitslagen (12–13 dec):** TO-FILL → VOL.9. P4
  col-3-box zegt dit expliciet («SPEELRONDE 16: NOG ONBEKEND»).
- **Brieven + beste P8-teksten:** geen echte brieven binnen per ter
  perse → voorbeeldbrief Joris + disclosure, belofte naar VOL.9
  (W50 universele belofte; F-MAIL-regel: alleen brieven die de
  gebruiker direct stuurt tellen).
- **Kerstvakantie vanaf za 19 dec:** gedekt op P1/P2 (W50-belofte 5).
- **MD17-tijden:** de trend-pool gaf GMT-tijden (13:30/15:45/19:00);
  dit nummer gebruikt CET (20:00/16:30/18:45/21:00/12:15/14:30/16:45)
  — geverifieerd via vavel (GMT) + gzt (+03:00) + today-predictions.

## 9. Ruimte-inkortingen (fan-out; bewuste inhoudsverliezen, geen fouten)

Spanish is longer than the compact Chinese it replaces; builds 1–5
fixed every overflow by shortening Spanish strings only (see
FIX-LOG.md for the full record):

- Build 2 (35 counted replacements): F1 P1 bridge kept (W50 form);
  F2 P1 box rows → 2 lines each (parentheticals shortened, dates
  dropped — Dutch carries them); F3 P6 gloss → 4 lines; F4 P7 col3
  −175px (PAS OP notes, HET WOORD Spanish, BRIEVEN disclosure
  shortened; BRIEVEN height-formula string aligned to the
  already-shorter drawn string — a core quirk); F5 P8 bridge 3 → 2
  lines; F6 Q139 stem 2 → 1 line (`Las Navidades empiezan el sábado
  19 de diciembre. → ___`); F7 22 of 23 grown P8 notes shortened to
  1 line each (Q137 keeps 2 lines: its key is the redirected Spanish
  sentence itself).
- Build 3 (1 replacement): P8 bridge 2 → 1 line
  (`Sin una única respuesta correcta.`).
- Build 4 (2 replacements): O1 P2 feature title gloss → mixed case
  `Cuatro palabras clave` (occlusion fix); O2 P7 HET WOORD title
  size 23 → 18 (verbatim W50 port).
- Build 5 (2 replacements): O3 P1 box title gloss `EN CIFRAS` →
  `CIFRAS`; O4 P2 box title tsize 23 → 21 for that box only.
- Core content (articles, titles, exercise stems) is untouched —
  no Dutch fact was cut or changed by the fan-out.

## 10. Open punten / voor de coördinator

- **Furniture-label interpretation (task note vs W50 precedent):**
  the task note says furniture labels keep Chinese and only the
  English gloss is translated. For nl the furniture label is Dutch
  and the gloss is Chinese, so the gloss is what got translated —
  per the W50 same-pair FINAL precedent (`2026-w50-nl-es`: Dutch
  core text byte-identical; Chinese explanation layer fully replaced
  by Spanish). Flagged for coordinator confirmation; the edition
  follows the W50 precedent.
- **Footer deviation from tables.py:** the footer follows the W50
  form (`De Lucerna　VOL.8　Texto en neerlandés　Explicaciones en
  español　LUCERNA DUTCH WEEKLY`), deviating from the tables.py
  canonical form.
- **P8 separator:** `— PÁGINA {pg} —` per tables.py canonical es
  form + W51 zh-cn-es precedent. (W50 nl-es kept Dutch `PAGINA`,
  treated as a W50 miss.)
- **keydiff [137, 138]:** the two NL-stem E exercises have keys
  redirected to Spanish (W50 precedent); p8 compare is CLEAN
  otherwise.
- **Q59 CORE_DESIGN:** key `scoorde` never appears in the article —
  verb-conjugation exercise (stem gives the infinitive `scoren`;
  the learner forms the past tense). Same class as zh-cn-es Q112.
  Identically in the core; not a defect.
- **Q137 keeps 2 lines:** its key is the redirected Spanish
  sentence and cannot fit on one line; P8-keys still within bounds
  (2460/2560).
- **Inherited P2 spill (+7.77px):** `WIST JE DAT?` box, line
  `lijnnummers IC, ICD en S.` below the box bottom — identical in
  the round-3 FINAL core (spill_sweep on core-nl gives the same
  SPILL). Not a fan-out defect; left as is.
- **Inherited P4 boxtitle OBSERVE:** `SPEELRONDE 16: NOG ONBEKEND`
  over=+40.5px, exactly as in core. Not a defect; left as is.
- **P8 photo caption:** ends 1253.8, 10.2px above the answers rule
  at 1264; no collision (visually confirmed).
- **Render-queue incidents:** see FIX-LOG.md (00:10Z stale ownerless
  dir removed by rmdir after verification; nl-it orphan lock
  00:14–00:33Z not touched by me, queue drained on its own; my
  driver claimed after 457 attempts, RENDER-CHAIN-OK 01:05:04Z).
- No other open points. No git ops done; no publishing; nothing
  deleted.
