# WEEKLY-KIT — 2026-w51-es-it (Spanish target, Italian explanations)

VOL.8 · week 14–20 December 2026 · 150 exercises · build 6 (correction
build, 2026-12-08). Fan-out of the W51 Spanish core
(`production/2026-w51/core-es`, FINAL). Italian explanation layer only;
Spanish target content byte-identical to the core except the layout
fixes in §4 and the correction notes in §5 and the Stranger Things
anniversary reframe in §12.

Build 4 was PUBLISHED (remote HEAD 941f1021, 52nd edition) and passed
an independent proofread with verdict FINAL. Build 5 corrects three P8
answer notes found afterwards (see §5). No other content changed:
p1–p7 SVGs byte-identical to build 4; only the p8 SVG changed.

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
- Correction-build scratch (build 5):
  `hidden_files/w51/scratch-fix-es-it-correction-dec08/`
  (`render_driver5.sh`, `build5.log`, `build5-run.log`, `dump_reg5.py`,
  `three_way_check5.py`, `registry.json`, `freeze-baseline5.log`,
  `freeze-diff5.json`, `p8-extract5.json`, `p8-compare5.json`,
  `occlusion5.json`, `boxtitle5/`, `spill5/`, `edge5/`, `style5.log`,
  `export5.log`, `jpeg5.log`, `fontdedup5.log`, `flate5.log`,
  `print-preslim.pdf`, `web-preslim.pdf`,
  `edition-svg-build5.sha256`, `p8-note14/45/135.png` crops).
- Correction-build scratch (build 6, Stranger Things reframe):
  `hidden_files/w51/scratch-fix-es-it-stranger-dec08/`
  (`fix6.py`, `render_driver6.sh`, `build6.log`, `build6-run.log`,
  `dump_reg6.py`, `three_way_check6.py`, `export_text6.py`,
  `registry.json`, `registry-build5.json`, `freeze-baseline6/`,
  `freeze-diff6.json`, `p8-extract6.json`, `p8-compare6.json`,
  `occlusion6.log`, `boxtitle6.log`, `spill6.log`, `style6.log`,
  `edge6/`, `edge6.log`, `three_way6.log`, `export6.log`,
  `dump-reg-build6.log`, `jpeg6.log`, `fontdedup6.log`, `flate6.log`,
  `print-preslim.pdf`, `web-preslim.pdf`, `print-slim-tmp.pdf`,
  `print-preslim.txt`, `print-preslim-layout.txt`,
  `web-preslim.txt`, `web-preslim-layout.txt`, `print-slim.txt`,
  `print-slim-layout.txt`, `web-slim.txt`, `web-slim-layout.txt`,
  `edition-svg-build6.sha256`, `content56.py.build5.bak`,
  `recon-build5/` (build-5 text.md reconstruction: hashes exactly to
  the build-5 text SHA, proving the export is exact),
  `qc-p5-para-factbox.png`, `qc-p5-para-start.png`,
  `qc-p5-col3.png`, `qc-p5-exercises.png`, `qc-p8-notes6869.png`).
- Tools: `tools/venv/bin/python` only. No git operations in this build;
  no commits/pushes; no Discord; no `checks.py` exists in `tools/`
  (verified: `ls tools/checks.py` → No such file or directory) — no
  "checks.py PASS" is claimed.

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
7. **Build 5 (correction, 2026-12-08):** three P8 answer-note fixes
   only (§5), in the edition sources; core untouched. `run.py` build 5:
   TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; by level/page/type
   identical to build 4; MODELO 99 words; every flow end identical to
   build 4 (P8-keys cursor still 2564/2560 — zero flow growth, as
   pre-measured: all three notes keep their wrap line counts).
   Render (lock `render.lock.d`, claimed 10:37:49Z, memory 1224 MB
   available, released 10:39:57Z): `render.py` → print PDF 1,554,400 B
   + web PDF 408,187 B (pre-slim). Text re-export:
   `2026-w51-es-it.text.md`, 53,341 bytes (+7 vs build 4: +4/+4/−1,
   exactly the three note changes).
