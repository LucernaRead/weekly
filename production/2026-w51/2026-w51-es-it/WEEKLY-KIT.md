# WEEKLY-KIT — 2026-w51-es-it (Spanish target, Italian explanations)

VOL.8 · week 14–20 December 2026 · 150 exercises · built 2026-12-08.
Fan-out of the W51 Spanish core (`production/2026-w51/core-es`, FINAL).
Italian explanation layer only; Spanish target content byte-identical
to the core except the layout fixes in §4.

## §1 Source
- Core: `production/2026-w51/core-es` (VOL.8, 150 exercises; core gates
  2026-12-07: run.py 0 warnings TOTAL 150, freeze 8/8, p8 extract
  150/150 compare CLEAN, occlusion 0, keycheck 150/150, golden 8/8).
- Style precedent: W50 es-it (`production/2026-w50/2026-w50-es-it`) for
  Italian explanation style; W51 en-it scratch
  (`hidden_files/w51/scratch-fanout-en-it-dec07`) for the apply-script /
  export / three-way-check approach.
- Build scratch (translation table, logs, gate JSONs):
  `hidden_files/w51/scratch-fanout-es-it-dec08/`
  (`translations.py`, `build_map.py`, `map.json`, `apply_map.py`,
  `fix2.py`, `fix3.py`, `export_text_fanout.py`, `three_way_check.py`,
  `render_driver.sh`, `build1–4.log`, `render.log`, `freeze1/`,
  `freeze-diff*.json`, `p8-*-final.json`, `occlusion4.json`,
  `spill4.log`, `boxtitle.log`, `registry.json`,
  `edition-svg-build2/3/4/final.sha256`, `text-diff-core-vs-ed.txt`).
- Tools: `tools/venv/bin/python` only. No git operations in this build;
  no commits/pushes; no Discord.

## §2 Build
1. Copied core-es build sources (content12/34/56/7/8.py, bslib4.py,
   svglib.py, render.py, run.py) + `assets/` into the edition dir.
2. CJK inventory of the unmodified core copy: 255 distinct literals,
   468 occurrences. Translation map: 260 entries, 472 replacements
   (the extractor's `[\u4e00-\u9fff]` misses the one literal whose only
   CJK char is 。 (U+3002), `"entre el 15 y el 20。"`, added as EXTRA).
   `apply_map.py` verified every count on a scratch copy before writing,
   checked for U+FFFD, compile-checked each file. Result: 260 applied,
   0 remaining CJK in code lines (only svglib.py:341 docstring "for 重阳"
   remains, not rendered).
3. Fix pass 2 (P7 col3 geometry, see §4), fix pass 3 (occlusion, §4),
   fix pass 4 (spill, §4). Final build = build 4.
4. `run.py` build 4: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE.
   By page P1 10 / P2 18 / P3 18 / P4 18 / P5 18 / P6 18 / P7 12 / P8 38;
   by level A2 48 / B1 74 / B2 28; by type Completare frasi 47,
   Scelta multipla 52, Abbinare parole 16, Formare frasi 7,
   Trasformare frasi 6, Vero o falso 4, Cloze (scelta) 13, Traduci 4,
   Scrivi 1. MODELO words: 99.
   Flow ends (build 4): P1-quiz 2491/2560, P2-ex 2492/2580,
   P3-ex 2495/2580, P4-ex 2012/2580, P5-ex 2406/2580, P6-ex 2458/2580,
   P7 col3 1963.89 (= core), P8-ex 1024/1252, P8-keys cursor 2564/2560.
5. Render (lock `render.lock.d`, claimed 08:35:36Z, memory 1222 MB
   available, released 08:38:57Z; next holder cascade-zh-tw-ko-dec08
   claimed at 08:38:57Z): `render.py` → print PDF + web PDF (render.py
   runs `webpdf.py` itself).
6. Text export `export_text_fanout.py` (stub-bslib4 recording run, same
   approach as en-it; es content needs `text_w`/`GUT`/`Flow.y` in the
   stub — added) → `2026-w51-es-it.text.md`, 53,334 bytes.

