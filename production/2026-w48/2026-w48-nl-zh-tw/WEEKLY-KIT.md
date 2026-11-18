# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands, Traditional Chinese reader, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: fan-out build dir `production/2026-w48/2026-w48-nl-zh-tw/`; slug `2026-w48-nl-zh-tw` (Dutch text, Traditional Chinese explanations). Built from the frozen core `production/2026-w48/core-nl/` (slug `2026-w48-nl-zh-cn`, print SHA `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`, verified before building); Dutch target text, facts and answer keys unchanged — only the explanation layer was rewritten in Traditional Chinese. **Simplified and Traditional Chinese are independent editions — no conversion between them; this edition is written entirely in Traditional Chinese (verified: 0 Simplified-only characters).** Core proofread: one full round, zero issues (`hidden_files/w48/scratch-proof-nl/PROOFREAD-REPORT.md`).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text, Noto Serif/Sans CJK TC for Traditional Chinese explanations. Masthead `De Lucerna`. Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　荷語週報 VOL.5　正文荷語　講解繁體中文` + `第 N 版／共 8 版`).
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Traditional Chinese small grey notes (W47 nl-zh-tw pattern).
- Images: same 7 real photos + 1 program-drawn chart as the core (all PD/CC0, verified — see core KIT §5); the P6 chart is OEFENDATA (invented practice data, labelled as such on the page in Dutch + Traditional Chinese).

## 2. Content per page

