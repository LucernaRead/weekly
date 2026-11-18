# WEEKLY-KIT — 2026-W48 · German fan-out, Korean reader edition

- Edition: `2026-w48-de-ko` — German target text, Korean explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Korean-geometry fixes in §7 (all in the translation layer).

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

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `독일어 주간　VOL.5　대림절 첫 주일　크리스마스 시장이 한창` (letter-spacing 7.0); footer `Die Lucerna　독일어 주간 VOL.5　독일어 텍스트　한국어 설명`; page line `N / 8쪽`; gloss prefix `주 — `; E-section instructions `한국어로 번역하세요` / `독일어로 번역하세요`.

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
Each with Korean caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-ko/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_ko.py`, `transform48.py`, `build_edition48.py`, `fix_ko_tr.py`, `ko/` logs + measurement scripts).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants). The `fix_ko_tr.py` fixes live in `tr48_ko.py` itself (§7) — no post-transform edition-source edit script is needed for ko. `transform48.py` handles ko with the SC CJK index (ko keeps SC per W46 precedent); `NOTE_WRAP_KO = 'full'` (full-width parens + spaced · sep for keys).
- Reproduce: `tools/venv/bin/python transform48.py ko` → `build_edition48.py ko pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-ko-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py ko post`. The edition dir was re-created from scratch (rm -rf + transform) for this build against the fix6 core; the delivered files are from the second transform (pre2 ALL GATES PASS, then render + post). The first transform/pre failed 2 gates (see §7) and is superseded.
- Render: lock `render.lock.d` held 20:25:12–20:26:00 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 825 MB at lock grab (≥500 MB gate). The render had been blocked on the memory gate since 20:04 UTC (available 324–512 MB; one earlier lock grab at 20:04:07 was released immediately when the post-grab read was 432 MB < 500 MB; a 110 s tight poll found no window, 388–453 MB). Print PDF written 20:25, web PDF 20:25.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-ko.pdf` — 11,924,310 bytes, SHA-256 `3e4ab6185be3c83b2a5ee666773b3dd0087b46dde5ee7d924dc3de43096d5117`, 8 pages, 1462.5 × 2025 pts (larger than the ~10.3 MB Latin-script editions because the Noto Sans/Serif CJK SC fonts are embedded — ko keeps SC per W46 precedent)
  - Web PDF: `Die-Lucerna-VOL5-de-ko-web.pdf` — 1,758,626 bytes (< 7 MB), SHA-256 `7ad9e23db18ce3b143df424130dd9648f3e9d0778e33f1905150defb9d916ebd`, 8 pages, 53,906 text bytes
  - Text export: `2026-w48-de-ko.text.md` — 53,149 bytes, SHA-256 `bc81b79e53bdd99ccc3e41fa31582bee81a3c95cc3669d0caa34cae7ad7b0198`, 44,206 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Korean, no ASCII double quotes): "Die Lucerna 독일어 주간 VOL.5: 대림절 첫 주일(11월 29일), 독일의 세르비아전 3대1 승리와 네덜란드와의 네이션스리그 결전, 분데스리가 11라운드, 드레스덴과 뉘른베르크 크리스마스 시장 개장, 2027년 연방 예산과 전기세 논쟁. 독일어 텍스트, 한국어 설명, A2~B2 수준, 이번 주 화제의 150문제."