## §3 Gates (all pass, on the shipped build-4 artifacts)
- run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- freeze baseline (core): 8/8 byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run). NOTE: at 08:03–08:05 UTC a
  concurrent process re-rendered core-es/svg p1–p8; the re-render is a
  deterministic reproduction from core sources (Chinese content intact,
  freeze 8/8 proves byte-identity). Not by this builder.
- freeze diff core vs edition: added CJK chars 13, all U+3000
  full-width-space separators; added Latin strings 447, all Italian
  explanation-layer strings. No Spanish target string added/removed.
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[], extra=0,
  keydiff=[137, 138] (the two A2 Traduci items; informational per
  tools/p8.py — translation-item keys are legitimately Italian).
- occlusion_audit.py: 0 flags (selftest OK).
- boxtitle_check.py: 0 DEFECT, 2 OBSERVE (both inherited in class from
  the core, which overflows the same boxes: P2 "I mercatini di Natale"
  +204 px vs core +112; P5 "In cifre" +53.7 px vs core +17.7; both
  overhang into empty column space, no overlap, no clip).
- spill_sweep.py: 0 SPILL (78 OBSERVE).
- style_check.py: rc=0; badges 138, no mismatches; CJK chars in visible
  text: 0.
- pdftotext print vs web: byte-identical (115,951 bytes each).
- three_way_check.py: (a) registry vs core 147/150 — diffs only 137,
  138 (Italian Traduci keys) + 150 (Scrivi registry key is an
  explanation-layer label, translated per W50 precedent);
  (b) printed keys from P8 SVG 150/150, registry vs printed 150/150;
  Q150 prints as "✓ Vedi il testo modello nella sezione H (99 parole)";
  (c) key-in-article 150 checked, 0 missing.
- P8 last baseline MEASURED (not flow cursor): PDF span origin
  1913.5 pt = SVG y 2551.3; footer hline at 2596 → 44.7 px clear gap.
  (Flow cursor 2564 is past the 2560 bottom by 4 px, but the last
  printed baseline is 2551.3, inside.)
- SVG hashes: edition-svg-build4 == edition-svg-final (dump_reg.py
  re-run reproduces identical SVGs); p2–p8 identical build 2→3→4, only
  p1/p7 changed by fix 3, only p1 by fix 4.
- Print/web PDFs contain the same 3 images as the core at the same
  resolutions (pdfimages -list identical). Print PDF is smaller than the
  core's (1.55 MB vs 3.36 MB) because it embeds only Latin glyphs, not
  the CJK font subset — expected.

## §4 Translation decisions (Italian explanation layer)
Precedent: W50 es-it. Type names: 完成句子→Completare frasi;
单选→Scelta multipla; 完形单选→Cloze (scelta); 词汇配对→Abbinare
parole; 造句→Formare frasi; 句型转换→Trasformare frasi;
判断对错→Vero o falso; 翻译→Traduci; 写作→Scrivi.
instr: 填空→Completa; 造句→Costruisci; 改写→Riscrivi;
判断→Vero o falso; 把词和释义配对→Abbina le parole; 翻译→Traduci;
写作→Scrivi.
- Gloss/bridge: "term, italian · term, italian."; 讲解｜ prefix dropped.
- Box/band titles keep Spanish head + Italian subtitle: "LOS PREMIOS
  I premi", "VIDA　Vita", "DEPORTE　SPORT", "A FONDO　APPROFONDIMENTO",
  "LENGUA　LA LINGUA", "EJERCICIOS　ESERCIZI　PAGINA N",
  "EJERCICIOS Y RESPUESTAS　ESERCIZI E RISPOSTE", "Pagina 8".
- Footer: "La Lucerna　SETTIMANALE SPAGNOLO VOL.8　TESTI IN SPAGNOLO
  SPIEGAZIONI IN ITALIANO"; right footer `Pagina {n} di {total}`;
  gloss prefix "Nota — ".
