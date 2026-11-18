# WEEKLY-KIT — 2026-W48 · German fan-out, English reader edition

- Edition: `2026-w48-de-en` — German target text, English explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the English-geometry fixes in §7 (all in the translation layer).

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

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `GERMAN WEEKLY　VOL.5　FIRST ADVENT　CHRISTMAS MARKETS IN FULL SWING` (letter-spacing 1.5); footer `Die Lucerna　GERMAN WEEKLY VOL.5　German text　English explanations`; page line `Page N of 8`; gloss prefix `Note — `; E-section instructions `Translate into English` / `Translate into German`.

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
Each with English caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-en/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_en.py`, `transform48.py`, `build_edition48.py`, `en/` logs).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants).
- Reproduce: `tools/venv/bin/python transform48.py en` → `build_edition48.py en pre` → render under `render.lock.d` (`render.py`, then `tools/webpdf.py svg/ Die-Lucerna-VOL5-de-en-web.pdf`) → `build_edition48.py en post`. The edition dir was re-created from scratch (rm -rf + transform) for this redo against the fix6 core, and re-transformed once more for the §7 boxtitle fix; the delivered files are from the final transform (pre ALL GATES PASS, then render + post).
- Render: lock `render.lock.d` held ~17:14–17:17 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 1,525 MB just before render (≥500 MB gate); print PDF written 17:15, web PDF 17:16.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-en.pdf` — 10,348,305 bytes, SHA-256 `63fad755ef3b55310ce6f9d4eda93f36c8270cdbaa323ab1935127c5ed58d325`, 8 pages, 1462.5 × 2025 pts
  - Web PDF: `Die-Lucerna-VOL5-de-en-web.pdf` — 1,508,353 bytes (< 7 MB), SHA-256 `a0c63932cd63633e14488674290ed432d4773399611ca3fb7444313c75fb605c`, 8 pages, 50,815 text bytes
  - Text export: `2026-w48-de-en.text.md` — 50,196 bytes, SHA-256 `013bf0955771c382748440a89e504330ec213f4b00fa9d854d546c7892559c2e`, 48,520 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, English, no ASCII double quotes): "Die Lucerna German Weekly VOL.5: first Advent (29 November), Germany's 3–1 win in Serbia and the Nations League decider against the Netherlands, Bundesliga matchday 11, Dresden and Nuremberg Christmas markets open, the 2027 federal budget and the electricity-tax row; German text, English explanations, levels A2–B2, 150 exercises based on this week's topics."

## §6 Gates (final round — all green, logs in `scratch-fanout-de/en/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words; date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 518..1432, date line 1446..1862 — gaps **151px / 14px**, both positive, no overlap. (The 14px gap is real and measured with letter-spacing; the pre-fix5 verify template omitted letter-spacing and under-measured the middle by 1.7×len(s) — see §7.)
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2481.2 (bottom 2560) — fits with 79px margin; joined-para extra lines 96.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +49/−70 (CJK 208→18), p2 +47/−80 (236→17), p3 +58/−76 (235→16), p4 +36/−52 (182→15), p5 +52/−76 (220→16), p6 +47/−67 (250→17), p7 +81/−105 (463→23), p8 +171/−1066 (1502→24); added CJK characters: 0; added Latin strings 443. Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature ends 1003/1540; P3 col3 ends 1582.1/1608; P4 col3 ends 1125.5/1140; P5 col3 image ends 1731.4/1744; P6 col3 ends 1377.8/1740; P7 col3 ends 1508.5/1548; P7 image ends 1553.73 (see §8 — core-identical flow-end, ink clear of the 1548 divider by ~10px, not a defect); P8 battery ends col3 1397.1/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **50,815 bytes**, word multiset identical, raw normalised identical, raw byte-identical (49,757 bytes). Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.9375pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`en/core_p8extract.json` vs `en/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → en `The first Sunday of Advent is 29 November.`; Q138 `各地圣诞市场都已开市。` → `Christmas markets everywhere are already open.`; Q139 `我点燃第一支蜡烛。` → `I light the first candle.`; Q150 `开放题` → `Open task`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the English translation "vor fast leeren Rängen = in front of almost empty stands" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-en.text.md` (1,190 lines) read end to end — English explanations throughout, 0 CJK characters, German frozen text intact, 150 exercises in order, answers cross-checked spot-wise (Q48 C Wirtz 2:0; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 band right text `FIRST ADVENT · EURO NIGHT` visibly clear of the German title; P1 topband middle visibly clear of the date (14px gap); P4 shows the corrected "rund 70 deutsche Fans" sentence with clean wrapping; P5 ADVENTSWÖRTER box title sits inside its box at 22pt; P6 chart note ends well inside the page; P7 toolbox gloss and image credit clear of the Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-17)

First pre run of the redo FAILED 1 gate (`GATE FAILURES: ['boxtitle48 exit 0']`): boxtitle 12/15 fit, 3 OVER — all three at exactly the W47 en D5 widths, because the W48 core carries the short Chinese glosses at the large sizes while the English glosses are longer:

- `ADVENTSWÖRTER　Advent words` 431.0 > 400.5 @24 → size 22 via LAYOUT_EN (395.2 fits; kept at 22, not 21, so the title stays above boxtitle_check's 22pt detection floor — W47 en D5 comment, same widths).
- `DER WERKZEUGKASTEN　Toolbox` 423.1 > 400.5 @23 → size 21 via LAYOUT_EN (386.4 fits; W47 en D5 precedent).
- `IN DIESER AUSGABE　In this issue` 428.1 > 400.5 @24 → size 22 via LAYOUT_EN (392.4 fits; W47 en D5 precedent, same as fr/it).
- The redo's first pre run was also interrupted once by a service restart mid-run (after run.py + boxtitle, before verify/occlusion/p8/freeze — no process left running; the full pre was re-run from scratch, idempotent). After the LAYOUT fix, re-transform + pre went ALL GATES PASS; boxtitle 15/15.
- Note on the previous round's "en pre passed" record: the old en pre log claimed 15/15 boxtitle fit with the same titles and widths — that claim is not reproducible against the fix6 core with the current `boxtitle48.py` (BOLD-measured, 12/15 before the fix). The W47 D5 fixes above are the authoritative precedent (same three titles, same widths, same sizes), and they are now recorded in `tr48_en.py` LAYOUT_EN instead of living only as post-transform edits.
- Topband measurement note: the redo's verify template includes letter-spacing 1.7 in the topband check (transform48.py lines 299/303, added for the fr 61px overlap); the old en verify under-measured the middle (577..1373) while the corrected check reads 518..1432 — gap to the date 14px, still positive, no overlap, occlusion 0.
- Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.9375pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/fr/es/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P1 topband middle-to-date gap is 14px (middle 518..1432, date 1446..1862) — positive and verified on the card, but the tightest topband gap in this family; if a future core change lengthens the middle string, this is the first place to re-measure.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
