# WEEKLY-KIT — 2026-W48 · German fan-out, Portuguese reader edition

- Edition: `2026-w48-de-pt` — German target text, Portuguese explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Portuguese-geometry fixes in §7 (all in the translation layer).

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

Levels: A2 69 / B1 67 / B2 14 (verify.py). Types: same as core (单选 52 / 完成句子 41 / 句型转换 11 / 判断对错 8 / 完形填空 8 / 造句 8 / 词汇配对 12 / 翻译 4 / 对话补全 5 / 写作 1).

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `SEMANAL ALEMÃO　VOL.5　PRIMEIRO ADVENTO　MERCADOS DE NATAL` (letter-spacing 3.0); footer `Die Lucerna　SEMANAL ALEMÃO VOL.5　Texto alemão　Explicações em português`; page line `Página N de 8`; gloss prefix `Nota — `; E-section instructions `Traduz para português` / `Traduz para alemão`.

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
Each with Portuguese caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-pt/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_pt.py`, `transform48.py`, `build_edition48.py`, `fix_pt_pre.py`, `fix_pt_tr.py`, `pt/` logs).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants).
- Reproduce: `tools/venv/bin/python transform48.py pt` → `build_edition48.py pt pre` → render under `render.lock.d` (`render.py`, then `tools/webpdf.py svg/ Die-Lucerna-VOL5-de-pt-web.pdf`) → `build_edition48.py pt post`. The edition dir was re-created from scratch (rm -rf + transform) for this redo against the fix6 core; the delivered files are from that single transform (pre ALL GATES PASS, then render + post).
- Render: lock `render.lock.d` held 16:59:05–~17:02 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 1,247 MB just before render (≥500 MB gate); print PDF written 17:01, web PDF 17:01.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-pt.pdf` — 10,353,693 bytes, SHA-256 `38e8324b0c72710cca0bb09982ecb2fb500b5e911de014f3a90f4671f2d9cb94`, 8 pages, 1462.5 × 2025 pts
  - Web PDF: `Die-Lucerna-VOL5-de-pt-web.pdf` — 1,513,714 bytes (< 7 MB), SHA-256 `1184b383a06e6b016ec58a4730e226df914deb0070554ae04b359f745bac6e6b`, 8 pages, 51,389 text bytes
  - Text export: `2026-w48-de-pt.text.md` — 50,666 bytes, SHA-256 `efb791e2992513a39142119a5fc42eb6ffb8da5588b6fdb4382469e1b8344b2c`, 48,766 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Portuguese, no ASCII double quotes): "Die Lucerna semanal alemão VOL.5: primeiro Advento (29 de novembro), vitória da Alemanha 3-1 na Sérvia e jogo decisivo da Liga das Nações contra os Países Baixos, 11.ª jornada da Bundesliga, abertura dos mercados de Natal de Dresda e Nuremberga, orçamento federal 2027 e imposto sobre a eletricidade; texto em alemão, explicações em português, níveis A2–B2, 150 exercícios sobre os temas da semana."