## §6 Gates (final round — all green, logs in `scratch-fanout-de/ko/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words ("MUSTER　모범 글(87단어)"); date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 701..1249, date line 1446..1862 — gaps **334px / 197px**, both positive, no overlap (widest topband gaps in the family — the Korean middle string is short).
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source). Fixed titles: DER WERKZEUGKASTEN　도구 상자 @21 385.8; IN DIESER AUSGABE　이번 호 내용 @22 375.5; Fragen title 이번 주의 다섯 가지 질문　Die Fragen der Woche @18 384.1 (non-bold — the gate measures it non-bold).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2441.8 (bottom 2560) — fits with 118.2px margin.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +166/−55 (CJK 208→240), p2 +175/−64 (236→280), p3 +171/−59 (235→331), p4 +119/−41 (182→206), p5 +148/−56 (220→257), p6 +186/−53 (250→282), p7 +402/−85 (463→569), p8 +1140/−541 (1502→1772); added CJK characters: 3490; added Latin strings 152. (For a Hangul reader edition the added CJK is the Korean explanation layer itself — the freeze gate counts Hangul syllables as CJK and allows it; the gate passed.) Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P3 col3 ends 1582.13/1608; P4 col3 ends 1134.49/1140; P5 col3 image ends 1702.4/1744; P6 col3 ends 1350.15/1740; P7 col3 ends 1536.5/1548; P7 image ends 1553.73 (core-identical, see §8); P8 battery ends col3 1397.09/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — raw normalised identical, raw byte-identical. Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`ko/core_p8extract.json` vs `ko/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → ko `대림절 첫 주일은 11월 29일이에요.`; Q138 `各地圣诞市场都已开市。` → `곳곳의 크리스마스 시장이 이미 문을 열었어요.`; Q139 `我点燃第一支蜡烛。` → `저는 첫 번째 촛불을 켜요.`; Q150 `开放题` → `자유 과제`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards). NOTE: `p8.py extract` drops spaces at span boundaries — it reports Q138 as '곳곳의크리스마스 시장이...' and Q139 as '저는 첫번째 촛불을...', but the text.md and the SVG spans carry the spaces ('곳곳의 크리스마스', '첫 번째'); extractor limitation, not a content defect (same class as ru's wrapped-key truncation artifact).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Korean translation "vor fast leeren Rängen = 거의 빈 관중석 앞에서" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-ko.text.md` (1,189 lines) read end to end — Korean explanations throughout, German frozen text intact, 150 exercises in order, answers cross-checked (Q48 C Wirtz 2:0; Q56 früher, Wirtz 14th minute, Gruda 50th; Q82 Richtig with the note '아이들은 아기 예수나 산타클로스에게 소원 목록을 써요'; Q85 B 4+8=12; Q88 B 4+6+8=18; Q89 A 560,9 Milliarden Euro, note '5,609억 유로'; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Person-abbreviation notes uniformly "(N인칭 단수)" (1인칭/2인칭/3인칭). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband visibly clear (334/197px gaps); P1 edition line fits; P4 shows the corrected "rund 70 deutsche Fans" sentence and the Kopfball photo WITH its caption text + credit, clear of the results table; P3 painting caption present; P5 Adventskalender image + caption present; P6 chart note on one line; P7 toolbox fits at 21, Lesesaal caption present; P8 heads fit, MUSTER 87단어, keys end above the footer rule, Fußball 1905 caption present.

## §7 Defects fixed (build rounds, 2026-11-17)

First pre FAILED 2 gates (ko/pre.log); fixes in `fix_ko_tr.py` (LAYOUT_KO only, no TR changes; all measured with the gates' own `text_w`, BOLD where gates use BOLD; LAYOUT anchors verified by simulating transform48's replace + compiling, nl lesson):

- P4 col3 1154.49 > 1140 (over 14.49): image 470→450 + caption 670→650 via LAYOUT (fr/nl/ru/ja precedent; saves 20). Ends 1134.49. The caption LAYOUT entry carries NO trailing `#` comment — the caption string sits on the same line as the call, and a comment there would eat it (the fr caption bug).
- Boxtitles 12/15 (BOLD, budget 400.5): DER WERKZEUGKASTEN　도구 상자 422.5 @23 → 21 (385.8; @22 is 404.2, still OVER by 3.7 — do not stop at 22); IN DIESER AUSGABE　이번 호 내용 409.6 @24 → 22 (375.5); Fragen title 이번 주의 다섯 가지 질문　Die Fragen der Woche 405.3 @19 → 18 (384.1, NON-bold — the gate measures it non-bold, 405.3 matches text_w bold=False exactly). Glosses kept.
- Everything else passed the first pre: P7 col3 1536.5, P5 image 1702.4, P6 1350.15, wrap 0 violations, occlusion 0.

Second pre ALL GATES PASS (ko/pre2.log); render + post clean. No further fixes needed. Render was then blocked ~21 min on the memory gate (see §5) — no content change; the pre2-passed edition dir was rendered as-is.

Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/es/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P4 col3 ends 1134.49 (limit 1140) — the tightest geometry margin in the family (5.5px, shared with fr/nl/ru/ja). If a future core change lengthens the P4 Und Sie line, this is the first place to re-measure. Keys flow margin 118.2px is comfortable.
- Print PDF is 11,924,310 B (vs ~10.3 MB for the Latin-script editions) because the Noto Sans/Serif CJK SC fonts are embedded (ko keeps SC per W46 precedent); the web PDF is 1,758,626 B (< 7 MB). No action — expected for a Hangul reader edition.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