8. **Build 6 (correction, 2026-12-08):** Stranger Things
   anniversary reframe (§12), in the edition sources; core
   untouched. `run.py` build 6: TOTAL 150, zero FLOW OVERFLOW /
   HEAD TOO WIDE; by level/page/type identical to build 5; MODELO
   99 words; P5-main 1209 → 1274, P5 col3 1431.75 → 1462.28,
   P5-ex 2406/2580 unchanged, P8-keys cursor still 2564/2560.
   Render (lock `render.lock.d`, claimed 12:09:59Z, memory 1187 MB
   available, released 12:12:03Z): `render.py` → print PDF
   1,554,479 B + web PDF 408,257 B (pre-slim). Text re-export:
   `2026-w51-es-it.text.md`, 53,444 bytes (+103 vs build 5).

## §3 Gates (all pass, on the shipped build-6 artifacts — re-run from
scratch; build-5 numbers in §10 for comparison, full build-6
measurements in §12)
- run.py: TOTAL 150, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- freeze baseline (core): 8/8 byte-identical; core integrity confirmed
  (shipped core SVGs unchanged by the run).
- freeze diff core vs edition: added CJK chars 13, all U+3000
  full-width-space separators; added Latin strings 466, all Italian
  explanation-layer strings plus the Stranger Things reframe
  fragments. No Spanish target string added/removed.
  Diff-vs-build-5: the ONLY changed strings are the Stranger
  Things item lines (see §12) — all other pages identical.
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[], extra=0,
  keydiff=[137, 138] (the two A2 Traduci items; informational per
  tools/p8.py — translation-item keys are legitimately Italian).
- occlusion_audit.py: 0 flags (selftest OK, all 6 classes fired).
- boxtitle_check.py: 0 DEFECT, 2 OBSERVE (both inherited in class from
  the core, which overflows the same boxes: P2 "I mercatini di Natale"
  +204 px vs core +112; P5 "In cifre" +53.7 px vs core +17.7; both
  overhang into empty column space, no overlap, no clip).
- spill_sweep.py: 0 SPILL (78 OBSERVE). P1 BREVES fix (box height 432)
  intact.
- style_check.py: rc=0; badges 138, no mismatches; CJK chars in visible
  text: 0; P8 min font 10.12 pt (≥ 9.75); paper `#fbfaf6` present;
  out-of-palette fills all also present in the core (P6 chart colours).
- pdf_edge_scan.py (delivered slimmed print PDF, 200 dpi):
  0 TOUCH, 0 NEAR on all 8 pages.
- pdftotext print vs web: byte-identical, 116,298 bytes each
  (`-layout`; default extraction also byte-identical, 50,557 bytes).
- three_way_check.py: (a) registry vs core 147/150 — diffs only 137,
  138 (Italian Traduci keys) + 150 (Scrivi registry key is an
  explanation-layer label, translated per W50 precedent);
  (b) printed keys from P8 SVG 150/150, registry vs printed 150/150;
  Q150 prints as "✓ Vedi il testo modello nella sezione H (99 parole)";
  (c) key-in-article 150 checked, 0 missing.
- P8 last baseline MEASURED (not flow cursor): PDF span yMax
  1916.2 pt = SVG y 2554.9; footer hline at 2596 → 41.1 px clear gap.
  (Flow cursor 2564 is past the 2560 bottom by 4 px, but the last
  printed baseline is 2554.9, inside — same pattern as build 4/5.)
- SVG hashes: p1–p4/p6/p7 byte-identical to build 5; only p5 changed
  (`4cf7100aad86e2b78688c91f1e4f03c667563090dead6d435b3a79867b45c466`)
  and p8 (`dfd790fd8de28d79dceb615676836848bebe691808bf2bcb467eb38b72187188`).
- Print/web PDFs contain the same 3 images as the core at the same
  resolutions (pdfimages -list identical). Print PDF is smaller than
  the core's (252 KB slimmed vs 3.36 MB) because it embeds only Latin
  glyphs plus the few CJK glyphs of the P7 letter's full-width parens,
  not the CJK font subsets — expected.
