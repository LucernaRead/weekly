# WEEKLY-KIT — 2026-W48 es-nl (Spanish target, Dutch-speaking readers)

- **Edition:** `2026-w48-es-nl` — Spanish weekly for Dutch-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into Dutch; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-nl` difference map (~250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-nl was the read-only reference for the difference pattern.
- **Status:** COMPLETE — build 1, all hard gates green, full self-check zero issues (2026-11-17).

## 1. What this edition is

Eight pages, 150 exercises, A2 47 / B1 75 / B2 28; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.

| Page | Section | Content (Spanish body, frozen) |
|---|---|---|
| P1 | PORTADA | «¡España vota el domingo!» — 29-N general election Sunday 29 Nov, 9:00–20:00; 38.728.356 voters (35.958.711 in Spain, 2.769.645 abroad); 350 seats, absolute majority 176; campaign ends Fri 27 Nov 24:00; reflection day Sat 28; RTVE eight-spokesperson debate Mon 23 22:00; Atresmedia four-way debate proposed for Mon 23, PSOE unconfirmed; postal vote deadline Wed 25; Champions J5 Tue 24–Wed 25; Black Friday Fri 27; Advent starts Sun 29. Editorial ballot-box illustration (not a photo). Exercises 1–10. |
| P2 | VIDA · Leven | «La semana, día a día: del lunes 23 al domingo 29» — week calendar, debates, postal vote, reflection day, Advent; date-saying box; exercises 11–28. |
| P3 | CULTURA · Cultuur | «Se enciende el Adviento: cuatro velas hacia la Navidad» — Advent wreath (three purple, one pink candle), first purple candle = hope, Gaudete Sun 13 Dec; Madrid Christmas lights Sat 21 Nov (Plaza de Cibeles) to 6 Jan; Christmas markets; tree usually 8 Dec. Kepler 1903 Advent calendar (PD). Exercises 29–46. |
| P4 | DEPORTE · Sport | «La Champions decide y la Liga no para» — Champions J5 (Real Madrid 12 pts / Barça 9 / Atlético 4 after J4; Viking 4); LaLiga J14 table Fri 27–Mon 30. Exercises 47–64. |
| P5 | JUVENTUD · Jongeren | «Black Friday con cabeza: comprar sin perder la cabeza» — Fri 27 Nov, Cyber Monday Mon 30; smart-shopping three questions; price traps; postal-vote deadline Wed 25 and vote Sun 29 reminder ("Primero votar; después, comprar"). Nuremberg Christmas market painting, Ritter 1930 (PD). Exercises 65–82. |
| P6 | A FONDO · Achtergrond | «Leer el resultado: cómo se cuentan los votos» — polls close Sun 29 20:00, count (escrutinio) province by province by D'Hondt, 3% threshold, 350 seats / 176 absolute majority; night-of-29 result provisional, general count 4–7 Dec, new Cortes 23 Dec. Policy sentence: "En La Lucerna solo publicamos datos oficiales, con su fuente." Timeline 23 NOV. (four-way debate, Feijóo/Abascal/Colau confirmed, PSOE unconfirmed) and 26 NOV. ("Está previsto un debate a cuatro de la Academia (sin confirmar)", TV Academy hosting). 29-N result numbers honestly deferred to VOL.6. Exercises 83–100. |
| P7 | LENGUA · Taal | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into Dutch. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each exactly 2×, article + P7). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short Dutch note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (Dutch)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("SPAANS WEEKBLAD", letter-spacing 8) and footer notes are in Dutch. Style follows W47 es-nl: bridge no prefix, "=" style.
- Terminology: escrutinio = de stemmentelling; jornada de reflexión = de dag van bezinning; la urna = de stembus; la papeleta = het stembiljet; el debate = het debat; el escaño = de zetel; la mayoría = de (absolute) meerderheid; el pacto = het pact / de alliantie; el ticket = de kassabon.
- E-section (P8 TRADUCE): keys 137/138 are the Dutch sentences ("Zondag is stemdag." / "Op vrijdag kopen we een boek.") — the translation targets, per the W45/W46 ES×EN ruling. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into Dutch. No new letters invented; no email checked.

## 3. Build & gates (build 1, 2026-11-17 02:46–02:47 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 02:46:03 UTC at 1037 MB available (poll try=6); rechecked 1039 MB; run.py start 1075 MB; render.py start 938 MB. Lock released 02:47 UTC (rm owner.txt, then rmdir).
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1962.39 (core 1933.39; banner rect bottom 2577.39 < footer rule 2596).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-nl.pdf` 5,503,914 B, SHA-256 `db9471685f77ebca05bbb6e9c823583a1c0c02650de45a4519cc5cce34495b55`; web `La-Lucerna-VOL5-es-nl-web.pdf` 733,504 B, SHA-256 `2c46525b1d96d4590ce376d72b5a4edd543496f69b3e2529432542586817e382` (render.py reported 45,541 text bytes); 8 pages; single file < 7 MB.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv; direct sha256 comparison).
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK (6 classes fired); **0 flags**.
- **print/web text layer:** `pdftotext -layout` byte-identical, 98,856 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 397 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours); masthead UnifrakturMaguntia 196; U+3000 separators 119; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 (each quote 1× in P7 with gloss + present in its article page; per-element text join method, same as de/fr/it/pt).
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (Dutch sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-nl.text.md` 44,773 B, 1855 lines, header `# 2026-w48-es-nl`, SHA-256 `695b314600b24884076f70ae12ef41f681b02585e11505e316c62f135dc26905`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; 0 CJK chars; exercise numbers 1–150 all present.
- **Visual:** all 8 rendered pages inspected (cards/*.png, build 1): no overflow, overlap, truncation or tofu. P1 insert line complete — "TEKSTEN IN HET SPAANS　UITLEG IN HET NEDERLANDS — DE EDITIE VOOR NEDERLANDSTALIGE LEZERS" ends at 1413.0, 26.5 px clear of the CINCO CLAVES box (the tightest of all 10 languages, still fits); P2 DECIR EL FUTURO last line in column 2 (x=538.5, y=1512.88); P4 "por primera vez / indefinido)." verified by SVG coordinates to be separate columns (x 572.5 vs 989.0), not an overlap; P7 banner clear of footer (rect bottom 2577.39); P8 all 150 keys + model text + swan photo fit.
- **Full self-read:** `.text.md` read end to end (1855 lines); explanation layer all Dutch, no Chinese or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 passed all gates — no rebuild needed.** Pre-render fixes (applied 2026-11-16/17, wrap-measured): P1 → "«Stemmentelling»: tellen na 20.00 uur."; errores #2 → "Na si: tegenwoordige tijd."; errores #4 → "Na no creo que: aanvoegende wijs (sea)."; quote glosses #2/#3/#6/#7 shortened to 1 line **with the " (Página N)" ref appended**; LA PALABRA gloss (2 occurrences) → "escrutinio = stemmentelling: 29e, 20.00 uur: stembussen open, stemmen tellen." (2 lines, pre-emptive col-3 fix after the it build-1 lesson); E3 → "Stemmen per post vóór woensdag de 25e versturen. → ___"; H bridge → "Schrijfopdracht; modeltekst (99 woorden)."; answer notes shortened (6× postal note → "Stemmen per post uiterlijk op de 25e versturen"; Q2/Q4/Q32/Q40/Q43 note → "tijd"; Q45 note → "voorwerp"; Q46 note → "indirect."; Q56/Q85/Q88/Q89/Q90/Q91/Q96/Q104/Q108/Q119 note → "Advent = wachten"; Q133/Q135/Q139). The Q2-note replacement also shortened content7.py gloss #1 (same string, 2× total) — both shortened consistently, audit still clean. After fixes: wrap_audit 0 violations; measure_keys 0 wrapped, columns end [2551.8, 2549.2, 2551.8, 2366.1]. P2-flow check: box 1017, maxk 7, FITS (1-line margin). Predicted col3 1962.39, banner 2577.39 — matched exactly on the build.
2. **W47 nl content7.py D6 banner tweak NOT applied** (`py = fy + 66 + 3*128 + 105 + 30` → `+ 1` in W47 es-nl): the W48 col-3 stack already ends at the en-proven level (1962.39) and the banner clears the footer by 18.6 px, so the tweak is unnecessary here; no change made.
3. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
4. **Keys 137/138:** Dutch sentences by design (see §2); not a key mismatch.

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found D-boxtitle (3) + D-invite (no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions.

- **D-boxtitle (3):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　De cijfers` → `…　Cijfers` (ink_r 974.5 → 943.5, box right 961.0).
  - P1 `EN ESTA EDICIÓN　In dit nummer` → `…　Inhoud` (ink_r 1883.7 → 1798.9, box right 1862.0).
  - P5 `EL PLAN DE LA SEMANA　Weekplan` → `…　Plan` (ink_r 995.7 → 933.8).
- **D-invite:** P7 editorial note (`ldcn`, content7.py:101) appended ` Schrijf ons!` (ko `편지를 보내 주세요!` / zh-tw `歡迎來信！` template). Disclosure otherwise unchanged. `ldcn` 4 → 5 wrapped lines (measured before rendering), P7 col3 ends 1962.39 → 1991.39 (fr build-2 safe level), banner/footer clear.
- **Observation (not a D, not fixed):** P7 si note drops the "don't use the future" contrast (core: si clause takes present, not future) — recorded only, per proof.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-nl.pdf` 5,503,824 B, SHA-256 `0881b62fa4247e668c9b0e427a337e4915efcbdf9e06022fab51eade9ba2a6db`; web `La-Lucerna-VOL5-es-nl-web.pdf` 733,425 B, SHA-256 `b4d641baae72cdcfc2c091d88109cb50e6b8b2ba77a722d1a7d36c20e824727e`; text.md 44,772 B, SHA-256 `1607eced7a3fe62fecda64e7cc0934bff3e45bff678a33e5da0cb119e545b2b3`. text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 4 edited strings.
- **Gates (self-run, 2026-11-17 ~09:44–09:48 UTC, lock held, avail 580–618 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (30 titles, 263 body lines); print/web `pdftotext -layout` byte-identical (99,143 B); P8 min font 10.12 pt (397 spans); 8 pages visually inspected (contact sheet + P1/P5/P7 crops): titles inside panels, invite line clean, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/nl-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-nl.json, p8-compare-nl.json, occlusion-nl.json, freeze/nl/ (cleaned after gates).
