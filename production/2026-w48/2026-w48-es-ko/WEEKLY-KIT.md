# WEEKLY-KIT — 2026-W48 es-ko (Spanish target, Korean-speaking readers)

- **Edition:** `2026-w48-es-ko` — Spanish weekly for Korean-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into Korean; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-ko` difference map (~250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-ko was the read-only reference for the difference pattern.
- **Status:** COMPLETE — build 1, all hard gates green, full self-check zero issues (2026-11-17).

## 1. What this edition is

Eight pages, 150 exercises, A2 47 / B1 75 / B2 28; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.

| Page | Section | Content (Spanish body, frozen) |
|---|---|---|
| P1 | PORTADA | «¡España vota el domingo!» — 29-N general election Sunday 29 Nov, 9:00–20:00; 38.728.356 voters (35.958.711 in Spain, 2.769.645 abroad); 350 seats, absolute majority 176; campaign ends Fri 27 Nov 24:00; reflection day Sat 28; RTVE eight-spokesperson debate Mon 23 22:00; Atresmedia four-way debate proposed for Mon 23, PSOE unconfirmed; postal vote deadline Wed 25; Champions J5 Tue 24–Wed 25; Black Friday Fri 27; Advent starts Sun 29. Editorial ballot-box illustration (not a photo). Exercises 1–10. |
| P2 | VIDA · 생활 | «La semana, día a día: del lunes 23 al domingo 29» — week calendar, debates, postal vote, reflection day, Advent; date-saying box; exercises 11–28. |
| P3 | CULTURA · 문화 | «Se enciende el Adviento: cuatro velas hacia la Navidad» — Advent wreath (three purple, one pink candle), first purple candle = hope, Gaudete Sun 13 Dec; Madrid Christmas lights Sat 21 Nov (Plaza de Cibeles) to 6 Jan; Christmas markets; tree usually 8 Dec. Kepler 1903 Advent calendar (PD). Exercises 29–46. |
| P4 | DEPORTE · 스포츠 | «La Champions decide y la Liga no para» — Champions J5 (Real Madrid 12 pts / Barça 9 / Atlético 4 after J4; Viking 4); LaLiga J14 table Fri 27–Mon 30. Exercises 47–64. |
| P5 | JUVENTUD · 청년 | «Black Friday con cabeza: comprar sin perder la cabeza» — Fri 27 Nov, Cyber Monday Mon 30; smart-shopping three questions; price traps; postal-vote deadline Wed 25 and vote Sun 29 reminder ("Primero votar; después, comprar"). Nuremberg Christmas market painting, Ritter 1930 (PD). Exercises 65–82. |
| P6 | A FONDO · 심층 | «Leer el resultado: cómo se cuentan los votos» — polls close Sun 29 20:00, count (escrutinio) province by province by D'Hondt, 3% threshold, 350 seats / 176 absolute majority; night-of-29 result provisional, general count 4–7 Dec, new Cortes 23 Dec. Policy sentence: "En La Lucerna solo publicamos datos oficiales, con su fuente." Timeline 23 NOV. (four-way debate, Feijóo/Abascal/Colau confirmed, PSOE unconfirmed) and 26 NOV. ("Está previsto un debate a cuatro de la Academia (sin confirmar)", TV Academy hosting). 29-N result numbers honestly deferred to VOL.6. Exercises 83–100. |
| P7 | LENGUA · 언어 | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into Korean. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each exactly 2×, article + P7). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short Korean note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (Korean)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("스페인어 주간지", letter-spacing 8) and footer notes are in Korean. Style follows W47 es-ko: "은/는 …이에요/예요" explanatory style; svglib reader routing `_kr_index` + "KR" family + `"cjk"`.
- Terminology: escrutinio = 개표; jornada de reflexión = 투표 전 묵상의 날; la urna = 투표함; la papeleta = 투표용지; el debate = 토론; el escaño = 의석; la mayoría = 과반수; el pacto = 합의/동맹; el ticket = 영수증.
- E-section (P8 TRADUCE): keys 137/138 are the Korean sentences ("일요일은 투표일이에요." / "금요일에 우리는 책 한 권을 사요.") — the translation targets, per the W45/W46 ES×EN ruling. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into Korean. No new letters invented; no email checked.

## 3. Build & gates (build 1, 2026-11-17 06:49–06:51 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 06:49:03 UTC at 1144 MB available (poll try=22, loop proc_8463e2aae46f — third ko poll loop; loop 1 SIGTERM'd at try=6, loop 2 timed out after 30 tries with the lock held 29/30); rechecked 1057 MB; run.py start 985 MB; render.py start 907 MB; 0 other render processes running. Lock released 06:51 UTC (rm owner.txt, then rmdir).
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1962.39 (core 1933.39; banner rect bottom 2577.39 < footer rule 2596).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-ko.pdf` 6,876,156 B, SHA-256 `da6c75b80d37b411a6340eb9973f1df8a0ef00ed22bcaf86dbd67af2a74d9575`; web `La-Lucerna-VOL5-es-ko-web.pdf` 993,512 B, SHA-256 `4ed4164e1a5e4c2ed7ea2d9a9c9d35526d3776fc86a8603fb78a9b6f2d4c530d` (render.py reported 47,716 text bytes); 8 pages. Both PDFs under 7 MB.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv; direct sha256 comparison).
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK (6 classes fired); **0 flags**.
- **print/web text layer:** `pdftotext -layout` byte-identical, 106,363 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 829 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours); masthead UnifrakturMaguntia 196; U+3000 separators 120; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 — with a **space-stripped, CJK-run-aware comparison**: the per-element-join method used for the Latin editions fails CJK editions because digits/Hangul split into separate font runs. After stripping all whitespace from both sides, all 8 quotes + all 8 glosses match. (Same method as ja.)
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (Korean sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-ko.text.md` 46,956 B, 1818 lines, header `# 2026-w48-es-ko`, SHA-256 `e2beebd993fc979308c6285fc9658f7ed40ba62d894385f8bfc62e78517b0fca`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; exercise numbers 1–150 all present. 0 CJK ideographs, 0 Cyrillic, 0 kana — explanation layer all Korean (Hangul 3420 chars), no Chinese or other-native residue.
- **Visual:** all 8 rendered pages inspected (cards/*.png, build 1): no overflow, overlap, truncation or tofu. P1 insert line complete ("스페인어 텍스트　한국어 해설 — 한국어 독자를 위한 판", right end 1156.8); P2 DECIR EL FUTURO last line in column 2 (x=538.5, y=1455.76); P4 "por primera vez / 과거형(pretérito indefinido)" verified by SVG coordinates to be separate columns (option a x=572.5 y=1856 vs D bridge x=1045.6 y=1825.5), not an overlap; P7 banner clear of footer (rect bottom 2577.39); P8 header note clear of the 1-line swan caption (caption 411.9 px, 1 line; note left edge 1396.6), keys 137/138 in full Korean, 150 ✓ present, model text + swan photo fit.
- **Full self-read:** `.text.md` read end to end (1818 lines); explanation layer all Korean, no Chinese or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 passed all gates — no rebuild needed.** Pre-render fixes (applied 2026-11-16/17, wrap-measured): quote gloss #2 → "약 3,873만 명의 유권자가 투표에 불려요. 스페인 약 3,596만 명, 해외 약 277만 명이에요."; H bridge → "작문 문제예요. 모범 글(99단어)은 아래에 있어요."; no P7 col-3 fix needed (predicted col3 1962.39 — matched exactly on the build). After fixes: wrap_audit 0 violations; measure_keys fits (8 wrapped absorbed), columns end [2551.8, 2566.5, 2551.8, 2474.1]. P2-flow check: box 960, maxk 9, FITS. P8 caption pre-checked 2026-11-17: 411.9 px, 1 line, no wrap risk (ru was the only edition with a caption wrap).
2. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
3. **Keys 137/138:** Korean sentences by design (see §2); not a key mismatch.
4. **Lock contention:** ko needed three poll loops to acquire the render lock (06:05–06:49 UTC); all pre-render checks were already clean, so no work was lost — only the wait.

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found D-boxtitle (2) only (ko already had the invite sentence `편지를 보내 주세요!`; no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions.

- **D-boxtitle (2):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　이번 주 숫자` → `…　숫자` (ink_r 984.7 → 910.8, box right 961.0).
  - P5 `EL PLAN DE LA SEMANA　이번 주 계획` → `…　계획` (ink_r 998.9 → 925.0).
- **D-invite:** none — ko `ldcn` already ends `편지를 보내 주세요!` (template for the other 8 editions). Untouched.
- **Tool-count note:** `boxtitle_check` reports 42 titles here vs 46 in the proof run — a counting artifact, not lost content: the tool splits title elements at spaces, so dropping `이번 주 ` (2 space-separated words per title × 2 titles) removes 4 counted elements. Body lines identical (596), text.md diff is exactly the 2 edits, freeze 8/8.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-ko.pdf` 6,875,763 B, SHA-256 `cee676a69ea34d0a9a040d5523b3135e5143efac082c320770d7b257c1195c33`; web `La-Lucerna-VOL5-es-ko-web.pdf` 993,209 B, SHA-256 `6f083508e4eeeca09994a3697b02fbd14b50ebfd62b10ff8b62254e83817be6a`; text.md 46,934 B, SHA-256 `d550f4193188dc86bff2ff005f105244351668e5f6406af499311a1f62a88eb9`. text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 2 edited strings.
- **Gates (self-run, 2026-11-17 ~10:03–10:07 UTC, lock held, avail 1051–1055 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (42 titles, 596 body lines); print/web `pdftotext -layout` byte-identical (106,341 B); P8 min font 10.12 pt (829 spans); 8 pages visually inspected (contact sheet + P1/P5 crops): titles inside panels, Korean clean, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/ko-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-ko.json, p8-compare-ko.json, occlusion-ko.json, freeze/ko/ (cleaned after gates).
