# WEEKLY-KIT — 2026-w52-de-fr

German target, French reader explanations. Lucerna Weekly VOL.9,
week 21–27 December 2026. Fan-out of FINAL core `core-de`
(independent proofread round 4, FINAL, 2026-12-14).

- Source core: `/home/hatch/workspace/weekly-git/production/2026-w52/core-de/`
  Core four SHA recomputed before starting, all matched dispatch:
  - text `2026-w52-de.text.md` 44,627 B
    `e27a13ed94e0345bae5d9cda3cc24cf24700fd57c593828e15cc60acea6688b3`
  - print `Die-Lucerna-VOL9-de.pdf` 602,160 B
    `bd8ed9bc25dba0986ffa5af7bb1018a936f36d15c6c0adde4d206ef83833011a`
  - web `Die-Lucerna-VOL9-de-web.pdf` 312,986 B
    `bdc708144bc23037cc1ee97a1b94b7b764a1b00280e4288c34c5f30a78527974`
  - ABSTRACT 295 B
    `4ba68580fa49c55ec44aacae436c970ce7bb1a26896cddce09bf80562f92cb71`
  - 150 exercises (A2 69 / B1 68 / B2 13); MUSTER 100 words.
    Lead: «Deutschland singt im Stadion». 10 TO-FILL.
- This edition: 8 pages, 150 exercises, same numbering and keys.
- Scratch/logs:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w52/scratch-fanout-de-fr/`

## Translation conventions (explanation layer only, W51 de-fr reference)

Frozen byte-identical: German articles, exercise prompts/options/matching
words, keys AND notes, MUSTER text, captions, heads, box titles/items,
chart labels, table rows, P7 lesson paras/examples, clinic wrong/right
sentences, `label`/`invite`/reader letter, teaser, P8 writing prompt,
`— SEITE n —` separators, P8 keys header German parts.

Translated: bridges/glosses (German term kept, explanation in French),
vocab `words` lists (term kept, gloss in French), P7 `tb` explanations
after `=`, clinic notes (3rd element), P7 intro at y=262, `defer`
(TO-FILL 10 marker kept verbatim), word-of-week explanation, phrases
second elements, masthead/tagline/top strip, "Plus à la page 7",
"Plus aux pages 1 et 7.", BLITZQUIZ caption, "Réponses à la page 8",
"Les données de la semaine", etvous
("Et vous ? … Écrivez deux phrases en allemand !"), instr + type labels.
French forms follow the W51 de-fr edition where they exist.

- Type labels: Lückentext→Texte à trous, Multiple Choice→Choix multiple,
  Richtig oder falsch→Vrai ou faux, Satzbau→Construction de phrases,
  Umschreiben→Réécriture, Wortpaare→Appariement, Dialog→Dialogue,
  Schreiben→Rédaction.
- instr: Ergänzen→Complétez, Rechnen→Calculez, Entscheiden→Décidez,
  Ordnen→Ordonnez, Ordnen Sie zu→Associez, Umschreiben→Reformulez.
- Furniture: footer `Die Lucerna　HEBDO ALLEMAND VOL.9　TEXTES EN ALLEMAND
  EXPLICATIONS EN FRANÇAIS` + `Page {n} sur {total}`; gloss prefix
  `Note — `; top strip `WÖCHENTLICH AUF DEUTSCH　CHAQUE SEMAINE`;
  subtitle `HEBDO ALLEMAND　VOL.9　L'ALLEMAGNE CHANTE`;
  tagline `TEXTES EN ALLEMAND　EXPLICATIONS EN FRANÇAIS — L'ÉDITION POUR
  LES LECTEURS FRANCOPHONES`; P8 band `ÜBUNGEN & ANTWORTEN　Exercices &
  réponses` / `SCHLUSSTEST　Test final　Alle Antworten unten auf dieser
  Seite　Toutes les réponses au bas de cette page`; MUSTER label
  `MUSTER　Texte modèle (100 mots)`; ANTWORTEN header
  `ANTWORTEN　TOUTES LES RÉPONSES AVEC DE COURTES NOTES (PAGES 1–8)`.
- Fonts: svglib `_D5_READER = "latin"` (inherited from core); Latin
  core + French layer in Newsreader, CJK faces only for U+3000/symbols
  (pdffonts below). No CJK text.

