# WEEKLY-KIT — 2026-W48 · German fan-out, Dutch reader edition

- Edition: `2026-w48-de-nl` — German target text, Dutch explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Dutch-geometry fixes in §7 (all in the translation layer).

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

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `DUITS WEEKBLAD　VOL.5　EERSTE ADVENT　KERSTMARKTEN IN VOLLE GANG` (letter-spacing 2.0); footer `Die Lucerna　DUITS WEEKBLAD VOL.5　Duitse tekst　Nederlandse uitleg`; page line `Pagina N van 8`; gloss prefix `Uitleg — `; E-section instructions `Vertaal in het Nederlands` / `Vertaal in het Duits`.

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
Each with Dutch caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-nl/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_nl.py`, `transform48.py`, `build_edition48.py`, `fix_nl_tr.py`, `fix_nl_notes.py`, `nl/` logs).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants). Geometry fixes live in `tr48_nl.py` itself (`LAYOUT_NL` + TR values, §7) — no post-transform edition-source edit script is needed for nl.
- Reproduce: `tools/venv/bin/python transform48.py nl` → `build_edition48.py nl pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-nl-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py nl post`. The edition dir was re-created from scratch (rm -rf + transform) three times in this build (pre failed 8 gates → fix → pre pass → caption bug found in visual check → fix → pre pass → notes-normalization fix → pre pass); the delivered files are from the third transform (pre ALL GATES PASS, then render + post).
- Render (final): lock `render.lock.d` held 18:14:51–18:15:24 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 655 MB at lock grab (≥500 MB gate); print PDF written 18:15, web PDF 18:15.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-nl.pdf` — 10,346,540 bytes, SHA-256 `961297aafbeabaa1324fc782e0b2a2091f3d6f628f530796930192e2e77ec9c2`, 8 pages, 1462.5 × 2025 pts
  - Web PDF: `Die-Lucerna-VOL5-de-nl-web.pdf` — 1,506,563 bytes (< 7 MB), SHA-256 `1f249fc3863c497b688019c07bb828d7cefacf0169e0215c967839a115fb3c16`, 8 pages, 50,969 text bytes
  - Text export: `2026-w48-de-nl.text.md` — 50,324 bytes, SHA-256 `577a46a2d91b80012c3c40066d4b749c18acf1cf6f01f5676229896b883bdac6`, 48,681 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Dutch, no ASCII double quotes): "Die Lucerna Duits weekblad VOL.5: eerste advent (29 november), de 3-1-overwinning van Duitsland in Servië en de beslissende Nations League-wedstrijd tegen Nederland, speelronde 11 van de Bundesliga, opening van de kerstmarkten van Dresden en Neurenberg, de federale begroting 2027 en de energiebelasting; Duitse tekst, Nederlandse uitleg, niveaus A2–B2, 150 oefeningen over de thema's van de week."

