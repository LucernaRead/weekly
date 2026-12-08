# WEEKLY KIT — La Lucerna Spanish Weekly, VOL.8 (2026-W51, 14–20 Dec 2026)

Fan-out of the W51 Spanish core (`production/2026-w51/core-es/`, FINAL)
for French readers: Spanish target text byte-identical (freeze diff, see
Measurements); only the explanation layer — exercise instructions and type
names, vocabulary glosses, grammar notes, P8 answer notes, readers'-corner
disclosure, headers — rewritten natively in French. Not machine-translated
from the Spanish layer, not carried over from the core's Chinese layer.
Builder's self-check, not the final verdict — an independent proofread
follows.

## Spec

- Format: 8 pages, 4 columns, 1950×2700 px/page; SOP §1.1 (newsprint
  #fbfaf6, book-green #37402f, olive #46581f, Newsreader / Noto Serif).
  Masthead La Lucerna. VOL.8 (volumes.json: 2026-W51=8).
- Files: `content12.py` (P1+P2), `content34.py` (P3+P4), `content56.py`
  (P5+P6), `content7.py` (P7), `content8.py` (P8); `bslib4.py`,
  `svglib.py`, `run.py`, `render.py` reused from the core, with the
  footer changed to VOL.8 and the P1 line "TEXTES EN ESPAGNOL —
  EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR LES LECTEURS FRANCOPHONES".
  Masthead: "HEBDOMADAIRE ESPAGNOL　VOL.8　EL GORDO　LA INVESTIDURA
  EL CINE" at 36pt, spacing 1.8 (measured 1624px < 1774px page width).
- Exercises: 150 (numbered 1–150, registry-generated answers). By level:
  A2 48 / B1 74 / B2 28. By page: P1 10, P2 18, P3 18, P4 18, P5 18,
  P6 18, P7 12, P8 38. By type (French names): Compléter des phrases
  47, Choix multiple 52, Associer les mots 16, Former des phrases 7,
  Transformer des phrases 6, Vrai ou faux 4, Texte à trous (choix) 13,
  Traduire 4, Écrire 1. Model text 99 words (core-measured
  `len(MODELO.split()) == 99`, untouched by the fan-out).
- P8 answers minimum font: 10.12pt (PyMuPDF-measured on the print PDF;
  SOP §1.1 floor 9.75pt; below the 11.25pt target, released per §1.1
  step 4 and recorded; same value as the core and W50).
- Output: print PDF `La-Lucerna-VOL8-es-fr.pdf` (CairoSVG full render,
  8 pages); web PDF `La-Lucerna-VOL8-es-fr-web.pdf` (render.py, text
  layer 50,250 bytes, byte-identical to the print PDF's text layer);
  text export `2026-w51-es-fr.text.md` (source-manuscript export, 53,422
  bytes); `ABSTRACT.txt` (French reader abstract, see Files).

## Contents (same as core; only the explanation layer differs)

- P1 front page (A2): "El Gordo llega el martes 22: la semana del
  décimo". El Gordo drawn Tue 22 Dec, 9:00, Teatro Real; €2,870M in
  prizes (€98M more than 2025); 205 series; €20 a décimo; Gordo
  €400,000 per décimo; second prize €125,000, third €50,000; 100,000
  numbers, 1,807 prizes. Five keys; LOS PREMIOS and EL SORTEO EN
  CIFRAS boxes; AHORA TÚ quiz 1–6; sommaire; word of the week
  «el décimo»; UNA SEMANA, CINCO CITAS (LA RAE / GRANADA / VALENCIA);
  QUIZ RELÁMPAGO 7–10. Image: 1890 Teatro Real engraving (PD).
- P2 life (A2): "La Navidad toma las calles". Christmas markets:
  Plaza Mayor 27 Nov–31 Dec, 104 stands; Fira de Santa Llúcia since
  1786; Feria del Belén, Sevilla, until 22 Dec; Madrid lights 21 Nov–
  6 Jan; Vigo since 14 Nov; La Navideña ice rink until 7 Jan; Feria de
  Santo Tomás, Bilbao, Mon 21 Dec (outside the week, noted). Days-of-
  the-week table (Mon 14–Sun 20 Dec); ¿Y TÚ? call for two sentences.
  Exercises 11–28.
- P3 culture (A2→B1): "El cine cierra el año". Goya nominations Tue 15
  Dec, 11:00 (232 Spanish feature films in competition); Forqué awards
  Sat 19; Granada European Capital of Culture 2031 (announced Thu 3
  Dec); two big premieres («Vengadores: Doomsday» Thu 17, «Dune: Parte
  tres» Fri 18); re-releases of «Dune» and «Dune: Parte dos». Exercises
  29–46. Line-art film camera (editorial illustration).
- P4 sport (B1): "La jornada 16, la Copa y la Champions". LaLiga
  matchday 16, Fri 11–Mon 14 Dec (closes Mon 14, 21:00, Espanyol–
  Celta); Copa del Rey round of 32, Tue 15–Thu 17 (single match, small
  club's ground; the 4 Supercopa teams enter); Champions matchday 6,
  Tue 8–Wed 9 (5 Spanish teams; Real Madrid the only team with a
  perfect record, 15 points, first; Barcelona 4th, 12 points);
  matchday 17, the last before the Christmas break, Sat 19–Sun 20 Dec.
  Exercises 47–64.
- P5 youth (B1): "Benidorm Fest y las series". 18 Benidorm Fest 2027
  songs unveiled Thu 17 Dec; 896 songs received by RTVE; semi-finals
  Tue 26 and Thu 28 Jan 2027, final Sat 30 Jan; Eurovision
  participation still undecided. «Stranger Things» final-season volume
  2, one year ago: Thu 25 Dec 2025 (volume 1, 26 Nov 2025, 4 episodes,
  briefly crashed the platform; final episode Wed 31 Dec 2025, also in
  cinemas in the US). Fri 25 Dec 2026 is a rewatch. Exercises 65–82.
  Line-art microphone (editorial illustration).
- P6 in depth (B2): "Cómo se elige un presidente". 29-N → investiture:
  general count 4–7 Dec; elects proclaimed 8–16 Dec; new Cortes
  constituted Wed 23 Dec, 10:00; investiture 15–20 Jan (per the Senate
  president); the King opens the round of consultations. First vote
  needs an absolute majority: 176 of 350 seats; second vote 48 hours
  later needs a simple majority; no winner in 2 months → new elections.
  Feijóo (PP) and Abascal (Vox) negotiate behind closed doors; PSOE
  sets up a 22-member caretaker committee chaired by Francina Armengol.
  Christmas basket +8.6% (OCU, 17 fresh foods since Dec 2025; November
  inflation 4.1%); pensions +~3.5% from Jan 2027 (final figure Tue 15);
  retirement age rises to 67 on 1 Jan 2027; Christmas campaign to
  create 588,365 contracts (+9.1% vs 2025, Randstad); unemployment down
  4,234 in November to 2.4 million. Exercises 83–100.
- P7 language focus (A2→B2): A2 future simple (infinitive + -é/-ás/
  -á/-emos/-éis/-án; tendré, podré, habrá); B1 lottery words (décimo,
  bombo, tocar, suerte; three verbs); B2 words of the year (Oxford
  «slopaganda» 1 Dec, +1,300% in twelve months; Cambridge «human»
  18 Nov; Collins «mogging» 3 Nov; Dictionary.com «maxxing» 25 Oct;
  FundéuRAE chooses the Spanish word in December, 2025 «arancel»
  17 Dec; RAG Galician vote closes Wed 16 Dec). Common errors (he +
  infinitive, date format, cuando + future subjunctive). Word of the
  week «corazonada». Readers' letters: example letter (Marta, studying
  Spanish in Beijing, marked ejemplo, written by the editors) + bilingual
  disclosure, no real letters, promise carried to VOL.9. 8 quotes taken
  verbatim from this issue (see §3). Next week preview (VOL.9): El Gordo
  result, Christmas at home, readers' letters, Cortes constituted,
  end-of-year series. Exercises 101–112.
- P8 test + answers (38): A complete the chronicle 8, B general
  knowledge 8, C read and answer 4, D build sentences 4, E translate 4,
  F match words 4, G dialogue 5, H writing 1; answers grouped by page,
  one French note per exercise; model text «Mi semana de Navidad»
  99 words (Mon 14 Espanyol–Celta, Tue 15 Goya nominations, Wed 16
  Copa, Thu 17 Benidorm, Fri 18 «Dune: Parte tres», Sat 19 Forqué and
  Barça–Real Sociedad, Sun 20 Deportivo–Real Madrid, Tue 22 El Gordo,
  Wed 23 Cortes constituted).

**Explanation layer (this edition's own work):** all reader-facing
explanatory text rewritten natively in French, including the P1 bridge
glosses, every exercise instruction and type name, vocabulary notes,
the P6 chart captions, P7 grammar notes and error comments, the P8
one-line note per exercise and model-text note, and the readers'-corner
disclosure. Spanish headlines, articles, quotes and exercise stems
untouched.

## 3. Quotes of the week (P7, verbatim from this issue's P1–P6)

1. «El Gordo deja 400.000 euros por décimo.» (P1)
2. «Los niños de San Ildefonso cantan los números y los premios, uno a uno, en directo por televisión y por radio.» (P1)
3. «El mercado de la Plaza Mayor abre del 27 de noviembre al 31 de diciembre.» (P2)
4. «La Fira de Santa Llúcia se celebra desde 1786.» (P2)
5. «La gala será el sábado 6 de febrero de 2027 en el Navarra Arena de Pamplona.» (P3)
6. «La jornada 17, la última antes del parón de Navidad, se juega el fin de semana del 19 y el 20 de diciembre.» (P4)
7. «El jueves 17 de diciembre se dan a conocer las 18 canciones candidatas del Benidorm Fest 2027.» (P5)
8. «En la primera votación, el candidato necesita la mayoría absoluta: 176 escaños de 350.» (P6)

French translations are one line each at 19.5pt in 873px (shortened
where needed — see FIX-LOG.md; the Spanish quotes are verbatim).

## 4. Trend / fact sources (same as core)

- Trend pool: `hidden_files/w51/trends/es.md`. W51 is trend-based for
  14–20 Dec 2026; the core was built from it and this fan-out uses the
  core as built. The Spanish election fill (29-N official result)
  belongs to the W49/W50 fill round, not to W51 — the result slots
  stay TO-FILL (see §6).
- Dates / weekdays re-checked with `date` (Europe/Paris): Mon 14,
  Tue 15, Wed 16, Thu 17, Fri 18, Sat 19, Sun 20, Mon 21, Tue 22,
  Wed 23, Fri 25 Dec 2026; Tue 29 Nov 2026; Fri 15, Wed 20, Tue 26,
  Thu 28, Sat 30 Jan 2027; Sat 6 Feb 2027. All consistent with the
  edition text. Day counts verified: 29 Nov → 23 Dec = 24 days;
  29 Nov → investiture 15–20 Jan = 47–52 days.
- Red line: no international politics; Spanish domestic politics
  allowed. No US news in the English edition is not an es rule; the
  es core's red-line filtering is inherited unchanged.

## 5. Images (public domain only, frozen from the core)

| Page | Image | Licence / credit |
|---|---|---|
| P1 | `assets/teatro_real1890.jpg` — 1890 Teatro Real ball engraving | PD (verified W49, reused file); credit "Grabado, 1890 — dominio público (Wikimedia Commons)" |
| P3 | Editorial line-art film camera `illus_cine` (added in `svglib.py`) | Not a photo, editorial illustration, labelled |
| P5 | Editorial line-art microphone `illus_micro` (added in `svglib.py`) | Not a photo, editorial illustration, labelled |
| P7 | `assets/book_hours.jpg` medieval book of hours decorated initials | PD, reused W47–W50 |
| P8 | `assets/swan_pen.jpg` swan pen photo | PD, reused W47–W50 |
| Top strip | `assets/lucerna-moth.svg` | Reused W50 (note: its `<title>`/aria-label carries the Chinese words "三色蛾" — a shared brand-asset artifact, not visible text; identical in the core) |

- `svglib.py` also defines `illus_bombo` (lottery-drum line art), unused
  this week, kept for later. `assets/teatro_real1853.jpg` (1853 Teatro
  Real photo, used W50 P3) is copied in but unused this week.
- SVG sha256 (final build 6 — see Measurements for the full list; the
  values below are the first 16 chars): p1 e418df8294defb1d,
  p2 fa31a5b4c1d110b2, p3 8a76eb2b06eee866,
  p4 9a524c5e57970832, p5 e12e4cef4f6e28a,
  p6 fcf2d6c996a7a69e, p7 76b477222721a38d,
  p8 5b248f3bcb00714d. Any later `run.py` invocation must reproduce
  these hashes exactly (content modules may rewrite edition SVGs only
  if the hashes still match). Only p5 and p8 changed vs build 5.

## 6. TO-FILL (19 occurrences, all boxed, carried over exactly from the core)

`grep -o "TO-FILL"` counts 19 in the edition SVGs, 19 in the text
export, 19 in the core SVGs — identical. No fill data invented.

1. **P1 — RAE director** (2): "El jueves 10, segunda votación para
   elegir director. Resultado: [TO-FILL — DIRECTOR DE LA RAE]".
2. **P3 — Goya nominations** (2): "Nominaciones a los Goya: [TO-FILL —
   martes 15, 11:00]". **Forqué winners** (2): "Ganadores de los
   Forqué: [TO-FILL — sábado 19]".
3. **P4 — Jornada 16 results** (3): "[TO-FILL — JORNADA 16, fuente
   oficial de LaLiga]" (article + box note + table note, one set of
   numbers). **Champions jornada 6 results** (2): "[TO-FILL —
   CHAMPIONS, JORNADA 6, fuente oficial de la UEFA]".
