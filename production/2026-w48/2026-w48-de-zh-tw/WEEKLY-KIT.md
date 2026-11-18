# WEEKLY-KIT — 2026-W48 · German fan-out, Traditional-Chinese reader edition

- Edition: `2026-w48-de-zh-tw` — German target text, Traditional-Chinese explanations
- Week: Mon 2026-11-23 – Sun 2026-11-29 · VOL.5 · Press time: Mon 2026-11-16
- Lead story: **Erster Advent am Sonntag — die Märkte sind voll** (same as core)
- Status: COMPLETE — built, all gates green, 8/8 pages visually checked, 150/150 keys hand-checked against the core's live P8 output, zero findings. (Fix round 7, 2026-11-17 21:52–21:57 UTC: B-group proof defect #1 fixed — P8 person-note brackets normalized to full-width — full rebuild, all gates re-run green — see §7.)
- Built from the fix6 core `2026-w48-de-zh-cn` (frozen; print SHA `d5d92889528292b3e5f7da9717e03d0c380d09c12cf53dff023714fd696767e9`, 11,777,971 B) by explanation-layer translation only. German text, exercises, keys, images, facts and layout are the core's, unchanged, except the Traditional-Chinese-geometry fix in §7 (all in the translation layer). Simplified and Traditional Chinese are independent editions (mainland vs Taiwan/HK audiences); this edition is written in Traditional Chinese throughout — no Simplified leakage.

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

Pairing furniture (VOL.5): masthead `Die Lucerna`; edition line `德文週刊　VOL.5　第一主日　聖誕市集正旺` (letter-spacing 7.0); footer `Die Lucerna　德文週刊 VOL.5　德文文本　繁體中文解說`; page line `第 N 頁／共 8 頁`; gloss prefix `註 — `; E-section instructions `譯成繁體中文` / `譯成德文。`.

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
Each with Traditional-Chinese caption + printed credit. No new image sourced for this edition.

## §5 Build / reproduction

- Build dir: `~/workspace/weekly-git/production/2026-w48/2026-w48-de-zh-tw/` (build code + deliverables). Scratch: `~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-de/` (`tr48_zh_tw.py`, `transform48.py`, `build_edition48.py`, `fix_zh_tw_tr.py`, `fix_zh_tw_notes.py`, `zh-tw/` logs + measurement scripts).
- Method: whole core-de dir copied, explanation layer rewritten via `transform48.py` (W47 TR base + fresh W48 keys; 4 E-pairs for Q137–140; FOOTER; TYPEMAP/INSTRMAP; furniture constants). The `fix_zh_tw_tr.py` fix lives in `tr48_zh_tw.py` itself (§7) — no post-transform edition-source edit script is needed for zh-tw. `transform48.py` handles zh-tw with the TC CJK index; `NOTE_WRAP_ZH_TW = 'full'` (full-width parens + spaced · sep for keys). Note the table file is `tr48_zh_tw.py` (underscore), not `tr48_zh-tw.py`.
- Reproduce: `python3 fix_zh_tw_notes.py` (applies the §7 notes fix to `tr48_zh_tw.py`; idempotent guard: each of the 6 anchors must occur exactly once) → `tools/venv/bin/python transform48.py zh-tw` → `build_edition48.py zh-tw pre` → render under `render.lock.d` (`render.py`, then `~/workspace/weekly-git/tools/webpdf.py svg/ Die-Lucerna-VOL5-de-zh-tw-web.pdf` — `webpdf.py` lives in the repo-root `tools/`, not in the edition dir) → `build_edition48.py zh-tw post`. The edition dir was re-created from scratch (rm -rf + transform) for this build against the fix6 core; the delivered files are from the notes-fix transform (pre ALL GATES PASS first try, then render + post). The previous build's SHAs are superseded (§7).
- Render: lock `render.lock.d` held 21:55:47–21:57:00 UTC 2026-11-17 (owner.txt written at grab, removed before rmdir at release); available memory 2,228 MB at lock grab (≥500 MB gate); print PDF written 21:56, web PDF 21:56.
- Deliverables:
  - Print PDF: `Die-Lucerna-VOL5-de-zh-tw.pdf` — 11,841,210 bytes, SHA-256 `f917fb945e19d267083204f37d3f0054d96a23baa3c27ad6d11e124d9207f219`, 8 pages, 1462.5 × 2025 pts (larger than the ~10.3 MB Latin-script editions because the Noto Sans/Serif CJK TC fonts are embedded)
  - Web PDF: `Die-Lucerna-VOL5-de-zh-tw-web.pdf` — 1,950,441 bytes (< 7 MB), SHA-256 `0615a0299d25e0d2c3038c523da364ab5cbe6d09e6016129a5059c3da04384ba`, 8 pages, 50,919 text bytes
  - Text export: `2026-w48-de-zh-tw.text.md` — 50,169 bytes, SHA-256 `9c76af33bfa5e27001bd12516b6ccf146240fc2ad8245a81e9ce4f07a8dba716`, 42,627 chars, 593 entries, 150 exercises, 36 `### ` headings (exported from production sources in reading order, never from PDF)
  - `ABSTRACT.txt` (one line, Traditional Chinese, no ASCII double quotes): "Die Lucerna 德文週刊 VOL.5：第一主日將臨期（11 月 29 日）、德國 3:1 勝塞爾維亞與對荷蘭的歐國聯決戰、德甲第 11 輪、德勒斯登與紐倫堡聖誕市集開市、2027 年聯邦預算與電力稅之爭；德文文本、繁體中文解說，A2–B2 程度，本週話題 150 道練習。"

