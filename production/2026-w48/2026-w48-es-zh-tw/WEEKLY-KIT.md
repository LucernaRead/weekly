# WEEKLY-KIT — 2026-W48 es-zh-tw (Spanish target, Traditional-Chinese-speaking readers)

- **Edition:** `2026-w48-es-zh-tw` — Spanish weekly for Traditional-Chinese-speaking readers
- **Issue dates:** 2026-11-23 (Mon) – 2026-11-29 (Sun), **VOL.5**
- **Built from:** `production/2026-w48/core-es/` (frozen; finalised 2026-11-16, 4th independent proofread, zero issues). Only the explanation layer was rewritten into Traditional Chinese; all Spanish body text, headlines, exercises, numbers, facts, dates and answer keys are verbatim from core.
- **Fan-out method:** W47 `2026-w47-es-zh-tw` difference map (~250 mappings) + fresh translation table for the 149 W48-new Chinese strings (167 occurrences), applied by `hidden_files/w48/scratch-fanout-es/apply_map.py` + `apply_tr.py`. W47 es-zh-tw was the read-only reference for the difference pattern. Simplified and Traditional Chinese are independent editions, never converted from each other — the zh-tw explanation layer was written natively in Traditional.
- **Status:** COMPLETE — build 1, all hard gates green, full self-check zero issues (2026-11-17).

## 1. What this edition is

Eight pages, 150 exercises, A2 47 / B1 75 / B2 28; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38.

| Page | Section | Content (Spanish body, frozen) |
|---|---|---|
| P1 | PORTADA | «¡España vota el domingo!» — 29-N general election Sunday 29 Nov, 9:00–20:00; 38.728.356 voters (35.958.711 in Spain, 2.769.645 abroad); 350 seats, absolute majority 176; campaign ends Fri 27 Nov 24:00; reflection day Sat 28; RTVE eight-spokesperson debate Mon 23 22:00; Atresmedia four-way debate proposed for Mon 23, PSOE unconfirmed; postal vote deadline Wed 25; Champions J5 Tue 24–Wed 25; Black Friday Fri 27; Advent starts Sun 29. Editorial ballot-box illustration (not a photo). Exercises 1–10. |
| P2 | VIDA · 生活 | «La semana, día a día: del lunes 23 al domingo 29» — week calendar, debates, postal vote, reflection day, Advent; date-saying box; exercises 11–28. |
| P3 | CULTURA · 文化 | «Se enciende el Adviento: cuatro velas hacia la Navidad» — Advent wreath (three purple, one pink candle), first purple candle = hope, Gaudete Sun 13 Dec; Madrid Christmas lights Sat 21 Nov (Plaza de Cibeles) to 6 Jan; Christmas markets; tree usually 8 Dec. Kepler 1903 Advent calendar (PD). Exercises 29–46. |
| P4 | DEPORTE · 體育 | «La Champions decide y la Liga no para» — Champions J5 (Real Madrid 12 pts / Barça 9 / Atlético 4 after J4; Viking 4); LaLiga J14 table Fri 27–Mon 30. Exercises 47–64. |
| P5 | JUVENTUD · 青年 | «Black Friday con cabeza: comprar sin perder la cabeza» — Fri 27 Nov, Cyber Monday Mon 30; smart-shopping three questions; price traps; postal-vote deadline Wed 25 and vote Sun 29 reminder ("Primero votar; después, comprar"). Nuremberg Christmas market painting, Ritter 1930 (PD). Exercises 65–82. |
| P6 | A FONDO · 深讀 | «Leer el resultado: cómo se cuentan los votos» — polls close Sun 29 20:00, count (escrutinio) province by province by D'Hondt, 3% threshold, 350 seats / 176 absolute majority; night-of-29 result provisional, general count 4–7 Dec, new Cortes 23 Dec. Policy sentence: "En La Lucerna solo publicamos datos oficiales, con su fuente." Timeline 23 NOV. (four-way debate, Feijóo/Abascal/Colau confirmed, PSOE unconfirmed) and 26 NOV. ("Está previsto un debate a cuatro de la Academia (sin confirmar)", TV Academy hosting). 29-N result numbers honestly deferred to VOL.6. Exercises 83–100. |
| P7 | LENGUA · 語言 | Three grammar columns: A2 future (ir a + infinitive vs simple future votaré; months lower case, 1st = el uno); B1 conditional (votaría/compraría/vería; polite requests); B2 cuando + future → subjunctive, no creo que + subjunctive vs creo que + indicative. Typical-mistakes clinic (4 items). Word of the week «el escrutinio». Readers' letters = **editorial sample letter (Diego, marked "ejemplo, escrito por la redacción") + editorial note (no real letters had arrived by press time; promise moves to VOL.6) + open call**, translated into Traditional Chinese. **Golden sentences: 8, each verbatim from this issue's articles** (SVG census: each exactly 2×, article + P7). VOL.6 preview (29-N results, letters + best texts, Christmas, league). Exercises 101–112. |
| P8 | EJERCICIOS Y RESPUESTAS | 38 mixed exercises (A cloze 8, B general 8, C two-city reading 4, D sentence building 4, E translate 4, F 29N vocabulary match 4, G polling-station dialogue 5, H writing 1); writing model text **99 words** (Madrid first vote, RTVE debate, Champions, Black Friday, reflection day, first Advent candle; word count printed on the page); **all 150 answers + one short Traditional-Chinese note per item**, grouped by page; swan-pen photo (PD) in the last column. Exercises 113–150. |