4. **P6 — Official 29-N result** (5): "EL RESULTADO — [TO-FILL]",
   "[TO-FILL — RESULTADO OFICIAL DEL 29-N] Escrutinio general, del 4
   al 7 de diciembre; fuente: Junta Electoral Central / Ministerio del
   Interior", "Participación: [TO-FILL] · PP: [TO-FILL] votos /
   [TO-FILL] escaños · PSOE: [TO-FILL] / [TO-FILL] Vox: [TO-FILL] /
   [TO-FILL] · ¿Mayoría absoluta (176)? [TO-FILL]". **Pensions final
   figure** (1): "[TO-FILL — PENSIONES, DATO DEFINITIVO 15 DIC]".

Fill round: the fill agent fills the slots in the matching `content*.py`
`[TO-FILL]` positions (keeping the "provisional / official" labels and
sources), re-runs `run.py` + `render.py`, re-runs all §7 gates, and
confirms zero TO-FILL remains before handing to independent proofread.

## 7. Build commands and gate outputs (final build 6, 2026-12-08)

```sh
cd /home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-es-fr
/home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
/home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
# render (lock-gated; see "Render lock" below)
#   scratch/render_driver.sh — trap-based release only if this agent
#   created the lock; 5 s tight polls, 360 attempts (30 min) per round;
#   never delete another agent's lock
#   render.py writes the print PDF and La-Lucerna-VOL8-es-fr-web.pdf;
#   NO extra tools/webpdf.py call (it makes a 7-byte-different
#   duplicate — the render.py web PDF is canonical)
# slim (see FIX-LOG.md): jpeg_passthrough + font_dedup on print,
#   flate_to_jpeg q80 on web; text layer verified byte-identical at each step
cd /home/hatch/workspace/weekly-git
tools/venv/bin/python tools/freeze.py diff --core-svg production/2026-w51/core-es/svg --edition-svg production/2026-w51/2026-w51-es-fr/svg
tools/venv/bin/python tools/p8.py extract --p8 production/2026-w51/2026-w51-es-fr/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/p8.py compare --core-p8 <freeze-baseline reproduction of core P8> --edition-p8 production/2026-w51/2026-w51-es-fr/svg/p8-ejercicios.svg --total 150
tools/venv/bin/python tools/occlusion_audit.py production/2026-w51/2026-w51-es-fr/svg/
tools/venv/bin/python tools/boxtitle_check.py production/2026-w51/2026-w51-es-fr/
tools/venv/bin/python tools/spill_sweep.py production/2026-w51/2026-w51-es-fr/
tools/venv/bin/python tools/style_check.py production/2026-w51/2026-w51-es-fr/La-Lucerna-VOL8-es-fr.pdf production/2026-w51/2026-w51-es-fr/svg/
pdftotext La-Lucerna-VOL8-es-fr.pdf print.txt; pdftotext La-Lucerna-VOL8-es-fr-web.pdf web.txt  # must be byte-identical
```

