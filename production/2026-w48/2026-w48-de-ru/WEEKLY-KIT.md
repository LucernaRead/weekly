# WEEKLY-KIT — 2026-W48 · German fan-out, Russian reader edition

- Edition: `2026-w48-de-ru` — German target text, Russian explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Russian-geometry fixes in §7 (all in the translation layer).

## §1 Contents

8 pages, 1950×2700, 4 columns. **150 exercises**, continuous numbering 1–150, all in the registry.

| Page | Section | Level | Ex. |
|---|---|---|---|
| P1 | Front: lead + Fragen der Woche + sommaire + word of the week + Blitzquiz | A2 | 10 |
| P2 | Leben: Erster Advent & Alltag + Rechnen | A2 | 18 |
| P3 | Kultur: Weihnachtsmärkte in vollem Gang (Dresden & Nürnberg, 1930 painting) | A2→B1 | 18 |
| P4 | Sport: Serbien 1:3, Niederlande-Endspiel, MD10/MD11, Europapokal 24.–26. Nov | B1 | 18 |
| P5 | Jugend: Adventskalender & Nikolaus + Wochenplan (1903 calendar) | B1 | 18 |
| P6 | Vertiefung: Haushalt 2027 & Stromsteuer + practice chart | B2 | 18 |
| P7 | Sprache: A2/B1/B2 lessons + Sätze der Woche + Fehlerklinik + Leserbriefe + VOL.6 teaser | A2/B1/B2 | 12 |
| P8 | Schluss test + Schreiben (MUSTER 87 words) + all answers | mixed | 38 |

