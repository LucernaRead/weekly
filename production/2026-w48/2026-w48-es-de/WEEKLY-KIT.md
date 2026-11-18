# WEEKLY-KIT — 2026-W48 es-de (Spanish target, German-speaking readers)

- **Edition:** `2026-w48-es-de` — Spanish weekly for German-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into German; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-de` difference map (~250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-de was the read-only reference for the difference pattern.
- **Status:** COMPLETE — build 2, all hard gates green, full self-check zero issues (2026-11-17).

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
| P7 | LENGUA · Language focus | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into German. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each 1× in P7 with its German gloss, plus present in its article page). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short German note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (German)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("SPANISCHE WOCHENZEITUNG", letter-spacing 4) and footer notes are in German. Style follows W47 es-de: bridge "Hinweis · … <space, no => …" and glosses space-separated ("el debate Debatte · …").
- Terminology: escrutinio = die Stimmenauszählung; jornada de reflexión = der Tag der Besinnung; la urna = die Wahlurne; la papeleta = der Stimmzettel; el debate = die Debatte; el escaño = der Sitz; la mayoría = die Mehrheit; el pacto = der Pakt / das Bündnis; el ticket = der Kassenbon.
- E-section (P8 TRADUCE): keys 137/138 are the German sentences ("Sonntag ist Wahltag." / "Am Freitag kaufen wir ein Buch.") — the translation targets, per the W45/W46 ES×EN ruling applied to German. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into German. No new letters invented; no email checked.

## 3. Build & gates (build 2, 2026-11-17 00:17–00:18 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 00:17:20 UTC at 1524 MB available (poll-lock.sh try=19); rechecked 1372 MB; run.py start 1129 MB; render.py start 1098 MB; no other render running. Lock released 00:18 UTC (rm owner.txt, then rmdir). Build 1 (2026-11-16 23:27–23:28 UTC): lock 1066 MB, run.py start ~1000 MB, render.py start ~947 MB.
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1962.39 (core 1933.39).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-de.pdf` 5,504,267 B, SHA-256 `f9509e8c5a6b37fb2f06ad6acfb987a33a287e7a7221fe588e1ad5c6aeed7b32`; web `La-Lucerna-VOL5-es-de-web.pdf` 733,908 B, SHA-256 `0abe448d275550b06a64cc9499004ef251c3a5c8f36259ce5679cd80997df0a9` (render.py reported 45,720 text bytes); 8 pages; single file < 7 MB.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv, Pillow 13.x; direct sha256 comparison — the freeze tool's own 0/8 would be a redirect artefact, not used). — CORRECTED 2026-11-17 (see §7): round-1 proof re-ran freeze against the shipped SVGs and got 7/8 — `svg/p7-lengua.svg` was stale (rewritten by a standalone `content7.py` run at 00:20, after the 00:18 render; it printed exercises 1.–12. instead of 101.–112.). The delivered PDF was correct. Fixed by a full `run.py` rerun (build 3); freeze now 8/8.
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK; **0 flags** on build 2 (build 1 had 14 — see §4).
- **print/web text layer:** `pdftotext -layout` byte-identical, 99,150 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 396 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours); masthead UnifrakturMaguntia 196; U+3000 separators 120; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 (each quote 1× in P7 with gloss; each also present in its article page: quote 1 on P1+P2, 2 on P1, 3 on P2, 4–5 on P3, 6 on P4, 7 on P5, 8 on P6). Note: raw substring counts fail because P7 quotes are split across <text> elements in extraction order — census used per-element text joins.
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (German sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-de.text.md` 44,906 B, 1851 lines, header `# 2026-w48-es-de`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; 0 CJK chars; exercise numbers 1–150 all present.
- **Visual:** all 8 rendered pages inspected (cards/*.png): no overflow, overlap, truncation or tofu. P1 "Stimmenauszählung" para 1 line; P7 quote glosses all 1 line with refs, preview banner clear of footer; P8 swan image + caption clear of the RESPUESTAS header; P4 "por primera vez(Vergangenheit)" scare resolved by SVG coordinates — option a at x=572.5, D-section bridge "(Vergangenheit)." at x=989.0, separate columns, not an overlap (same class of low-res misread as en's "votar é").
- **Full self-read:** `.text.md` read end to end (1851 lines); explanation layer all German, no Chinese or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 → build 2 (occlusion 14 flags → 0; answers-flow overflow):** German strings wrap longer than the fixed Chinese budgets. Two defect classes, both fixed at the source with `wrap()`-measured shortenings; no frozen Spanish changed:
   - P7 quote gloss + ref wraps: the rendered line is gloss + " (Página N)"; gloss alone 1 line but +ref = 2 lines. de #5/#6 (+ref) collided with the banner / next quote row. The audit now measures gloss+ref.
   - P8 answers-flow overflow: de keys flow ended y=2605 (bottom 2560), 4× "!! FLOW OVERFLOW", p8 extract PARSE_FAIL (lines-split-fail) as a consequence, occlusion 14 flags (P7 COVER 1 + TEXTX 1, P8 TEXTX 12 — all downstream of the overflow clamp piling items 147–150 at the bottom). Root cause: 24 answer notes wrapped to 2 lines at 13.5 pt SERIF (flow needed ~155 px more than 4 columns hold). Fix = shorten notes so each "N. KEY — note" fits 1 line; notes render ONLY in the answers.
   - Fixes applied: P1 para → "„Stimmenauszählung“: Auszählung ab 20 Uhr."; errores#4 → "Nach no creo que: Konjunktiv (sea)."; glosses #2–#6 shortened to 1 line each with ref; LA PALABRA gloss → "escrutinio = Stimmenauszählung: Am 29. um 20:00 Uhr werden die Urnen geöffnet und die Stimmen gezählt." (3 lines); E3 → "Die Briefwahl bis Mittwoch, 25., abschicken. → ___"; H bridge → "Schreibaufgabe; Mustertext (99 Wörter)."; 24 answer notes (incl. 6× repeated postal note → "Briefwahl bis zum 25. abschicken"; Q150 note → "Siehe den Mustertext in Abschnitt H (99 Wörter)"). After fixes: wrap_audit 0 violations; measure_keys 0 wrapped, columns end [2551.8, 2549.2, 2551.8, 2366.1].
   - Build 1 numbers (superseded): print 5,504,655 B SHA `4a3faa20fa0470c4bd023a8de488d7d95ecae7d403dd21ef241127134103efea`; web 734,294 B SHA `5d7204f4c924944291a757dda6991ef680e769f7340ff2614d1fdb121d38f095`; freeze 8/8; print/web byte-identical 111,779 B; run.py rc=0 BUT 4× FLOW OVERFLOW warnings (gate FAIL).
   - Build 2 result: P8-ex flow back to y=913.05 (core 913); P7 col3 1962.39; occlusion 0 flags.
2. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
3. **Keys 137/138:** German sentences by design (see §2); not a key mismatch.

## 5. Sources & images

- All facts, dates, scores and sources are core's (see `core-es/WEEKLY-KIT.md` §5): election calendar (La Moncloa guide; INE voter counts), debates (democrata.es / doblelectura.es / 20minutos / Infobae), D'Hondt allocation (LOREG), Champions J5 (Eurosport; J4 points Real Madrid 12 / Barça 9 / Atlético 4 / Viking 4), LaLiga J14 (LaLiga), Advent/Christmas (marypages.com et al.), Black Friday 27 Nov / Cyber Monday 30 Nov (calendar facts). No new sources introduced by the fan-out.
- Images (same files as core, unchanged pixels): P3 Richard Ernst Kepler «Im Lande des Christkinds» (1903 Advent calendar), PD; P5 Wilhelm Ritter Nuremberg Christmas market (1930), PD (author 1860–1948); P7 Book of Hours decorated initials (Use of Metz), PD (W47 reuse); P8 The Swan Pen, PD (W47 reuse); P1 ballot-box illustration drawn by the editorial program (not a photo, captioned as such). No unlicensed images.

## 6. Self-check record

- **Source audit (2026-11-16):** compiles OK; render.py names VOL5-es-de; svglib `_D5_READER = "latin"` (unchanged, per W47 es-de); frozen Spanish literals 765/765 verbatim; 0 Simplified-only chars; remaining CJK only 3 svglib.py comment lines (same as W47, not rendered text). de keeps "Página N" refs (unlike nl/ru which translate them per W47).
- **Build 2 full gate suite (2026-11-17 00:17–00:19 UTC):** run.py 0 warnings; freeze 8/8; p8 150/150 + CLEAN; occlusion 0; print/web byte-identical; P8 min font 10.12 pt; §1.1 measured; quotes 8/8; 150 keys 148/150 + 2 adjudicated; 8 pages visually inspected; full text self-read. **Zero issues.**
- **Files changed (this edition only):** content12.py, content34.py, content56.py, content7.py, content8.py (explanation layer + build-2 fixes), bslib4.py, svglib.py (mapping), render.py (output names), ABSTRACT.txt (509 B), WEEKLY-KIT.md (this file), plus build outputs (svg/, cards/, PDFs, .text.md). Core-es untouched; W43/W45/W46/W47 untouched; no insert.py / lint --write / git actions; no Discord.
- **Scratch record:** `hidden_files/w48/scratch-fanout-es/` — de-run2.log, de-render2.log, freeze-de2.log, p8-de2.json, p8-compare-de2.json, occlusion-de2.json, de-print2.txt, de-web2.txt, STATUS.md.

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found D-boxtitle (3) + D-de-freeze + D-invite (no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions. Never run `content7.py` standalone again — it rewrites `svg/p7-lengua.svg` with a local 1.–12. registry (see below).

- **D-boxtitle (3):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　ZAHLEN` → `…　Zahlen` (ink_r 974.5 → 946.3, box right 961.0).
  - P5 `EL PLAN DE LA SEMANA　Der Plan` → `…　Plan` (ink_r 980.7 → 933.8).
  - P7 `LA PALABRA　WORT DER WOCHE` → `…　Wort der Woche` (ink_r 1881.5 → 1825.3, box right 1862.0).
  - P1 `KURZNACHRICHTEN` +0.7 is MARGINAL (within 1.0 px tolerance), not a defect — untouched.
- **D-de-freeze:** shipped `svg/p7-lengua.svg` (mtime 00:20:04) was stale: a standalone `content7.py` run after the 00:18 render rewrote it with an empty registry, printing P7 exercises 1.–12.; the delivered PDF was correct (101.–112.). Fixed by a full `run.py` rerun in the fixed order content12→34→56→7→8 (never `content7.py` alone). Fresh SVG verified to carry 101.–112. (grep + P7 crop); freeze re-run 8/8.
- **D-invite:** P7 editorial note (`ldcn`, content7.py:101) appended ` Schreiben Sie uns!` (ko `편지를 보내 주세요!` / zh-tw `歡迎來信！` template). Disclosure otherwise unchanged. Note wraps to one extra line; P7 col3 ends 1962.39 → 1991.39, banner/footer clear.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-de.pdf` 5,504,273 B, SHA-256 `f7a7951e87840d7cc475656b7ed0525172f8aafab8bd7d2e9006e72f70f7a90b`; web `La-Lucerna-VOL5-es-de-web.pdf` 733,916 B, SHA-256 `1665811cacc6a2eb1b0e6d94e11260c71b9a514d71b48814b1bb500567cc5ebc`; text.md 44,921 B, SHA-256 `3d33f7b4736a0e74d9bcb7f36e07097be102de309e9ec72cd31570c9f2aa62b2`. text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 4 edited strings.
- **Gates (self-run, 2026-11-17 ~08:43–08:55 UTC, lock held, avail ≥1251 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (30 titles, 264 body lines, 1 marginal); print/web `pdftotext -layout` byte-identical (99,314 B); P8 min font 10.12 pt (396 spans); 8 pages visually inspected (contact sheet + P1/P5/P7 crops + P7 exercises crop): titles inside panels, invite line clean, P7 101.–112. correct, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/de-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-de.json, p8-compare-de.json, occlusion-de.json, freeze/de/.