- `run.py`: zero FLOW OVERFLOW / HEAD TOO WIDE; TOTAL 150; by level
  A2 48 / B1 74 / B2 28; by page P1 10, P2–P6 18 each, P7 12, P8 38;
  ALL DONE. Flow ends: P1-headline 1715/1828, P1-citas 2262/2300,
  P1-quiz 2491/2560, P2-feature 1291/1540, P2-ex 2374/2580, P3-main
  1522/1560, P3-ex 2495/2580, P4-main 969/1080, P4-ex 2012/2580,
  P5-main 1244/1560, P5-ex 2406/2580, P6-main 961/1540, P6-ex
  2458/2580, P7-a2 1157/1560, P7-b1 1220/1560, P7-b2 1410/1560,
  P7 col3 1963.89 (= core), P8-ex 1024/1252, P8-keys 2533/2560.
  All flow ends identical to build 5 except P5-main (1179 → 1244: the
  longer anniversary para + fact-box entry; P5 col3 ends 1462.28 vs
  1431.75, 157.7px clear of the exercises header at 1620). P8 last key
  BASELINE re-measured from the shipped print PDF at SVG y=2548.7
  ("111. arancel — …", PDF span origin y=1911.5pt) — identical to
  build 5; footer at 2624.0, 75.3px clear; NOT the flow cursor (2533).