- Kicker: "SETTIMANALE SPAGNOLO　VOL.8　EL GORDO　LA INVESTIDURA
  EL CINE", spacing 3.4 (measured: core 1665.5 px at 11.5; Italian
  text_w 1473.0 + 3.4×57 = 1666.8).
- Top strip: "CADA SEMANA EN ESPAÑOL　LEGGI LO SPAGNOLO CHE LEGGONO
  GLI SPAGNOLI" (825.7 px, fits).
- P1 band right: "MANCANO 8 GIORNI　COMPRA IL DÉCIMO" (621.0 px) +
  "Il risultato nel VOL.9".
- P8 header: "RESPUESTAS　LE RISPOSTE — ordinate per pagina: cerca il
  numero" + right "Una nota in italiano per ogni risposta　✓ = testo
  modello"; writing item key "Domanda aperta — testo modello sotto in
  questa pagina", note "Vedi il testo modello nella sezione H
  (99 parole)", bridge "Tema di scrittura; testo modello (99 parole).";
  content8.py line 135 type-check changed `== "写作"` → `== "Scrivi"`.
- Translation exercises: A2 items' keys become Italian ("Martedì è il
  giorno dell'estrazione di El Gordo.", "Giovedì si ascoltano le
  canzoni."), note "Cfr. l'originale."; B1/B2 items' keys stay Spanish,
  stems become Italian ("Il paniere natalizio sale in media dell'8,6%.
  → ___", "Senza la maggioranza assoluta bisogna negoziare. → ___").
- Render filenames: `La-Lucerna-VOL8-es-it.pdf` /
  `La-Lucerna-VOL8-es-it-web.pdf` (render.py runs webpdf.py itself;
  do NOT call webpdf.py separately).

## §5 Layout fixes made in this edition (not in the core)
1. P7 col3 geometry (fix2.py): Italian ldcn (4 wrap lines) + corazonada
   note (4 lines) grew P7 col3 by 87 px, pushing the LA PRÓXIMA SEMANA
   box onto the footer (box y=2569.89, bottom 2665.89). Shortened:
   corazonada note → "corazonada = presentimento, intuizione: la
   campagna si chiama «Corazonada»." (2 lines); ldcn → "Nota della
   redazione: nessuna lettera vera; pubblichiamo un esempio. La
   promessa passa al VOL.9!" (3 lines). P7 col3 ends 1963.89 again,
   box y=2482.89 as in the core. (The "Scriveteci!" invitation is in
   the Spanish disclosure directly above; the donor-homage detail is
   in the P1 article and the Spanish word text.)
2. P1 word-of-week note (fix3.py): Italian note wrapped to 2 lines;
   its 2nd line (baseline y=1855.8) was struck by the row-B hline at
   y=1844 (occlusion LINEX). Shortened to 1 line: "décimo = biglietto
   della lotteria: 20 euro." (the 400.000 euro value is in the Spanish
   definition directly above it).
3. P7 quote 6 gloss (fix3.py): wrapped to 2 lines, cell 132 px vs the
   fixed 108 px slot; "(Página 4)" overlapped quote 7 (occlusion
   TEXTX). Shortened to 1 line: "L'ultima giornata prima della pausa
   di Natale: 19–20 dicembre."
4. P1 BREVES box (fix4, content12.py:144): "bajo la lluvia." sat
   10.40 px below the drawn box (bottom 2290). The SAME spill exists
   in the core (verified: core spill sweep also 1 SPILL, identical
   box/line) — inherited, not a fan-out regression. Fixed in this
   edition only (core untouched): box height 416 → 432 (bottom 2306;
   next text at y=2348, 42 px clear). Spill re-run: 0 SPILL.

