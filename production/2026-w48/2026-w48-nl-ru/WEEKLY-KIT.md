# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands, Russian reader, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: fan-out build dir `production/2026-w48/2026-w48-nl-ru/`; slug `2026-w48-nl-ru` (Dutch text, Russian explanations). Built from the frozen core `production/2026-w48/core-nl/` (slug `2026-w48-nl-zh-cn`, print SHA `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`, verified before building); Dutch target text, facts and answer keys unchanged — only the explanation layer was rewritten in Russian. Core proofread: one full round, zero issues (`hidden_files/w48/scratch-proof-nl/PROOFREAD-REPORT.md`).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text, Noto Serif for Cyrillic explanations. Masthead `De Lucerna`. Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　ГОЛЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.5　ТЕКСТЫ НА ГОЛЛАНДСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ` + `Страница N из 8`).
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Russian small grey notes (W47 nl-ru pattern).
- Images: same 7 real photos + 1 program-drawn chart as the core (all PD/CC0, verified — see core KIT §5); the P6 chart is OEFENDATA (invented practice data, labelled as such on the page in Dutch + Russian).

## 2. Content per page

Same pages as the core (see core KIT §2): P1 Champions League Tue 24 Nov (Real Madrid–PSV, Feyenoord–FC Porto) + Feyenoord's three-in-nine-days + Klassieker Sun 29 Nov + numbers box + agenda + word of the week `de klassieker` + 1912 photo + IN HET KORT + lightning quiz; P2 shoe / Black Friday / Pakjesavond (A2); P3 arrival look-back + Heel Nederland Leest (A2→B1); P4 European football + Klassieker + Eredivisie (B1); P5 Expeditie Robinson + surprises (B1); P6 buy-or-make + OEFENDATA chart (B2); P7 language (A2 voetbalwoorden, B1 verleden tijd, B2 omdat-zinnen), PAS OP clinic, HET WOORD `«de klassieker»`, readers' corner (labelled editor's example letter + disclosures), 8 golden sentences, VOLGENDE WEEK (VOL.6); P8 A–H, 38 items, reading text about Daan, dialogue, translations 137/138 Dutch→Russian, 139/140 Russian→Dutch, F match set, model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46, B1 73, B2 31; by type Дополнение предложения 65, Выбор ответа 44, Сопоставление 8, Верно или неверно 7, Составление предложения 8, Выбор в тексте 13, Перевод 4, Сочинение 1 (registry output, final build). Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`); `p8.py compare` vs core: CLEAN, keydiff [137, 138] — the only keys that differ are the Chinese→Russian translation items; 139/140 keys are the frozen Dutch sentences, so they never differ (W47 shipped nl-ru is also [137, 138]).
- P8 chip counts vs core: A2 8, B1 24, B2 3 — identical.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **min 10.125pt** (spans 654; sizes [10.125, 10.5, 14.625, 18.75]). SOP §1.1 floor is 9.75pt — passes.

## 4. Fan-out fixes (explanation-layer only)

All found by the pre-build width scan (`widthscan48.py`, 2px safety margin) or the build-1 render. Dutch target text, facts and keys untouched. Translation memory: W47 nl-ru (`mem-ru.json` + `trans_table.py` TR/TYPES) + 76 fresh translations (`fresh48.py`).

1. Kicker: 36pt/spacing=4 (`ГОЛЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.5　ДЕ КЛАССИКЕР　ПАКЬЕСАВОНД`).
2. Title sizes (measured, slot CW−18 = 404.5px unless noted): P1 agenda-note 19→19pt (fits), numbers-box title `f.box` tsize 23→23, `ZO ONTHOUD JE HET　ЗАПОМНИ` box tsize 23→21, `DE INKORTING` 24→24pt, `VOOR OF TEGEN?` 21→21pt, `HET WOORD　СЛОВО НЕДЕЛИ` 23→23pt, `PAKJESAVOND IN VIER WOORDEN` 28→28pt, `ZINNEN VAN DE WEEK` 27→27pt, `VOLGENDE WEEK` 24→24pt, `ANTWOORDEN` 25→25pt, band title 46→46pt.
3. Bridges (width scan, 20.5pt sans): Russian bridges run at full column width (no width cap needed); capcn_w=397.5; dt_zh_w=418.75 (disclosure 2 lines). No orphan line-start punctuation in any scanned bridge.
4. **P1-headline overflow (build 1: `FLOW OVERFLOW [P1-headline] col 2 y=1797 need 99 bottom 1828`, flow ended y=1942 — same as ja).** Cause: the DE WEEK IN CIJFERS box items carry a redundant parenthetical that repeats the same date/teams in Russian (e.g. `24 — ноября: «Реал» — ПСВ; «Фейеноорд» — «Порту» (24 ноября: «Реал» — ПСВ; «Фейеноорд» — «Порту»)`); at the box inner width 386.5px the 4 items took 13 lines vs the core's 11, and the column-break cascade wasted a further ~400px. Fix: dropped the pure-repeat parenthetical from all 4 items (lead + Russian gloss kept, nothing else removed). Final build: `flow[P1-headline] ended col 2/2 y=1243`.
5. **P8-keys overflow (build 1: `FLOW OVERFLOW [P8-keys] col 3 y=2552 need 16 bottom 2560`, flow ended y=2590).** 14 answer notes wrapped to 2 lines in the 422.5px answers column. Fix: shortened 11 notes to one line each (keys untouched): #2, #5, #6, #11, #60, #62, #63, #91, #104, #127, #135 — e.g. #135 `Подл. + глаг. + время + доп.` (visible on the P8 card). The P6 word-order notes #97/#98/#99/#100 keep the full-word form (W47 pattern). `map-ru.json` values were re-synced for all shortened strings. Final build: zero FLOW OVERFLOW; `flow[P8-keys] ended col 3/3 y=2504 (bottom 2560)`.
6. **Map-sync incident (caught and fixed before the final build):** the first map-sync pass shortened the P7 golden-sentence translation (`Традиция живёт, пока люди продолжают её праздновать.`) because it shares a key stem with a P8 note. Restored in `map-ru.json` (key `传统因人们不断庆祝而活着。`); the P8 note (key `传统靠人们继续庆祝而活着`, no period) correctly stays shortened. The edition's golden sentence in content7.py was verified intact on the P7 card.
7. P7 readers' corner: disclosure `Настоящих писем и лучших текстов пока нет — образец; обещание на VOL.6.` (2 lines at 20pt) + invitation `Образец от редакции. Присылайте письма для VOL.6!` (2 lines). P7 col3 ends 1956.5px — 19.5px below the ZINNEN rule's y=1937, but the rule spans only the left ~2/3 of the page and stops before col 3, so there is no overlap; the value is identical to the core layout. Verified visually on the P7 card — BRIEVEN box bottom clear of the rule.
8. E-section directions: 137/138 `Переведите на русский` (Dutch→Russian), 139/140 `Переведите на голландский` (Russian→Dutch). 139/140 bodies translated to Russian; keys stay Dutch.
9. Footer `De Lucerna　ГОЛЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.5　ТЕКСТЫ НА ГОЛЛАНДСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ` (full-width-space separators) + `Страница N из 8`; gloss prefix `Пояснение — `.
10. Gate-script corrections (in `gates_nl.py`, my own scratch tool — not a shared tool, not the edition): (a) p8_compare expectation corrected from [137,138,139,140] (copied from the ja family, where all four keys are Chinese sentences) to [137,138] for the nl family — verified against the W47 shipped nl-ru (`p8.py compare` also [137,138]) and the core-nl 139/140 keys (frozen Dutch sentences). (b) s11 `·`-in-footer check changed from per-file-line to per-`<text>`-element: nl SVGs are a single line, so the line-based check false-positived on the 14 legitimate `·` separators (bridges, directory, options) that the core itself carries. Footer elements contain no `·`.

## 5. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Russian (`Настоящих писем и лучших текстов пока нет — образец; обещание на VOL.6.`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W48 promises honoured in the issue: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (preview — see core KIT §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 6. Build / reproduce commands

Build dir `production/2026-w48/2026-w48-nl-ru/` (applied from core-nl by `hidden_files/w48/scratch-fanout-nl/apply48nl.py` with `map-ru.json`; `svglib.py` copied verbatim from W47 nl-ru):

```
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-ru
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-nl-ru-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/export_fanout48.py . ru
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/gates_nl.py ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-ru ru
```

Deliverables in the edition dir: `De-Lucerna-VOL5-nl-ru.pdf` (print, 12,272,498 bytes, sha256 `4cd655452f7c8e68d8f4802e155d90bd8cb21a2d797b0d923f02449baa40524f`), `De-Lucerna-VOL5-nl-ru-web.pdf` (web, 1,631,007 bytes, sha256 `f971537248812502579a7b99d3458996b93b263260c353cdbe27791ad7c7e4e5`; < 7 MB), `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-ru.text.md` (57,048 bytes, sha256 `220ae1b07f42ee8fdf65f0c85d1120761fc26db334b3b9a18f9645b1b4c4f11f`, exported from the production source, never from PDF).

Geometry notes (final build, `run.py` log): P1 headline flow ends col 2 y=1243 (bottom 1828); P1-extra ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1092; P2 col3 ends 1534.25; P2-ex ends col 3 y=2323 (bottom 2580). P3 feature ends col 1 y=839; P3 col3 ends 1106.6; P3-ex ends col 2 y=2555 (bottom 2580). P4 feature ends col 1 y=875; P4 col3 ends 1265.6; P4-ex ends col 2 y=2406 (bottom 2580). P5 main ends col 1 y=1482; P5 col3 ends 1451.6; P5-ex ends col 2 y=2317 (bottom 2580). P6 main ends col 1 y=1121; P6 chart ends 717, content to 738.7; P6 col3 ends 1052.0; P6-ex ends col 3 y=1926 (bottom 2580). P7 columns end A2 1190 / B1 1282 / B2 1371 (bottom 1560); P7 col3 ends 1956.5; P7 photo ends 1891.8. P8 exercises end col 3 y=808 (bottom 1252); P8 pen photo placed at (1439.5, 824.14), ends 1121.59; P8 answers flow ends col 3 y=2504 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in the final build (build 1 had the P1-headline and P8-keys overflows fixed in §4.4/§4.5).

## 7. Self-check record (builder, 2026-11-17)

- **`.text.md` full read-through: zero issues.** All 150 exercises read end-to-end (cross-checked mechanically against the core: Dutch bodies identical except 139/140 reader-language source sentences; all 150 keys identical except 137/138 by design — see `consistency48.py` log); E-section directions correct (137/138 Dutch→Russian, 139/140 Russian→Dutch); disclosure + invitation correct; 8 golden quotes with (Pagina N); no Chinese residue (Cyrillic 10707, CJK 0); writing ex 150 correct (99 words).
- **150-key verification vs registry (mechanical):** `p8.py extract` keys from the printed P8 SVG compared against the core via `p8.py compare` — CLEAN, keydiff [137, 138]. **Zero mismatches.**
- **8-card visual pass (rendered PNGs, all viewed):** P1 clean (masthead, kicker [36,4], lead strip, numbers box after the §4.4 fix, agenda, directory, word of the week, 1912 photo, quiz 7–10); P2 clean (sint-oud photo, WIST JE DAT, EN JIJ, four-word boxes, exercises 11–28); P3 clean (gracht photo, SINTERKLAAS IN CIJFERS, exercises 29–46); P4 clean (Kinderdijk photo, HET PROGRAMMA, exercises 47–64); P5 clean (strand photo, ZO KIJK JE ROBINSON, exercises 65–82); P6 clean (OEFENDATA chart bars 42/31/15/12, VOOR OF TEGEN, exercises 83–100; chart title `УЧЕБНЫЕ ДАННЫЕ` reaches the box edge but stays inside, no overflow); P7 clean (A2/B1/B2 columns, PAS OP, HET WOORD, BRIEVEN box, 8 golden sentences incl. the restored `Традиция живёт…`, VOLGENDE WEEK); P8 clean (exercises 113–150 continuous, answers 1–150 complete including 150. ✓ fully above the footer, pen photo, model text 99 words). No overflow, no overlap, no residue.
- **SVG-extracted text read-through:** leftover_zh gate 0 marker chars; freeze-diff added CJK 7 (only U+3000 ideographic-space separators in footer/kicker — Cyrillic is not CJK).

## 8. Gate outputs (final build, 2026-11-17)

`gates_nl.py` (11/11 PASS; JSON `hidden_files/w48/scratch-fanout-nl/gates-ru.json`):

- Builder self-check: TOTAL 150, by page 10/18/18/18/18/18/12/38, A2 46 / B1 73 / B2 31, model essay 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE warnings (final build; build 1 had the P1-headline and P8-keys overflows fixed in §4.4/§4.5).
- `occlusion_audit.py svg/`: selftest OK, **0 flags**.
- `p8.py extract --total 150`: noted set **150/150**; compare vs core: **CLEAN**, keydiff [137, 138].
- Freeze repro (clean-dir re-run of `run.py`, direct sha256): **8/8 MATCH**.
- Freeze diff vs core-nl: added CJK 7 (U+3000 only); added Latin strings 78 (explanation layer, expected).
- nl checks: 8 golden Dutch quotes BARE exactly 1× each; kinsoku 0; P6 chart bar widths [168, 124, 60, 48].
- Web vs print text layer (PyMuPDF): all 8 pages, 7711/7711 words, multiset diff **0**.
- P8 answer font size: min **10.125pt** (floor 9.75pt).
- P8 chips: core = edition {A2: 8, B1: 24, B2: 3}.
- §1.1 SVG audit: paper `#fbfaf6` ×8, no gold/brick, no `·` in footer elements, VOL.5 (no VOL.4).
- Leftover Chinese: 0 marker chars in literals + text.md.
- Render: final build lock acquired 02:24:59 UTC 2026-11-17 (available 1019 MB ≥ 500 MB gate), lock released 02:25:42 UTC immediately after the render, verified gone (owner.txt removed before rmdir). No EPERM / Disk quota exceeded; no other line's processes touched; no W43/W45/W46/W47 files touched.
- `.text.md` re-exported from source after the §4.4/§4.5 fixes: 57,044 bytes; 142 single-exercise lines + 2 match headers + 8 match items = 150; 8 golden lines; 6 gloss lines.

## 9. Delivery note

Files only, in `production/2026-w48/2026-w48-nl-ru/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The core §4 verification debt (Germany–Netherlands / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision (parent/coordinator).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text, Noto Serif for Cyrillic explanations (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + kicker `ГОЛЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК　VOL.5　ДЕ КЛАССИКЕР　ПАКЬЕСАВОНД` on P1; every page carries the footer strip (`De Lucerna　ГОЛЛАНДСКИЙ ЕЖЕНЕДЕЛЬНИК VOL.5　ТЕКСТЫ НА ГОЛЛАНДСКОМ　ОБЪЯСНЕНИЯ НА РУССКОМ` + `Страница N из 8`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.125pt min (see §3/§8).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).

## 11. 返修记录（2026-11-17，独立复校 D 项修复）

- 独立复校（`hidden_files/w48/scratch-proof-fanout-nl/PROOF-REPORT.md`）D1（唯一可见
  版式缺陷）：P7 BRIEVEN 框内俄语披露句 `пока` 一词溢出奶油框右缘 11px（墨水至
  x=1873，框缘 x=1862）；D2：P6 `VOOR OF TEGEN?　ЗА ИЛИ ПРОТИВ?` 行 text.md 丢 `### `。
- D1 根因：`content7.py` 披露句 `dt_zh` 的 wrap 宽 `dt_zh_w = 418.75` 大于框内可用宽
  （1862 − 1461.5 = 400.5），wrap 放行首行 `…текстов пока` 至 x=1874.8。
  修法：`dt_zh` 字号 20 → 19（`lh` 公式内 wrap 字号同步改 19；`dt_zh_w` 不变；
  词句未动）。实测（svglib wrap/text_w）：19pt 时同为 2 行，首行末 x=1854.2
  （框内 7.8px 余量），次行 1797.2；19.5pt 仍溢出（1864.5）。不采用缩窄 wrap 宽
  方案（390.5 → 3 行，lh +29，邀请行下移后 ZINNEN 横线 y=1937 会穿进邀请行行间）；
  不删 `пока`（荷兰语 `nog geen` = “尚未”，删词改义，且 20pt 删词版余量仅 0.4px）。
  `run.py` 重跑：无 FLOW OVERFLOW；P7 col3 ends 仍为 1956.5（lh 不变，零版式位移）。
- D1 核实：重渲后 P7 卡 PNG 像素复测——披露句两行带内及全页 x>1862 的深色墨点
  0 个；P7 卡目视确认 `пока` 在框内（首行末 “…текстов пока”，次行 “нет — образец…”）。
- D2 根因与修法同其余 6 版：导出器 `export_fanout48.py` rect 分支阈值 21 → 19，
  重出 text.md；`### ` 行 22 行，与核心版逐行一致。
- 新 text.md：57,048 bytes，sha256 `220ae1b07f42ee8fdf65f0c85d1120761fc26db334b3b9a18f9645b1b4c4f11f`。
- 门禁重跑（`gates_nl.py`，2026-11-17）：11/11 ALL OK——occlusion 0 flags；
  p8 extract 150/150；p8 compare CLEAN，keydiff [137, 138]；freeze repro 直接
  sha256 8/8；freeze diff 新增 CJK 7，全为 U+3000；nl checks 金句 8×1、
  图表 [168, 124, 60, 48]；text layers 7711/7711、multiset diff 0；
  P8 答案字号 min 10.125pt（spans 654）；p8 chips 与核心一致；§1.1 audit 通过；
  leftover_zh 0。
- 目视：8 页重渲卡已逐页看过（P1 头版、P2、P3、P4、P5、P6 图表与 VOOR OF TEGEN
  框、P7 修复页、P8 答案 1–150 齐全在页脚之上），无溢出/重叠/截断；P7 框底与
  ZINNEN 横线关系与修复前一致（横线过框底空白垫层，复校已裁定）。
- 渲染锁：04:42:40–04:44:13 UTC 持有（与 nl-ko 共用一次持锁），抢锁前可用内存
  1182 MB，持锁后复查 1100 MB，均 ≥500 MB；渲染后立即释放（先删 owner.txt
  再 rmdir，已验锁目录消失）。等锁期间另有 ru-fanout-continuation /
  core-zh-cn-fix / zh-cn-fix / fanout-zh-cn-fix1 / pt-zh-tw-fanout /
  fix-en-de / es-fanout / pt-es-label-fix / zh-tw-fanout-builder / fix-en-fr /
  core-zh-cn-fix2 等线先后持锁，均未动他人锁，只前台每 2 分钟轮询抢锁。