Levels: A2 69 / B1 67 / B2 14 (registry). Types: same as core (单选 52 / 完成句子 41 / 句型转换 11 / 判断对错 8 / 完形填空 8 / 造句 8 / 词汇配对 12 / 翻译 4 / 对话补全 5 / 写作 1).

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.5　ПЕРВЫЙ АДВЕНТ　РОЖДЕСТВЕНСКИЕ РЫНКИ` (letter-spacing 0.5); footer `Die Lucerna　НЕМЕЦКИЙ ЕЖЕНЕДЕЛЬНИК VOL.5　Немецкий текст　Пояснения на русском`; page line `Страница N из 8`; gloss prefix `Примечание — `; E-section instructions `Переведите на русский` / `Переведите на немецкий`.

## §2 Trend / fact sources

All facts are the core's, unchanged. See core-de `WEEKLY-KIT.md` §2 (checked 2026-11-16: Nations League MD5 Serbia–Germany 1:3, MD6 Germany–Netherlands Mon 16 Nov; Bundesliga MD10/MD11; UCL/UEL MD5 24–26 Nov; Dresden Striezelmarkt 25 Nov, 592nd edition, since 1434; Nuremberg Christkindlesmarkt 27 Nov, 17:30 prologue; 1st Advent Sun 29 Nov 2026; Bundestag budget 2027 €560.9bn, final vote Fri 27 Nov; Stromsteuer 2.05 ct/kWh, EU minimum 0.1 ct/kWh).

## §3 W47 promises honoured / carried

Same as core §3 (1st Advent, Europe matchdays, MD11, Christmas markets, no real letters by press time — P7 carries the labelled editor's example + bilingual deferral disclosure, promise carried to VOL.6).

## §4 Images (all public domain; core-de `WEEKLY-KIT.md` §4 / `assets/CREDITS.md`)

1. `fussball.jpg` — Staff Sgt. Stephanie Jacobs, U.S. Air Force, DVIDS 333458 — P1.
2. `kopfball.jpg` — DVIDS 333408 — P4.
3. `weihnachtsmarkt1930.jpg` — Wilhelm Ritter (1860–1948), Nuremberg Christmas market, 1930 — P3.
4. `christkind.jpg` — Richard Ernst Kepler, "Im Lande des Christkinds", Advent calendar 1903 — P5.
5. `lesesaal.jpg` — Carol M. Highsmith, Main Reading Room, Library of Congress, 2009 — P7.
6. `fussball1905.jpg` — unknown photographer, Switzerland's first international match, Paris, Feb 1905 — P8.
Each with Russian caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-ru/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_ru.py`, `transform48.py`, `build_edition48.py`, `fix_ru_tr.py`, `fix_ru_pre2.py`, `fix_ru_notes.py`, `fix_ru_muster.py`, `ru/` logs).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants). The `fix_ru_*.py` fixes live in `tr48_ru.py` itself (§7) — no post-transform edition-source edit script is needed for ru.
- Reproduce: `tools/venv/bin/python transform48.py ru` → `build_edition48.py ru pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-ru-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py ru post`. The edition dir was re-created from scratch (rm -rf + transform) for this build against the fix6 core; the delivered files are from the final transform (pre5 ALL GATES PASS, then render + post). Earlier renders 1–2 were superseded by the notes/MUSTER fixes and are not delivered.
- Render: lock `render.lock.d` held 19:28:15–~19:29 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 1,121 MB at lock grab (≥500 MB gate); print PDF written 19:28, web PDF 19:28. (Render 2 at 19:24 was superseded by the MUSTER-regex fix, which changes only verify.py; the print PDF is byte-identical between renders 2 and 3, the text.md SHA is identical, and the P3/P4/P8 cards are SHA-identical — the rebuild is a verification fix, not a content change.)
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-ru.pdf` — 10,565,343 bytes, SHA-256 `2d08e015350ace402fd94f2f5aabdf9d6dbd54aeedec168d5c87d3fff45b9834`, 8 pages, 1462.5 × 2025 pts
  - Web PDF: `Die-Lucerna-VOL5-de-ru-web.pdf` — 1,655,487 bytes (< 7 MB), SHA-256 `11b003475df8c187e8c52a4d0e2fee2c95132c926c22c814c983c2bcb1fa3b70`, 8 pages, 59,087 text bytes
  - Text export: `2026-w48-de-ru.text.md` — 57,842 bytes, SHA-256 `5f7bc26e072c256ab5b20f35033c200472211936a3de639c103dd255b5e8c4c1`, 48,557 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Russian, no ASCII double quotes): "Die Lucerna Немецкий еженедельник VOL.5: первый Адвент (29 ноября), победа Германии над Сербией 3:1 и решающий матч Лиги наций против Нидерландов, 11-й тур Бундеслиги, открытие рождественских рынков Дрездена и Нюрнберга, федеральный бюджет 2027 года и спор о налоге на электроэнергию; текст на немецком, пояснения на русском, уровни A2–B2, 150 упражнений по темам недели."

## §6 Gates (final round — all green, logs in `scratch-fanout-de/ru/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words; date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 536..1414, date line 1446..1862 — gaps **169px / 32px**, both positive, no overlap.
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2475.4 (bottom 2560) — fits with 84.6px margin; joined-para extra lines 108 (first pre).
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +181/−55 (CJK 208→18), p2 +184/−65 (236→17), p3 +189/−60 (235→16), p4 +146/−40 (182→15), p5 +173/−57 (220→16), p6 +221/−52 (250→17), p7 +398/−85 (463→23), p8 +1022/−773 (1502→24); added CJK characters: 0; added Latin strings 226. Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature ends 1032/1540; P3 col3 ends 1582.13/1608; P4 col3 ends 1134.49/1140; P5 col3 image ends 1731.4/1744; P6 col3 ends 1405.53/1740; P7 col3 ends 1538.0/1548; P7 image ends 1553.73 (core-identical, see §8); P8 battery ends col3 1397.09/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **59,087 bytes**, word multiset identical, raw normalised identical, raw byte-identical (58,007 bytes). Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`ru/core_p8extract.json` vs `ru/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → ru `Первое воскресенье Адвента — 29 ноября.`; Q138 `各地圣诞市场都已开市。` → `Рождественские рынки повсюду уже открыты.`; Q139 `我点燃第一支蜡烛。` → `Я зажигаю первую свечу.`; Q150 `开放题` → `Свободное задание — следуйте пунктам из рамки письма`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards). NOTE: `p8.py extract` truncates wrapped keys — it reports Q137 as `Первое воскресенье Адвента` and Q150 as `Свободное задание`, dropping the wrapped continuation lines; the full sentences are verified present in the SVG (span dump) and in `text.md`, and the other 148 keys match REG exactly, so this is an extractor limitation, not a content defect.
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Russian translation "vor fast leeren Rängen = перед почти пустыми трибунами" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-ru.text.md` (1,189 lines) read end to end — Russian explanations throughout, 0 CJK characters, German frozen text intact, 150 exercises in order, answers cross-checked (Q48 C Wirtz 2:0; Q56 früher, Wirtz 14th minute, Gruda 50th; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Two consistency findings from the read were fixed and rebuilt (see §7 N1/N2); the final text was re-read at the changed lines (Q34/Q38 notes, person abbreviations) — zero findings remaining.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband middle visibly clear of the date (32px gap); P1 edition line fits; P4 shows the corrected "rund 70 deutsche Fans" sentence and the Kopfball photo WITH its caption text + credit, clear of the results table; P3 painting caption present; P5 Adventskalender image + caption present; P6 chart note ends inside the page (1785.0); P7 toolbox/disclosure/NOCH EIN WORT boxes fit at 21pt; P8 heads B/D/F fit at 22pt, keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-17)