## §6 Gates (final round — all green, logs in `scratch-fanout-de/pt/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words; date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 595..1355, date line 1446..1862 — gaps **228px / 91px**, both positive, no overlap.
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2481.2 (bottom 2560) — fits with 79px margin; joined-para extra lines 97.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +50/−70 (CJK 208→18), p2 +47/−80 (236→17), p3 +57/−76 (235→16), p4 +37/−52 (182→15), p5 +52/−76 (220→16), p6 +48/−67 (250→17), p7 +82/−105 (463→23), p8 +174/−1067 (1502→24); added CJK characters: 0; added Latin strings 449. Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature ends 1003/1540; P3 col3 ends 1582.1/1608; P4 col3 ends 1125.5/1140; P5 col3 image ends 1731.4/1744; P6 col3 ends 1405.5/1740; P7 col3 ends 1538.0/1548; P7 image ends 1553.73 (see §8 — core-identical flow-end, ink clear of the 1548 divider by ~10px, not a defect); P8 battery ends col3 1397.1/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **51,389 bytes**, word multiset identical, raw normalised identical, raw byte-identical (50,339 bytes). Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.9375pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`pt/core_p8extract.json` vs `pt/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → pt `O primeiro domingo do Advento é 29 de novembro.`; Q138 `各地圣诞市场都已开市。` → `Os mercados de Natal já estão abertos em toda a parte.`; Q139 `我点燃第一支蜡烛。` → `Acendo a primeira vela.`; Q150 `开放题` → `Tarefa livre`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Portuguese translation "vor fast leeren Rängen = em bancadas quase vazias" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-pt.text.md` (1,190 lines) read end to end — Portuguese explanations throughout, 0 CJK characters, German frozen text intact, 150 exercises in order, answers cross-checked spot-wise (Q48 C Wirtz 2:0; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 band right text `PRIMEIRO ADVENTO · NOITE UEFA` visibly clear of the German title; P4 shows the corrected "rund 70 deutsche Fans" sentence with clean wrapping; P6 chart note ends well inside the page; P7 toolbox gloss and image credit clear of the Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-17)

First pre run of the previous round (before the core D1 stop) FAILED 2 gates (`pt-pre1.log`): boxtitle48 11/15 fit (4 OVER) + measure_keys48 KEYS FLOW EXHAUSTED (ends 2576.7 > 2560). The redo re-verified every fix against the fix6 core text (the fix6 change touches only D1, which has no intersection with any pt geometry fix) and all of them still apply; the redo's first pre run passed all gates outright:

- Pre-transform geometry fixes (`fix_pt_pre.py`, 8 items, all pre-measured with the edition's own svglib.text_w): edition line `MERCADOS DE NATAL EM PLENO AUGE` (1987.0px > 1797 budget) → `MERCADOS DE NATAL` (1610.8 @3.0); topband middle `UM NÚMERO POR SEMANA / O ALEMÃO QUE OS ALEMÃES LEEM` (ends 1466, overlapped date by 20px) → `CADA SEMANA / O ALEMÃO DOS ALEMÃES` (ends 1355, gap 91px); P1 band right `PRIMEIRO ADVENTO ESTA SEMANA NOITES EUROPEIAS` (starts 1013 vs title ends 1275) → `PRIMEIRO ADVENTO · NOITE UEFA` (starts 1348, gap 73px); P8 battery heads `A LÜCKENTEXT Preenchimento` (430.1 > CW 422.5) → `Lacunas` and `F WÖRTER PAAREN Associações` (435.3) → `Pares`; boxtitle `As grandes perguntas Die Fragen der Woche` (401.0 > 400.5 @19) → `Grandes perguntas Die Fragen der Woche` (378.4); boxtitle `DER WERKZEUGKASTEN Material` (408.2 @23) → size 22 via LAYOUT; P6 chart note parenthetical → `(Dados de exemplo da redação, não uma sondagem real.)` (ends 1861.9).
- Boxtitle BOLD lesson (the reason the first-round pre-measure missed 4 titles): `boxtitle48.py` measures BOLD; the first-round pre-measure used `text_w(bold=False)`, ~21px narrower. Fixed in `fix_pt_tr.py` with BOLD measurements: WERKZEUGKASTEN 411.7 @22 → size 21 (393.0); LESERBRIEFE 403.5 @23 → size 22 (385.9); NOCH EIN WORT 411.7 @22 → size 21 (393.0); DIE WOCHE IN ZAHLEN gloss `Em números` (417.5 @21) → `Números` (381.0 @21). The redo's boxtitle log confirms 15/15 fit at these sizes.
- P8 keys flow EXHAUSTED (2576.7 > 2560; pt notes 4,079 chars vs en 3,802, +277): ~235 chars of meaning-preserving note shortenings in `fix_pt_tr.py` (28 TR replacements, es pattern: shared-note compression, `euros`→`€`, `contra`→en-dash, weekday abbreviations, S-V-O). Keys flow now ends 2481.2.
- Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.9375pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/fr/es/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