- Slimming (build 6; build 4 shipped unslimmed): print PDF
  jpeg_passthrough 1,554,479 → 295,652 B (3 images swapped, A4 150 PPI
  q80) + font_dedup → 252,427 B (< 1 MB); web PDF flate_to_jpeg
  408,257 → 271,583 B (3 images re-encoded, same dimensions). Text
  layers byte-identical through slimming (default + `-layout`,
  print + web, slimmed print vs web).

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
   Verified intact in build 5 (spill 0 SPILL; box height still 432).

## §6 Correction build 5 — three P8 answer-note fixes (2026-12-08)
Found by a fresh independent proofread of the sibling es-nl, verified
by grep in THIS edition; the core carries the same grammar-analysis
error in Chinese (content8.py:65 "主语 + 动词 + 宾语") but per the
settled rule ("inherited from core does not excuse a defect") the fix
is IN THIS EDITION ONLY — the core was not touched. Article, stems
and keys are correct and unchanged in all three cases; only the
Italian answer notes changed. Each replacement was wrap-measured
before rendering (13.5 pt, column 422.5 px) and keeps its line count,
so the P8 flow did not grow (P8-keys cursor 2564/2560, last baseline
2551.3 — both unchanged from build 4).
1. Note 14 (content12.py:264): "La Navideña di Plaza Mayor dura fino
   al 7 gennaio" → "La Navideña di Plaza de España dura fino al
   7 gennaio" (+4 chars; 1 line, 382.1/422.5 px). Wrong square: this
   edition's own P2 article (content12.py:186) and stem
   (content12.py:265) say Plaza de España, and La Navideña 2026–27
   is at Plaza de España, 21 Nov–7 Jan. Plaza Mayor is the OTHER
   market (27 Nov–31 Dec, 104 casetas) — its facts (article
   content12.py:183, notes 13/15, P7 golden sentence) are correct and
   untouched.
2. Note 135 (content8.py:65): "(Soggetto + verbo + oggetto)" →
   "(Tempo + verbo + soggetto)" (−1 char; 1 line, 409.4/422.5 px).
   "El sábado es la gala de los Forqué." is copular: no direct
   object; "el sábado" is a time adverbial, "la gala" the
   subject/predicative complement. The new label follows the
   sentence's own word order, matching the sibling notes
   ("Soggetto + verbo + tempo", "Il tempo prima, il verbo dopo").
3. Note 45 (content34.py:106; found by an all-"oggetto" sweep, added
   to scope by the coordinator): "(Soggetto + verbo + oggetto +
   tempo)" → "(Soggetto + verbo + predicativo + tempo)" (+2 chars;
   still 2 lines, first line 422.1/422.5 px). "Granada será Capital
   Europea de la Cultura en 2031." is copular: "será" is the copula,
   "Capital…" the predicative complement (complemento predicativo),
   not a direct object. Wording per the coordinator's suggestion.
- Whole-edition sweep: no other "Plaza Mayor" in a La Navideña
  context; no other "+ oggetto" label remains in any source, SVG or
  the shipped text/PDFs. The one remaining "Plaza Mayor dura" line
  (text.md:937, P7 golden sentence) is the correct market fact.
- Verified on the rendered P8 card (crops in correction scratch):
  notes 14/45/135 read correctly, one line / two lines / one line,
  no overlap, no clip.

## §7 TO-FILL (19 places, verbatim, unfilled — never invent fill data)
P1 BREVES RAE director result (vote Thu 10 Dec); P3 Goya nominations
(Tue 15 Dec 11:00) + Forqué winners (Sat 19 Dec); P4 J16 results
(11–14 Dec) + Champions J6 results (8–9 Dec) + Copa-table footer;
P6 result box (10 places: official 29-N result, turnout, PP/PSOE/Vox
votes+seats, absolute majority?) + pensions definitive figure
(Tue 15 Dec). Winner consistency: PP/Feijóo (per core KIT §6).

