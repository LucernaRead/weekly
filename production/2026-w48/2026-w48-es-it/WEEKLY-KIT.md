# WEEKLY-KIT — 2026-W48 es-it (Spanish target, Italian-speaking readers)

- **Edition:** `2026-w48-es-it` — Spanish weekly for Italian-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into Italian; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-it` difference map (~250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-it was the read-only reference for the difference pattern.
- **Status:** COMPLETE — build 2, all hard gates green, full self-check zero issues (2026-11-17).

## 1. What this edition is

Eight pages, 150 exercises, A2 47 / B1 75 / B2 28; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.

| Page | Section | Content (Spanish body, frozen) |
|---|---|---|
| P1 | PORTADA | «¡España vota el domingo!» — 29-N general election Sunday 29 Nov, 9:00–20:00; 38.728.356 voters (35.958.711 in Spain, 2.769.645 abroad); 350 seats, absolute majority 176; campaign ends Fri 27 Nov 24:00; reflection day Sat 28; RTVE eight-spokesperson debate Mon 23 22:00; Atresmedia four-way debate proposed for Mon 23, PSOE unconfirmed; postal vote deadline Wed 25; Champions J5 Tue 24–Wed 25; Black Friday Fri 27; Advent starts Sun 29. Editorial ballot-box illustration (not a photo). Exercises 1–10. |
| P2 | VIDA · Vita | «La semana, día a día: del lunes 23 al domingo 29» — week calendar, debates, postal vote, reflection day, Advent; date-saying box; exercises 11–28. |
| P3 | CULTURA · Cultura | «Se enciende el Adviento: cuatro velas hacia la Navidad» — Advent wreath (three purple, one pink candle), first purple candle = hope, Gaudete Sun 13 Dec; Madrid Christmas lights Sat 21 Nov (Plaza de Cibeles) to 6 Jan; Christmas markets; tree usually 8 Dec. Kepler 1903 Advent calendar (PD). Exercises 29–46. |
| P4 | DEPORTE · Sport | «La Champions decide y la Liga no para» — Champions J5 (Real Madrid 12 pts / Barça 9 / Atlético 4 after J4; Viking 4); LaLiga J14 table Fri 27–Mon 30. Exercises 47–64. |
| P5 | JUVENTUD · Giovani | «Black Friday con cabeza: comprar sin perder la cabeza» — Fri 27 Nov, Cyber Monday Mon 30; smart-shopping three questions; price traps; postal-vote deadline Wed 25 and vote Sun 29 reminder ("Primero votar; después, comprar"). Nuremberg Christmas market painting, Ritter 1930 (PD). Exercises 65–82. |
| P6 | A FONDO · Approfondimento | «Leer el resultado: cómo se cuentan los votos» — polls close Sun 29 20:00, count (escrutinio) province by province by D'Hondt, 3% threshold, 350 seats / 176 absolute majority; night-of-29 result provisional, general count 4–7 Dec, new Cortes 23 Dec. Policy sentence: "En La Lucerna solo publicamos datos oficiales, con su fuente." Timeline 23 NOV. (four-way debate, Feijóo/Abascal/Colau confirmed, PSOE unconfirmed) and 26 NOV. ("Está previsto un debate a cuatro de la Academia (sin confirmar)", TV Academy hosting). 29-N result numbers honestly deferred to VOL.6. Exercises 83–100. |
| P7 | LENGUA · La lingua | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into Italian. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each exactly 2×, article + P7). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short Italian note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (Italian)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("SETTIMANALE SPAGNOLO", letter-spacing 6) and footer notes are in Italian. Style follows W47 es-it: bridge no prefix, "=" style.
- Terminology: escrutinio = lo scrutinio; jornada de reflexión = la giornata di riflessione; la urna = l'urna; la papeleta = la scheda; el debate = il dibattito; el escaño = il seggio; la mayoría = la maggioranza; el pacto = il patto / l'alleanza; el ticket = lo scontrino.
- E-section (P8 TRADUCE): keys 137/138 are the Italian sentences ("Domenica è il giorno del voto." / "Venerdì compriamo un libro.") — the translation targets, per the W45/W46 ES×EN ruling. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into Italian. No new letters invented; no email checked.

## 3. Build & gates (build 2, 2026-11-17 01:46–01:49 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 01:46:53 UTC at 872 MB available; rechecked 01:47:00 at 830 MB; run.py start 829 MB; **render.py start 482 MB — briefly below the 500 MB gate** (other lines' load dipped the host mid-render); render.py still completed rc=0 with no OOM and all gates green. Lock released 01:49 UTC (rm owner.txt, then rmdir). Build 1 (01:10–01:11 UTC): lock 932 MB, run.py start 809 MB, render.py start 790 MB.
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1962.39 (core 1933.39; banner rect bottom 2577.39 < footer rule 2596).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-it.pdf` 5,501,755 B, SHA-256 `678e23ff1e924c53f183441b1aee9fa49a263a901f37e414ee2af8fbbc7f975c`; web `La-Lucerna-VOL5-es-it-web.pdf` 731,341 B, SHA-256 `983fc89f08707f50c14ef59ce1917d34fe6a7c65dd92e05150e412c69d5c6cff` (render.py reported 45,576 text bytes); 8 pages; single file < 7 MB.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv; direct sha256 comparison).
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK (6 classes fired); **0 flags** on build 2 (build 1 had 3 — see §4).
- **print/web text layer:** `pdftotext -layout` byte-identical, 102,457 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 401 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours); masthead UnifrakturMaguntia 196; U+3000 separators 124; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 (each quote 1× in P7 with gloss + present in its article page; per-element text join method, same as de/fr).
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (Italian sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-it.text.md` 44,803 B, 1844 lines, header `# 2026-w48-es-it`, SHA-256 `039394b29eb866f61aed296c5f881abbe4d4bbadfed32049509bec45146c3169`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; 0 CJK chars; exercise numbers 1–150 all present.
- **Visual:** all 8 rendered pages inspected (cards/*.png, build 2): no overflow, overlap, truncation or tofu. P7 banner clear of footer (rect bottom 2577.39); P2 DECIR EL FUTURO last line in column 2 (x=538.5, y=1512.88); P4 "por primera vez / indefinido)." verified by SVG coordinates to be separate columns (x 572.5 vs 989.0), not an overlap — the D-section instruction wraps to 2 lines, which is fine.
- **Full self-read:** `.text.md` read end to end (1844 lines); explanation layer all Italian, no Chinese or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 → build 2 (P7 banner hits footer, 3 TEXTX flags):** build 1 P7 col3 ended 2020.39 (core 1933.39, +87 px); banner rect bottom 2635.39 > footer rule 2596, text line 2 at y=2615.39 vs footer text 2624. Root cause, measured: col-3 stack growth = LA PALABRA gloss 3 lines (core 2, +29 px) + CARTAS Italian editorial note 5 lines (core 3, +58 px); ERRORES identical to core. The wrap_audit LA PALABRA budget (max 3 lines) is too lax — 3 lines still pushes the banner onto the footer when the cartas note is also long. **New rule: LA PALABRA gloss max 2 lines and cartas note max 4 lines, unless the other is short enough that col3 extra ≤ +58 px total (banner bottom ≤ 2606.39, the fr-proven level). Check P7 col3 end in the run.py log after every build.** Fixes, explanation layer only, wrap-measured: LA PALABRA gloss (2 occurrences) → "escrutinio = scrutinio: il 29 alle 20:00 si aprono le urne e si contano le schede." (2 lines); cartas note → "Nota della redazione: nessuna lettera vera né miglior testo alla chiusura; pubblichiamo una lettera di esempio. La promessa passa al VOL.6." (4 lines; all 4 facts kept). Build 2 result: col3 1962.39, banner bottom 2577.39, occlusion 0 flags.
2. **Pre-render wrap/key fixes (applied 2026-11-16, wrap-measured):** P1 → "«Scrutinio»: contare le schede dopo le 20:00."; quote glosses #2/#3/#4/#5/#6 shortened to 1 line **with the " (Página N)" ref appended**; E3 → "Il voto per corrispondenza entro mercoledì 25. → ___"; H bridge → "Tema di scrittura; testo modello (99 parole)."; answer notes shortened (6× postal note → "Il voto per corrispondenza entro il 25"; Q4/Q43 note → "tempo"; Q46 note → "indirette."; Q91/Q133/Q136/Q139; Q150 note → "Vedi il testo modello nella sezione H (99 parole)"). After fixes: wrap_audit 0 violations; measure_keys 4 wrapped (Q32/Q40/Q56/Q90 remain 2 lines — absorbed by packing), no exhaustion, columns end [2567.5, 2564.9, 2567.5, 2381.8]. P2-flow check: box 1017, maxk 7, FITS (1-line margin).
3. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
4. **Keys 137/138:** Italian sentences by design (see §2); not a key mismatch.
5. **Build 1 numbers (superseded):** print 5,501,790 B, SHA-256 `b2875fab28b79a49d7927b04b092a180bc92fe10b9314e34a4eadfce006fd28e`; web 731,374 B, SHA-256 `db8b248163e3bf26f7771a540eb2f0c8bba94a5b73735a8e5fc45ced38fef557` (45,623 text bytes).

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found D-boxtitle (5) + D-invite (no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions.

- **D-boxtitle (5):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　IN CIFRE` → `…　In cifre` (ink_r 978.5 → 950.0, box right 961.0).
  - P1 `EN ESTA EDICIÓN　IL NUMERO` → `…　Il numero` (ink_r 1865.7 → 1828.0, box right 1862.0).
  - P2 `EL CALENDARIO　IL CALENDARIO` → `…　Calendario` (ink_r 984.4 → 909.1, box right 961.0).
  - P5 `EL PLAN DE LA SEMANA　IL PIANO` → `…　Piano` (ink_r 993.7 → 947.6).
  - P7 `ERRORES TÍPICOS　ERRORI TIPICI` → `…　Errori tipici` (ink_r 1888.7 → 1844.2, box right 1862.0).
- **D-invite:** P7 editorial note (`ldcn`, content7.py:101) appended ` Scriveteci!` (ko `편지를 보내 주세요!` / zh-tw `歡迎來信！` template). Disclosure otherwise unchanged. `ldcn` stays at 4 wrapped lines (measured before rendering), P7 col3 ends unchanged at 1962.39, banner/footer clear.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-it.pdf` 5,501,871 B, SHA-256 `ebb958a28c4a7000731fb48dc31c0db7f7772b1a809a141e6989be8606eb2808`; web `La-Lucerna-VOL5-es-it-web.pdf` 731,451 B, SHA-256 `421f787c49ebf547ac0dce3f426ac746243c1b808a7394b57115e6a80dd1d205`; text.md 44,809 B, SHA-256 `53cfa55aece4a543c82820477ff74ebcde88a81b4a7bb34f09f817c0607d9b76`. text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 6 edited strings.
- **Gates (self-run, 2026-11-17 ~09:26–09:30 UTC, lock held, avail 539–786 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (30 titles, 262 body lines); print/web `pdftotext -layout` byte-identical (102,466 B); P8 min font 10.12 pt (401 spans); 8 pages visually inspected (contact sheet + P1/P2/P5/P7 crops): titles inside panels, invite line clean, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/it-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-it.json, p8-compare-it.json, occlusion-it.json, freeze/it/ (cleaned after gates).
