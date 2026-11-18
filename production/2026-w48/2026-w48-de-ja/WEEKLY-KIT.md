# WEEKLY-KIT — 2026-W48 · German fan-out, Japanese reader edition

- Edition: `2026-w48-de-ja` — German target text, Japanese explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings.
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Japanese-geometry fixes in §7 (all in the translation layer).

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

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `ドイツ語週刊　VOL.5　待降節第1主日　クリスマス市は真っ盛り` (letter-spacing 7.0); footer `Die Lucerna　ドイツ語週刊 VOL.5　ドイツ語テキスト　日本語解説`; page line `N / 8 ページ`; gloss prefix `注 — `; E-section instructions `日本語に訳しなさい` / `ドイツ語に訳しなさい`.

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
Each with Japanese caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-ja/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_ja.py`, `transform48.py`, `build_edition48.py`, `fix_ja_tr.py`, `ja/` logs + measurement scripts).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants). The `fix_ja_tr.py` fixes live in `tr48_ja.py` itself (§7) — no post-transform edition-source edit script is needed for ja. `transform48.py` handles ja with the JP CJK index; `NOTE_WRAP_JA = 'full'` (full-width parens + spaced · sep for keys).
- Reproduce: `tools/venv/bin/python transform48.py ja` → `build_edition48.py ja pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-ja-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py ja post`. The edition dir was re-created from scratch (rm -rf + transform) for this build against the fix6 core; the delivered files are from the second transform (pre2 ALL GATES PASS, then render + post). The first transform/pre failed 6 gates (see §7) and is superseded.
- Render: lock `render.lock.d` held 19:49:52–19:51:20 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 544 MB at lock grab (≥500 MB gate); print PDF written 19:50, web PDF 19:51.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-ja.pdf` — 15,954,485 bytes, SHA-256 `5049ca05fc6cefa4e5419292cf8f5957e7e1a8d1d120eb3320a538080ea18bb9`, 8 pages, 1462.5 × 2025 pts (larger than the ~10.3 MB Latin-script editions because the Noto Sans/Serif CJK JP fonts are embedded)
  - Web PDF: `Die-Lucerna-VOL5-de-ja-web.pdf` — 1,941,230 bytes (< 7 MB), SHA-256 `e012714c3609374769c78467abe813c0e8398f4df118e6b69e510311e9386335`, 8 pages, 54,064 text bytes
  - Text export: `2026-w48-de-ja.text.md` — 53,207 bytes, SHA-256 `2b01ab772b5bf9b9ff302f24be8dcfe98cb4f127fff4fb43addecbc36d6fab4e`, 43,547 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Japanese, no ASCII double quotes): "Die Lucerna ドイツ語週刊 VOL.5：待降節第1主日（11月29日）、ドイツのセルビア戦3対1の勝利とオランダとのネーションズリーグ決戦、ブンデスリーガ第11節、ドレスデンとニュルンベルクのクリスマス市開場、2027年連邦予算と電気税をめぐる論争。ドイツ語テキスト、日本語解説、A2～B2レベル、今週の話題の150問。"

