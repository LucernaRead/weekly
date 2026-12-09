# WEEKLY-KIT — De Lucerna, Nederlands (nl) · reader Portuguese (pt) · VOL.8 · week 14–20 december 2026

Fan-out edition (target=nl, reader=pt). Build date: 2026-12-08–09. Builder: `fanout-nl-pt-dec08`.
Source: `core-nl` FINAL (proofread-round3, 2026-12-08, verdict FINAL — 0 issues). Core untouched; fan-out only.
Fan-out dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-pt/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-pt-dec08/`
Translation map: 254 entries (`map.json`, built by `build_map.py` from the nl-en inventory + 1 extra Q150 key). Portuguese is European (tu forms: vais/envia/escreve; "comboio", "época", "rinque de gelo", "Neerlandês" for Dutch).

## 1. Specificatie

- Week: 2026-W51, 14–20 december 2026 (ma–zo). VOL.8 (`production/volumes.json`: `"2026-W51": 8`).
- 8 pagina's, 1950×2700, 4 kolommen. Structuur per SOP §4 (same as core-nl).
- 150 oefeningen, genummerd 1–150, registry-generated antwoorden (zie §6).
- Niveaus: A2 47 · B1 71 · B2 32. Per pagina: P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- Model essay P8-H: 98 woorden (opgave: 80–100).
- Type names (PT, ko-pt precedent): Texto com lacunas / Escolha múltipla / Completar a frase / Preencher / Formar frases / Ligar as palavras / Verdadeiro ou falso / Traduzir / Escrever. Gloss prefix "Nota — ". Q150 key label "(pergunta aberta, ver o modelo abaixo)".
- Masthead/footer: `The Lucerna　SEMANÁRIO NEERLANDÊS VOL.8　TEXTO EM NEERLANDÊS　EXPLICAÇÕES EM PORTUGUÊS`. Tagline: `TEXTOS EM NEERLANDÊS　EXPLICAÇÕES EM PORTUGUÊS — A EDIÇÃO PARA OS LEITORES DE LÍNGUA PORTUGUESA`.
- ABSTRACT.txt: Portuguese, één regel, geen ASCII double quotes, 582 B.
- D2: ported from core-ko into svglib.py (trailing-space runs advance by unkerned width, sum of per-char advances).
- CJK: 0 CJK chars in all 7 build sources; edition SVGs carry only U+3000 separators in PT furniture strings + the inherited moth mark 三色蛾 on p1 (byte-identical to core p1).

## 2. Inhoud per pagina

Same Dutch content as core-nl (see core KIT §2), with Portuguese explanations. Per-page summaries:

- **P1 (A2) — Voorpagina.** Lead: Buma haalt de deadline van donderdag 17 december niet; advies pas rond 15 januari 2027. Agenda MA 14–VR 18, inhoud, HET WOORD VAN DE WEEK «het minderheidskabinet», Binnenhof-foto (1934), WAT IS DE RAAD VAN STATE?, IN HET KORT, BLIKSEMQUIZ (4 MC). 10 oefeningen.
- **P2 (A2) — Leven.** Kerstmarkten (Leiden, Maastricht, Valkenburg) + Dickens Festijn Deventer + Amsterdam Light Festival + NS nieuwe dienstregeling zo 13 dec + schoonmaakstaking (~35%) + kerstvakantie za 19 dec–zo 3 jan. 18 oefeningen.
- **P3 (A2→B1) — Cultuur.** Top 2000 (stembus sloot ma 7 dec 16:00; top 10 ma 7 dec 17:00–18:00, preview — zie §8; hele lijst ma 14 dec) + Light Festival + Dickens/A Christmas Carol + afscheid Jeroen Kramer (vr 4 dec). 18 oefeningen.
- **P4 (B1) — Sport.** Eredivisie speelronde 15 + stand + speelronde 16/17 programma's + KNVB-beker R2 + WK Darts + F1 Abu Dhabi (Verstappen 76e GP-zege) + Thialf World Cup 3. 18 oefeningen.
- **P5 (B1) — Jongeren.** 3FM Serious Request (Glazen Huis Markt Arnhem, vanaf vr 18 dec) + Spotify Wrapped 2026 + Expeditie Robinson + Winter Vol Liefde seizoen 4 vanaf ma 4 jan 2027. 18 oefeningen.
- **P6 (B2) — Verdieping.** Fatbike minimumleeftijd 14 + Intersolve-hack + Belastingplan Eerste Kamer di 15 dec. OEFENDATA-grafiek (verzonnen cijfers, gelabeld). 18 oefeningen.
- **P7 (A2/B1/B2) — Taal.** A2 Decemberwoorden + Woorden van het Jaar + B1 zullen + infinitief + B2 als-zinnen + PAS OP clinic + HET WOORD «de fatbike» + BRIEVEN VAN LEZERS (voorbeeldbrief Joris) + 8 gouden zinnen, verbatim uit dit nummer + VOLGENDE WEEK (VOL.9). 12 oefeningen.
- **P8 — Toets.** A kroniek-cloze (8) · B algemene MC (8) · C leestekst «Lisa» + 4 MC · D zinnen maken (4) · E vertalen (4) · F woorden matchen (4) · G dialoog Glazen Huis (5) · H schrijven + model essay (98 woorden). Alle antwoorden per pagina, met Portuguese toelichting. 38 oefeningen.

## 3. Bronnen (alle geverifieerd 2026-12-07, inherited from core-nl)

See core-nl WEEKLY-KIT.md §3 (Buma/raadvanstate.nl + ANP; Eredivisie MD15; MD16/MD17 programma's; F1 Abu Dhabi; Oxford/Cambridge/Collins Word of the Year; Thialf World Cup 3; Intersolve; KNVB-beker R2; WK Darts; Robinson 2026; trend pool `hidden_files/w51/trend-nl.md`). No new facts introduced by the fan-out; all PT strings are translations of the core's verified Dutch/Chinese text.

## 4. Afbeeldingen (alleen publiek domein / CC0, inherited from core-nl)

Same 8 images as core-nl (binnenhof.jpg 1934 PD; westertoren.jpg CC0; gracht.jpg CC0; elftal1912.jpg PD; strand.jpg CC0; fietsen.jpg PD; boeken.jpg CC0; pen.jpg CC0; lucerna-moth.svg required by svglib.py). Captions remain Dutch (shared layer).

## 5. Build / reproduce

```bash
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-nl-pt
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py   # bouwt svg/*.svg, registry 150
# render (alleen met render lock + free -m available >= 500 MB; waiter script in scratch):
sh /home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-nl-pt-dec08/render_driver.sh
#  -> render.py (svg/ -> cards/*.png + Lucerna-VOL8.pdf print) + webpdf.py (Lucerna-VOL8.web.pdf)
# gates (vanuit repo root):
tools/venv/bin/python tools/freeze.py diff --core-svg <core-nl>/svg --edition-svg svg
tools/venv/bin/python tools/p8.py compare --core-dir <core-nl> --edition-dir . --target nl --total 150
tools/venv/bin/python tools/p8.py extract --p8 svg/p8-toets.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py --json <out> svg
tools/venv/bin/python tools/boxtitle_check.py .
tools/venv/bin/python tools/spill_sweep.py .
```

NB: render.py in this edition writes `Lucerna-VOL8.pdf` (inherited name from core; the print PDF does not go into the repo). The first render (01:40–01:41 UTC, run3 SVGs) was superseded: the occlusion/boxtitle fixes were applied after the SVGs were built but before re-running run.py, so that render's PDFs were stale and were replaced by the final render from run5 SVGs.

## 6. Metingen

- Registry: TOTAL 150 — A2 47 · B1 71 · B2 32; per pagina 10/18/18/18/18/18/12/38; types: Completar a frase 64 · Escolha múltipla 45 · Ligar as palavras 8 · Verdadeiro ou falso 7 · Formar frases 8 · Texto com lacunas 13 · Traduzir 4 · Escrever 1. keydiff vs core [137, 138, 150]; typediff 150.
- `run.py` run5 (final): rc=0, zero `!!`. Flow ends: P1-headline 1408 (1828), P1-extra 2229 (2300), P1-quiz 2521 (2560); P2-feature 1130 (1540), P2-ex 2473 (2580); P3-feature 1143 (1540), P3-ex 2526 (2580); P4-feature 1511 (1560), P4-ex 2435 (2580); P5-main 989 (1560), P5-ex 2524 (2580); P6-main 1544 (1560), P6-ex 1926 (2580); P7-a2 1539, b1 1312, b2 1279 (1560), col3 1976.0; P8-ex 940 (1252) with photo placed (ends 1253.8); P8-keys 2551/2560 (9 px spare — tight). P7-a2 1539/1560 (21 px spare); P3-ex 2526/2580; P1-quiz 2521/2560.
- Render (final, run5 SVGs): lock claimed 2026-12-09 01:58:07 UTC via `render_driver.sh` (queue wait ~8 min; holders rotated every ~2–3 min), render.py rc=0 (01:58:33), webpdf.py rc=0 (01:58:49), lock released cleanly (trap). Memory available 1703 MB at driver start. 8 cards regenerated 01:58 UTC.
- Print PDF `Lucerna-VOL8.pdf`: 20,279,833 B, sha256 `81756e150670ff649439c649d036d337d97fb3ead8f7654926180f2ee47ac6ee`.
- Web PDF `Lucerna-VOL8.web.pdf`: 1,566,406 B, sha256 `dc34caea3d0e386b2b8f9f3c49ce622871423991e8e8d0b09ecd04f543a48176`, 54,407 text bytes. pdftotext: print 117,933 B / web 117,933 B; 813 non-empty lines byte-identical; whitespace-stripped md5 identical (`99c1a9df677d3dc44b81605e406106bf`).
- `.text.md` `2026-w51-nl-pt.text.md`: 56,870 B, 1355 lines, 150 exercises, sha256 `50afee2fd2f941258b7c4d98b8145f010df0575116b41b0e7f38dee5b7105320`. Fullwidth colon count 0.
- ABSTRACT.txt: 582 B, sha256 `3325e89dd3018148227b8fd58b9dd23fdb706509bc8876bbb538e08ccf9c1841`.
- P8 true last-line baseline (SVG text max y + PDF span origins, agree exactly): **2551.3** (bottom 2560; last line `38. stembus — stembus = autocarro do voto`).
- P8 answer min font (PyMuPDF, keys flow): **10.12 pt** (floor 9.75 pt).
- Gates (run5 SVGs): freeze baseline 8/8 byte-identical; freeze diff rc=0 (added CJK 9, all U+3000; added Latin 460); p8 extract 150/150; p8 compare CLEAN keydiff=[137, 138]; occlusion 0 flags (selftest OK); boxtitle 0 DEFECT, 1 OBSERVE (inherited P4 +40.5 px); spill 1 SPILL (inherited P2 +7.77 px).

## 7. Proofread

- proofread-round1-self.md (eigen ronde, in edition dir): self-proofread, NOT FINAL certification — an independent round is required. See that file for the full read-through (all 8 cards viewed, P7 attributions checked line by line).
- Coordinator follow-up (2026-12-09): stray core copy `2026-w51-nl-nl.text.md` cmp-verified byte-identical and deleted; Q105 note `wij + zullen: zullen horen` confirmed ASCII `:` (fullwidth-colon count 0 in all build sources + text.md). See FIX-LOG.md.

## 8. TO-FILL / beloftes naar VOL.9 (inherited from core-nl, NOT filled)

- Top 2000 top 10 (2026): preview in P3 + P1 IN HET KORT (announcement Mon 7 Dec 17:00–18:00 CET); result to VOL.9.
- Volledige Top 2000-lijst (ma 14 dec, verwacht 13:00–14:00): preview in P3 + P7 VOLGENDE WEEK; result to VOL.9.
- Belastingplan-stemming Eerste Kamer (di 15 dec): preview in P1/P6; result to VOL.9.
- Speelronde 16-uitslagen (12–13 dec): TO-FILL → VOL.9 (P4 col-3-box: «SPEELRONDE 16: NOG ONBEKEND»).
- Brieven + beste P8-teksten: no real letters received by press time → voorbeeldbrief Joris + disclosure, promise to VOL.9 (F-MAIL rule: only letters the user sends directly count).
- Pers-tijd: core built 2026-12-07; events of 14–15 Dec fall after press time and stand as previews, same treatment as W50.

## 9. Ruimte-inkortingen (bewuste inhoudsverliezen, geen fouten)

Fan-out PT shortenings (see FIX-LOG.md for the full record):

- **Round 1 (overflow):** P6 gloss entry 88 shortened (articles dropped — all five terms are 'de' words, no gender contrast lost); P8-ex bridge entry 0 shortened; P8-keys Q15/Q22/Q29/Q121/Q63 shortened.
- **Round 2 (overflow):** 9 more P8 keys shortened to 1 line (Q23/Q69/Q82/Q94/Q103/Q112/Q116/Q144/Q148). Q135 pattern note and Q33/Q123 deliberately left 2 lines (as in EN).
- **Round 3 (occlusion):** P1 top line `NEERLANDÊS A SÉRIO, TODA A SEMANA` → `NEERLANDÊS A SÉRIO`; P1 agenda subtitle `Os grandes acontecimentos da semana` → `Os grandes eventos da semana`; P2 box title `Uma forma de memorizar` → `Lembrar`; P6 chart title `O gráfico (dados de treino)` → `Gráfico (dados de treino)`.
- **Round 4 (boxtitle):** P1 stats title `A semana em números` → `Números`; P1 agenda subtitle → `Os grandes eventos`; P1 agenda body `Ver as páginas…` → `Ver páginas…`; P6 chart title → `Gráfico (treino)` (full `Dados de treino` note stays in the caption); P7 `A palavra da semana` → `Palavra da semana`.
- Core §9 shortenings inherited unchanged (P1 lead clauses, P2 kop, P4 stand-box, P7 PAS OP #2, etc.) — see core-nl WEEKLY-KIT.md §9.

## 10. Open punten / blockers

- Geen inhoudelijke blocker. Self-proofread CLEAN (see proofread-round1-self.md); independent round still required before FINAL.
- P8-keys ends 2551/2560 (9 px spare) — tight; any future PT lengthening on P8 keys risks re-overflow.
- P8 photo caption ends 1253.8 (keys hline at 1264) — no overlap, but tight.
- P7-overlap blind spot (from core): occlusion audit sees 0 flags for text-vs-later-filled-rect; visual check still needed (done in self-proofread).