First pre FAILED 9 gates (ru/pre.log); fixes in `fix_ru_tr.py` (all measured with the gates' own `text_w`/`wrap`, BOLD where gates use BOLD):

- P8 heads B/D/F HEAD TOO WIDE @24 (433.1/424.4/452.5 > CW 422.5): size 24→22 via LAYOUT (397.1/389.0/414.9 fit; fr precedent).
- Boxtitles 11/15 (BOLD, budget 400.5): WERKZEUGKASTEN 433.2 @23 → 21 (395.6); LESERBRIEFE 423.4 @23 → 21 (386.6); NOCH EIN WORT 401.4 @22 → 21 (383.1); IN DIESER AUSGABE 445.8 @24 → 21 (390.1).
- P1 edition line 1928.0 > 1797 @ spacing 0.5: dropped ' В РАЗГАРЕ' (1717.6; it precedent). Band right 791.6px (overlapped the German title ending 1275) → 'ПЕРВЫЙ АДВЕНТ · ВЕЧЕР УЕФА' (418.0px, gap 162; es/it/nl precedent). P1 middle left untouched (verify passed, gaps 169/32).
- P3 col3 1641.66 > 1608: vocab Christkindlesmarkt 3→2 lines via 'нюрнбергская ярмарка' + Und Sie RU 4→3 lines (ends 1582.13); Striezelmarkt vocab + P3 Uitleg gloss changed to the same ярмарка forms for page consistency.
- P4 col3 1183.49 > 1140: image 470→450 + caption 670→650 (fr precedent) + Und Sie RU 4→3 lines (ends 1134.49). The caption LAYOUT entry carries NO trailing `#` comment — the caption string sits on the same line as the call, and a comment there would eat it (the fr caption bug).
- P7 col3 1594.0 > 1548: disclosure (TR) 5→3 lines (ends 1538.0; mirrors it).
- P8 keys flow 2668.1 > 2560: note-shortening is a bad lever for ru (sim `ru/sim_keys.py`: 121 chars saves only 15.6px — the joined flow barely reflows). Used the designed per-language knobs `KEYS_SIZE_RU` / `KEYS_LH_RU` in `tr48_ru.py`.

Second pre FAILED 3 gates (ru/pre2.log); fixes in `fix_ru_pre2.py`:

- P8 answers floor False: KEYS 12.75 SVG = 9.5625 PDF pt < 9.75 — the floor is measured in PDF pt (SVG × 0.75), so the SVG size must stay ≥ 13.0. Final: KEYS_SIZE_RU 13.25 (family standard, floor 9.9375pt), KEYS_LH_RU 1.08 (simulated flow ends 2507.0).
- Occlusion EDGE ×2 on P6 (pre-existing: ÜBUNGSDATEN note is a single unwrapped p.text at 19.5pt; ink ends 2014.85 > 1950): parenthetical shortened to '(Учебный пример, а не настоящий опрос.)' (ends 1785.0; it/nl precedent).

Full text.md read findings (ru/pre4.log ALL GATES PASS after fix); fixes in `fix_ru_notes.py`:

- N1 gloss split: P3 Uitleg + vocab box say 'дрезденская/нюрнбергская ярмарка' but the P8 key notes Q34/Q38 still said 'рождественский рынок Дрездена/Нюрнберга'. Aligned the notes to the ярмарка forms (content34.py:103/:111).
- N2 mixed person abbreviation in P8 key notes: '(N-е лицо ед. ч.)' 7× vs '(N-е л. ед. ч.)' 6×. Normalized all 7 full forms to the abbreviated majority form (nl precedent; 0 'лицо ед' residual, 13× 'л. ед').

MUSTER regex fix (ru/pre5.log ALL GATES PASS); fix in `fix_ru_muster.py`:

- verify.py printed 'MUSTER label: MISSING' while the P8 card shows 'MUSTER Образец текста (87 слов)'. The check regex (`MUSTER_RE_RU`) expected 'слова'; correct Russian after 87 is the genitive plural 'слов'. Pattern corrected to 'слов'. The label on the page was always right; only the check was wrong. (Not a build gate — that is why pre3/pre4 passed — but a zero-findings edition must not carry a MISSING diagnostic.)

Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 keys line-height 1.08 (vs the family-standard 1.18) — the only typography deviation in this edition, needed because Cyrillic keys overflow at 13.25/1.18 (flow ends 2668.1 > 2560); font size stays at the family-standard 13.25pt, so the P8 floor reads 9.94pt like every other edition. Keys flow ends 2475.4 (bottom 2560), margin 84.6px.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/es/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P4 col3 ends 1134.49 (limit 1140) — the tightest geometry margin in the family (5.5px); P7 col3 ends 1538.0 (limit 1548), margin 10px. If a future core change lengthens the P4 Und Sie line or the P7 disclosure, these are the first places to re-measure.
- Web PDF differs from render 2's web PDF by 20 bytes (1,655,507 vs 1,655,487 B) although the print PDF is byte-identical and the text layers are byte-identical (58,007 B) — the delta is in the PDF container metadata, not content; the delivered web SHA is the render-3 one above.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