## §8 Standing rules
- Spanish target content stays byte-identical to the core; only the
  explanation layer is translated (plus the §5 layout fixes and the
  §6 correction notes).
- TO-FILL spots stay verbatim/boxed/unfilled.
- `index.json` only via `node lint.mjs --write` (insertion is the
  coordinator's job, not this build). Print PDF does NOT go into
  `issues/`.
- P7 letter's full-width parens "（ejemplo, escrito por la
  redacción）" are core Spanish target content, kept verbatim.

## §9 Proofread record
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
- Independent proofread round 2: `proofread-round2-independent.md`
  (2026-12-08). Full SOP §8 proofread from scratch; verdict FINAL —
  0 issues. (Its O7 noted the note-135/45 "oggetto" labels as
  inherited-from-core and left them; build 5 corrects them per the
  settled rule. Its §8 "market/calendar dates not exhaustively
  re-checked" caveat is what the sibling proofread's La Navideña
  catch closes for this edition.)
- Self-proofread round 3 (correction build 5):
  `proofread-round3-correction.md` (2026-12-08). Verifies the three
  §6 fixes in source, SVG, PDF text and rendered card; whole-edition
  sweep for remaining occurrences; all gates re-run on the shipped
  build-5 artifacts. Verdict: READY — 3/3 fixes verified, all gates
  green, no other issues found.
- Independent proofread of build 5: to be dispatched by the
  coordinator (not done in this build).
- Correction build 6 (Stranger Things reframe, 2026-12-08): seven
  items verified in source, text.md, registry, rendered SVGs, rendered
  cards (5 crops viewed) and both PDF text layers; all gates re-run
  green on the shipped build-6 artifacts (see §12). No independent
  proofread in this build; a fresh round follows (coordinator).

## §10 Artifacts (SHA-256, sizes) — build 6 (shipped; supersedes build 5)
- Print PDF `La-Lucerna-VOL8-es-it.pdf` (slimmed):
  `bd8209eee6f96f18bfa5963d1c15f848d35a99389554a3ad6b6b27e34061c43e`,
  252,427 bytes.
- Web PDF `La-Lucerna-VOL8-es-it-web.pdf` (slimmed):
  `fd3191a8e5f1953b6c9ee9b07ac30ce114bfdcf558978236da45183661461a43`,
  271,583 bytes.
- Text `2026-w51-es-it.text.md`:
  `1f11e2f29e8b0d649779f3c1c8908cf9c5a4114f9401834780e54d64b743642b`,
  53,444 bytes.
- ABSTRACT.txt:
  `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c`,
  228 bytes, single line, no ASCII double quotes (unchanged from
  build 4).
- Edition SVGs (build 6; p1–p4/p6/p7 = build 5):
  p1 `158f8ea884008919264a5a3b16ee59fd54af9123a2b6aa25030de7b2b60bcc17`,
  p2 `77e020aa36dcc58d0b79811872941f953cd4a4edb2c72895c4d39536673d0619`,
  p3 `ce8fd571f0c1c7da8e2f2742fe7e9f219a719ba18441c793ecae9f1657ab4080`,
  p4 `9a96a0573b82d31b499351d84f6730a62c2983bea41bd69a0a15825d2079c5d2`,
  p5 `4cf7100aad86e2b78688c91f1e4f03c667563090dead6d435b3a79867b45c466`
  (CHANGED — Stranger Things reframe),
  p6 `297e73335ba0b09f7624c5e7bc5713df6dc2077a45fba22e6dd1b8f9b325e390`,
  p7 `d9373fcd701c71da6549370c5321456665d3711b0ed0745dd0fd2ce9c032be2d`,
  p8 `dfd790fd8de28d79dceb615676836848bebe691808bf2bcb467eb38b72187188`
  (CHANGED — Q68/Q69 answer notes).
- Pre-slim build-6 PDFs (for reference, in build-6 scratch):
  print 1,554,479 B, web 408,257 B.
- Build-5 artifacts (superseded; published build 4 was remote HEAD
  941f1021, build 5 never published):
- Print PDF `La-Lucerna-VOL8-es-it.pdf` (slimmed):
  `63a94ae2dbab87797c88b5a3fdc2a4ae1c6e805a34c9eb4d66b1fba2a6fbd690`,
  252,348 bytes.
- Web PDF `La-Lucerna-VOL8-es-it-web.pdf` (slimmed):
  `5575802771b7af22d07677c91c16a7c41de3c253c638f88bb615911880c12246`,
  271,513 bytes.
- Text `2026-w51-es-it.text.md`:
  `e08d096c333e762de99c234ce1f3a80d4ba7bb88e0e5bb398b14478bd042b05f`,
  53,341 bytes.
- ABSTRACT.txt:
  `7aba9695c1d1a38ec2a30b6e914ba79293ebddfe3b1d13a621a03d044687b77c`,
  228 bytes, single line, no ASCII double quotes (unchanged from
  build 4).
- Edition SVGs (build 5; p1–p7 = build 4):
  p1 `158f8ea884008919264a5a3b16ee59fd54af9123a2b6aa25030de7b2b60bcc17`,
  p2 `77e020aa36dcc58d0b79811872941f953cd4a4edb2c72895c4d39536673d0619`,
  p3 `ce8fd571f0c1c7da8e2f2742fe7e9f219a719ba18441c793ecae9f1657ab4080`,
  p4 `9a96a0573b82d31b499351d84f6730a62c2983bea41bd69a0a15825d2079c5d2`,
  p5 `43179bef81c7dd20525a636b9b1a49d7c2b2b3187745e2ad2ec16ee4fd316b88`,
  p6 `297e73335ba0b09f7624c5e7bc5713df6dc2077a45fba22e6dd1b8f9b325e390`,
  p7 `d9373fcd701c71da6549370c5321456665d3711b0ed0745dd0fd2ce9c032be2d`,
  p8 `d442a556a5e666d518897a5358c0c56563c9dda236da8d95e0b83644fbf2722a`.
- Pre-slim build-5 PDFs (for reference, in correction scratch):
  print 1,554,400 B, web 408,187 B.
- Build-4 artifacts (superseded; published as remote HEAD 941f1021):
  print `36418470cef84738b3d85f3697fb8eab2d3ec40babe279c580180eace6b31cde`
  1,554,397 B; web
  `0e963db2c7c9b1e6dc7c4fe1dff86703219746502b5807c367201ce4157ffeb7`
  408,178 B; text
  `5cac03c82cb7c0aa9524b6cf65d3046ec466f67e9fb83a325698e68991383c98`
  53,334 B.

## §11 ABSTRACT.txt (Italian, single line)
La Lucerna, un settimanale in spagnolo: El Gordo e il sorteggio del 22 dicembre, il Natale nelle strade, i Goya e i Forqué, la Liga e la Coppa, il Benidorm Fest e l'investidura, con 150 esercizi da A2 a B2 e tutte le risposte.

## §12 Correction build 6 — Stranger Things anniversary reframe (2026-12-08)
Build 6 corrects the published build 4 (build 5's three P8 notes +
this reframe). The published edition dated the «Stranger Things»
season-5 release to December 2026; it aired in 2025: Vol. 1 Wed
Nov 26, 2025; Vol. 2 Thu Dec 25, 2025; finale Wed Dec 31, 2025
(verified with `date -d`: 2025-12-25 Thu, 2025-12-31 Wed,
2026-12-25 Fri, 2026-12-31 Thu). Pattern proven by es-pt build 11,
which passed round-6 independent proofread FINAL — 0 issues with
exactly this reframe. All seven changes in `content56.py` only;
core untouched. Spanish source strings VERBATIM identical to es-pt;
Italian glosses reworded in-edition style. No independent proofread
in this build; a fresh round follows (coordinator).
1. Article para: "hace un año, el jueves 25 de diciembre de 2025,
   llegó a Netflix el volumen 2..." / "El volumen 1 se había
   estrenado el 26 de noviembre..." / "El capítulo final, el
   miércoles 31 de diciembre..." / "¿qué pasó con Once y con
   Vecna?"
2. Fact box: "25 — de diciembre, jueves: «Stranger Things»,
   volumen 2, hace un año (giovedì 25 dicembre: «Stranger
   Things», volume 2, un anno fa)".
3. shb line 1: "el viernes 25 vuelve «Stranger Things», un año
   después." (Dec 25, 2026 IS a Friday — rewatch framing).
4. etvous: "¿Vuelves a ver «Stranger Things» el 25 o esperas al
   final?" + Italian gloss "«Stranger Things» la riguardi il 25
   o aspetti il finale?"
5. Q68 stem "llega el..." → "se estrenó el..." (key B UNCHANGED);
   key gloss "Il volume 2 di «Stranger Things» esce il 25
   dicembre" → "è uscito il 25 dicembre".
6. Q69 key gloss weekday: "giovedì 31 dicembre" → "mercoledì
   31 dicembre" (finale aired Wednesday Dec 31, 2025; key C
   UNCHANGED). Whole-edition sweep of Italian notes tied to Dec
   25/31 weekdays: the only others are the fact-box gloss (item 2,
   fixed) and Q120 "«Stranger Things» torna il 25 dicembre" (no
   weekday, unchanged by design); no other wrong weekday found.
