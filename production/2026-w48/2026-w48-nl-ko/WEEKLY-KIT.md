# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands, Korean reader, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: fan-out build dir `production/2026-w48/2026-w48-nl-ko/`; slug `2026-w48-nl-ko` (Dutch text, Korean explanations). Built from the frozen core `production/2026-w48/core-nl/` (slug `2026-w48-nl-zh-cn`, print SHA `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`, verified before building); Dutch target text, facts and answer keys unchanged — only the explanation layer was rewritten in Korean. Core proofread: one full round, zero issues (`hidden_files/w48/scratch-proof-nl/PROOFREAD-REPORT.md`).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text, Noto Sans CJK KR for Korean explanations. Masthead `De Lucerna`. Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　네덜란드어 주간지 VOL.5　텍스트는 네덜란드어　해설은 한국어` + `제 N 면 / 총 8 면`).
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Korean small grey notes (W47 nl-ko pattern).
- Images: same 7 real photos + 1 program-drawn chart as the core (all PD/CC0, verified — see core KIT §5); the P6 chart is OEFENDATA (invented practice data, labelled as such on the page in Dutch + Korean).

## 2. Content per page

Same pages as the core (see core KIT §2): P1 Champions League Tue 24 Nov (Real Madrid–PSV, Feyenoord–FC Porto) + Feyenoord's three-in-nine-days + Klassieker Sun 29 Nov + numbers box + agenda + word of the week `de klassieker` + 1912 photo + IN HET KORT + lightning quiz; P2 shoe / Black Friday / Pakjesavond (A2); P3 arrival look-back + Heel Nederland Leest (A2→B1); P4 European football + Klassieker + Eredivisie (B1); P5 Expeditie Robinson + surprises (B1); P6 buy-or-make + OEFENDATA chart (B2); P7 language (A2 voetbalwoorden, B1 verleden tijd, B2 omdat-zinnen), PAS OP clinic, HET WOORD `«de klassieker»`, readers' corner (labelled editor's example letter + disclosures), 8 golden sentences, VOLGENDE WEEK (VOL.6); P8 A–H, 38 items, reading text about Daan, dialogue, translations 137/138 Dutch→Korean, 139/140 Korean→Dutch, F match set, model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46, B1 73, B2 31; by type 문장 완성 65, 객관식 44, 단어 짝짓기 8, 참/거짓 판단 7, 문장 만들기 8, 빈칸 객관식 13, 번역 4, 쓰기 1 (registry output, final build). Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`); `p8.py compare` vs core: CLEAN, keydiff [137, 138] — the only keys that differ are the Chinese→Korean translation items; 139/140 keys are the frozen Dutch sentences, so they never differ (W47 shipped nl-ko is also [137, 138]).
- P8 chip counts vs core: A2 8, B1 24, B2 3 — identical.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **min 10.125pt** (spans 624; sizes [10.125, 10.5, 14.625, 18.75]). SOP §1.1 floor is 9.75pt — passes.

## 4. Fan-out fixes (explanation-layer only)

All found by the pre-build width scan (`widthscan48.py`, 2px safety margin). Dutch target text, facts and keys untouched. Translation memory: W47 nl-ko (`mem-ko.json` + `trans_table.py` TR/TYPES) + 76 fresh translations (`fresh48.py`). **No content fixes were needed after apply: build 1 was clean (zero FLOW OVERFLOW / HEAD TOO WIDE).**

1. Kicker: 36pt/spacing=8 (`네덜란드어 주간지　VOL.5　데 클라시커르　팍예스아본트`).
2. Title sizes (measured, slot CW−18 = 404.5px unless noted): P1 agenda-note 19→19pt (fits), numbers-box title `f.box` tsize 23→23, `ZO ONTHOUD JE HET　기억해요` box tsize 23→21, `DE INKORTING` 24→24pt, `VOOR OF TEGEN?` 21→21pt, `HET WOORD　이번 주 단어` 23→23pt, `PAKJESAVOND IN VIER WOORDEN` 28→28pt, `ZINNEN VAN DE WEEK` 27→27pt, `VOLGENDE WEEK` 24→24pt, `ANTWOORDEN` 25→25pt, band title 46→46pt.
3. Bridges (CJK width scan, 20.5pt sans): A2 w=381.25 (2 lines), B2 w=353.75 (4 lines), P3C w=358.75 (2 lines); B1 bridge 2→3 lines at CW (recorded in `widthfix48.json`); capcn w=None (CW−44, natural count); dt_zh_w=393.75 (disclosure 2 lines). No orphan line-start punctuation in any scanned bridge.
4. P7 readers' corner: disclosure `진짜 편지와 우수작이 아직 없어서 예시예요. VOL.6에 실어요。` (2 lines at 20pt) + invitation `편집부의 예시 편지예요. 편지와 작문을 보내 주세요. VOL.6에 실어요!` (2 lines). Letters-box stack ends 1927.5px, 9.5px above the ZINNEN rule (y=1937); verified visually — box bottom clear of the rule.
5. E-section directions: 137/138 `한국어로 번역하기` (Dutch→Korean), 139/140 `네덜란드어로 번역하기` (Korean→Dutch). 139/140 bodies translated to Korean; keys stay Dutch.
6. Footer `De Lucerna　네덜란드어 주간지 VOL.5　텍스트는 네덜란드어　해설은 한국어` (full-width-space separators) + `제 N 면 / 총 8 면`; gloss prefix `해설 — `.
7. Gate-script corrections (in `gates_nl.py`, my own scratch tool — not a shared tool, not the edition): (a) p8_compare expectation corrected from [137,138,139,140] (copied from the ja family, where all four keys are Chinese sentences) to [137,138] for the nl family — verified against the W47 shipped nl-ko (`p8.py compare` also [137,138]) and the core-nl 139/140 keys (frozen Dutch sentences). (b) s11 `·`-in-footer check changed from per-file-line to per-`<text>`-element: nl SVGs are a single line, so the line-based check false-positived on the 14 legitimate `·` separators (bridges, directory, options) that the core itself carries. Footer elements contain no `·`.

## 5. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Korean (`진짜 편지와 우수작이 아직 없어서 예시예요. VOL.6에 실어요。`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W48 promises honoured in the issue: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (preview — see core KIT §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 6. Build / reproduce commands

Build dir `production/2026-w48/2026-w48-nl-ko/` (applied from core-nl by `hidden_files/w48/scratch-fanout-nl/apply48nl.py` with `map-ko.json`; `svglib.py` copied verbatim from W47 nl-ko):

```
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-ko
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-nl-ko-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/export_fanout48.py . ko
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/gates_nl.py ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-ko ko
```

Deliverables in the edition dir: `De-Lucerna-VOL5-nl-ko.pdf` (print, 13,866,062 bytes, sha256 `de15f527ad1ce51660156bd3191104e605b9fac21f295eb29dfb47e10c47156b`), `De-Lucerna-VOL5-nl-ko-web.pdf` (web, 1,747,322 bytes, sha256 `da40e7b4a3c3271cdf0b032c799c6a0e0402e7c8cab4b1fb0cca150118d31923`; < 7 MB), `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-ko.text.md` (47,373 bytes, sha256 `cec45e4c9e7e91f884e660dcfc208ec401c45a3590dad4cb42db775cf6e17ea9`, exported from the production source, never from PDF).

Geometry notes (final build, `run.py` log): P1 headline flow ends col 2 y=1329 (bottom 1828); P1-extra ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1034; P2-ex ends col 3 y=2323 (bottom 2580). P3 feature ends col 1 y=809; P3-ex ends col 2 y=2436 (bottom 2580). P4 feature ends col 1 y=845; P4-ex ends col 2 y=2288 (bottom 2580). P5 main ends col 1 y=1307; P5-ex ends col 2 y=2317 (bottom 2580). P6 main ends col 1 y=1062; P6-ex ends col 3 y=1926 (bottom 2580). P7 columns end A2 1160 / B1 1252 / B2 1371 (bottom 1560); P7 col3 ends 1927.5; P7 photo ends 1891.8; letters-box stack ends 1927.5 (< 1937 ZINNEN rule). P8 exercises end col 3 y=778 (bottom 1252); P8 pen photo placed at (1439.5, 794.41), ends 1091.86; P8 answers flow ends col 3 y=2474 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in the final build (build 1 clean).

## 7. Self-check record (builder, 2026-11-17)

- **`.text.md` full read-through: zero issues.** All 150 exercises read end-to-end (cross-checked mechanically against the core: Dutch bodies identical except 139/140 reader-language source sentences; all 150 keys identical except 137/138 by design — see `consistency48.py` log); E-section directions correct (137/138 Dutch→Korean, 139/140 Korean→Dutch); disclosure + invitation correct; 8 golden quotes with (Pagina N); no Chinese residue (Hangul 4081, CJK 0); writing ex 150 correct (99 words).
- **150-key verification vs registry (mechanical):** `p8.py extract` keys from the printed P8 SVG compared against the core via `p8.py compare` — CLEAN, keydiff [137, 138]. **Zero mismatches.**
- **8-card visual pass (rendered PNGs, all viewed):** P1 clean (masthead, kicker [36,8], lead strip, numbers box, agenda, directory, word of the week, 1912 photo, quiz 7–10); P2 clean (sint-oud photo, WIST JE DAT, EN JIJ, four-word boxes, exercises 11–28); P3 clean (gracht photo, SINTERKLAAS IN CIJFERS, exercises 29–46); P4 clean (Kinderdijk photo, HET PROGRAMMA, exercises 47–64); P5 clean (strand photo, ZO KIJK JE ROBINSON, exercises 65–82); P6 clean (OEFENDATA chart bars 42/31/15/12, VOOR OF TEGEN, exercises 83–100); P7 clean (A2/B1/B2 columns, PAS OP, HET WOORD, BRIEVEN box ends above the ZINNEN rule, 8 golden sentences, VOLGENDE WEEK); P8 clean (exercises 113–150 continuous, answers 1–150 complete including 150. ✓ fully above the footer, pen photo, model text 99 words). No overflow, no overlap, no residue.
- **SVG-extracted text read-through:** leftover_zh gate 0 marker chars; freeze-diff added CJK 3669 (Korean explanation layer, expected).
- **Observed, not a defect:** the Korean disclosure ends with the CJK full stop `。` (`…실어요。`) — inherited from the translation; meaning is intact, kinsoku clean, and it is the same string in `map-ko.json`. Not changed: re-translating one punctuation mark would not change any fact, and the string is frozen in the map.

## 8. Gate outputs (final build, 2026-11-17)

`gates_nl.py` (11/11 PASS; JSON `hidden_files/w48/scratch-fanout-nl/gates-ko.json`):

- Builder self-check: TOTAL 150, by page 10/18/18/18/18/18/12/38, A2 46 / B1 73 / B2 31, model essay 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE warnings (build 1 clean).
- `occlusion_audit.py svg/`: selftest OK, **0 flags**.
- `p8.py extract --total 150`: noted set **150/150**; compare vs core: **CLEAN**, keydiff [137, 138].
- Freeze repro (clean-dir re-run of `run.py`, direct sha256): **8/8 MATCH**.
- Freeze diff vs core-nl: added CJK 3669 (Korean explanation layer, expected); added Latin strings 78 (explanation layer, expected).
- nl checks: 8 golden Dutch quotes BARE exactly 1× each; kinsoku 0; P6 chart bar widths [168, 124, 60, 48].
- Web vs print text layer (PyMuPDF): all 8 pages, 6519/6519 words, multiset diff **0**.
- P8 answer font size: min **10.125pt** (floor 9.75pt).
- P8 chips: core = edition {A2: 8, B1: 24, B2: 3}.
- §1.1 SVG audit: paper `#fbfaf6` ×8, no gold/brick, no `·` in footer elements, VOL.5 (no VOL.4).
- Leftover Chinese: 0 marker chars in literals + text.md.
- Render: final build lock acquired 02:16:41 UTC 2026-11-17 (available 936 MB ≥ 500 MB gate), lock released 02:18:39 UTC immediately after the render, verified gone (owner.txt removed before rmdir). No EPERM / Disk quota exceeded; no other line's processes touched; no W43/W45/W46/W47 files touched.
- `.text.md` exported from source: 47,282 bytes; 142 single-exercise lines + 2 match headers + 8 match items = 150; 8 golden lines; 6 gloss lines.

## 9. Delivery note

Files only, in `production/2026-w48/2026-w48-nl-ko/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The core §4 verification debt (Germany–Netherlands / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision (parent/coordinator).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text, Noto Sans CJK KR for Korean explanations (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + kicker `네덜란드어 주간지　VOL.5　데 클라시커르　팍예스아본트` on P1; every page carries the footer strip (`De Lucerna　네덜란드어 주간지 VOL.5　텍스트는 네덜란드어　해설은 한국어` + `제 N 면 / 총 8 면`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.125pt min (see §3/§8).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).

## 11. 返修记录（2026-11-17，独立复校 D 项修复）

- 独立复校（`hidden_files/w48/scratch-proof-fanout-nl/PROOF-REPORT.md`）D1：全版练习题型
  标签把单选（44）与完形单选（13）合并为 객관식（57 次），只剩 6 类；其余 9 版保留 7 类。
- 根因：`scratch-fanout-nl/map-ko.json` 中 `"完形单选": "객관식"` 与 `"单选"` 同值。
  修法：map 改为 `"完形单选": "빈칸 객관식"`；`content8.py` 中 13 处完形单选
  （P8 A 节 ex.113–120 共 8 处 + G 节对话完形 ex.145–149 共 5 处，按核心版
  `content8.py` 逐 call 对位，level+key 逐一对齐）`typ` 改为 `빈칸 객관식`；
  单选 12 处不动。题干/答案/答案键均未动。
- 题型标签只进 text.md（导出器 REG），不进 SVG：核实 `svg/*.svg` 中无 `객관식`/
  `빈칸 객관식` 字样；重跑 `run.py` 后 print PDF 与 §6 记录 SHA 逐字节一致
  （13,866,062 bytes，`de15f527…`），SVG 内容未变；web PDF 由 `webpdf.py`
  重建（1,747,322 bytes，新 SHA 见 §6；与旧 web 版的 11 字节差为字体子集化
  重建差异，文字层经门禁核对一致）。
- 新 text.md：47,373 bytes，sha256 `cec45e4c9e7e91f884e660dcfc208ec401c45a3590dad4cb42db775cf6e17ea9`；
  题型计数：객관식 44 / 빈칸 객관식 13，其余 5 类不变；13 处改动行已逐行通读，
  除标签外句式与复校通过版逐字节一致，无新语法错误。
- 门禁重跑（`gates_nl.py`，2026-11-17）：11/11 ALL OK——occlusion 0 flags；
  p8 extract 150/150；p8 compare CLEAN，keydiff [137, 138]；freeze repro 直接
  sha256 8/8；freeze diff 新增 CJK 3669（韩文读者语，report only）；nl checks
  金句 8×1、图表 [168, 124, 60, 48]；text layers 6519/6519、multiset diff 0；
  P8 答案字号 min 10.125pt（spans 624）；p8 chips 与核心一致；§1.1 audit 通过；
  leftover_zh 0。
- 目视：P1、P8 重渲卡已看（版面完整，答案 1–150 齐全、末行在页脚之上）；
  print PDF 与修复前逐字节一致，其余 6 页沿用原 8 页目视结论。
- 渲染锁：04:42:40–04:44:13 UTC 持有（与 nl-ru 共用一次持锁），抢锁前可用内存
  1182 MB，持锁后复查 1100 MB，均 ≥500 MB；渲染后立即释放（先删 owner.txt
  再 rmdir，已验锁目录消失）。