Same pages as the core (see core KIT §2): P1 Champions League Tue 24 Nov (Real Madrid–PSV, Feyenoord–FC Porto) + Feyenoord's three-in-nine-days + Klassieker Sun 29 Nov + numbers box + agenda + word of the week `de klassieker` + 1912 photo + IN HET KORT + lightning quiz; P2 shoe / Black Friday / Pakjesavond (A2); P3 arrival look-back + Heel Nederland Leest (A2→B1); P4 European football + Klassieker + Eredivisie (B1); P5 Expeditie Robinson + surprises (B1); P6 buy-or-make + OEFENDATA chart (B2); P7 language (A2 voetbalwoorden, B1 verleden tijd, B2 omdat-zinnen), PAS OP clinic, HET WOORD `«de klassieker»`, readers' corner (labelled editor's example letter + disclosures), 8 golden sentences, VOLGENDE WEEK (VOL.6); P8 A–H, 38 items, reading text about Daan, dialogue, translations 137/138 Dutch→Traditional Chinese, 139/140 Traditional Chinese→Dutch, F match set, model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46, B1 73, B2 31; by type 完成句子 65, 單選 44, 詞彙配對 8, 判斷對錯 7, 造句 8, 完形單選 13, 翻譯 4, 寫作 1 (registry output, final build). Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`); `p8.py compare` vs core: CLEAN, keydiff [137, 138] — the only keys that differ are the Simplified-Chinese→Traditional-Chinese translation items; 139/140 keys are the frozen Dutch sentences, so they never differ (W47 shipped nl-zh-tw is also [137, 138]).
- P8 chip counts vs core: A2 8, B1 24, B2 3 — identical.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **min 10.125pt** (spans 582; sizes [10.125, 10.5, 14.625, 18.75]). SOP §1.1 floor is 9.75pt — passes.

## 4. Fan-out fixes (explanation-layer only)

All found by the pre-build width scan (`widthscan48.py`, 2px safety margin) or the gates run. Dutch target text, facts and keys untouched. Translation memory: W47 nl-zh-tw (`mem-zh-tw.json` + `trans_table.py` TR/TYPES) + 76 fresh translations (`fresh48.py`).

1. Kicker: 36pt/spacing=8 (`荷 語 週 報　VOL.5　DE KLASSIEKER　PAKJESAVOND`).
2. Title sizes (measured, slot CW−18 = 404.5px unless noted): P1 agenda-note 19→19pt (fits), numbers-box title `f.box` tsize 23→23, `ZO ONTHOUD JE HET　口訣` box tsize 23→21, `DE INKORTING` 24→24pt, `VOOR OF TEGEN?` 21→21pt, `HET WOORD　本週生詞` 23→23pt, `PAKJESAVOND IN VIER WOORDEN` 28→28pt, `ZINNEN VAN DE WEEK` 27→27pt, `VOLGENDE WEEK` 24→24pt, `ANTWOORDEN` 25→25pt, band title 46→46pt.
3. Bridges (CJK width scan, 20.5pt sans): A2 w=370.0 (2 lines), B2 w=341.25 (4 lines), P3C w=372.5 (2 lines); B1 bridge 2→3 lines at CW (recorded in `widthfix48.json`); capcn w=None (CW−44, natural count); dt_zh_w=391.25 (disclosure 2 lines). No orphan line-start punctuation in any scanned bridge.
4. **Kinsoku failure in the P6 chart caption (gates run 1: 10/11, nl_checks FAIL).** The caption `練習數據：虛構數字，僅供練習，非真實調查。問題：你為收禮夜做什麼？（100 名年輕人）` wrapped at 18.5pt/378.5px into `…非真實調查` / `。問題：…` / `）` — line 2 started with `。` and line 3 was a lone `）`. The width scan had not covered this caption (it is a chart caption, not a bridge). Fix: one added character — `虛構數字` → `虛構的數字` — re-measured with the real `svglib.wrap` before applying: new wrap is `…非真實調` / `查。問題：…（100 名年輕` / `人）`, all line starts clean; `map-zh-tw.json` synced with the same string. Rebuilt (run.py rc=0, zero overflow, TOTAL 150; SVG sha256 diff vs the first build: only p6-verdieping.svg changed, the other 7 pages byte-identical), re-rendered, gates re-run: **11/11, kinsoku=[]**. Chart geometry unchanged (P6 chart ends 691, content to 714.28).
5. P7 readers' corner: disclosure `截稿時未收到真實來信或第 8 版最佳作文，刊登示例信，承諾順延 VOL.6。` (2 lines at 20pt) + invitation `編輯部示例信，非真實來信。歡迎寄來你的來信和作文，VOL.6 刊登！` (2 lines). Letters-box stack ends 1927.5px, 9.5px above the ZINNEN rule (y=1937); verified visually — box bottom clear of the rule.
6. E-section directions: 137/138 `譯成繁體中文` (Dutch→Traditional Chinese), 139/140 `譯成荷蘭語` (Traditional Chinese→Dutch). 139/140 bodies translated to Traditional Chinese; keys stay Dutch.
7. Footer `De Lucerna　荷語週報 VOL.5　正文荷語　講解繁體中文` (full-width-space separators) + `第 N 版／共 8 版`; gloss prefix `譯注 | `.
8. Gate-script corrections (in `gates_nl.py`, my own scratch tool — not a shared tool, not the edition): (a) p8_compare expectation corrected from [137,138,139,140] (copied from the ja family, where all four keys are Chinese sentences) to [137,138] for the nl family — verified against the W47 shipped nl-zh-tw (`p8.py compare` also [137,138]) and the core-nl 139/140 keys (frozen Dutch sentences). (b) s11 `·`-in-footer check changed from per-file-line to per-`<text>`-element: nl SVGs are a single line, so the line-based check false-positived on the 14 legitimate `·` separators (bridges, directory, options) that the core itself carries. Footer elements contain no `·`.
9. **返修 D-ZH-TW-1（2026-11-17，第二轮复校）**：text.md L285 P6 图表说明 `虛構數字` 缺"的"字，与源（`content56.py` L143 `虛構的數字`）、SVG、web PDF 文字层三方不一致。修法：只从源重出 zh-tw text.md（`export_fanout48.py . zh-tw`），不动 SVG/PDF。重出后 diff 恰好 1 行（L285 补"的"），其余 429 行逐行相同；`虛構數字` 残留 0 处；print/web PDF SHA 未变。详见 `hidden_files/w48/scratch-fanout-nl-zh-tw-fix/FIX-LOG.md`。

## 5. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Traditional Chinese (`截稿時未收到真實來信或第 8 版最佳作文，刊登示例信，承諾順延 VOL.6。`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W48 promises honoured in the issue: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (preview — see core KIT §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 6. Build / reproduce commands

Build dir `production/2026-w48/2026-w48-nl-zh-tw/` (applied from core-nl by `hidden_files/w48/scratch-fanout-nl/apply48nl.py` with `map-zh-tw.json`; `svglib.py` copied verbatim from W47 nl-zh-tw):

```
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-zh-tw
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-nl-zh-tw-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/export_fanout48.py . zh-tw
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/gates_nl.py ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-zh-tw zh-tw
```

Deliverables in the edition dir: `De-Lucerna-VOL5-nl-zh-tw.pdf` (print, 13,878,253 bytes, sha256 `6962c0653423df5ad79bea161ef8caded67fb2bcd70ace1798a2e37f22dc4fa9`), `De-Lucerna-VOL5-nl-zh-tw-web.pdf` (web, 1,931,657 bytes, sha256 `42a537f7aa97b42a38acbb0bd9f6d3e7b9fc24b00871f34b77a0b7cc2598eca4`; < 7 MB), `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-zh-tw.text.md` (43,785 bytes, sha256 `3091bb67a65a6273716fedd05cad8e6d56b76417c1107cd7e3903362adca1b6d`, exported from the production source, never from PDF; re-exported 2026-11-17 for D-ZH-TW-1, §4.9 — 1 line changed vs the 43,782-byte / `8f6be577…` version, PDFs untouched).

Geometry notes (final build, `run.py` log): P1 headline flow ends col 2 y=1329 (bottom 1828); P1-extra ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1034; P2 col3 ends 1447.25; P2-ex ends col 3 y=2323 (bottom 2580). P3 feature ends col 1 y=809; P3 col3 ends 1106.6; P3-ex ends col 2 y=2436 (bottom 2580). P4 feature ends col 1 y=845; P4 col3 ends 1265.6; P4-ex ends col 2 y=2288 (bottom 2580). P5 main ends col 1 y=1280; P5 col3 ends 1335.6; P5-ex ends col 2 y=2317 (bottom 2580). P6 main ends col 1 y=1062; P6 chart ends 691, content to 714.28; P6 col3 ends 1026.0; P6-ex ends col 3 y=1926 (bottom 2580). P7 columns end A2 1160 / B1 1222 / B2 1371 (bottom 1560); P7 col3 ends 1927.5; P7 photo ends 1891.8; letters-box stack ends 1927.5 (< 1937 ZINNEN rule). P8 exercises end col 3 y=749 (bottom 1252); P8 pen photo placed at (1439.5, 764.69), ends 1062.14; P8 answers flow ends col 3 y=2458 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in the final build (build 1 clean; the §4.4 caption fix was a gates-level kinsoku failure, not a flow overflow).

## 7. Self-check record (builder, 2026-11-17)

- **`.text.md` full read-through: zero issues.** All 150 exercises read end-to-end (cross-checked mechanically against the core: Dutch bodies identical except 139/140 reader-language source sentences; all 150 keys identical except 137/138 by design — see `consistency48.py` log); E-section directions correct (137/138 Dutch→Traditional Chinese, 139/140 Traditional Chinese→Dutch); disclosure + invitation correct; 8 golden quotes with (Pagina N); **0 Simplified-only characters** (scanned for 读/发/国/学/对/为/说/这/让/关/实/头/乐/车/过/还/进/远/长/门/开/义/习/马/风/龙/龟/仅/刘/帅/师/复 — none found); writing ex 150 correct (99 words).
- **150-key verification vs registry (mechanical):** `p8.py extract` keys from the printed P8 SVG compared against the core via `p8.py compare` — CLEAN, keydiff [137, 138]. **Zero mismatches.**
- **8-card visual pass (rendered PNGs, all viewed):** P1 clean (masthead, kicker [36,8], lead strip, numbers box, agenda, directory, word of the week, 1912 photo, quiz 7–10); P2 clean (sint-oud photo, WIST JE DAT, EN JIJ, four-word boxes, exercises 11–28); P3 clean (gracht photo, SINTERKLAAS IN CIJFERS, exercises 29–46); P4 clean (Kinderdijk photo, HET PROGRAMMA, exercises 47–64); P5 clean (strand photo, ZO KIJK JE ROBINSON, exercises 65–82); P6 clean (OEFENDATA chart bars 42/31/15/12, VOOR OF TEGEN, exercises 83–100; chart caption after the §4.4 fix wraps in 3 clean lines, no orphan punctuation); P7 clean (A2/B1/B2 columns, PAS OP, HET WOORD, BRIEVEN box ends above the ZINNEN rule, 8 golden sentences, VOLGENDE WEEK); P8 clean (exercises 113–150 continuous, answers 1–150 complete including 150. ✓ fully above the footer, pen photo, model text 99 words). No overflow, no overlap, no residue.
- **SVG-extracted text read-through:** leftover_zh gate 0 marker chars; freeze-diff added CJK 1064 (Traditional Chinese explanation layer, expected).

## 8. Gate outputs (final build, 2026-11-17)

`gates_nl.py` (11/11 PASS; JSON `hidden_files/w48/scratch-fanout-nl/gates-zh-tw.json`):

- Builder self-check: TOTAL 150, by page 10/18/18/18/18/18/12/38, A2 46 / B1 73 / B2 31, model essay 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE warnings (final build).
- `occlusion_audit.py svg/`: selftest OK, **0 flags**.
- `p8.py extract --total 150`: noted set **150/150**; compare vs core: **CLEAN**, keydiff [137, 138].
- Freeze repro (clean-dir re-run of `run.py`, direct sha256): **8/8 MATCH**.
- Freeze diff vs core-nl: added CJK 1064 (Traditional Chinese explanation layer, expected); added Latin strings 78 (explanation layer, expected).
- nl checks: 8 golden Dutch quotes BARE exactly 1× each; kinsoku 0 (first gates run failed this check — 2 orphan lines in the P6 chart caption, fixed in §4.4, re-run clean); P6 chart bar widths [168, 124, 60, 48].
- Web vs print text layer (PyMuPDF): all 8 pages, 6537/6537 words, multiset diff **0**.
- P8 answer font size: min **10.125pt** (floor 9.75pt).
- P8 chips: core = edition {A2: 8, B1: 24, B2: 3}.
- §1.1 SVG audit: paper `#fbfaf6` ×8, no gold/brick, no `·` in footer elements, VOL.5 (no VOL.4).
- Leftover Chinese: 0 marker chars in literals + text.md.
- Render: first build lock acquired 02:30:12 UTC 2026-11-17 (available 1005 MB ≥ 500 MB gate), released 02:31:25 UTC; re-render (kinsoku fix) lock acquired 02:41:37 UTC (available 1229 MB), released 02:42:40 UTC immediately after the render, verified gone (owner.txt removed before rmdir). No EPERM / Disk quota exceeded; no other line's processes touched; no W43/W45/W46/W47 files touched.
- `.text.md` exported from source: 43,785 bytes (re-exported 2026-11-17, D-ZH-TW-1, §4.9); 142 single-exercise lines + 2 match headers + 8 match items = 150; 8 golden lines; 6 gloss lines.

## 9. Delivery note

Files only, in `production/2026-w48/2026-w48-nl-zh-tw/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The core §4 verification debt (Germany–Netherlands / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision (parent/coordinator).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text, Noto Serif/Sans CJK TC for Traditional Chinese explanations (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + kicker `荷 語 週 報　VOL.5　DE KLASSIEKER　PAKJESAVOND` on P1; every page carries the footer strip (`De Lucerna　荷語週報 VOL.5　正文荷語　講解繁體中文` + `第 N 版／共 8 版`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages; the whole edition is Traditional Chinese, no Simplified residue.
- P8 answers zone ≥ 9.75pt floor: measured 10.125pt min (see §3/§8).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).