7. Q78 stem "Todos están" → "Todos estaban" (key "esperando"
   UNCHANGED).
- UNCHANGED BY DESIGN, verified still present: Q69 options/key C;
  Q76 gerund "viendo" ("El 25 estaremos ___ «Stranger Things»");
  D V/F Vol 1 "Verdadero"; P8 Q120 key B "vuelve"; notes 14/45/135
  (note 14 "Plaza de España", note 45 "(Soggetto + verbo +
  predicativo + tempo)", note 135 "(Tempo + verbo + soggetto)").
  Old strings 0× in source, text.md, registry, SVGs and both PDF
  text layers: "el viernes 25 de diciembre llega", "el jueves 31
  de diciembre, también", "Todos están ___ el capítulo final",
  "venerdì 25 dicembre", "la guardi il 25", "esce il 25
  dicembre", "è giovedì 31 dicembre", "el viernes 25 llega
  «Stranger Things»", "¿qué pasará con Once y con Vecna?",
  "¿Ves «Stranger Things» el 25".
- run.py: TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE; by
  level/page/type identical to build 5; MODELO 99 words. Flow ends:
  P5-main col 1/2 y=1274 (build 5: 1209; bottom 1560), P5 col3
  ends 1462.28 (build 5: 1431.75 — same as es-pt build 10),
  P5-ex 2406/2580 (unchanged); all other flows identical to build 5;
  P8-keys cursor 2564/2560 (unchanged).