## §6 Gates (final round — all green, logs in `scratch-fanout-de/nl/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words; date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 590..1360, date line 1446..1862 — gaps **223px / 86px**, both positive, no overlap.
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2514.1 (bottom 2560) — fits with 46px margin; joined-para extra lines 98.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +50/−70 (CJK 208→18), p2 +47/−80 (236→17), p3 +56/−76 (235→16), p4 +37/−52 (182→15), p5 +52/−76 (220→16), p6 +47/−67 (250→17), p7 +82/−105 (463→23), p8 +176/−1066 (1502→24); added CJK characters: 0; added Latin strings 449. Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature ends 1003/1540; P3 col3 ends 1582.1/1608; P4 col3 ends 1134.5/1140 (see §7 — the tightest geometry margin in the family, 5.5px); P5 col3 image ends 1731.4/1744; P6 col3 ends 1377.8/1740; P7 col3 ends 1538.0/1548; P7 image ends 1553.73 (core-identical, see §8); P8 battery ends col3 1397.1/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **50,969 bytes**, word multiset identical, raw normalised identical, raw byte-identical (49,908 bytes). Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`nl/core_p8extract.json` vs `nl/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → nl `De eerste zondag van de advent is op 29 november.`; Q138 `各地圣诞市场都已开市。` → `De kerstmarkten zijn overal al open.`; Q139 `我点燃第一支蜡烛。` → `Ik steek de eerste kaars aan.`; Q150 `开放题` → `Open opdracht`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Dutch translation "vor fast leeren Rängen = voor bijna lege tribunes" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" outside the inherited core-copy KIT history text (the only "50" hits in the delivered text are Gruda's 50th-minute goal, Q50's number, Q56's note, and Q150's number).
- Full text read: the exported `2026-w48-de-nl.text.md` (1,189 lines) read end to end — Dutch explanations throughout, 0 CJK characters, German frozen text intact, 150 exercises in order, answers cross-checked spot-wise (Q48 C Wirtz 2:0; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband middle visibly clear of the date (86px gap); P1 edition line fits at spacing 2.0; P1 band right 'EERSTE ADVENT · UEFA-AVOND' clear of the German title; P1 IN DIESER AUSGABE 'Inhoud' fits at 24; P4 shows the corrected "rund 70 deutsche Fans" sentence and the restored "Kopfball im Spiel" caption with the image/caption clear of the results table; P5 ADVENTSWÖRTER box title fits; P6 chart note ends well inside the page; P7 WERKZEUGKASTEN box title fits at 20 and the toolbox gloss and image credit clear of the Sätze divider; P8 F head 'WÖRTER PAAREN Paren' fits and keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-17)

First pre FAILED 8 gates (`nl/pre.log`); all fixed in `tr48_nl.py` via `fix_nl_tr.py` (all replacements asserted, measurements with the gates' own `svglib.text_w`, BOLD where gates use BOLD; script `nl/measure_nl_fix.py`):

- G1 topband middle overlaps date by 7.4px (verify.py OVERLAP assertion crash, which also killed the P8-floor gate): 'ELKE WEEK EEN NUMMER / HET DUITS DAT DUITSERS LEZEN' (ends 1453.1) → 'ELKE WEEK / HET DUITS VAN DE DUITSERS' (ends 1359.7, gaps 223px to VOL line / 86px to date; parallels it 'OGNI SETTIMANA / IL TEDESCO DEI TEDESCHI').
- G2 P1 edition line w=1813.3 > 1797 at spacing 4.0 (wrap audit): ED_SPACING_NL 4.0 → 2.0 (w=1691.3, margin 106px; it precedent 2.0). Full wording 'KERSTMARKTEN IN VOLLE GANG' kept.
- G3 P1 band right overlaps the 46pt German title (wrap audit: title ends 1275, right starts 1088; occlusion TEXTX 210×20.8px): the whole pair 'EERSTE ADVENT DEZE WEEK / EUROPESE AVONDEN' renders as ONE 27pt bold line (767px) → 'EERSTE ADVENT · UEFA-AVOND' (461.6px, starts 1393, gap 118px; es/it precedent '· UEFA' single-line form).
- G4 P8 F head 'Combineren' 440.9 > CW 422.5 (HEAD TOO WIDE): gloss → 'Paren' (364.4 @24pt; standard Dutch term for matching pairs).
- G5 boxtitle 'DER WERKZEUGKASTEN Werktuig' 438.9 > 400.5 @23: size 23→20 via LAYOUT (@21 400.8 still OVER by 0.3; @20 381.7 fits).
- G6 boxtitle 'IN DIESER AUSGABE In dit nummer' 458.4 > 400.5 @24: gloss → 'Inhoud' (373.2 @24pt; size kept).
- G7 P4 col3 ends 1154.49 > 1140 (table title at 1140): image 470→450, caption 670→650 via LAYOUT (fr precedent verbatim: fr col3 ended 1154.5 for the same reason; ends 1134.49 after the fix).
- G8 P6 ÜBUNGSDATEN note runs past the right page edge (occlusion EDGE: ink box ends x=2004.6 > 1950): parenthetical '(Deze cijfers zijn een oefenvoorbeeld van de redactie, geen echte enquête.)' → '(Oefencijfers, geen echte enquête.)' (line ends x=1650.0; it precedent).
- P8-floor gate failure was a knock-on of the verify.py crash (G1): the floor line never printed. Re-check on the re-run: floor True, P8 min 9.94pt.
- Second pre ALL GATES PASS — then the visual check caught a defect NO gate catches (see next item).
- CAPTION BUG (first render shipped P4 with NO caption text): the LAYOUT caption entry put a trailing `# ...` audit comment after `CW,` on the `cy3 = caption(...)` line — but the caption call spans lines and its string argument sits on that same line, so the comment swallowed the whole 'Kopfball im Spiel...' string. The render still showed the Foto credit line (it became the `fr` argument), so the page looked plausible and every gate passed (freeze only fails on ADDED strings; text.md export reads sources, not the SVG). Caught by the visual check (caption text absent under the P4 photo; SVG grep confirmed 0 hits). Fixed by moving the audit comment to its own line ABOVE the call (in `tr48_nl.py` LAYOUT_NL and in `fix_nl_tr.py`); re-transform + pre ALL GATES PASS, P4 col3 ends 1134.49, Kopfball present in the SVG (count 1), caption visible on the re-rendered card. RULE (also in FIX-LOG): never put a trailing `#` comment on a line that continues a multi-line call — audit comments go on their own line above the call, or after the call's closing paren. The same pattern exists in `fix_fr.py` (fr P4 caption) — fr's delivered P4 SVG also has 0 'Kopfball' hits (verified 2026-11-17); fr needs the same fix + rebuild — FLAGGED to the coordinator, not fixed here (fr is outside this edition's scope).
- NOTES NORMALIZATION (found in the full text read): tr48_nl.py translated the same Chinese note '(第N人称单数)' two ways — 6× '(Ne pers. enk.)' and 7× '(Ne pers. ev.)' — mixed inside one P8 answer key. Normalized all 6 'enk.' to 'ev.' via `fix_nl_notes.py` (majority form; standard Dutch abbreviation for enkelvoud, pairing with 'mv.'). 'ev.' is shorter, so the P8 keys flow only shrank. Diff of the rebuilt text.md vs the pre-fix text.md is exactly one line (line 1189, the P8 answers line) with only those 6 substitutions (`nl/text-before-notesfix.md` kept for the record).

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/es/it/pt/nl alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P4 col3 ends 1134.49 (bottom 1140) — the tightest geometry margin in this family (5.5px); if a future core change lengthens the P4 col3 (image/caption/Und Sie box), this is the first place to re-measure. P8 keys flow ends 2514.1 (bottom 2560) — 46px margin, same as fr.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
