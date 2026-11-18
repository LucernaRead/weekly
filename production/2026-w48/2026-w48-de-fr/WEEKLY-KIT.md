# WEEKLY-KIT — 2026-W48 · German fan-out, French reader edition

- Edition: `2026-w48-de-fr` — German target text, French explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings. (Rebuilt 2026-11-17 ~20:41–20:42 UTC after the P4 caption bug was found in the first redo build — see §7.)
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the French-geometry fixes in §7 (all in the translation layer / edition sources).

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
| P8 | Schluss test + Schreiben (MUSTER 87 mots) + all answers | mixed | 38 |

Levels: A2 69 / B1 67 / B2 14 (verify.py). Types: same as core (单选 52 / 完成句子 41 / 句型转换 11 / 判断对错 8 / 完形填空 8 / 造句 8 / 词汇配对 12 / 翻译 4 / 对话补全 5 / 写作 1).

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `HEBDO ALLEMAND　VOL.5　PREMIER AVENT　MARCHÉS DE NOËL EN PLEINE SAISON` (letter-spacing 1.7); band right `PREMIER AVENT · SOIRÉE EURO`; footer `Die Lucerna　HEBDO ALLEMAND VOL.5　Texte allemand　Explications en français`; page line `Page N sur 8`; gloss prefix `Note — `; E-section instructions `Traduisez en français` / `Traduisez en allemand`.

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
Each with French caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-fr/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_fr.py`, `transform48.py`, `build_edition48.py`, `fix_fr.py`, `fr/` logs).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants), then the 8 edition-source geometry fixes in `fix_fr.py` applied to the transformed copy (§7). `LAYOUT_FR` is empty — all fr geometry fixes live in `fix_fr.py`.
- Reproduce: `tools/venv/bin/python transform48.py fr` → `python3 fix_fr.py` → `build_edition48.py fr pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-fr-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py fr post`. The edition dir was re-created from scratch (rm -rf + transform) for this redo against the fix6 core, and re-created AGAIN for the caption-bug rebuild (§7); the delivered files are from the rebuild's single transform (pre2 ALL GATES PASS, then render + post).
- Render (rebuild): lock `render.lock.d` held 20:41:52–20:42:38 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 544 MB at lock grab (≥500 MB gate — tight; the ko render 20:04–20:25 the same evening was blocked below the gate); print PDF written 20:42, web PDF 20:42.
- Deliverables (rebuild — supersedes the defective first-redo files, print `8be78701…`, web `d7d28734…`, text `7e1c3d4a…`):
  - Print PDF: `Die-Lucerna-VOL5-de-fr.pdf` — 10,351,295 bytes, SHA-256 `0cb0167b0e6770f7d9a50957567cb142af51cca8c39e3019fe7653008723fc01`, 8 pages, 1462.5 × 2025 pts
  - Web PDF: `Die-Lucerna-VOL5-de-fr-web.pdf` — 1,511,336 bytes (< 7 MB), SHA-256 `f753ecbbdc1769a5ab20525b20472bec73fd12fa69cc5b10feb2951b291e85d4`, 8 pages, 51,914 text bytes
  - Text export: `2026-w48-de-fr.text.md` — 51,193 bytes, SHA-256 `dd4f5d65d63ae4d8850e42d7111ac6f00a58bbebe2e6c01f81f6be003ceb2ffe`, 49,253 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, French, no ASCII double quotes): "Die Lucerna hebdo allemand VOL.5 : premier Avent (29 novembre), victoire 3-1 de l'Allemagne en Serbie et match décisif de Ligue des nations contre les Pays-Bas, 11e journée de Bundesliga, ouverture des marchés de Noël de Dresde et Nuremberg, budget fédéral 2027 et taxe sur l'électricité ; texte allemand, explications en français, niveaux A2–B2, 150 exercices sur les thèmes de la semaine."

## §6 Gates (final round — rebuild, all green, logs in `scratch-fanout-de/fr/` — `pre2.log`, `post2.log`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words; P6 chart bars 240/360/480. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 551..1399, date line 1446..1862 — gaps **184px / 47px**, both positive, no overlap.
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2514.1 (bottom 2560) — fits with 45.9px margin.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +50/−70 (CJK 208→18), p2 +49/−80 (236→17), p3 +56/−76 (235→16), p4 +39/−52 (182→15), p5 +52/−76 (220→16), p6 +48/−67 (250→17), p7 +84/−105 (463→23), p8 +176/−1064 (1502→24); added CJK characters: 0; added Latin strings 456. Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature ends 1003/1540; P3 col3 ends 1582.1/1608; P4 col3 ends 1134.49/1140; P5 col3 image ends 1731.4/1744; P6 col3 ends 1377.8/1740; P7 col3 ends 1508.5/1548; P7 image ends **1547.73** (fr-only: image resized 125→119, see §7 — the family-standard 1553.73 does not apply here); P8 battery ends col3 1397.1/1555; P8 image ends 1620.9; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **51,914 bytes**, word multiset identical, raw normalised identical, raw byte-identical. Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`fr/core_p8extract.json` vs `fr/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → fr `Le premier dimanche de l'Avent est le 29 novembre.`; Q138 `各地圣诞市场都已开市。` → `Les marchés de Noël sont déjà ouverts partout.`; Q139 `我点燃第一支蜡烛。` → `J'allume la première bougie.`; Q150 `开放题` → `Exercice libre`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the French translation "vor fast leeren Rängen = devant des tribunes presque vides" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-fr.text.md` (1,189 lines) read end to end — French explanations throughout, 0 CJK characters, German frozen text intact, 150 exercises in order, answers cross-checked spot-wise (Q48 C Wirtz 2:0; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 mots; P4 caption now present in the export: "Kopfball im Spiel: So sieht ein Duell in der Luft aus — um jeden Ball wird gekämpft. Heute Abend spielt die Nationalelf in Berlin gegen die Niederlande. (Seite 4)"). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband middle visibly clear of the date (47px gap); P1 edition line fits; P4 shows the corrected "rund 70 deutsche Fans" sentence with clean wrapping, the Kopfball photo with its full caption + Foto credit, and the image/caption clear of the results table; P5 ADVENTSWÖRTER box title fits; P6 chart note ends well inside the page; P7 toolbox gloss and image credit clear of the Sätze divider; P8 keys end above the footer rule.

## §7 Defects fixed (build rounds, 2026-11-17)

- **P4 caption bug — found in the first redo build, fixed by full rebuild (2026-11-17 ~20:40 UTC).** Root cause: `fix_fr.py`'s P4 caption sub replaced `cy3 = caption(p, bx, 670, CW,` with `cy3 = caption(p, bx, 650, CW,  # W48 fr: caption 670 -> 650 ...` — a trailing `#` audit comment on a line that continues a multi-line call, whose caption string sits on that same line. The comment ate the whole "Kopfball im Spiel: …" string; the render still showed the Foto credit line (it became the `fr` argument), so the page looked plausible and EVERY gate passed (freeze only fails on ADDED strings; text.md export reads sources, not the SVG). Caught by the visual check during the nl round (caption text absent under the P4 photo; SVG grep confirmed 0 hits). This is the same defect class as the nl caption bug found the same day (same pattern in `tr48_nl.py` LAYOUT_NL). Fix: the audit comment moved to its own line ABOVE the call in `fix_fr.py` (with a warning comment recording the rule); the other 7 `fix_fr.py` subs were re-checked — all other trailing comments sit after a call's closing paren on a single-line call and are safe. Rebuild: rm -rf + transform + fix_fr.py (8/8 patches) + pre2 ALL GATES PASS + render + post GATE FAILURES: none + full re-verify (captions grep Kopfball 1, 150-key check 146/150, visual 8/8, full text read 1,189 lines). RULE (in FIX-LOG): never put a trailing `#` comment on a line that continues a multi-line call — audit comments go on their own line above the call, or after the call's closing paren. The first-redo deliverables (print `8be78701…`, web `d7d28734…`, text `7e1c3d4a…`) are superseded and kept only in this history record.
- First-redo pre passed ALL GATES PASS (the caption bug is invisible to every gate). The 8 `fix_fr.py` geometry fixes, all re-verified present against the fix6 core before the transform:
  - IN DIESER AUSGABE　Sommaire 24 → 22 (W47 fr D5 precedent: @24 407.5px over box; @22 373.5px fits).
  - Fragen subtitle "Les grandes questions　Die Fragen der Woche" 19 → 18 (W47 fr fix: @19 405.3px over; @18 fits).
  - P8 F head "F　WÖRTER PAAREN　Associations" 24 → 22 (W47 fr fix3b/D5: @24 444.5px > column 422.5px; @22 407.5px fits).
  - P4 col3: image 470 → 450 + caption 670 → 650 (col3 ended 1154.5, past the 1140 table title; ends 1134.49 after the fix).
  - DER WERKZEUGKASTEN　Outils 23 → 22 (@23 401.7px ran 1.2px past the box; @22 fits 400.5).
  - P7 image 125 → 119, caption 130 → 124 (caption ended 1553.7, past the 1548 Satze rule; P7 image now ends 1547.73).
- Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1547.73 (build.log `P7 image ends`) — fr-only geometry: image resized 125→119 + caption 130→124 by `fix_fr.py` (caption must clear the 1548 Satze rule); the family-standard 1553.73 core value does not apply to fr. The 1547.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits below it, ink clear of the Sätze divider; the SOP canonical occlusion audit reports 0 flags.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