- Render (lock `render.lock.d`, claimed 12:09:59Z after the queue
  — cascade-zh-tw-ja, corr-zh-tw-en, fanout-es-zh-cn, fix-es-nl,
  fix-es-fr each held it first; memory 1187 MB available;
  released 12:12:03Z): `render.py` → print PDF 1,554,479 B +
  web PDF 408,257 B (pre-slim). Text re-export:
  `2026-w51-es-it.text.md`, 53,444 bytes (+103 vs build 5).
  Reconstruction control: re-exporting from the build-5
  `content56.py` backup reproduces the build-5 text.md byte-for-byte
  (SHA `e08d096c…`); diff vs build 6 shows exactly 9 changed lines
  = the seven items, nothing else.
- Registry diff vs build 5: exactly 2 entries changed — Q68 note
  ("esce" → "è uscito") and Q69 note ("giovedì" → "mercoledì");
  keys unchanged (B, C). Registry keydiff vs core: [137, 138, 150]
  (by design, as build 5).
- freeze baseline (core self-reproduction): 8/8 SVGs
  byte-identical; core integrity intact.
- freeze diff core vs edition: added CJK chars 13, all U+3000
  (same as build 5); added Latin strings 466 (build 5: 447; p5
  46 → 65, all other pages identical). String-level diff vs the
  build-5 freeze JSON: ONLY p5/p8 moved, and every changed fragment
  is a Stranger Things reframe fragment (article-para reflow,
  fact box, shb, etvous + gloss, Q68 stem + gloss, Q69 gloss,
  Q78 stem). No Spanish target text lost.