- **checks.py: no edition-local checks.py exists for es-fr** (other
  editions carry one, e.g. es-nl/es-en; this edition never had one).
  No checks.py was run and no checks.py PASS is claimed. Equivalent
  coverage was done by hand in the build-5 fix: the 8 P7 quotes
  verified verbatim 2× each (article + P7 frases box) during the
  self-proofread, the French badge/footer verified on all 8 pages,
  TO-FILL counted 19, and no non-U+3000 CJK in visible text
  (style check).
- Print PDF (shipped, slimmed): 255,481 bytes (< 1 MB),
  sha256 1a8f95662cde25f7e30c3eedfc8869da2368c3b5e1b958a4840cff8d60923c61
  (fat build 1,557,527 bytes, kept in the fix scratch dir)
- Web PDF (shipped, slimmed): 274,656 bytes (< 7 MB),
  sha256 c993e499d733ece022a89bff2bb9c1a6ed728610a209011c4d226f4ab455d7cd
  (fat build 411,330 bytes, kept in the fix scratch dir)
- pdftotext print vs web (shipped slimmed files): byte-identical,
  50,349 bytes. 8 pages, 1462.5 x 2025 pts.
- text.md: 53,526 bytes,
  sha256 12a2455c6ed61e6a37dc8952f93ca6eb4a824dae3fe4cb7e4e7e9b291ad58d20
  (build 5: 53,422 bytes; +104 bytes = exactly the seven reframe items,
  9 changed lines, nothing else)
