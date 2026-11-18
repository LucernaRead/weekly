# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands, Spanish reader, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: fan-out build dir `production/2026-w48/2026-w48-nl-es/`; slug `2026-w48-nl-es` (Dutch text, Spanish explanations). Built from the frozen core `production/2026-w48/core-nl/` (slug `2026-w48-nl-zh-cn`, print SHA `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`, verified before building); Dutch target text, facts and answer keys unchanged — only the explanation layer was rewritten in Spanish. Core proofread: one full round, zero issues (`hidden_files/w48/scratch-proof-nl/PROOFREAD-REPORT.md`).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text and Spanish explanations. Masthead `De Lucerna`. Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　VOL.5　TEXTO EN NEERLANDÉS　EXPLICACIONES EN ESPAÑOL　LUCERNA DUTCH WEEKLY` + `Página N de 8`).
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Spanish small grey notes (W47 nl-es pattern).
- Images: same 7 real photos + 1 program-drawn chart as the core (all PD/CC0, verified — see core KIT §5); the P6 chart is OEFENDATA (invented practice data, labelled as such on the page in Dutch + Spanish).

## 2. Content per page

Same pages as the core (see core KIT §2): P1 Champions League Tue 24 Nov (Real Madrid–PSV, Feyenoord–FC Porto) + Feyenoord's three-in-nine-days + Klassieker Sun 29 Nov + numbers box + agenda + word of the week `de klassieker` + 1912 photo + IN HET KORT + lightning quiz; P2 shoe / Black Friday / Pakjesavond (A2); P3 arrival look-back + Heel Nederland Leest (A2→B1); P4 European football + Klassieker + Eredivisie (B1); P5 Expeditie Robinson + surprises (B1); P6 buy-or-make + OEFENDATA chart (B2); P7 language (A2 voetbalwoorden, B1 verleden tijd, B2 omdat-zinnen), PAS OP clinic, HET WOORD `«de klassieker»`, readers' corner (labelled editor's example letter + disclosures), 8 golden sentences, VOLGENDE WEEK (VOL.6); P8 A–H, 38 items, reading text about Daan, dialogue, translations 137/138 Dutch→Spanish, 139/140 Spanish→Dutch, F match set, model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46, B1 73, B2 31; by type Completar las frases 65, Una opción 44, Emparejar palabras 8, Verdadero o falso 7, Formar frases 8, Texto con huecos 13, Traducción 4, Escritura 1 (registry output, final build). Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`); `p8.py compare` vs core: CLEAN, keydiff [137, 138] — the only keys that differ are the Chinese→Spanish translation items; 139/140 keys are the frozen Dutch sentences, so they never differ (W47 shipped nl-es is also [137, 138]).
- P8 chip counts vs core: A2 8, B1 24, B2 3 — identical.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **min 10.125pt** (spans 184; sizes [10.125, 10.5, 14.625, 18.75]). SOP §1.1 floor is 9.75pt — passes.

## 4. Fan-out fixes (explanation-layer only)

All found by the pre-build width scan (`widthscan48.py`, 2px safety margin), the build-1/2 renders, or the 8-page visual pass. Dutch target text, facts and keys untouched. Translation memory: W47 nl-es (`mem-es.json` + `trans_table.py` TR/TYPES) + 76 fresh translations (`fresh48.py`).

1. Kicker: 36pt/spacing=8 (`SEMANARIO NEERLANDÉS　VOL.5　DE KLASSIEKER　PAKJESAVOND`).
2. Title sizes (measured, slot CW−18 = 404.5px): P1 INHOUD 24→22pt, numbers-box title `f.box` tsize 23→22, `ZO ONTHOUD JE HET　RECUERDA` box tsize 23→21, `DE GRAFIEK　DATOS DE PRÁCTICA` 24→20pt, `HET WOORD　PALABRA SEMANAL` 23→21pt, PAKJESAVOND row title 28→27pt (shares its row with the right-anchored subtitle). (Same defect class as the W47 D5 rebuild: bold-caps box titles widen in Newsreader.)
3. Bridges dropped to full column width (Latin readers): A2, B2, P3C bridges all wrap at CW (A2 3 lines at CW — accepted, target was 2; B2 4 lines, P3C 2 lines); capcn at CW−44 (4 lines). No `w` override needed for es.
4. **P8-keys overflow (build 1: `FLOW OVERFLOW [P8-keys] col 3 y=2567/2590`, flow ended 2590, bottom 2560 — Spanish answer notes longer than the core's Chinese ones; same defect class as nl-de/nl-fr build 1).** Two rounds of shortening, each measured to drop from 2 lines to 1 (13.5pt serif, width 422.5px):
   - Round 1 (build 2): the 3 P8 word-order notes #133–135 to the standard Spanish S/V/O abbreviation: #133 `Sujeto + verbo + tiempo` → `S + V + tiempo` (415.9px), #134 `Sujeto + verbo + objeto + lugar` → `S + V + O + lugar` (362.1px), #135 `Sujeto + verbo + tiempo + objeto` → `S + V + tiempo + O` (403.2px). Build 2 still overflowed once (`y=2550`, flow 2590) — the 3 saved lines were partly absorbed before reaching #150 (the #150 para start moved only 2567→2550).
   - Round 2 (build 3): #128 `La jornada 14 de la Eredivisie empieza el viernes 27 de noviembre` → `La jornada 14 empieza el viernes 27 de noviembre` (367.9px; drops only "de la Eredivisie", implied by context) and #140 `surprise es una expresión fija` → `expresión fija` (394.0px; the word "surprise" is in the sentence). Keys untouched. Final build: zero FLOW OVERFLOW; `flow[P8-keys] ended col 3/3 y=2548 (bottom 2560)`. Note: #136 already uses the W47 override `S + V + O + modo`; the P6 word-order notes #97/#98/#100 keep the full-word form (W47 pattern); ex 50 keeps the full form of the #128 note (its answer-key entry sits in col 2, which has room) — same question, same meaning, different length by column.
5. P7 readers' corner: disclosure `Aún no hay cartas reales ni mejores textos — un ejemplo; en VOL.6.` (2 lines at 20pt) + invitation `Ejemplo de la redacción. ¡Enviadnos cartas y textos para VOL.6!` (2 lines). Letters-box stack ends 1927.5px, 9.5px above the ZINNEN rule (y=1937); verified visually — box bottom clear of the rule.
6. E-section directions: 137/138 `Traducir al español` (Dutch→Spanish), 139/140 `Traducir al neerlandés` (Spanish→Dutch). 139/140 bodies translated to Spanish; keys stay Dutch.
7. Footer `De Lucerna　VOL.5　TEXTO EN NEERLANDÉS　EXPLICACIONES EN ESPAÑOL　LUCERNA DUTCH WEEKLY` (full-width-space separators) + `Página {n} de {total}`; gloss prefix `Nota — `; bridge prefix `Nota — `.
8. Gate-script corrections (in `gates_nl.py`, my own scratch tool — not a shared tool, not the edition): (a) p8_compare expectation corrected from [137,138,139,140] (copied from the ja family, where all four keys are Chinese sentences) to [137,138] for the nl family — verified against the W47 shipped nl-es (`p8.py compare` also [137,138]) and the core-nl 139/140 keys (frozen Dutch sentences). (b) s11 `·`-in-footer check changed from per-file-line to per-`<text>`-element: nl SVGs are a single line, so the line-based check false-positived on the 14 legitimate `·` separators (bridges, directory, options) that the core itself carries. Footer elements contain no `·`.

## 5. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Spanish (`Aún no hay cartas reales ni mejores textos — un ejemplo; en VOL.6.`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W48 promises honoured in the issue: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (preview — see core KIT §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 6. Build / reproduce commands

Build dir `production/2026-w48/2026-w48-nl-es/` (applied from core-nl by `hidden_files/w48/scratch-fanout-nl/apply48nl.py` with `map-es.json`; `svglib.py` copied verbatim from W47 nl-es):

```
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-es
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-nl-es-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/export_fanout48.py . es
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/gates_nl.py ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-es es
```

Deliverables in the edition dir: `De-Lucerna-VOL5-nl-es.pdf` (print, 12,094,026 bytes, sha256 `4a885cde7d7bdddb721dbdb79a6e84a8391d46b4ad9c94a504fff1410fb8b0da`), `De-Lucerna-VOL5-nl-es-web.pdf` (web, 1,492,885 bytes, sha256 `8140bc56239bd1c608f1014e893f29c7e3bc22316bdc443ffd6f6ceb584f93ef`; < 7 MB), `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-es.text.md` (46,911 bytes, sha256 `d5dd1ca68ef0170ba645d5f367b5d0ba72b26ab142eda6940d023113144d8e1c`, exported from the production source, never from PDF).

Geometry notes (final build, `run.py` log): P1 headline flow ends col 2 y=1380 (bottom 1828); P1-extra ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1062; P2-ex ends col 3 y=2323 (bottom 2580). P3 feature ends col 1 y=809; P3-ex ends col 2 y=2466 (bottom 2580). P4 feature ends col 1 y=875; P4-ex ends col 2 y=2406 (bottom 2580). P5 main ends col 1 y=1337; P5-ex ends col 2 y=2317 (bottom 2580). P6 main ends col 1 y=1092; P6-ex ends col 3 y=1926 (bottom 2580). P7 columns end A2 1190 / B1 1252 / B2 1371 (bottom 1560); P7 col3 ends 1956.5; P7 photo ends 1891.8; letters-box stack ends 1927.5 (< 1937 ZINNEN rule). P8 exercises end col 3 y=778.4 (bottom 1252); P8 pen photo placed at (1439.5, 794.41), ends 1091.86; P8 answers flow ends col 3 y=2548 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in the final build.

## 7. Self-check record (builder, 2026-11-17)

- **`.text.md` full read-through: zero issues.** All 150 exercises read end-to-end; E-section directions correct (137/138 Dutch→Spanish, 139/140 Spanish→Dutch); disclosure + invitation correct; 8 golden quotes with (Pagina N); no Chinese residue; writing ex 150 correct (99 words). Notes: ex 70/94 carry the "(de)" gender marker (W47 pattern); ex 78 note "zij → gaat maken" correct for singular zij (she); ex 79 note "zij (plural) → gaan schrijven" correct for "De kinderen"; ex 89 note "Un surprise es un regalo escondido…" (masculine article for a de-word, W47 pattern); ex 139 note "Ordinal 88e" (W47 override); ex 144 uses the W47 es `gedicht=poema a` spacing; ex 32 uses the Spanish ordinal "88.ª edición".
- **150-key verification vs registry (mechanical):** `p8.py extract` keys from the printed P8 SVG compared against the `.text.md` Respuesta values (`hidden_files/w48/scratch-fanout-nl/verify_keys_es.py`) — 142 single-line matches + 8 matching items (25–28 = d/c/a/b, 141–144 = c/b/d/a, confirmed against the `.text.md` Respuesta letters) + writing ex 150 (SVG `✓` marker). **Zero mismatches.**
- **8-card visual pass (rendered PNGs, all viewed):** P1 clean (masthead, kicker [36,8], lead strip, numbers box, agenda, directory, word of the week, 1912 photo, quiz 7–10); P2 clean (sint-oud photo, WIST JE DAT, EN JIJ, four-word boxes, exercises 11–28); P3 clean (gracht photo, SINTERKLAAS IN CIJFERS, exercises 29–46); P4 clean (Kinderdijk photo, HET PROGRAMMA, exercises 47–64); P5 clean (strand photo, ZO KIJK JE ROBINSON, exercises 65–82); P6 clean (OEFENDATA chart bars 42/31/15/12, ¿SÍ O NO?, exercises 83–100); P7 clean (A2/B1/B2 columns, PAS OP, HET WOORD, BRIEVEN box ends above the ZINNEN rule, 8 golden sentences, VOLGENDE WEEK); P8 clean (exercises 113–150 continuous, answers 1–150 complete including 150. ✓ fully above the footer, pen photo, model text 99 words). No overflow, no overlap, no residue.
- **SVG-extracted text read-through:** leftover_zh gate 0 marker chars; freeze-diff added CJK only U+3000 ×7 (footer full-width spaces).

## 8. Gate outputs (final build, 2026-11-17)

`gates_nl.py` (11/11 PASS; JSON `hidden_files/w48/scratch-fanout-nl/gates-es.json`):

- Builder self-check: TOTAL 150, by page 10/18/18/18/18/18/12/38, A2 46 / B1 73 / B2 31, model essay 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE warnings (final build; builds 1–2 had the P8-keys overflow fixed in §4.4).
- `occlusion_audit.py svg/`: selftest OK, **0 flags**.
- `p8.py extract --total 150`: noted set **150/150**; compare vs core: **CLEAN**, keydiff [137, 138].
- Freeze repro (clean-dir re-run of `run.py`, direct sha256): **8/8 MATCH**.
- Freeze diff vs core-nl: added CJK 7, all U+3000 (footer separators); added Latin strings (explanation layer, expected).
- nl checks: 8 golden Dutch quotes BARE exactly 1× each; P6 chart bar widths [168, 124, 60, 48]; kinsoku n/a (Latin reader).
- Web vs print text layer (PyMuPDF): all 8 pages, 8040/8040 words, multiset diff **0**.
- P8 answer font size: min **10.125pt** (floor 9.75pt).
- P8 chips: core = edition {A2: 8, B1: 24, B2: 3}.
- §1.1 SVG audit: paper `#fbfaf6` ×8, no gold/brick, no `·` in footer elements, VOL.5 (no VOL.4).
- Leftover Chinese: 0 marker chars in literals + text.md.
- Render: final build (build 3) lock acquired 00:41:29 UTC 2026-11-17 (available 965 MB ≥ 500 MB gate), lock released 00:42:37 UTC immediately after the render, verified gone (owner.txt removed before rmdir, per the coordinator's lock-release clarification). Build 1 (00:15:57, available 621 MB) and build 2 (00:30:05, available 903 MB) rendered but had the P8-keys overflow; fixed at source and re-rendered. No EPERM / Disk quota exceeded; no other line's processes touched; no W43/W45/W46/W47 files touched.
- `.text.md` re-exported from source after the §4.4 fix: 46,907 bytes; 142 single-exercise lines + 2 match headers + 8 match items = 150; 8 golden lines; 6 gloss lines.

## 9. Delivery note

Files only, in `production/2026-w48/2026-w48-nl-es/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The core §4 verification debt (Germany–Netherlands / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision (parent/coordinator).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text and Spanish explanations (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + kicker `SEMANARIO NEERLANDÉS　VOL.5　DE KLASSIEKER　PAKJESAVOND` on P1; every page carries the footer strip (`De Lucerna　VOL.5　TEXTO EN NEERLANDÉS　EXPLICACIONES EN ESPAÑOL　LUCERNA DUTCH WEEKLY` + `Página N de 8`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.125pt min (see §3/§8).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).

## 11. 返修记录（2026-11-17，独立复校 D 项修复）

- 独立复校（`hidden_files/w48/scratch-proof-fanout-nl/PROOF-REPORT.md`）D 项：
  D1：P6 `DE GRAFIEK　DATOS DE PRÁCTICA`——text.md 丢 `### ` 标题标记（PDF 不受影响）。
- 根因（已定位）：导出器 `scratch-fanout-nl/export_fanout48.py` 的 rect 分支要求
  框标题 `bold 且 size >= 21` 才出 `### `；该版 widthfix 把这几处 `p.text`
  框标题压到 19–20pt，跌破阈值。修法：导出器阈值 21 → 19（其余条件不变），
  用修复后的导出器从生产源重出 text.md；SVG/PDF 内容未动。
- 新 text.md：46,911 bytes，sha256 `d5dd1ca68ef0170ba645d5f367b5d0ba72b26ab142eda6940d023113144d8e1c`；`### ` 行 22 行，与核心版
  逐行一致（行号、荷兰语标题、读者语译文）。
- 门禁重跑（`gates_nl.py`，2026-11-17）：11/11 ALL OK——occlusion 0 flags；
  p8 extract 150/150；p8 compare CLEAN，keydiff [137, 138]；freeze repro 直接
  sha256 8/8；freeze diff 新增 CJK 7，全为 U+3000；nl checks 金句 8×1、
  图表 [168, 124, 60, 48]；text layers 8040/8040、multiset diff 0；
  P8 答案字号 min 10.125pt（spans 184）；p8 chips 与核心一致；
  §1.1 audit 通过；leftover_zh 0。
- PDF 未重渲：print/web 两版 SHA 与 §6 记录一致（字节未变），原 8 页目视结论
  仍然有效；本次只改 text.md，无需新目视。