## 2. Explanation layer (Traditional Chinese)

- Vocab-box glosses, Notes boxes, P7 language column, exercise instructions/guidance, P8 answer notes, masthead pairing badge ("西班牙語週報", letter-spacing 11.5) and footer notes are in Traditional Chinese. Style follows W47 es-zh-tw: "譯注｜" prefix, space-separated glosses, sentences end "。"; uses 週 and 「」 quotes; svglib reader routing `"cjk"` only (family stays SC, as W47 did).
- Terminology: escrutinio = 計票; jornada de reflexión = 投票前靜默日; la urna = 投票箱; la papeleta = 選票; el debate = 辯論; el escaño = 席位; la mayoría = 多數; el pacto = 協議/結盟; el ticket = 收據; Cyber Monday = 網路星期一.
- E-section (P8 TRADUCE): keys 137/138 are the Traditional-Chinese sentences ("週日是投票日。" / "週五我們買一本書。") — the translation targets, per the W45/W46 ES×EN ruling. All other 148 keys are byte-identical to core.
- F-MAIL: core's letter handling reused — editorial sample letter + deferral disclosure translated into Traditional Chinese. No new letters invented; no email checked.

## 3. Build & gates (build 1, 2026-11-17 07:42–07:44 UTC)

- **Render memory (coordinator gate ≥500 MB):** lock acquired 07:42:56 UTC at 1342 MB available (poll try=19, loop proc_9ade2c123a59 — second zh-tw poll loop; loop 1 SIGTERM'd at try=3); rechecked 1476 MB; run.py start 1515 MB; render.py start 1454 MB; 0 other render processes running. Lock released 07:44 UTC (rm owner.txt, then rmdir).
- **run.py:** exit 0, 0 warnings; TOTAL 150 (A2 47 / B1 75 / B2 28; by page 10/18/18/18/18/18/12/38); model text 99 words; P8-ex flow ended y=913.05 (core 913); P7 col3 ends 1933.39 (core 1933.39 — core level; banner rect bottom 2548.39 < footer rule 2596).
- **render.py:** exit 0; print `La-Lucerna-VOL5-es-zh-tw.pdf` 6,962,866 B, SHA-256 `d681c12e1418c439a57e3a06c410d7d98c66ac5dcce76b3af5ee2077a601d581`; web `La-Lucerna-VOL5-es-zh-tw-web.pdf` 1,184,199 B, SHA-256 `ff3027d75b4fcb2e7a78a93c581ae5ee7b38e4a5a406d211b5eb0e46859c88e7` (render.py reported 43,992 text bytes); 8 pages. Both PDFs under 7 MB.
- **freeze:** baseline 8/8 SVGs byte-identical (tools/venv; direct sha256 comparison).
- **p8.py:** extract 150/150; compare vs core CLEAN, missing=[] extra=0 uncertain=[], keydiff=[137, 138] (expected, see §2).
- **occlusion_audit:** selftest OK (6 classes fired); **0 flags**.
- **print/web text layer:** `pdftotext -layout` byte-identical, 101,789 bytes each.
- **P8 min font:** 10.12 pt (PyMuPDF, 768 spans; SOP §1.1 floor 9.75 pt).
- **§1.1 measured:** paper #fbfaf6 on all 8 SVGs; fill palette identical to core (no new colours); masthead UnifrakturMaguntia 196; U+3000 separators 120; VOL.5 ×9 in SVGs, VOL.4 0; VOL.6 ×3 (next-week refs only); "12 de noviembre" 0 hits.
- **Golden sentences:** SVG census PASS 8/8 — with a **space-stripped, CJK-run-aware comparison**: the per-element-join method used for the Latin editions fails CJK editions because digits/kanji split into separate font runs. After stripping all whitespace from both sides, all 8 quotes + all 8 glosses match. (Same method as ja/ko.)
- **150-key check:** printed keys vs core 148/150 identical; only 137/138 differ (Traditional-Chinese sentences, adjudicated); Q47=A (12 points), Q88=B (official data with source), Q150=✓.
- **Text export:** `2026-w48-es-zh-tw.text.md` 43,250 B, 1800 lines, header `# 2026-w48-es-zh-tw`, SHA-256 `d34e9cde631a314d60f98d97762f5c21d0ba3aa200d67dbe597ee422e2f4f314`; exported from production source via `hidden_files/w48/scratch-fanout-es/extract_text2_fanout.py`, never extracted back from PDF; exercise numbers 1–150 all present. 0 Simplified-only characters — the single hit from a crude simplified-char scan, 只 (U+53EA) in "本報只刊登官方公布的數據並註明來源", is a character shared by both scripts and valid Traditional, not residue; the 7 strings identical in Simplified and Traditional (投票箱, 希望, 原形, 信封, 陷阱, 不能少, 席位) are likewise shared forms, as established 2026-11-16.
- **Visual:** all 8 rendered pages inspected (cards/*.png, build 1): no overflow, overlap, truncation or tofu. P1 insert line complete ("西班牙語正文　繁體中文講解 — 給繁體中文讀者的版本", right end 1168.5); P2 DECIR EL FUTURO last line in column 2 (x=538.5, y=1370.08 — same as core); P4 "por primera vez / 把句子改成過去時（pretérito indefinido）" verified by SVG coordinates to be separate columns (option a x=572.5 y=1856 vs D bridge x=1173.5 y=1825.5), not an overlap; P7 banner clear of footer (rect bottom 2548.39); P8 header note clear of the 1-line swan caption (caption 411.9 px, 1 line), keys 137/138 in full Traditional Chinese, 150 ✓ present, model text + swan photo fit.
- **Full self-read:** `.text.md` read end to end (1800 lines); explanation layer all Traditional Chinese, no Simplified or other-native residue; frozen Spanish, facts, numbers, dates and keys unchanged vs core.

## 4. Adjudications & build history

1. **Build 1 passed all gates — no rebuild needed.** No pre-render fixes were needed: 0 wrap violations; measure_keys fits (2 wrapped absorbed), columns end [2551.8, 2564.9, 2551.8, 2381.8]. P2-flow check: box 874, maxk 11, FITS. No P7 col-3 fix needed (predicted col3 1933.39 — matched exactly on the build). P8 caption pre-checked 2026-11-17: 411.9 px, 1 line, no wrap risk (ru was the only edition with a caption wrap).
2. **Q150:** writing question keyed "✓" in print vs REG key "(open question, model text follows)" — accepted exception, same as core (149/150 + Q150).
3. **Keys 137/138:** Traditional-Chinese sentences by design (see §2); not a key mismatch.
4. **Lock contention:** zh-tw needed two poll loops to acquire the render lock (first SIGTERM'd at try=3, second acquired try=19 at 07:42:56 UTC); all pre-render checks were already clean, so no work was lost — only the wait.

## 7. FIX-LOG — round-1 proof fixes (2026-11-17, build 3)

Round-1 independent proof found D-boxtitle (2) + D-zh-tw-s2t (no other D). Fixes, all in this edition only; frozen Spanish untouched; no insert.py / lint --write / git actions. W47 es-zh-tw was NOT touched (its 公布 residue is out of scope).

- **D-boxtitle (2):** reader titles shortened so ink stays inside the #f0eee5 panel (pre-measured with the edition's own `svglib.text_w`, calibrated to proof ink within 0.5 px):
  - P1 `LA SEMANA EN CIFRAS　數字看本週` → `…　數字` (ink_r 983.5 → 914.5, box right 961.0).
  - P5 `EL PLAN DE LA SEMANA　本週計劃` → `…　計劃` (ink_r 974.7 → 928.7).
- **D-zh-tw-s2t (2):** simplified residue `公布` → traditional `公佈`, fixed in the SOURCE files (not just text.md):
  - content56.py:207 / P8 Q88 note: `本報只刊登官方公布的數據並註明來源` → `…公佈…` (text.md L1648).
  - content12.py:282 / P8 Q24 note: `11 月 24–28 日不公布民調` → `…不公佈民調` (text.md L1711).
  - Re-check: OpenCC s2t AND s2tw over text.md + all 8 SVG texts = 0 changed chars; text.md `公佈` ×2, `公布` ×0; p8 SVG `公佈` present, `公布` 0.
- **D-invite:** none — zh-tw `ldcn` already ends `歡迎來信！` (template for the other 8 editions). Untouched.
- **New SHAs (build 3):** print `La-Lucerna-VOL5-es-zh-tw.pdf` 6,962,272 B, SHA-256 `f1597ca14b91231e7af05d546179b5b035ac4f2804890b3582724dfbbf5a65f7`; web `La-Lucerna-VOL5-es-zh-tw-web.pdf` 1,183,589 B, SHA-256 `b1149bfa0eb0faf4c3799d1894d5fab2798efe6e7e001c02b3cb773fd4f53a10`; text.md 43,235 B, SHA-256 `65299213f89a2e73e4b3074393e05222e80a5e400f4f7cef22b3cf8718e20d4d`. text.md re-exported via `scratch-fanout-es/extract_text2_fanout.py`; diff vs build 2 is exactly the 4 edited strings.
- **Gates (self-run, 2026-11-17 ~10:09–10:11 UTC, lock held, avail 765–835 MB):** run.py rc=0 TOTAL 150, 0 overflow/warnings; freeze baseline 8/8 (direct sha256); p8 extract 150/150, compare vs core CLEAN keydiff=[137, 138] (expected); Q47=A, Q88=B, Q150=✓; occlusion_audit 0 flags, selftest OK (6 classes fired); boxtitle_check 0 DEFECT (30 titles, 329 body lines); print/web `pdftotext -layout` byte-identical (101,774 B); P8 min font 10.12 pt (768 spans); 8 pages visually inspected (contact sheet + P1/P5 crops): titles inside panels, Traditional Chinese clean, no overflow/overlap/truncation.
- **Scratch record:** `hidden_files/w48/scratch-fix-fanout-es/` — logs/zh-tw-{run,render,extract,boxtitle,freeze,p8,p8compare,occlusion}.log, p8-zh-tw.json, p8-compare-zh-tw.json, occlusion-zh-tw.json, freeze/zh-tw/ (cleaned after gates).