- ABSTRACT.txt: 422 bytes,
  sha256 804a0f6b44d63e54383ea9a49879cc6d38acd750abef5dbd1e670ab596d7704d
  (unchanged from build 4)
- SVG sha256 (full): p1 e418df8294defb1d2b493de9bc013f6a40c787d9aecfad603ed2de29c73517cd,
  p2 fa31a5b4c1d110b2d8c04dffaedc4166b671be717561c49604187ad6a035bc32,
  p3 8a76eb2b06eee8667fdb5b905778bf932b8ff1abeceb0e4bf4b3027ce3b0f7b8,
  p4 9a524c5e57970832c490608a29e9df474d0e5d68a34f79787583f4764a8fb454,
  p5 e12e4cef4f6e28aab1e6a367ef5e8a241597263e68c3db6df4100f98ac178206,
  p6 fcf2d6c996a7a69e4ca5b834e87ad3c47147358c780d2164464b7ee0ea8b367b,
  p7 76b477222721a38d58e014ce6cab80524debd3c751a17371c0efbbdd9dd814c7,
  p8 5b248f3bcb00714d399f68b4ee3d494ae6457fea9fb037b6f7b8dee78ee557c8
  (p1–p4, p6, p7 byte-identical to build 5; only p5 and p8 changed)