## §6 TO-FILL (19 places, verbatim, unfilled — never invent fill data)
P1 BREVES RAE director result (vote Thu 10 Dec); P3 Goya nominations
(Tue 15 Dec 11:00) + Forqué winners (Sat 19 Dec); P4 J16 results
(11–14 Dec) + Champions J6 results (8–9 Dec) + Copa-table footer;
P6 result box (10 places: official 29-N result, turnout, PP/PSOE/Vox
votes+seats, absolute majority?) + pensions definitive figure
(Tue 15 Dec). Winner consistency: PP/Feijóo (per core KIT §6).

## §7 Standing rules
- Spanish target content stays byte-identical to the core; only the
  explanation layer is translated (plus the §5 layout fixes).
- TO-FILL spots stay verbatim/boxed/unfilled.
- `index.json` only via `node lint.mjs --write` (insertion is the
  coordinator's job, not this build). Print PDF does NOT go into
  `issues/`.
- P7 letter's full-width parens "（ejemplo, escrito por la
  redacción）" are core Spanish target content, kept verbatim.

## §8 Proofread record
- Self-proofread round 1: `proofread-round1.md` (2026-12-08). Full-text
  read of the .text.md; weekdays re-checked with `date -d`
  (Europe/Rome) — all match; numbers cross-checked article/box/
  exercise/note; TO-FILL 19 verbatim; golden sentences 8/8 verbatim
  with correct Italian glosses; model text 99 words. Verdict: no open
  findings. Observations accepted without change: O1 "Cinque chiavi"
  gloss condenses the Spanish body (the dropped ": il risultato
  arriva nel VOL.9" clause stands in the band text above); O2 the two
  boxtitle OBSERVEs (inherited, empty-space overhang); O3 citas box
  and "BENIDORM O SERIES" box have no Italian gloss (confirmed: none
  in the core either); O4 registry keydiff [137, 138, 150] explained
  in §3; O5 full-width parens kept verbatim.
- Independent proofread: to be dispatched by the coordinator (not done
  in this build).

## §9 Artifacts (SHA-256, sizes)
- Print PDF `La-Lucerna-VOL8-es-it.pdf`:
  `36418470cef84738b3d85f3697fb8eab2d3ec40babe279c580180eace6b31cde`,
  1,554,397 bytes.
- Web PDF `La-Lucerna-VOL8-es-it-web.pdf`:
  `0e963db2c7c9b1e6dc7c4fe1dff86703219746502b5807c367201ce4157ffeb7`,
  408,178 bytes.
- Text `2026-w51-es-it.text.md`:
  `5cac03c82cb7c0aa9524b6cf65d3046ec466f67e9fb83a325698e68991383c98`,
  53,334 bytes.
- ABSTRACT.txt:
  `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c`,
  228 bytes, single line, no ASCII double quotes.
- Edition SVGs (build 4 = final):
  p1 `158f8ea884008919264a5a3b16ee59fd54af9123a2b6aa25030de7b2b60bcc17`,
  p2 `77e020aa36dcc58d0b79811872941f953cd4a4edb2c72895c4d39536673d0619`,
  p3 `ce8fd571f0c1c7da8e2f2742fe7e9f219a719ba18441c793ecae9f1657ab4080`,
  p4 `9a96a0573b82d31b499351d84f6730a62c2983bea41bd69a0a15825d2079c5d2`,
  p5 `43179bef81c7dd20525a636b9b1a49d7c2b2b3187745e2ad2ec16ee4fd316b88`,
  p6 `297e73335ba0b09f7624c5e7bc5713df6dc2077a45fba22e6dd1b8f9b325e390`,
  p7 `d9373fcd701c71da6549370c5321456665d3711b0ed0745dd0fd2ce9c032be2d`,
  p8 `8cbe271f130635744ff62a17968ca2e85474c20683700718a4b7940385b577cb`.

## §10 ABSTRACT.txt (Italian, single line)
La Lucerna, un settimanale in spagnolo: El Gordo e il sorteggio del 22 dicembre, il Natale nelle strade, i Goya e i Forqué, la Liga e la Coppa, il Benidorm Fest e l'investidura, con 150 esercizi da A2 a B2 e tutte le risposte.
