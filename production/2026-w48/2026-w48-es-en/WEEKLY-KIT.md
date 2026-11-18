# WEEKLY-KIT — 2026-W48 es-en (Spanish target, English-speaking readers)

- **Edition:** `2026-w48-es-en` — Spanish weekly for English-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into English; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-en` difference map (250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-en was the read-only reference for the difference pattern.
- **Status:** COMPLETE — build 2, all hard gates green, full self-check zero issues (2026-11-16).

## 1. What this edition is

Eight pages, 150 exercises, A2 47 / B1 75 / B2 28; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.

| Page | Section | Content (Spanish body, frozen) |
|---|---|---|
| P1 | PORTADA | «¡España vota el domingo!» — 29-N general election Sunday 29 Nov, 9:00–20:00; 38.728.356 voters (35.958.711 in Spain, 2.769.645 abroad); 350 seats, absolute majority 176; campaign ends Fri 27 Nov 24:00; reflection day Sat 28; RTVE eight-spokesperson debate Mon 23 22:00; Atresmedia four-way debate proposed for Mon 23, PSOE unconfirmed; postal vote deadline Wed 25; Champions J5 Tue 24–Wed 25; Black Friday Fri 27; Advent starts Sun 29. Editorial ballot-box illustration (not a photo). Exercises 1–10. |
| P2 | VIDA · Life | «La semana, día a día: del lunes 23 al domingo 29» — week calendar, debates, postal vote, reflection day, Advent; date-saying box; exercises 11–28. |
| P3 | CULTURA · Culture | «Se enciende el Adviento: cuatro velas hacia la Navidad» — Advent wreath (three purple, one pink candle), first purple candle = hope, Gaudete Sun 13 Dec; Madrid Christmas lights Sat 21 Nov (Plaza de Cibeles) to 6 Jan; Christmas markets; tree usually 8 Dec. Kepler 1903 Advent calendar (PD). Exercises 29–46. |
| P4 | DEPORTE · Sport | «La Champions decide y la Liga no para» — Champions J5 (Real Madrid 12 pts / Barça 9 / Atlético 4 after J4; Viking 4); LaLiga J14 table Fri 27–Mon 30. Exercises 47–64. |
| P5 | JUVENTUD · Youth | «Black Friday con cabeza: comprar sin perder la cabeza» — Fri 27 Nov, Cyber Monday Mon 30; smart-shopping three questions; price traps; postal-vote deadline Wed 25 and vote Sun 29 reminder ("Primero votar; después, comprar"). Nuremberg Christmas market painting, Ritter 1930 (PD). Exercises 65–82. |
| P6 | A FONDO · In depth | «Leer el resultado: cómo se cuentan los votos» — polls close Sun 29 20:00, count (escrutinio) province by province by D'Hondt, 3% threshold, 350 seats / 176 absolute majority; night-of-29 result provisional, general count 4–7 Dec, new Cortes 23 Dec. Policy sentence: "En La Lucerna solo publicamos datos oficiales, con su fuente." Timeline 23 NOV. (four-way debate, Feijóo/Abascal/Colau confirmed, PSOE unconfirmed) and 26 NOV. ("Está previsto un debate a cuatro de la Academia (sin confirmar)", TV Academy hosting). 29-N result numbers honestly deferred to VOL.6. Exercises 83–100. |
| P7 | LENGUA · Language focus | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into English. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each exactly 2×, article + P7). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short English note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (English)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("SPANISH WEEKLY", letter-spacing 8) and footer notes are in English. Style follows W47 es-en: bridge "Note | … = … · …".
- Terminology: escrutinio = vote count; jornada de reflexión = reflection day; la urna = ballot box; la papeleta = ballot paper; el debate = debate; el escaño = seat; la mayoría = majority; el pacto = pact/alliance; el ticket = receipt.
- E-section (P8 TRADUCE): keys 137/138 are the English sentences ("Sunday is voting day." / "On Friday we buy a book.") — the translation targets, per the W45/W46 ES×EN ruling. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into English. No new letters invented; no email checked.

## 3. Build & gates (build 2, 2026-11-16 23:05–23:06 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 23:05:36 UTC at 912 MB available; rechecked 23:05:42 at 873 MB; no other render running. Lock released 23:06:50 UTC (rm owner.txt, then rmdir). Build 1 (22:24–22:28 UTC): lock 1132 MB, run.py start ~790 MB, render.py start ~881 MB.
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1962.39 (core 1933.39).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-en.pdf` 5,503,719 B, SHA-256 `132e57d8a79f9d3dca572b8d14c31f413b0e6d259838f6c7fde5d89fba1beb6b`; web `La-Lucerna-VOL5-es-en-web.pdf` 733,324 B, SHA-256 `1fc9d41b0d0e72d4a58595d54fea478c0ec2740818d412cce694a4799e854153` (render.py reported 45,329 text bytes); 8 pages; single file < 7 MB.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv, Pillow 13.0.0; direct sha256 comparison — the freeze tool's own 0/8 would be a redirect artefact, not used).
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK (6 classes fired); **0 flags** on build 2 (build 1 had 11 — see §4).
- **print/web text layer:** `pdftotext -layout` byte-identical, 105,963 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 407 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours; no gold/brick-red/near-black beyond the core palette); masthead UnifrakturMaguntia 196; U+3000 separators 118; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 (each exactly 2×).
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (English sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-en.text.md` 44,638 B, 1855 lines, header `# 2026-w48-es-en`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; 0 CJK chars; exercise numbers 1–150 all present.
- **Visual:** all 8 rendered pages inspected (cards/*.png): no overflow, overlap, truncation or tofu. P1 "Vote count" para 1 line; P7 quote glosses all 1 line, preview banner clear of footer; P8 swan image + caption clear of the RESPUESTAS header; P4 "por primera vez / indefinido)." verified by SVG coordinates to be separate columns (x 572.5 vs 989.0), not an overlap.
- **Full self-read:** `.text.md` + SVG text read end to end; explanation layer all English, no Chinese or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 → build 2 (occlusion, 11 flags → 0):** English strings wrap longer than the fixed Chinese budgets. 8 source edits, all pre-measured with `wrap()` before re-render; no frozen Spanish changed:
   - P1 para → "“Vote count”: counting ballots after polls close." (1 line).
   - P7 ERRORES note 4 → "After no creo que: subjunctive (sea)." (1 line; saved 26.5 px).
   - P7 LA PALABRA gloss → "escrutinio = vote count: after polls close at 20:00 on the 29th, ballot boxes are opened and votes counted." (3 lines; saved 29 px).
   - P7 quote glosses #2/#5/#6 shortened to 1 line each ("38.73 million voters are called to vote: 35.96 million in Spain, 2.77 million abroad." / "The Advent wreath: green branches, four candles — three purple, one pink." / "Champions League matchday 5: Tuesday 24 and Wednesday 25 November.").
   - P8 E3 body → "The postal vote must be sent by Wednesday 25. → ___" (1 line; "at the latest" dropped, still faithful to "hasta el miércoles 25").
   - P8 H bridge → "Writing task; model text (99 words) below." (1 line).
   - Build 2 result: P8-ex flow back to y=913.05 (core 913); P7 col3 1962.39; occlusion 0 flags.
2. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
3. **Keys 137/138:** English sentences by design (see §2); not a key mismatch.
4. **en tr-table bug (fixed during build):** key `"各省按 D\'Hondt 法分别分配席位"` had a stray backslash; the file has plain `D'Hondt`. Fixed directly in content56.py:212 → "Seats are allocated province by province, by the D'Hondt method".

## 5. Sources & images

- All facts, dates, scores and sources are core's (see `core-es/WEEKLY-KIT.md` §5): election calendar (La Moncloa guide; INE voter counts), debates (democrata.es / doblelectura.es / 20minutos / Infobae), D'Hondt allocation (LOREG), Champions J5 (Eurosport; J4 points Real Madrid 12 / Barça 9 / Atlético 4 / Viking 4), LaLiga J14 (LaLiga), Advent/Christmas (marypages.com et al.), Black Friday 27 Nov / Cyber Monday 30 Nov (calendar facts). No new sources introduced by the fan-out.
- Images (same files as core, unchanged pixels): P3 Richard Ernst Kepler «Im Lande des Christkinds» (1903 Advent calendar), PD; P5 Wilhelm Ritter Nuremberg Christmas market (1930), PD (author 1860–1948); P7 Book of Hours decorated initials (Use of Metz), PD (W47 reuse); P8 The Swan Pen, PD (W47 reuse); P1 ballot-box illustration drawn by the editorial program (not a photo, captioned as such). No unlicensed images.

## 6. Self-check record

- **Source audit (2026-11-16):** compiles OK; render.py names VOL5-es-en; svglib `_D5_READER = "latin"` (unchanged, per W47 es-en); frozen Spanish literals 765/765 verbatim; 0 Simplified-only chars; remaining CJK only 3 svglib.py comment lines (same as W47, not rendered text).
- **Build 2 full gate suite (2026-11-16 23:06–23:09 UTC):** run.py 0 warnings; freeze 8/8; p8 150/150 + CLEAN; occlusion 0; print/web byte-identical; P8 min font 10.12 pt; §1.1 measured; quotes 8/8; 150 keys 148/150 + 2 adjudicated; 8 pages visually inspected; full text self-read. **Zero issues.**
- **Files changed (this edition only):** content12.py, content7.py, content8.py (explanation layer + 8 occlusion fixes), content34.py, content56.py, bslib4.py, svglib.py (mapping), render.py (output names), ABSTRACT.txt, WEEKLY-KIT.md (this file), plus build outputs (svg/, cards/, PDFs, .text.md). Core-es untouched; W43/W45/W46/W47 untouched; no insert.py / lint --write / git actions; no Discord.
- **Scratch record:** `hidden_files/w48/scratch-fanout-es/` — es-en-run2.log, es-en-render2.log, freeze-en2.log, p8-en2.json, p8-compare-en2.json, occlusion-en2.json, STATUS.md.

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found 2 D-boxtitle + D-invite (no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions.

- **D-boxtitle (2):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　Numbers` → `…　Figures` (ink_r 971.5 → 952.2, box right 961.0).
  - P5 `EL PLAN DE LA SEMANA　The plan` → `…　Plan` (ink_r 981.7 → 933.8).
- **D-invite:** P7 editorial note (`ldcn`, content7.py:101) appended ` Write to us!` (ko `편지를 보내 주세요!` / zh-tw `歡迎來信！` template). Disclosure otherwise unchanged. Note wraps to one extra line; P7 col3 ends 1962.39 → 1991.39, banner/footer clear.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-en.pdf` 5,503,730 B, SHA-256 `3e3bb59aabf5f231e94b70cb58359bb976ae6cc3520ae457f764ce7fd80e2741`; web `La-Lucerna-VOL5-es-en-web.pdf` 733,344 B, SHA-256 `20ab92b7b76b957cd77abcfe315443db6a312bcb874352559a5cfc5122178598`; text.md 44,647 B, SHA-256 `b0558ab6fc39d7fdac30f5ba4cad08b7908a1276c9ba389bb55e6d58e7157cb9`. text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 3 edited strings.
- **Gates (self-run, 2026-11-17 ~08:41–08:50 UTC, lock held, avail ≥1327 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (30 titles, 258 body lines); print/web `pdftotext -layout` byte-identical (106,126 B); P8 min font 10.12 pt (407 spans); 8 pages visually inspected (contact sheet + P1/P5/P7 crops): titles inside panels, invite line clean, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/en-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-en.json, p8-compare-en.json, occlusion-en.json, freeze/en/.