- freeze.py diff (core SVG vs edition SVG): rc=0. Added CJK chars: 8
  total, all U+3000 full-width spaces (one per page, SOP §1.1
  separator; no CJK text — verified: zero non-U+3000 CJK in the
  edition SVGs). Added Latin strings 455 (build 5: 436; the +19 is all
  on p5 — the seven reframe items' reflow fragments: 22 new strings,
  3 old ones gone; p1–p4/p6/p7 added-string sets identical to build 5;
  p8 only the re-wrapped Q68/Q69 key lines), all adjudicated as the
  French explanation layer: every one of the 436 was scanned in build 5
  (a filter for strings with no French-indicative token left 139
  suspects, each checked by hand — French headings, wrap fragments of
  French glosses, and P8 keys in the "N. <Spanish key> — <French note>"
  format; no Spanish target sentence among them), and the 22 new p5
  strings were each checked in build 6 — all reflow fragments of the
  seven reframe items, no other Spanish target sentence among them.
  Removed strings are the Chinese explanation layer plus re-wrap
  fragments. Spanish target text frozen except the seven reframe items.
  (Note: the 3 CJK chars 三色蛾 in the raw p1 file are the moth asset's
  own `<title>`/aria-label, identical in the core, not visible text.)
  (Note: build 4's KIT recorded 437 from a freeze JSON written 08:31,
  before fix_gates.py ran at 08:34 — that JSON still listed the pre-fix
  P1 strings; the true post-fix build-4 count was already 436.)
- Freeze baseline: the core rebuilt from a scratch copy reproduces its
  checked-in SVGs 8/8 byte-identical (sha256 match), so the core is the
  baseline; the core-copy P8 is the full `run.py` product used for the
  p8 compare below.
- p8.py extract: 150/150. Compare vs core-copy P8: **CLEAN**,
  missing=[], extra_count=0, keydiff=[137, 138] — the two TRADUCE keys,
  which ARE the French translations (per W50 es-fr precedent: the key
  is the reader-language answer). Registry three-way check: registry vs
  core registry keydiff=[137, 138, 150]; 150 is the translated
  open-question label (per W51 en-fr precedent; p8 compare does not
  flag it — the printed key is the "✓" model-text line).
- occlusion_audit.py: selftest OK (all 6 planted classes fired, clean
  controls silent), **0 flags**.
- boxtitle_check.py: 34 titles, 285 body lines, **0 DEFECT**,
  2 OBSERVE, 0 marginal. The observes are inherited from the core:
  P2 'Les marchés de Noël' over +202.0px (core +112.0px), P5 'En
  chiffres' over +93.7px (core +17.7px). The P1 DEFECT found in build 3
  ('En chiffres' +19.1px) was fixed by shortening the subtitle to
  "Chiffres" (see FIX-LOG.md).
- spill_sweep.py: 30 boxes, 77 candidates, **0 SPILL**, 77 OBSERVE.
  The build-4 SPILL (P1 'bajo la lluvia.' BELOW +10.40px) is fixed in
  build 5: box height 416 → 432 (`content12.py:145`), line baseline
  y=2300.4, 5.6 px inside the new box bottom 2306 — verified on the
  rendered P1 card (full BREVES-box crop + 2× crop of the last line;
  see FIX-LOG.md).
- style_check.py: rc=0 on the shipped slimmed print PDF; badges 138,
  no mismatches; paper #fbfaf6 present; CJK chars in visible text 0;
  VOL.4/VOL.5 counts 0.
- Font minima (PyMuPDF on the shipped print PDF): P8 min 10.12pt, whole-doc
  min 10.12pt — above the SOP §1.1 floor of 9.75pt.
