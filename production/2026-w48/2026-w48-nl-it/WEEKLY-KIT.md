# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands, Italian reader, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: fan-out build dir `production/2026-w48/2026-w48-nl-it/`; slug `2026-w48-nl-it` (Dutch text, Italian explanations). Built from the frozen core `production/2026-w48/core-nl/` (slug `2026-w48-nl-zh-cn`, print SHA `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`, verified before building); Dutch target text, facts and answer keys unchanged — only the explanation layer was rewritten in Italian. Core proofread: one full round, zero issues (`hidden_files/w48/scratch-proof-nl/PROOFREAD-REPORT.md`).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text and Italian explanations. Masthead `De Lucerna`. Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　VOL.5　TESTI IN OLANDESE　SPIEGAZIONI IN ITALIANO　LUCERNA DUTCH WEEKLY` + `Pagina N di 8`).
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Italian small grey notes (W47 nl-it pattern).
- Images: same 7 real photos + 1 program-drawn chart as the core (all PD/CC0, verified — see core KIT §5); the P6 chart is OEFENDATA (invented practice data, labelled as such on the page in Dutch + Italian).

## 2. Content per page

Same pages as the core (see core KIT §2): P1 Champions League Tue 24 Nov (Real Madrid–PSV, Feyenoord–FC Porto) + Feyenoord's three-in-nine-days + Klassieker Sun 29 Nov + numbers box + agenda + word of the week `de klassieker` + 1912 photo + IN HET KORT + lightning quiz; P2 shoe / Black Friday / Pakjesavond (A2); P3 arrival look-back + Heel Nederland Leest (A2→B1); P4 European football + Klassieker + Eredivisie (B1); P5 Expeditie Robinson + surprises (B1); P6 buy-or-make + OEFENDATA chart (B2); P7 language (A2 voetbalwoorden, B1 verleden tijd, B2 omdat-zinnen), PAS OP clinic, HET WOORD `«de klassieker»`, readers' corner (labelled editor's example letter + disclosures), 8 golden sentences, VOLGENDE WEEK (VOL.6); P8 A–H, 38 items, reading text about Daan, dialogue, translations 137/138 Dutch→Italian, 139/140 Italian→Dutch, F match set, model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46, B1 73, B2 31; by type Completa la frase 65, Scelta multipla 44, Abbinamento 8, Vero o falso 7, Forma la frase 8, Cloze 13, Traduzione 4, Scrittura 1 (registry output, final build). Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`); `p8.py compare` vs core: CLEAN, keydiff [137, 138] — the only keys that differ are the Chinese→Italian translation items; 139/140 keys are the frozen Dutch sentences, so they never differ (W47 shipped nl-it is also [137, 138]).
- P8 chip counts vs core: A2 8, B1 24, B2 3 — identical.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **min 10.125pt** (spans 184; sizes [10.125, 10.5, 14.625, 18.75]). SOP §1.1 floor is 9.75pt — passes.

## 4. Fan-out fixes (explanation-layer only)

All found by the pre-build width scan (`widthscan48.py`, 2px safety margin), the build-1 render, the occlusion audit, or the 8-page visual pass. Dutch target text, facts and keys untouched. Translation memory: W47 nl-it (`mem-it.json` + `trans_table.py` TR/TYPES) + 76 fresh translations (`fresh48.py`).

1. Kicker: 36pt/spacing=8 (`SETTIMANALE OLANDESE　VOL.5　DE KLASSIEKER　PAKJESAVOND`).
2. Title sizes (measured, slot CW−18 = 404.5px): P1 agenda-note 19→18pt, `DE GRAFIEK　DATI INVENTATI` 24→23pt, `VOOR OF TEGEN?　PRO O CONTRO?` 21→20pt, `PAS OP!　CLINICA DEGLI ERRORI` 23→22pt. A2 bridge scanned to w=428.75 (2 clean lines). (Same defect class as the W47 D5 rebuild: bold-caps box titles widen in Newsreader.)
3. Bridges: A2 at w=428.75 (2 lines); B2, P3C dropped to full column width (Latin readers, 4/2 lines); capcn at CW−44 (4 lines).
4. **P8-keys overflow (build 1: `FLOW OVERFLOW [P8-keys] col 3 y=2553/2590`, flow ended 2590, bottom 2560 — Italian answer notes longer than the core's Chinese ones; same defect class as nl-de/nl-fr/nl-es build 1).** Shortened 4 notes in one round (es lesson: 3 lines were partly absorbed), each measured to drop from 2 lines to 1 (13.5pt serif, width 422.5px): #128 `La 14ª giornata dell'Eredivisie comincia venerdì 27 novembre` → `La 14ª giornata comincia venerdì 27 novembre` (348.3px; drops only "dell'Eredivisie", implied by context), #134 `Soggetto + verbo + complemento + luogo` → `S + V + O + luogo` (364.7px), #135 `Soggetto + verbo + tempo + oggetto` → `S + V + tempo + O` (398.9px), #140 `surprise è un'espressione fissa` → `espressione fissa` (413.9px; the word "surprise" is in the sentence). Keys untouched. Final build: zero FLOW OVERFLOW; `flow[P8-keys] ended col 3/3 y=2550 (bottom 2560)`. Note: #133 already uses the W47 override `S + V + tempo` and #136 `S + V + O + modo`; the P6 word-order notes #97/#98/#100 keep the full-word form (W47 pattern); ex 50 keeps the full form of the #128 note (its answer-key entry sits in col 2, which has room) — same question, same meaning, different length by column.
5. **P7 occlusion (build 2: `occlusion_audit` 1 TEXTX flag — the invitation's last line "testi per VOL.6!" overlapped the ZINNEN heading by 43.2×7.2px).** Root cause: the Italian HET WOORD gloss wrapped to 3 lines vs the core's 2, pushing the letters box 29px down (the width scan's P7 stack delta missed it — it only compared the disclosure/invitation line counts, not the HET WOORD gloss above the box). Fix: shortened the HET WOORD gloss `klassieker = il derby olandese: Feyenoord contro Ajax, la partita più grande dei Paesi Bassi.` → `klassieker = il derby olandese: Feyenoord contro Ajax.` (3→2 lines, 492.8px; the dropped phrase repeats the Dutch quote directly above it, "Het is de grootste wedstrijd van Nederland."). Build 3: occlusion **0 flags**; the invitation ends inside the box, above the ZINNEN rule (verified visually). Note: "P7 col3 ends 1957.0" in the run log is the box-rect bottom including padding — the same shape as the de edition (1956.5), not a defect.
6. P7 readers' corner: disclosure `Ancora nessuna lettera vera né migliori testi — un esempio; in VOL.6.` (2 lines at 20pt) + invitation `Lettera di esempio. Mandateci lettere e testi per VOL.6!` (2 lines). Letters-box stack ends above the ZINNEN rule (y=1937); verified visually — box bottom clear of the rule.
7. E-section directions: 137/138 `Traduci in italiano` (Dutch→Italian), 139/140 `Traduci in olandese` (Italian→Dutch). 139/140 bodies translated to Italian; keys stay Dutch.
8. Footer `De Lucerna　VOL.5　TESTI IN OLANDESE　SPIEGAZIONI IN ITALIANO　LUCERNA DUTCH WEEKLY` (full-width-space separators) + `Pagina {n} di {total}`; gloss prefix `Nota — `; bridge prefix `Nota — `.
9. Gate-script corrections (in `gates_nl.py`, my own scratch tool — not a shared tool, not the edition): (a) p8_compare expectation corrected from [137,138,139,140] (copied from the ja family, where all four keys are Chinese sentences) to [137,138] for the nl family — verified against the W47 shipped nl-it (`p8.py compare` also [137,138]) and the core-nl 139/140 keys (frozen Dutch sentences). (b) s11 `·`-in-footer check changed from per-file-line to per-`<text>`-element: nl SVGs are a single line, so the line-based check false-positived on the 14 legitimate `·` separators (bridges, directory, options) that the core itself carries. Footer elements contain no `·`.

## 5. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Italian (`Ancora nessuna lettera vera né migliori testi — un esempio; in VOL.6.`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W48 promises honoured in the issue: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (preview — see core KIT §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 6. Build / reproduce commands

Build dir `production/2026-w48/2026-w48-nl-it/` (applied from core-nl by `hidden_files/w48/scratch-fanout-nl/apply48nl.py` with `map-it.json`; `svglib.py` copied verbatim from W47 nl-it):

```
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-it
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-nl-it-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/export_fanout48.py . it
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/gates_nl.py ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-it it
```

Deliverables in the edition dir: `De-Lucerna-VOL5-nl-it.pdf` (print, 12,088,959 bytes, sha256 `a8db909dc6e97c8b1e3a5f3573a0a8246bb90c27a6139b1b8b7b98f4279bee7b`), `De-Lucerna-VOL5-nl-it-web.pdf` (web, 1,487,803 bytes, sha256 `54101b91d9a1a642d3d807c59f83ba1511246a020f604b7e7403edf6681ddce5`; < 7 MB), `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-it.text.md` (46,063 bytes, sha256 `2fa00aabecc11d5a6f3be189cfde52e738786f5bc98ddb0c0c3907fe60a5aa5c`, exported from the production source, never from PDF).

Geometry notes (final build, `run.py` log): P1 headline flow ends col 2 y=1380 (bottom 1828); P1-extra ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1064; P2-ex ends col 3 y=2323 (bottom 2580). P3 feature ends col 1 y=809; P3-ex ends col 2 y=2436 (bottom 2580). P4 feature ends col 1 y=875; P4-ex ends col 2 y=2406 (bottom 2580). P5 main ends col 1 y=1365; P5-ex ends col 2 y=2317 (bottom 2580). P6 main ends col 1 y=1092; P6-ex ends col 3 y=1926 (bottom 2580). P7 columns end A2 1160 / B1 1252 / B2 1371 (bottom 1560); P7 col3 ends 1957.0; P7 photo ends 1891.8; letters-box stack ends above the 1937 ZINNEN rule (verified visually + occlusion 0 flags). P8 exercises end col 3 y=778.4 (bottom 1252); P8 pen photo placed at (1439.5, 794.41), ends 1091.86; P8 answers flow ends col 3 y=2550 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in the final build.

## 7. Self-check record (builder, 2026-11-17)

- **`.text.md` full read-through: zero issues.** All 150 exercises read end-to-end; E-section directions correct (137/138 Dutch→Italian, 139/140 Italian→Dutch); disclosure + invitation correct; 8 golden quotes with (Pagina N); no Chinese residue; writing ex 150 correct (99 words). Notes: ex 70/94 carry the "(de)" gender marker (W47 pattern); ex 71 note "verslaggever = reporter (de)" (gender marker); ex 78 note "zij → gaat maken" correct for singular zij (she); ex 79 note "zij (plurale) → gaan schrijven" correct for "De kinderen"; ex 139 note "Ordinale 88e" (W47 override); ex 144 uses the W47 it `gedicht=poesia a` spacing; ex 32 uses the Italian ordinal "88ª edizione".
- **150-key verification vs registry (mechanical):** `p8.py extract` keys from the printed P8 SVG compared against the `.text.md` Risposta values (`hidden_files/w48/scratch-fanout-nl/verify_keys_it.py`) — 142 single-line matches + 8 matching items (25–28 = d/c/a/b, 141–144 = c/b/d/a, confirmed against the `.text.md` Risposta letters) + writing ex 150 (SVG `✓` marker). **Zero mismatches.**
- **8-card visual pass (rendered PNGs, all viewed):** P1 clean (masthead, kicker [36,8], lead strip, numbers box, agenda, directory, word of the week, 1912 photo, quiz 7–10); P2 clean (sint-oud photo, WIST JE DAT, EN JIJ, four-word boxes, exercises 11–28); P3 clean (gracht photo, SINTERKLAAS IN CIJFERS, exercises 29–46); P4 clean (Kinderdijk photo, HET PROGRAMMA, exercises 47–64); P5 clean (strand photo, ZO KIJK JE ROBINSON, exercises 65–82); P6 clean (OEFENDATA chart bars 42/31/15/12, PRO O CONTRO?, exercises 83–100); P7 clean (A2/B1/B2 columns, PAS OP, HET WOORD, BRIEVEN box ends above the ZINNEN rule, 8 golden sentences, VOLGENDE WEEK); P8 clean (exercises 113–150 continuous, answers 1–150 complete including 150. ✓ fully above the footer, pen photo, model text 99 words). No overflow, no overlap, no residue.
- **SVG-extracted text read-through:** leftover_zh gate 0 marker chars; freeze-diff added CJK only U+3000 ×7 (footer full-width spaces).

## 8. Gate outputs (final build, 2026-11-17)

`gates_nl.py` (11/11 PASS; JSON `hidden_files/w48/scratch-fanout-nl/gates-it.json`):

- Builder self-check: TOTAL 150, by page 10/18/18/18/18/18/12/38, A2 46 / B1 73 / B2 31, model essay 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE warnings (final build; build 1 had the P8-keys overflow fixed in §4.4, build 2 had the P7 occlusion fixed in §4.5).
- `occlusion_audit.py svg/`: selftest OK, **0 flags** (build 2 had 1 TEXTX flag, fixed in §4.5).
- `p8.py extract --total 150`: noted set **150/150**; compare vs core: **CLEAN**, keydiff [137, 138].
- Freeze repro (clean-dir re-run of `run.py`, direct sha256): **8/8 MATCH**.
- Freeze diff vs core-nl: added CJK 7, all U+3000 (footer separators); added Latin strings (explanation layer, expected).
- nl checks: 8 golden Dutch quotes BARE exactly 1× each; P6 chart bar widths [168, 124, 60, 48]; kinsoku n/a (Latin reader).
- Web vs print text layer (PyMuPDF): all 8 pages, 7921/7921 words, multiset diff **0**.
- P8 answer font size: min **10.125pt** (floor 9.75pt).
- P8 chips: core = edition {A2: 8, B1: 24, B2: 3}.
- §1.1 SVG audit: paper `#fbfaf6` ×8, no gold/brick, no `·` in footer elements, VOL.5 (no VOL.4).
- Leftover Chinese: 0 marker chars in literals + text.md.
- Render: final build (build 3) lock acquired 01:29:14 UTC 2026-11-17 (available 1104 MB ≥ 500 MB gate), lock released 01:30:05 UTC immediately after the render, verified gone (owner.txt removed before rmdir, per the coordinator's lock-release clarification). Build 1 (00:56:23, available 1372 MB) had the P8-keys overflow; build 2 (01:14:40, available 779 MB) fixed it but had the P7 occlusion; fixed at source and re-rendered. No EPERM / Disk quota exceeded; no other line's processes touched; no W43/W45/W46/W47 files touched.
- `.text.md` re-exported from source after the §4.4/§4.5 fixes: 46,059 bytes; 142 single-exercise lines + 2 match headers + 8 match items = 150; 8 golden lines; 6 gloss lines.

## 9. Delivery note

Files only, in `production/2026-w48/2026-w48-nl-it/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The core §4 verification debt (Germany–Netherlands / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision (parent/coordinator).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text and Italian explanations (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + kicker `SETTIMANALE OLANDESE　VOL.5　DE KLASSIEKER　PAKJESAVOND` on P1; every page carries the footer strip (`De Lucerna　VOL.5　TESTI IN OLANDESE　SPIEGAZIONI IN ITALIANO　LUCERNA DUTCH WEEKLY` + `Pagina N di 8`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.125pt min (see §3/§8).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).

## 11. 返修记录（2026-11-17，独立复校 D 项修复）

- 独立复校（`hidden_files/w48/scratch-proof-fanout-nl/PROOF-REPORT.md`）D 项：
  D1：`VOOR OF TEGEN?　PRO O CONTRO?`——text.md 丢 `### ` 标题标记（PDF 不受影响）。
- 根因（已定位）：导出器 `scratch-fanout-nl/export_fanout48.py` 的 rect 分支要求
  框标题 `bold 且 size >= 21` 才出 `### `；该版 widthfix 把这几处 `p.text`
  框标题压到 19–20pt，跌破阈值。修法：导出器阈值 21 → 19（其余条件不变），
  用修复后的导出器从生产源重出 text.md；SVG/PDF 内容未动。
- 新 text.md：46,063 bytes，sha256 `2fa00aabecc11d5a6f3be189cfde52e738786f5bc98ddb0c0c3907fe60a5aa5c`；`### ` 行 22 行，与核心版
  逐行一致（行号、荷兰语标题、读者语译文）。
- 门禁重跑（`gates_nl.py`，2026-11-17）：11/11 ALL OK——occlusion 0 flags；
  p8 extract 150/150；p8 compare CLEAN，keydiff [137, 138]；freeze repro 直接
  sha256 8/8；freeze diff 新增 CJK 7，全为 U+3000；nl checks 金句 8×1、
  图表 [168, 124, 60, 48]；text layers 7921/7921、multiset diff 0；
  P8 答案字号 min 10.125pt（spans 184）；p8 chips 与核心一致；
  §1.1 audit 通过；leftover_zh 0。
- PDF 未重渲：print/web 两版 SHA 与 §6 记录一致（字节未变），原 8 页目视结论
  仍然有效；本次只改 text.md，无需新目视。