Applied via scratch `map.json` (91 rules, 286 replacements, each count
verified on in-memory copies before writing; two-phase) plus one fix
(scratch `fix1.txt`): P7 NOCH EIN WORT sentence shortened after
spill_sweep flagged 1 SPILL (+15.33px below the fixed 150px box);
rebuilt, spill 0. Registry freeze over all exercises: page/level/key/
note identical 150/150 vs core (verify.py appended block).

## Build / reproduce

    cd /home/hatch/workspace/weekly-git/production/2026-w52/2026-w52-de-fr
    /home/hatch/workspace/weekly-git/tools/venv/bin/python run.py
    /home/hatch/workspace/weekly-git/tools/venv/bin/python dump_reg.py
    # render under tools/render.lock.d + memory gate (available >= 500 MB):
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render_serial.py <page>   # x8
    /home/hatch/workspace/weekly-git/tools/venv/bin/python render_serial.py pdf
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/webpdf.py svg <web-fat.pdf>
    /home/hatch/workspace/weekly-git/tools/venv/bin/python \
      /home/hatch/workspace/weekly-git/tools/flate_to_jpeg.py --quality 80 \
      <print-fat.pdf> Die-Lucerna-VOL9-de-fr.pdf   # and likewise the web PDF

- `run.py`: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends:
  P1-headline 1841 (bottom 1828, rule 1844, as core, visually clear),
  P1-advent 2226, P1-quiz 2486, P2-ex 2508, P3-ex 2141, P4-main 880,
  P4-ex 2347, P5-main 1023, P5-ex 2132, P6-main 1030, P6-ex 2352,
  P7 col3 1484.0, P8-battery 1227, P8-keys 2327 (bottom 2560).
- Render lock claimed atomically (mkdir) after waiting through other
  holders, owner `w52-fanout-de-fr pid=64852 2026-12-14T14:05:17Z`,
  available 2460 MB at claim (>= 500 MB gate), released after verifying
  own marker; foreign locks never touched. Driver + log in scratch
  (`render_driver.sh`, `render.log`).
- `verify.py` adapted to French furniture (footer, `Page N sur 8`,
  subtitle/tagline/top-band, MUSTER regex, extra forbidden German
  furniture strings, registry-freeze block vs core reg.json).

## Measurements / gates (final build, logs in scratch)

- `verify.py` rc=0: TOTAL 150, by page {1:10, 2:18, 3:18, 4:18, 5:18,
  6:18, 7:12, 8:38}, A2 69 / B1 68 / B2 13, numbering continuous,
  SVGs byte-identical after verify run, SOP 1.1 style audit True,
  P7 verbatim >=2 each (phrase 1 = 3), forbidden terms none, no CJK,
  French footer + `Page N sur 8` on 8/8 pages, MUSTER 100 words,
  P8 floor 9.75pt, registry freeze 150/150.
- `freeze.py baseline` (core-de): 8/8 SVGs byte-identical, core
  integrity re-hash unchanged.
- `freeze.py diff` core vs edition: rc=0; added CJK 6 characters, all
  U+3000 furniture separators; 254 added Latin strings, all
  explanation-layer/furniture (by map construction; removed strings
  are the German furniture/explanations they replace — no article
  text, keys or notes removed).
- `p8.py extract --total 150`: noted set 150/150.
  `p8.py compare --total 150`: CLEAN, missing=[], extra_count=0,
  uncertain=[], keydiff=[].
- `occlusion_audit.py svg --core`: selftest OK (6 planted classes
  fired), 0 flags, NEW vs core 0.
- `boxtitle_check.py`: 28 titles, 233 body lines, 0 DEFECT, 0 OBSERVE.
  `spill_sweep.py`: 32 boxes, 88 candidates, 0 SPILL, 88 OBSERVE
  (after fix1; first build 1 SPILL on P7 NOCH EIN WORT, fixed).
- `pdftotext` print vs web: byte-identical, 45,706 bytes each.
  Fat vs slim (flate_to_jpeg q80) text byte-identical for both PDFs.
  Both PDFs 8 pages, 1462.5 x 2025 pts.
- flate_to_jpeg q80 render diff (pdftoppm 100 dpi, mean abs diff /255):
  print worst page 0.000049 (P4), web worst 0.000293 (P4); gate
  <= 0.0005, q80 kept (no q85 needed).