- Render lock: the render took 1 driver round (~8 min wall time:
  ~6 min queued behind other agents, render ~2 min). This builder's
  lock was claimed at 12:07:40Z with 1367 MB available (≥ 500 MB) and
  released at 12:09:58Z by the trap; the lock was re-claimed 1 s later
  by es-it-stranger-dec08, which was not touched. No `webpdf.py` call
  this build — `render.py`'s web PDF is canonical. This builder never
  touched another holder's lock.
- Edge scan (D2, `pdf_edge_scan.py` on the shipped print PDF): 8 pages,
  0 TOUCH, 0 NEAR.

## 8. Self-proofread record (build 5, round 1 — SOP §8)

- NEW file `proofread-round1.md` (build 5 only — build 4's self-proofread
  was never written to a file, so this is the first self-proofread file;
  it does not cover build 4): full read of all 8 pages' SVG text
  (review_text.txt in the fix scratch dir, 1,829 lines) plus a visual
  check of the rendered P1 BREVES box on the shipped print PDF (full box
  crop + 2× crop of the last line).
- **Verdict: PASS, zero findings.** No defect found; nothing changed as
  a result of the proofread. Notes (not defects): P8 key 148 note uses
  French spacing before "?" (correct for a French note); keys 43/44 use
  compact "S+V+temps" vs key 45's spaced "S + V + attribut + temps"
  (pre-existing style inconsistency, both readable, not changed).