## §6 Gates (final round — all green, logs in `scratch-fanout-de/ja/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words ("MUSTER　模範文 (87語)"); date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 680..1270, date line 1446..1862 — gaps **313px / 176px**, both positive, no overlap (widest topband gaps in the family — the Japanese middle string is short).
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2529.8 (bottom 2560) — fits with 30.2px margin.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +67/−57 (CJK 208→287), p2 +65/−66 (236→324), p3 +61/−59 (235→375), p4 +41/−41 (182→239), p5 +61/−58 (220→307), p6 +53/−52 (250→322), p7 +93/−84 (463→576), p8 +574/−589 (1502→1902); added CJK characters: 3272; added Latin strings 145. (For a CJK reader edition the added CJK is the Japanese explanation layer itself — the freeze gate allows it; the gate passed.) Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P2-feature flow end 1003/1540; P3 col3 ends 1582.13/1608; P4 col3 ends 1134.49/1140; P5 col3 image ends 1731.4/1744; P6 col3 ends 1350.15/1740; P7 col3 ends 1508.5/1548; P7 image ends 1553.73 (core-identical, see §8); P8 battery ends col3 1397.09/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — raw normalised identical, raw byte-identical (53,014 bytes each). Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`ja/core_p8extract.json` vs `ja/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → ja `待降節の最初の主日は11月29日だ。`; Q138 `各地圣诞市场都已开市。` → `各地のクリスマス市はもう開いている。`; Q139 `我点燃第一支蜡烛。` → `私は最初のろうそくに火をつける。`; Q150 `开放题` → `自由課題`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards). NOTE: the p8extract values for Q137/Q139/Q150 are the full sentences (no truncation artifact here, unlike ru).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Japanese translation "vor fast leeren Rängen = ほぼ空席の観客席の前で" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the whole edition dir finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text).
- Full text read: the exported `2026-w48-de-ja.text.md` (1,189 lines) read end to end — Japanese explanations throughout, German frozen text intact, 150 exercises in order, answers cross-checked (Q48 C Wirtz 2:0; Q56 früher, Wirtz 14th minute, Gruda 50th; Q82 Richtig with the shortened note; Q85 B 4+8=12; Q88 B 4+6+8=18; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Zero findings.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband visibly clear (313/176px gaps); P1 edition line fits; P4 shows the corrected "rund 70 deutsche Fans" sentence and the Kopfball photo WITH its caption text + credit, clear of the results table; P3 painting caption present; P5 Adventskalender image + caption present; P6 chart note on one line; P7 toolbox/disclosure/NOCH EIN WORT boxes fit at 22pt, Lesesaal caption present; P8 heads fit, MUSTER 87語, keys end above the footer rule, Fußball 1905 caption present.

## §7 Defects fixed (build rounds, 2026-11-17)

First pre FAILED 6 gates (ja/pre.log); fixes in `fix_ja_tr.py` (all measured with the gates' own `text_w`/`wrap`, BOLD where gates use BOLD; LAYOUT anchors re-verified by simulating transform48's replace + compiling, nl lesson):

- P4 col3 1154.49 > 1140 (over 14.49): image 470→450 + caption 670→650 via LAYOUT (fr/nl/ru precedent; saves 20). Ends 1134.49. The caption LAYOUT entry carries NO trailing `#` comment — the caption string sits on the same line as the call, and a comment there would eat it (the fr caption bug).
- P7 col3 1564.5 > 1548 (over 16.5): disclosure (TR) 5→3 lines: '編集部の例：締め切りまでに手紙は届かなかった。作品を送ってください。VOL.6に掲載します！' (saves ~55). Ends 1508.5. This also clears the P7 LINEX flag (the Sätze divider at 1548 was crossed by the NOCH EIN WORT gloss tail '節のリース。').
- Boxtitles 12/15 (BOLD, budget 400.5): ADVENTSWÖRTER 411.9 @24 → 22 (377.6); DER WERKZEUGKASTEN 401.5 @23 → 22 (384.1); IN DIESER AUSGABE 408.0 @24 → 22 (374.0). Glosses kept.
- Wrap audit 1 violation: P2 Rechnen note 3 lines (limit 2; 20pt sans, width 795): shortened to 2 lines keeping all facts (first Advent Nov 29, markets open, Totensonntag over, Friday evening, Christkind prologue 17:30): '注意：待降節第1主日（11月29日）は市場が開いている——死者の日曜日は過ぎた。金曜の夜に行こう。17時30分にキリストの子がプロローグを述べる。'
- Occlusion TEXTX on P8: Q82 key note '（子どもたちはキリストの子やサンタクロースに願い事リストを書く）' renders as one unbreakable line ~468px wide in a 422.5px key column (text_w 489.4 with the '82. ' prefix), colliding with col4's '勝利）' by 16.8px. Shortened サンタクロース → サンタ (saves 4 chars ~53px; entry ~416px, margin ~6.5px; 'リスト' kept — the German Wunschzettel). No other key line collides (occlusion found exactly this one). Keys flow ends unchanged at 2529.8.

Second pre ALL GATES PASS (ja/pre2.log); render + post clean. No further fixes needed.

Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/es/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P4 col3 ends 1134.49 (limit 1140) — the tightest geometry margin in the family (5.5px, shared with nl/ru). If a future core change lengthens the P4 Und Sie line, this is the first place to re-measure. Keys flow margin 30.2px is the second-tightest; the Q82 note shortening (§7) is the reason it fits — if the note is ever re-translated longer, re-measure the P8 TEXTX overlap, not just the flow end.
- Print PDF is 15,954,485 B (vs ~10.3 MB for the Latin-script editions) because the Noto Sans/Serif CJK JP fonts are embedded; the web PDF is 1,941,230 B (< 7 MB). No action — expected for a CJK reader edition.

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