- SVG hashes: p1–p4/p6/p7 byte-identical to build 5; only p5
  (`4cf7100a…`) and p8 (`dfd790fd…`) changed.
- p8 extract: 150/150 noted. p8 compare: CLEAN, missing=[],
  extra=0, keydiff=[137, 138] (same as build 5).
- occlusion_audit.py: 0 flags (selftest OK, all 6 classes fired).
- boxtitle_check.py: 0 DEFECT, 2 OBSERVE (same two as build 5:
  P2 "I mercatini di Natale" +204 px vs core +112; P5 "In cifre"
  +53.7 px vs core +17.7; both inherited overhangs into empty
  column space, no overlap, no clip).
- spill_sweep.py: 0 SPILL (78 OBSERVE). P1 BREVES fix (box height
  432) intact.
- style_check.py: rc=0; badges 138, no mismatches; CJK chars in
  visible text: 0; P8 min font 10.12 pt (≥ 9.75); paper `#fbfaf6`
  present; out-of-palette fills all also present in the core.
- pdf_edge_scan.py (delivered slimmed print PDF, 200 dpi):
  0 TOUCH, 0 NEAR on all 8 pages.
- D2 scan: P1 SVG byte-identical to build 5 and occlusion 0 flags
  (the P1 word-of-week gloss is still one line, clear of the row-B
  rule).
- three_way_check.py: (a) registry vs core 147/150 — diffs only
  137, 138, 150 (by design); (b) printed keys from P8 SVG 150/150,
  registry vs printed 150/150; Q150 prints as "✓ Vedi il testo
  modello nella sezione H (99 parole)"; (c) key-in-article 150
  checked, 0 missing.
- P8 last baseline MEASURED (PyMuPDF spans on the final print
  PDF, not the flow cursor): lowest non-footer span "38. 15 — Le
  candidature ai Goya si annunciano il 15 dicembre", PDF yMax
  1916.2 pt = SVG y 2554.9; footer hline at 2596 → 41.1 px clear
  gap. (Flow cursor 2564 is past the 2560 bottom by 4 px, but the
  last printed baseline is 2554.9, inside — unchanged pattern from
  build 4/5.)
- Slimming (build 6 only): print PDF jpeg_passthrough 1,554,479 →
  295,652 B (3 images swapped) + font_dedup → 252,427 B (< 1 MB);
  web PDF flate_to_jpeg 408,257 → 271,583 B (3 images re-encoded,
  same dimensions). Text layers byte-identical through slimming
  (default + `-layout`, print + web, slimmed print vs web:
  50,557 B default, 116,298 B layout).
- Print/web PDFs contain the same 3 images as the core at the same
  resolutions (pdfimages -list identical).
- Rendered-card visual check (5 crops viewed): article para start
  ("hace un año, el jueves 25 de diciembre de 2025, llegó...") +
  continuation ("«The Bridge»—. El volumen 1 se había estrenado...
  El capítulo final, el miércoles 31 de diciembre... ¿qué pasó
  con Once y con Vecna?") clean; fact-box Stranger entry wraps
  inside its box; shb "viernes 25 vuelve «Stranger Things», un
  año después." clean; etvous ES + Italian gloss ("la riguardi
  il 25") clean; Q68 "se estrenó el..." + Q78 "Todos estaban ___"
  one line in section C, neighbours Q65/Q71 unaffected; P8 crops:
  Q68 note "68. B — ... è uscito il 25 dicembre" one line, Q69
  note "69. C — ... è mercoledì 31 dicembre, anche nei cinema
  americani" two lines, no overlap, no clip.
- No edition-local `checks.py` exists in `tools/` (verified) — no
  "checks.py PASS" is claimed. No independent proofread in this
  build; no commit/push/lint/Discord; core untouched.