- French checked throughout: instructions, glosses, P8 notes, type
  names, headers. No residual Chinese in any build source or SVG
  (verified by scan + freeze: only U+3000 separators and the moth
  asset's title remain).
- Weekdays re-checked with `date -d` (Europe/Paris) in build 4 — see §4
  (no date text changed in build 5).
- Defects found and fixed in build 5: P1 spill + P8 notes 45/135
  (FIX-LOG.md). No inherited item left open.
- Build 6 (2026-12-08, fix agent): the seven-item Stranger Things
  anniversary reframe (FIX-LOG.md). No new proofread file was written
  for build 6 — the round-2 independent verdict does not stand in
  substance and a fresh independent round follows; the builder's own
  check was the rendered-card visual verification of all seven items
  on the shipped print PDF (P5 article + fact box + shb/etvous +
  Q68/Q69/Q78 stems, P8 Q68/Q69 keys) plus the full gate suite in §7.

## 9. Notes / incidents

- The P7 fix went through two rounds: the measured-cursor quotes loop
  (build 2) still collided because each row also carries the +21 quote
  baseline offset; the correct fix was the core's fixed 108px pitch
  (which already fits the worst row once all translations are 1 line)
  plus one more col3 line saved (see FIX-LOG.md).
- `export_text_fanout_fr.py` (adapted from en-fr) needed three stub
  fixes for es content: `text_w` / `illus_*` re-exported from svglib
  (illus_* as no-ops), `GUT` + `CONTENT_BOTTOM` constants, and a `y`
  attribute on the stub Flow class. The core registry for the
  cross-check was dumped from a scratch copy of the core (never run in
  place); the copy's SVGs match the checked-in core SVGs 8/8.
- `render.py` writes both the print PDF and
  `La-Lucerna-VOL8-es-fr-web.pdf`; the driver's extra `tools/webpdf.py`
  call writes a 7-byte-different duplicate (`The-Lucerna-VOL8-es-fr.web.pdf`),
  which was removed. The render.py web PDF is canonical for this edition.
- Build 5 (2026-12-08, fix agent): fixed the build-4 SPILL in-edition
  (BREVES box 416 → 432) and two copular-analysis notes (P8 keys 45 and
  135) per the es-de ruling and the coordinator's scope addition; wrote
  the first self-proofread file (`proofread-round1.md`, build 5 only).
  Shipped PDFs are the slimmed versions (print 255,412 B, web 274,580 B);
  fat builds kept in the fix scratch dir. See FIX-LOG.md.
- Build 6 (2026-12-08, fix agent): the seven-item Stranger Things
  anniversary reframe, Spanish verbatim from the es-pt pattern (build 11,
  round-6 FINAL) — see FIX-LOG.md. Shipped PDFs are the slimmed versions
  (print 255,481 B, web 274,656 B); fat builds kept in the fix scratch dir.
  No commit, no push, no git touched, no Discord. The coordinator
  dispatches a fresh independent proofread next (the build-5 round-2
  verdict does not stand in substance).
- No commit, no push, no git touched, no Discord. The coordinator
  dispatches the independent proofread next.

## Files

- Edition dir: `production/2026-w51/2026-w51-es-fr/` — build sources
  (`content12/34/56/7/8.py`, `bslib4.py`, `svglib.py`, `run.py`,
  `render.py`, `dump_reg.py`), `svg/` (8 pages), print + web PDFs
  (shipped slimmed build 5), `2026-w51-es-fr.text.md`, `ABSTRACT.txt`,
  `WEEKLY-KIT.md`, `FIX-LOG.md`, `proofread-round1.md` (NEW, build 5).
- Scratch (translation table, logs, fix scripts, gates):
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-es-fr-dec08/`
  — `make_map_fr.py`, `apply_map_fr.py`, `map.json`, `fix_p7.py`,
  `fix_p7b.py`, `fix_gates.py`, `build.log`, `build2.log`, `build3.log`,
  `build4.log`, `render.log`, `freeze-diff.log`, `freeze-diff.json`,
  `p8-extract.log`, `p8-compare.log`, `occlusion2.log`, `boxtitle2.log`,
  `spill2.log`, `spill-core.log`, `registry.json` (overwritten with the
  build-5 registry by the fix agent's `dump_reg.py` run; build-4 values
  are recorded in §7 above), `core-registry.json`, `review_text.txt`,
  `print.txt`, `web.txt`, `export_text_fanout_fr.py`,
  `dump_core_reg.py`, `render_driver.sh`.
- Scratch (build-5 fix):
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-fr-spill-dec08/`
  — `build5.log`, `render_driver.sh`, `render.log`, `freeze-diff.log`,
  `freeze-diff.json`, `adjudicate_freeze.py`, `freeze-adjudication.log`,
  `p8-extract.log`, `p8-compare.log`, `occlusion.log`, `boxtitle.log`,
  `spill.log`, `registry-b5.json`, `text-b4.md`, `fat-print-b5.pdf`,
  `fat-web-b5.pdf`, `print-jpeg.pdf`, `print-slim.pdf`, `web-slim.pdf`,
  `print.txt`, `web.txt`, `print-shipped.txt`, `web-shipped.txt`,
  `review_text.txt`, `p1-1.png`, `p1-breves.png`, `p1-breves-2x.png`.
- Scratch (build-6 fix):
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-es-fr-stranger-dec08/`
  — `build6-run.log`, `render_driver.sh`, `render-build6.log`,
  `freeze-baseline/` (core rebuild 8/8), `freeze-baseline.log`,
  `freeze-diff-build6.json`, `freeze-diff-build6.log`,
  `p8-extract-build6.log`, `p8-compare-build6.log`, `occlusion-build6.log`,
  `boxtitle-build6.log`, `spill-build6.log`, `style-build6.log`,
  `edge-scan-build6.log`, `edge-scan-build6/`, `registry-b6.json`,
  `registry-b5-fanout.json`, `dump-reg-build6.log`, `export-build6.log`,
  `export_text_fanout_fr.py` (copy), `content56.py.build5.bak`,
  `text-build5.md`, `p5-build5.svg`, `p8-build5.svg`,
  `svg-hashes-build6.txt`, `svg-hashes-after-dumpreg.txt`,
  `svg-hashes-after-export.txt`, `fat-print-b6.pdf`, `fat-web-b6.pdf`,
  `print-jpeg.pdf`, `print-slim.pdf`, `web-slim.pdf`, `print.txt`,
  `web.txt`, `print-jpeg.txt`, `print-slim.txt`, `web-slim.txt`,
  `print-shipped.txt`, `web-shipped.txt`, `print-layout.txt`,
  `web-layout.txt`, `slim-print1-build6.log`, `slim-print2-build6.log`,
  `slim-web-build6.log`, `p5-build6.png`, `p8-build6.png`, `qc-p5-*.png`,
  `qc-p8-q68-q69.png`.
