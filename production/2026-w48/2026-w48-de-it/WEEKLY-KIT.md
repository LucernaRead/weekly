# WEEKLY-KIT — 2026-W48 · German fan-out, Italian reader edition

- Edition: `2026-w48-de-it` — German target text, Italian explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Italian-geometry fixes in §7 (all in the translation layer).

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

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `SETTIMANALE TEDESCO　VOL.5　PRIMO AVVENTO　MERCATINI NATALIZI` (letter-spacing 2.0); footer `Die Lucerna　SETTIMANALE TEDESCO VOL.5　Testo tedesco　Spiegazioni in italiano`; page line `Pagina N di 8`; gloss prefix `Nota — `; E-section instructions `Traduci in italiano` / `Traduci in tedesco`.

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
Each with Italian caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-it/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_it.py`, `transform48.py`, `build_edition48.py`, `fix_it_tr.py`, `it/` logs).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants). The `fix_it_tr.py` fixes live in `tr48_it.py` itself (§7) — no post-transform edition-source edit script is needed for it.
- Reproduce: `tools/venv/bin/python transform48.py it` → `build_edition48.py it pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-it-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py it post`. The edition dir was re-created from scratch (rm -rf + transform) for this redo against the fix6 core; the delivered files are from that single transform (pre ALL GATES PASS first try, then render + post).
- Render: lock `render.lock.d` held 17:41:45–~17:42 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 1,235 MB at lock grab (≥500 MB gate); print PDF written 17:42, web PDF 17:42.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-it.pdf` — 10,347,560 bytes, SHA-256 `5b5557a82049ecab5d7ea29aa38c4941d82d6f1a4f0d44caf50e6dea1bc857fd`, 8 pages, 1462.5 × 2025 pts
  - Web PDF: `Die-Lucerna-VOL5-de-it-web.pdf` — 1,507,615 bytes (< 7 MB), SHA-256 `c50c32fd55e2de2f99c89b1262f41c517f6ed5c1531c2df0cccf9773ee3678a0`, 8 pages, 51,411 text bytes
  - Text export: `2026-w48-de-it.text.md` — 50,686 bytes, SHA-256 `be42fd2e40b9888fb5a4bf14182baec81c6ef364170dd78e4ece0bd4e50ca400`, 48,985 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Italian, no ASCII double quotes): "Die Lucerna settimanale tedesco VOL.5: primo Avvento (29 novembre), vittoria 3-1 della Germania in Serbia e spareggio di Nations League contro i Paesi Bassi, 11ª giornata di Bundesliga, apertura dei mercatini natalizi di Dresda e Norimberga, bilancio federale 2027 e tassa sull'elettricità; testo tedesco, spiegazioni in italiano, livelli A2–B2, 150 esercizi sui temi della settimana."

## §6 Gates (final round — all green, logs in `scratch-fanout-de/it/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words; date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 572..1378, date line 1446..1862 — gaps **205px / 68px**, both positive, no overlap.
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2545.4 (bottom 2560) — fits with 15px margin; joined-para extra lines 96.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +50/−70 (CJK 208→18), p2 +46/−80 (236→17), p3 +57/−76 (235→16), p4 +36/−52 (182→15), p5 +52/−76 (220→16), p6 +47/−67 (250→17), p7 +82/−105 (463→23), p8 +178/−1066 (1502→24); added CJK characters: 0; added Latin strings 450. Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature ends 1003/1540; P3 col3 ends 1582.1/1608; P4 col3 ends 1125.5/1140; P5 col3 image ends 1731.4/1744; P6 col3 ends 1377.8/1740; P7 col3 ends 1508.5/1548; P7 image ends 1553.73 (core-identical, see §8); P8 battery ends col3 1397.1/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **51,411 bytes**, word multiset identical, raw normalised identical, raw byte-identical (50,351 bytes). Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`it/core_p8extract.json` vs `it/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → it `La prima domenica di Avvento è il 29 novembre.`; Q138 `各地圣诞市场都已开市。` → `I mercatini natalizi sono già aperti ovunque.`; Q139 `我点燃第一支蜡烛。` → `Accendo la prima candela.`; Q150 `开放题` → `Esercizio libero`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Italian translation "vor fast leeren Rängen = davanti a tribune quasi vuote" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-it.text.md` (1,189 lines) read end to end — Italian explanations throughout, 0 CJK characters, German frozen text intact, 150 exercises in order, answers cross-checked spot-wise (Q48 C Wirtz 2:0; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband middle visibly clear of the date (68px gap); P1 edition line fits; P1 IN DIESER AUSGABE box title fits at 22; P4 shows the corrected "rund 70 deutsche Fans" sentence with clean wrapping and the image/caption clear of the results table; P5 ADVENTSWÖRTER box title fits; P6 chart note ends well inside the page; P7 WERKZEUGKASTEN box title fits at 21 and the toolbox gloss and image credit clear of the Sätze divider; P8 F head fits and keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-17)

No new defects in this redo — pre passed ALL GATES PASS first try. The previous round's `fix_it_tr.py` fixes are already in `tr48_it.py` and were re-verified present against the fix6 core before the transform:

- Topband middle: 'UN NUMERO A SETTIMANA / IL TEDESCO CHE LEGGONO I TEDESCHI' (1028.0px, ended 1489, overlapped the date by 43px — the verify OVERLAP assertion crash also killed the P8-floor gate) → 'OGNI SETTIMANA / IL TEDESCO DEI TEDESCHI' (805.3px, ends 1377.7, gap 68px to date, 205px to VOL.5 line; parallels es/fr 'CHAQUE SEMAINE / L'ALLEMAND DES ALLEMANDS').
- Pre-fixed before the first transform (also in `tr48_it.py`): edition line 'MERCATINI NATALIZI IN PIENO SVOLGIMENTO' → 'MERCATINI NATALIZI' (2122.8 → 1588.3 @ spacing 2.0); band right 'PRIMO AVVENTO QUESTA SETTIMANA SERATE EUROPEE' (857.3px) → 'PRIMO AVVENTO · SERATA UEFA' (473.2px, gap 107px; es precedent NOCHE UEFA); P8 head 'A LÜCKENTEXT Testo con buchi' (433.3) → 'Buchi' (318.6); P6 chart note parenthetical → '(Dati di esempio, non un vero sondaggio.)' (was ending 2016.4, now 1762.4).
- P8 F head uses `Coppie` (short for WÖRTER PAAREN).
- NOCH EIN WORT uses `Un'altra parola`.
- LAYOUT_IT 2 entries: `DER WERKZEUGKASTEN　Attrezzi` 23→21 (@23 424.2px over box; @21 387.3px fits), `IN DIESER AUSGABE　Sommario` 24→22 (@24 409.3px over box; @22 375.2px fits).
- Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/es/it/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P8 keys flow ends 2545.4 (bottom 2560) — the tightest P8 margin in this family so far (15px); if a future core change lengthens the P8 answers, this is the first place to re-measure.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