- P8 minimum font (PyMuPDF): 9.75 pt print and web. P8 last answer
  baseline (real span origin, answers spans): 1913.97 pt = 2552.0 px,
  inside the 2560 guide, identical geometry to core (frozen keys).
- Fonts (web pdffonts): embedded subset Newsreader Regular/Bold/Italic
  + UnifrakturMaguntia + Noto Sans/Serif CJK SC (U+3000/symbols only).
- Dates/weekdays re-verified `date -d` Europe/Paris: 21 Mon, 22 Tue,
  23 Wed, 24 Thu, 25 Fri, 26 Sat, 27 Sun Dec 2026; 18 Fri, 20 Sun,
  29 Tue, 31 Thu Dec; 1 Fri, 3 Sun, 8 Fri Jan 2027; 8 Tue, 11 Fri
  Dec — all as printed.
- All 8 cards visually inspected page by page: no overflow, overlap,
  footer intrusion, truncation or image/caption mismatch. P1 photo:
  four flames visible (three violet, one rose), matching caption.

## Final files (SHA-256, lowercase)

- Print `Die-Lucerna-VOL9-de-fr.pdf`: 607,957 B,
  `b399e64993cf15823a55b27a0632ea04e75f20a6ea58f93774cb5561af5a08b6`
  (flate_to_jpeg q80 from 3,330,869 B; < 1 MB).
- Web `Die-Lucerna-VOL9-de-fr.web.pdf`: 318,797 B,
  `2451dcb3e40dce43c4f43cfe486b09eac271e917a972c587592c5edaa5fca84e`
  (tools/webpdf.py + flate_to_jpeg q80 from 928,774 B; real text layer).
- `2026-w52-de-fr.text.md`: 44,655 B, 1,756 lines,
  `2dff8ccafbfb895b618454491c819b1c646ab016c674797eb5a9e41dfb5459cd`.
- `ABSTRACT.txt` (French, one line, no ASCII double quote): 378 B,
  `954d71da8bdfa517e85abff380c7a430bb066a940105d5df7d619fcff717e96d`.
- SVG sha256: p1-front `56472640…`, p2-leben `573f379d…`,
  p3-kultur `d61e3507…`, p4-sport `45d94763…`, p5-jugend `04d74a05…`,
  p6-vertiefung `18fb7407…`, p7-sprache `4382714d…`,
  p8-uebungen `7d63ce95…` (full hashes reproducible from svg/).
- Cards (1950x2700 PNG): p1-front 1,114,980; p2-leben 884,822;
  p3-kultur 1,179,515; p4-sport 1,155,418; p5-jugend 793,383;
  p6-vertiefung 863,635; p7-sprache 831,864; p8-uebungen 1,208,369.

## TO-FILL (10, carried verbatim from the core)

1. [TO-FILL 1 · fällig 18. Dezember] P6 — Bundesrat Haushalt/Pflegereform.
2. [TO-FILL 2 · fällig 20. Dezember] P4 — Handball-EM semi/final.
3. [TO-FILL 3 · fällig 20. Dezember] P4 — Bundesliga MD14 + Christmas table.
4. [TO-FILL 4 · fällig 19./23. Dezember] P4 — Darts-WM German R1/R2 results.
5. [TO-FILL 5 · fällig 20. Dezember] P4 — Sportler des Jahres winners.
6. [TO-FILL 6 · fällig 23. Dezember] P1 — Deutschland singt / Union attendance.
7. [TO-FILL 7 · fällig 24. Dezember] P2 — Heiligabend weather.
8. [TO-FILL 8 · fällig 28. Dezember] P3 — Jumanji / Dunesday box office.
9. [TO-FILL 9 · fällig 28. Dezember] P5 — Christmas chart week #1.
10. [TO-FILL 10 · fällig vor VOL.10] P7 — real reader letters.

Count verified: 10 in `.text.md`, 10 in print PDF text, 10 in web PDF
text. Nothing invented.

## Proofread

Builder self-check round 1: `proofread-round1.md` — not FINAL
(builder self-check only; independent round still required).
One finding during the round (P7 NOCH EIN WORT spill) fixed and
rebuilt; final state rechecked, all 8 cards viewed.

No git/insert/publish actions; index.json untouched.
