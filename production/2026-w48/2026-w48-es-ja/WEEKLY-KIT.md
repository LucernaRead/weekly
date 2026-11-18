# WEEKLY-KIT — 2026-W48 es-ja (Spanish target, Japanese-speaking readers)

- **Edition:** `2026-w48-es-ja` — Spanish weekly for Japanese-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into Japanese; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-ja` difference map (~250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-ja was the read-only reference for the difference pattern.
- **Status:** COMPLETE — build 1, all hard gates green, full self-check zero issues (2026-11-17).

## 1. What this edition is

Eight pages, 150 exercises, A2 47 / B1 75 / B2 28; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.

| Page | Section | Content (Spanish body, frozen) |
|---|---|---|
| P1 | PORTADA | «¡España vota el domingo!» — 29-N general election Sunday 29 Nov, 9:00–20:00; 38.728.356 voters (35.958.711 in Spain, 2.769.645 abroad); 350 seats, absolute majority 176; campaign ends Fri 27 Nov 24:00; reflection day Sat 28; RTVE eight-spokesperson debate Mon 23 22:00; Atresmedia four-way debate proposed for Mon 23, PSOE unconfirmed; postal vote deadline Wed 25; Champions J5 Tue 24–Wed 25; Black Friday Fri 27; Advent starts Sun 29. Editorial ballot-box illustration (not a photo). Exercises 1–10. |
| P2 | VIDA · 生活 | «La semana, día a día: del lunes 23 al domingo 29» — week calendar, debates, postal vote, reflection day, Advent; date-saying box; exercises 11–28. |
| P3 | CULTURA · 文化 | «Se enciende el Adviento: cuatro velas hacia la Navidad» — Advent wreath (three purple, one pink candle), first purple candle = hope, Gaudete Sun 13 Dec; Madrid Christmas lights Sat 21 Nov (Plaza de Cibeles) to 6 Jan; Christmas markets; tree usually 8 Dec. Kepler 1903 Advent calendar (PD). Exercises 29–46. |
| P4 | DEPORTE · スポーツ | «La Champions decide y la Liga no para» — Champions J5 (Real Madrid 12 pts / Barça 9 / Atlético 4 after J4; Viking 4); LaLiga J14 table Fri 27–Mon 30. Exercises 47–64. |
| P5 | JUVENTUD · 若者 | «Black Friday con cabeza: comprar sin perder la cabeza» — Fri 27 Nov, Cyber Monday Mon 30; smart-shopping three questions; price traps; postal-vote deadline Wed 25 and vote Sun 29 reminder ("Primero votar; después, comprar"). Nuremberg Christmas market painting, Ritter 1930 (PD). Exercises 65–82. |
| P6 | A FONDO · 深掘り | «Leer el resultado: cómo se cuentan los votos» — polls close Sun 29 20:00, count (escrutinio) province by province by D'Hondt, 3% threshold, 350 seats / 176 absolute majority; night-of-29 result provisional, general count 4–7 Dec, new Cortes 23 Dec. Policy sentence: "En La Lucerna solo publicamos datos oficiales, con su fuente." Timeline 23 NOV. (four-way debate, Feijóo/Abascal/Colau confirmed, PSOE unconfirmed) and 26 NOV. ("Está previsto un debate a cuatro de la Academia (sin confirmar)", TV Academy hosting). 29-N result numbers honestly deferred to VOL.6. Exercises 83–100. |
| P7 | LENGUA · ことば | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into Japanese. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each exactly 2×, article + P7). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short Japanese note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (Japanese)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("スペイン語週刊", letter-spacing 11.5) and footer notes are in Japanese. Style follows W47 es-ja: "＝" full-width equals, sentences end "。"; svglib reader routing `_jp_index` + "JP" family + `"cjk"`.
- Terminology: escrutinio = 開票; jornada de reflexión = 投票前日（静粛日）; la urna = 投票箱; la papeleta = 投票用紙; el debate = 討論; el escaño = 議席; la mayoría = 過半数; el pacto = 合意／同盟; el ticket = レシート.
- E-section (P8 TRADUCE): keys 137/138 are the Japanese sentences ("日曜は投票日だ。" / "金曜に本を一冊買う。") — the translation targets, per the W45/W46 ES×EN ruling. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into Japanese. No new letters invented; no email checked.

## 3. Build & gates (build 1, 2026-11-17 04:45–04:46 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 04:45:26 UTC at 803 MB available (poll try=5, loop proc_48d1aee9bb6b); rechecked 697 MB; run.py start 730 MB; render.py start 706 MB; 0 other render processes running. Lock released 04:46 UTC (rm owner.txt, then rmdir).
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1962.39 (core 1933.39; banner rect bottom 2577.39 < footer rule 2596).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-ja.pdf` 11,957,545 B, SHA-256 `15e65fe79c48147d10c58edd6acc5a44dd63056a4a5874e9abb2c2cca36568d7`; web `La-Lucerna-VOL5-es-ja-web.pdf` 1,214,967 B, SHA-256 `d69fb5b082a0bf48193e65b8aa14f2e95dd0379a3f3679bd90ac5a7792b66477` (render.py reported 47,486 text bytes); 8 pages.
- **Print PDF size (11.96 MB) — adjudicated, not a build defect:** the brief's nominal "< 7 MB" is tied by SOP §241 to **web PDFs** ("单文件目标 < 7MB" in the webpdf.py context); the ja web PDF is 1,214,967 B — well under. W47 es-ja print shipped at 8,530,586 B, so ja print PDFs exceed 7 MB by precedent. The size is content-driven and outside the builder's control: embedded images total 5,124 KB (vs W47 ja 2,591 KB — P3 Advent calendar 2,979 KB vs 1,312 KB, P5 Nuremberg market 1,446 KB vs 580 KB; P7/P8 images identical) plus JP CJK font subsets (43 embedded font objects, all subsetted). No source change can shrink it without altering frozen images or the reader-language fonts.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv; direct sha256 comparison).
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK (6 classes fired); **0 flags**.
- **print/web text layer:** `pdftotext -layout` byte-identical, 105,437 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 773 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours); masthead UnifrakturMaguntia 196; U+3000 separators 120; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 — with a **space-stripped, CJK-run-aware comparison**: the per-element-join method used for the Latin editions fails ja because digits/kanji split into separate font runs ("約3873万..." renders as separate runs, so a space-joined census misses 7 of 8 glosses). After stripping all whitespace from both sides, all 8 quotes + all 8 glosses match. (Same method will be needed for ko/zh-tw.)
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (Japanese sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-ja.text.md` 46,569 B, 1788 lines, header `# 2026-w48-es-ja`, SHA-256 `75c8625a6f4849d65438357ad6a50a687ce69ef990c1550b417b15c45af0c57d`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; exercise numbers 1–150 all present. No Chinese source keys remain — 国/会 are valid Japanese kanji in Japanese words ("あなたの国では12月に光のお祭りがある", "新しい議会は12月23日に発足する"), not residue (false positives in the simplified-char scan, as established 2026-11-16).
- **Visual:** all 8 rendered pages inspected (cards/*.png, build 1): no overflow, overlap, truncation or tofu. P1 insert line complete ("スペイン語テキスト　日本語の解説 — 日本語読者のための版", right end 1191.7); P2 DECIR EL FUTURO last line in column 2 (x=538.5, y=1455.76); P4 "por primera vez / 過去形（pretérito indefinido）" verified by SVG coordinates to be separate columns (option a x=572.5 y=1856 vs D bridge x=1071.0 y=1825.5), not an overlap; P7 banner clear of footer (rect bottom 2577.39), ERRORES TÍPICOS title fits inside its box (ends ~1870.5 < box edge 1873.5); P8 header note clear of the 1-line swan caption, keys 137/138 in full Japanese, 150 ✓ present, model text + swan photo fit.
- **Full self-read:** `.text.md` read end to end (1788 lines); explanation layer all Japanese, no Chinese or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 passed all gates — no rebuild needed.** Pre-render fixes (applied 2026-11-16/17, wrap-measured): P1 → "「開票」：投票が終わった後で票を数えること。"; quote gloss #2 → "約3873万人の有権者が投票に呼ばれる。スペイン在住約3596万人、海外約277万人だ。"; H bridge → "作文問題。モデル文（99語）は下にある。"; LA PALABRA gloss (2 occurrences) → "escrutinio＝開票：29日20時に投票所が閉まり、投票箱を開けて票を数える。" (2 lines, pre-emptive col-3 fix after the it build-1 lesson). After fixes: wrap_audit 0 violations; measure_keys fits (7 wrapped absorbed), columns end [2567.5, 2566.5, 2551.8, 2442.7]. P2-flow check: box 960, maxk 9, FITS. Predicted col3 1962.39, banner 2577.39 — matched exactly on the build.
2. **tr-ja.json: 3 garbled entries fixed 2026-11-16** ("votarの未来形一人称は votaré", "votarの条件法一人称は votaría", "未来：voy a votar（予定）、votar é（未来形）。月は小文字で書く。") — applied, 0 leftover Chinese source literals. The fixed strings read correctly in the final text (e.g. "未来：voy a votar（予定）、votaré（未来形）。月は小文字で書く。" and "votarの未来形一人称は votaré").
3. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
4. **Keys 137/138:** Japanese sentences by design (see §2); not a key mismatch.
5. **Print PDF 11.96 MB:** adjudicated in §3 — web PDF (the < 7 MB target per SOP §241) is 1.21 MB; W47 es-ja print shipped at 8.53 MB; size is frozen-image + JP-font-subset driven.

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found D-boxtitle (3) + D-invite (no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions.

- **D-boxtitle (3):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　今週の数字` → `…　数字` (ink_r 983.5 → 914.5, box right 961.0).
  - P5 `EL PLAN DE LA SEMANA　今週の計画` → `…　計画` (ink_r 997.7 → 928.7).
  - P7 `ERRORES TÍPICOS　よくある間違い` → `…　間違い` (ink_r 1870.7 → 1778.7, box right 1862.0).
- **D-invite:** P7 editorial note (`ldcn`, content7.py:101) appended ` お便りをお待ちしています！` (ko `편지를 보내 주세요!` / zh-tw `歡迎來信！` template). Disclosure otherwise unchanged. `ldcn` 4 → 5 wrapped lines (measured before rendering), P7 col3 ends 1962.39 → 1991.39 (fr build-2 safe level), banner/footer clear.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-ja.pdf` 11,956,350 B, SHA-256 `9f29c9233fb4dbc531cc3a216e1debc16196186bdafefe226dd03ae35780b592`; web `La-Lucerna-VOL5-es-ja-web.pdf` 1,214,159 B, SHA-256 `898cb3d913aceb4e091231fff1dba253505e210117eef2c8f078fcbe217547b0`; text.md 46,579 B, SHA-256 `515593fc205d5b00cc9dd87124bef6f882ddb8e3d001746eb911bb06ee0eac1f`. Print PDF 11.96 MB is compliant (proof: SOP <7 MB target applies to the web PDF only; web PDF 1.21 MB ✓; W47 es-ja print was 8.53 MB). text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 4 edited strings.
- **Gates (self-run, 2026-11-17 ~09:58–10:02 UTC, lock held, avail 1149–1383 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (30 titles, 350 body lines); print/web `pdftotext -layout` byte-identical (105,593 B); P8 min font 10.12 pt (773 spans); 8 pages visually inspected (contact sheet + P1/P5/P7 crops): titles inside panels, invite line clean, CJK clean, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/ja-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-ja.json, p8-compare-ja.json, occlusion-ja.json, freeze/ja/ (cleaned after gates).