## §6 Gates (final round — all green, logs in `scratch-fanout-de/zh-tw/`)

- `verify.py` (verify.log): TOTAL 150; numbering continuous 1–150; SVGs byte-identical after re-run; SOP §1.1 style audit True; verbatim OK; forbidden terms all empty; P8 answers floor ≥ 9.75pt True; MUSTER label present, 87 words ("MUSTER　範文（87 詞）"); date checks 29 Nov+7=6 Dec, 25 Nov+2=27 Nov, 1 Dec+24=25 Dec all True. P1 topband (letter-spacing 1.7 included): VOL.5 line 88..367, middle line 699..1251, date line 1446..1862 — gaps **332px / 195px**, both positive, no overlap.
- `boxtitle48.py` (boxtitle.log): **15/15 titles fit** the 400.5px box budget (BOLD-measured; sizes read from the edition's own source). Fixed title: DER WERKZEUGKASTEN　工具箱 @22 384.1.
- `tools/boxtitle_check.py` (boxtitle-fix.log, boxtitle-fix/): 48 titles, 322 body lines, **1 DEFECT, 0 marginal** — the single DEFECT is P3 [TITLE] `WEIHNACHTEN IN DEUTSCHLAND` over +51.5px, whose SVG element is byte-identical to the fix6 core's own (x=1461.5, 24pt Newsreader bold; core run: same 1 DEFECT + 1 marginal P7 1.0px). It is the ruled-out core-identical STRADDLE observation item (ink spills past its beige box onto white paper, 36.5px short of the page edge, overlapping nothing); explicit DEFECT count excluding it is 0. The edition has 0 marginal (the core's P7 marginal does not occur here).
- `wrap_audit48.py` (wrap_audit.log): **0 violations** (band titles/subs, P1 edition line, P1 band pairs, P2 Rechnen note, P7 Sätze rows + clinic notes ≤ 2 lines).
- `measure_keys48.py` (measure_keys.log): P8 keys flow ends col 3 y=2379.2 (bottom 2560) — fits with 180.8px margin.
- `tools/occlusion_audit.py` (occlusion.log): **0 flags** (selftest OK: all 6 planted classes fired, clean controls silent).
- `tools/p8.py` (p8extract.log, p8compare.log): extract 150/150; compare vs live fix6 core: `status: CLEAN missing=[] extra_count=0 uncertain=[] keydiff=[137, 138, 139, 150]` (expected: E-section forward translations + Q150 open-task key).
- `tools/freeze.py` (freeze.log): diff exit 0; p1 +54/−46 (CJK 208→217), p2 +54/−48 (236→222), p3 +56/−51 (235→242), p4 +41/−36 (182→161), p5 +52/−47 (220→211), p6 +51/−44 (250→242), p7 +63/−67 (463→456), p8 +327/−320 (1502→1488); added CJK characters: 1330; added Latin strings 104. (For a CJK reader edition the added CJK is the explanation layer itself — the freeze gate allows it; the gate passed. The added-CJK count is small because the TC layer mostly replaces the SC core strings one-for-one rather than adding new ones.) Direct SHA-256: SVGs 8/8 identical after the verify re-run (freeze_direct.json).
- Chips: per page 10/15/18/15/18/18/12/35, total 141; P8 by level A2 22 / B1 13.
- Geometry (build.log): P3 col3 ends 1522.6/1608; P4 col3 ends 1125.49/1140 (no P4 image fix needed — the zh-tw Und Sie line is shorter than the other editions'); P5 col3 image ends 1702.4/1744; P6 col3 ends 1322.46/1740; P7 col3 ends 1508.5/1548; P7 image ends 1553.73 (core-identical, see §8); P8 battery ends col3 1397.09/1555; P8 image height 140; zero FLOW OVERFLOW / HEAD TOO WIDE.
- Web/print text layer: `pdftotext` default mode — both **50,919 bytes**, word multiset identical; `-raw` mode — both **49,868 bytes**, byte-identical. Both PDFs carry a real text layer; 8 pages each, 1462.5 × 2025 pts.
- P8 answers measured font size: PyMuPDF minimum span **9.94pt on BOTH print and web PDFs**. Above the 9.75pt floor; no page expansion needed.
- 150-key hand check: all 150 printed keys extracted from the live fix6 core P8 SVG (`core-de/svg/p8-uebungen.svg`, core print SHA `d5d928895282…`) and compared one by one with the edition P8 SVG (`zh-tw/core_p8extract.json` vs `zh-tw/p8extract.json`): **146/150 identical**, 4 value diffs, each read and verified as the correct E-section reader-language rendering — Q137 core `第一个将临期主日是 11 月 29 日。` → zh-tw `第一個將臨期主日是 11 月 29 日。` (Traditional script of the same sentence); Q138 `各地圣诞市场都已开市。` → `各地聖誕市集都已開市。` (市集 for market fair, Taiwan usage); Q139 `我点燃第一支蜡烛。` → `我點燃第一支蠟燭。`; Q150 `开放题` → `開放任務`. No copied `registry.json` was used as evidence. Cards (`cards/*.png`) verified as edition renders (all 8 SHA differ from core cards).
- D1 check (redo requirement): P4 German text reads "nur Kinder und rund 70 deutsche Fans" (inherited frozen from the fix6 core, content34.py:147); P7 toolbox gloss is the Traditional-Chinese translation "vor fast leeren Rängen = 在幾乎空蕩的看台前" (the TR key was updated to the fix6 Chinese source string "仅儿童与约 70 名德国球迷入场" — all 10 tr48 tables updated the same way, and `cjk_inventory.json` entry line 74 updated to match the new core); grep of the edition content sources, SVGs and text.md finds **0** residual "50 名德国球迷" / "50 deutsche Fans" (the only "50" hits are Gruda's 50th-minute goal, Q50's number, and Q113–115 note text; the single hit for the old string in the whole edition dir is the KIT §7 history prose quoting the pre-fix wording).
- Notes-fix verification (§7 defect): text.md line 1189 person notes **13/13 full-width** `（第N人稱單數）`, 0 half-width (grep count); P8 SVG text content likewise 13/13 full-width, 0 half-width, with all 6 fixed notes present (`schreibt`/`schaut`/`denkt … nach`/`öffne`/`machst`/`schaue`); whole-text.md half-width CJK paren census: only the 4 E-section instructions `(譯成繁體中文)×3 + (譯成德文。)×1` (lines 1115–1121, shared per-edition convention, intentionally half-width, untouched). Edition-vs-core text.md diff is identical to the pre-fix edition's diff except line 1189 — no other line changed.
- Full text read: the exported `2026-w48-de-zh-tw.text.md` (1,189 lines) read end to end — Traditional-Chinese explanations throughout (將臨期, 聖誕市集, 讀者來信, 寫作, 註解, 運動, 深入閱讀), German frozen text intact, 150 exercises in order, answers cross-checked (Q48 C Wirtz 2:0; Q56 früher, Wirtz 14th minute, Gruda 50th; Q82 Richtig with the note '孩子們給聖嬰或聖誕老人寫願望清單'; Q85 B 4+8=12; Q88 B 4+6+8=18; Q89 A 560,9 Milliarden Euro, note '5609 億歐元'; Q131 B Leipzig–Lens, Tuesday 24 Nov; Q140 model "Am 1. Dezember öffne ich das erste Türchen"; MUSTER carries "dem 24. November", 87 words). Person-abbreviation notes uniformly "（第N人稱單數）" (第一人稱/第二人稱/第三人稱). Zero findings. No Simplified leakage spotted.
- Full Traditional-Chinese check (OpenCC s2tw idempotence, venv `opencc`): text.md and all-8-SVG text each show exactly **1** differing character — `台` (U+53F0) → `臺` (U+81FA) in `看台` (P7 gloss `在幾乎空蕩的看台前`). Taiwan usage preference, not a Simplified character; **Simplified leakage 0**.
- Visual proofread: all 8 pages viewed one by one from the rendered print-PDF cards (`cards/p1-front.png` … `p8-uebungen.png`); **zero findings** (zero overflow, zero overlap, zero footer pressure). P1 topband visibly clear (332/195px gaps); P1 edition line fits; P4 shows the corrected "rund 70 deutsche Fans" sentence and the Kopfball photo WITH its caption text + credit, clear of the results table; P3 painting caption present; P5 Adventskalender image + caption present; P6 chart note on one line; P7 toolbox fits at 22, Lesesaal caption present; P8 heads fit, MUSTER 87 詞, keys end above the footer rule, Fußball 1905 caption present. P8 answers zoom-checked: Q113–116 `（第三人稱單數）` and Q145–149 `（第一人稱單數）`/`（第二人稱單數）` all render in full-width parens on the card.

## §7 Defects fixed (build rounds, 2026-11-17)

**Notes-fix round (fix round 7, 2026-11-17 21:52–21:57 UTC; B-group proof defect #1, minor/cosmetic):** P8 answer-key person notes mixed half- and full-width parens — 6 of 13 keys used `(第N人稱單數)` (Q116 `schreibt`, Q117 `schaut`, Q120 `denkt … nach`, Q145 `öffne`, Q146 `machst`, Q147 `schaue`) while 7 used `（第N人稱單數）`, violating this edition's own NOTE_WRAP='full'. Source: the 6 half-width values in `tr48_zh_tw.py` TR (lines 80/124/156/157/158/178); the other 7 values in the same table and all 7 in `fresh_zh_tw.py` were already full-width. Fix in `fix_zh_tw_notes.py` (6 asserted value replacements, each exactly once, no space before the full-width paren — matching the core form `schreibt（第三人称单数）`); census before the fix confirmed these 6 were the only half-width CJK paren groups in rendered content (the other half-width groups are the 4 E-section instructions, tuple syntax on TYPEMAP/INSTRMAP lines, and LAYOUT code — all untouched). Rebuild: rm -rf + transform48 zh-tw (TRANSFORM48 OK) + pre ALL GATES PASS first try + render + post GATE FAILURES: none. New deliverables in §5; superseded SHAs (print `401690c7b2439dbc072cfaced051545d6fec4e6b9c2f4d577e8dab68f1402a57`, web `4bd23faaab68d84ae602f37554ab86b93ae4ba5c6065d12c47d03c5b2568272e`, text `66beb8916665c2df5d81ba4f72279fc27c34e7347574ffc03f016ff3df6d7cda`) kept only in this history record. Side effects of the fix, all expected and measured: text.md +18 bytes (12 paren chars × +2 bytes UTF-8, minus 6 removed spaces) / −6 chars; P8 keys flow 2394.9 → 2379.2; freeze p8 +348/−328 → +327/−320, added Latin 111 → 104, added CJK still 1330; print PDF −59 bytes, web PDF −49 bytes; print/web text layers 50,892 → 50,919 bytes (default) / 49,868 raw (re-measured 2026-11-18; the 49,839 in this record was a transcription error). Core SHA unchanged after the fix.

First pre FAILED 1 gate (zh-tw/pre.log); fix in `fix_zh_tw_tr.py` (LAYOUT_ZH_TW only, no TR changes; measured with the gates' own `text_w`, BOLD; LAYOUT anchor verified by simulating transform48's replace + compiling, nl lesson):

- Boxtitles 14/15 (BOLD, budget 400.5): DER WERKZEUGKASTEN　工具箱 401.5 @23 → 22 (384.1). Gloss kept. (Same 1.0px over as ja; ja precedent.)
- Everything else passed the first pre: P4 col3 1125.49 (no image fix needed — the zh-tw Und Sie line is shorter), P7 col3 1508.5, wrap 0 violations, occlusion 0, keys flow 2394.9.

Second pre ALL GATES PASS (zh-tw/pre2.log); render + post clean. No further fixes needed.

Redo-start shared fix (D1 table keys): all 10 `tr48_*.py` line-26 keys updated from the old core gloss string ("仅儿童与 50 名德国球迷入场") to the fix6 string ("仅儿童与约 70 名德国球迷入场"); the translated values are unchanged (they never rendered the fan count). `cjk_inventory.json` line-74 entry updated to the fix6 string the same way, so the transform coverage check passes against the new core. Verified: transform `TRANSFORM48 OK`, residual CJK scan clean, 0 old-key residual across all 10 tables.

## §8 Honest shortfalls

- Same as core §8 (no real reader letters by press time; 16/20–22/24–26 Nov events are previews/fixtures at press time; P6 chart is labelled ÜBUNGSDATEN practice data).
- P8 answers at **9.94pt** — above the 9.75pt floor; no page expansion needed.
- P8 exercise stems at 15.375pt (20.5 SVG units) — the SOP §1.1 concession step 3 allows P8 stems to drop to 15.4pt; P1–P7 stems are at the full 16.5pt ladder floor (inherited W47 D1 fix).
- P8 cloze passage and dialogue passage at 14.625pt, option rows at 13.875pt — below the P8 15.4pt concession value; inherited structure (W47 §8 O1, pending coordinator's joint ruling).
- §1.1 text gap shared with the accepted W46-FR edition: no drop cap on the P1 lead first paragraph (SOP §1.1 asks for one; the 33/33 zero-findings FR edition has none). Flagged here for the coordinator rather than unilaterally rebuilding P1's flow.
- P7 image/caption flow-end 1553.73 (build.log `P7 image ends`) — CONSIDERED, NOT A DEFECT, NOT FIXED: identical to the finalized core (image 125, caption +130, A2 flow ended 1310.28 in core/en/es/pt alike; the core itself fixed 145→125 for this in its round 1). The 1553.73 is the flow y after the caption, not ink: the caption's last ink line (`Foto: Carol M. Highsmith — public domain`) sits at baseline 1533.6, ink bottom ≈1538, while the Sätze divider rule is at y=1548 and the Sätze heading baseline at 1588 (glyph top ≈1560) — real ink gaps of ~10px / ~22px, measured in `p7-sprache.svg` and confirmed on the rendered card; the SOP canonical occlusion audit (incl. LINEX line-crossing check) reports 0 flags.
- P4 col3 ends 1125.49 (limit 1140) — the most comfortable P4 margin in the family (14.5px; the zh-tw Und Sie line is shorter). Keys flow margin 180.8px is the most comfortable in the family.
- Print PDF is 11,841,210 B (vs ~10.3 MB for the Latin-script editions) because the Noto Sans/Serif CJK TC fonts are embedded; the web PDF is 1,950,441 B (< 7 MB). No action — expected for a CJK reader edition.
- zh-tw `台` / `臺` Taiwan usage preference (`看台`, P7 gloss): s2tw idempotence shows this single character; Simplified leakage 0. Observation, not a defect (same finding as the B-group proof).

## §9 VOL.6 promises

Same as core §9 (Sun 6 Dec: Nikolaus Day + 2nd Advent; Bundesliga MD12; Champions League MD6, 8–9 Dec).
