# WEEKLY KIT — De Lucerna, VOL.5 (Nederlands, Japanese reader, W48)

## 1. Spec

- Issue week: Mon 23 Nov – Sun 29 Nov 2026; slug week `2026-w48`; frontmatter week `2026-W48`; weekStart `2026-11-23`, weekEnd `2026-11-29`. VOL.5 confirmed via `tools/tables.py vol 2026-W48`.
- Edition: fan-out build dir `production/2026-w48/2026-w48-nl-ja/`; slug `2026-w48-nl-ja` (Dutch text, Japanese explanations). Built from the frozen core `production/2026-w48/core-nl/` (slug `2026-w48-nl-zh-cn`, print SHA `67ad1cfe4cbb8765468048ecbc6c5b6ea84cf51a01f68880793acd411bc3f1b2`, verified before building); Dutch target text, facts and answer keys unchanged — only the explanation layer was rewritten in Japanese. Core proofread: one full round, zero issues (`hidden_files/w48/scratch-proof-nl/PROOFREAD-REPORT.md`).
- Format: 8 pages, 1950×2700, 4 columns, newsprint `#fbfaf6`, cloth green `#37402f`, olive `#46581f`; Newsreader for Latin target text, Noto Serif/Sans CJK JP for Japanese explanations. Masthead `De Lucerna`. Pairing carried by the P1 subtitle slot + the pairing strip/footer on every page (`De Lucerna　オランダ語週刊 VOL.5　本文はオランダ語　解説は日本語` + `Nページ（全8ページ）`).
- P1 headline "Dinsdag: PSV in Madrid, Feyenoord thuis" = 34 non-whitespace characters ≤ 56 (`tools/cover.mjs` LIMITS.headline, other class).
- Levels A2–B2. Explanation layer: Dutch target text + Japanese small grey notes (W47 nl-ja pattern).
- Images: same 7 real photos + 1 program-drawn chart as the core (all PD/CC0, verified — see core KIT §5); the P6 chart is OEFENDATA (invented practice data, labelled as such on the page in Dutch + Japanese).

## 2. Content per page

Same pages as the core (see core KIT §2): P1 Champions League Tue 24 Nov (Real Madrid–PSV, Feyenoord–FC Porto) + Feyenoord's three-in-nine-days + Klassieker Sun 29 Nov + numbers box + agenda + word of the week `de klassieker` + 1912 photo + IN HET KORT + lightning quiz; P2 shoe / Black Friday / Pakjesavond (A2); P3 arrival look-back + Heel Nederland Leest (A2→B1); P4 European football + Klassieker + Eredivisie (B1); P5 Expeditie Robinson + surprises (B1); P6 buy-or-make + OEFENDATA chart (B2); P7 language (A2 voetbalwoorden, B1 verleden tijd, B2 omdat-zinnen), PAS OP clinic, HET WOORD `«de klassieker»`, readers' corner (labelled editor's example letter + disclosures), 8 golden sentences, VOLGENDE WEEK (VOL.6); P8 A–H, 38 items, reading text about Daan, dialogue, translations 137/138 Dutch→Japanese, 139/140 Japanese→Dutch, F match set, model essay `Mijn week met Europees voetbal en Sinterklaas` (99 words).

## 3. Measured exercise counts

- TOTAL 150; by page 10 / 18 / 18 / 18 / 18 / 18 / 12 / 38; by level A2 46, B1 73, B2 31; by type 文の完成 65, 選択問題 44, 対応付け 8, 正誤判断 7, 文を作る 8, 穴埋め選択 13, 翻訳 4, 作文 1 (registry output, final build). Model essay 99 words (80–100 band).
- P8 answers: registry-generated, printed set 150/150 (`p8.py extract`); `p8.py compare` vs core: CLEAN, keydiff [137, 138] — the only keys that differ are the Chinese→Japanese translation items; 139/140 keys are the frozen Dutch sentences, so they never differ (W47 shipped nl-ja is also [137, 138]).
- P8 chip counts vs core: A2 8, B1 24, B2 3 — identical.
- P8 answer font size, measured with PyMuPDF on the print PDF, page 8, answers zone: **min 10.125pt** (spans 568; sizes [10.125, 10.5, 14.625, 18.75]). SOP §1.1 floor is 9.75pt — passes.

## 4. Fan-out fixes (explanation-layer only)

All found by the pre-build width scan (`widthscan48.py`, 2px safety margin), the build-1 render, or the 8-page visual pass. Dutch target text, facts and keys untouched. Translation memory: W47 nl-ja (`mem-ja.json` + `trans_table.py` TR/TYPES) + 76 fresh translations (`fresh48.py`).

1. Kicker: 36pt/spacing=8 (`オ ラ ン ダ 語 週 刊　VOL.5　DE KLASSIEKER　PAKJESAVOND`).
2. Title sizes (measured, slot CW−18 = 404.5px unless noted): P1 agenda-note 19→19pt (fits), numbers-box title `f.box` tsize 23→23, `ZO ONTHOUD JE HET　こう覚えよう` box tsize 23→21, `DE INKORTING` 24→24pt, `VOOR OF TEGEN?` 21→21pt, `HET WOORD　今週の言葉` 23→23pt, `PAKJESAVOND IN VIER WOORDEN` 28→28pt, `ZINNEN VAN DE WEEK` 27→27pt, `VOLGENDE WEEK` 24→24pt, `ANTWOORDEN` 25→25pt, band title 46→46pt.
3. Bridges (CJK width scan, 20.5pt sans): A2 w=360.0 (2 lines), B2 w=380.0 (4 lines), P3C w=375.0 (2 lines); B1 bridge 2→3 lines at CW (recorded in `widthfix48.json`); capcn w=None (CW−44, natural count); dt_zh_w=416.25 (disclosure 2 lines). No orphan line-start punctuation in any scanned bridge.
4. **P1-headline overflow (build 1: `FLOW OVERFLOW [P1-headline] col 2 y=1797 need 99 bottom 1828`, flow ended y=1942).** Cause: the DE WEEK IN CIJFERS box items carry a redundant parenthetical that repeats the same date/teams in Japanese (e.g. `24 — 11月：レアル・マドリード対PSV；フェイエノールト対FCポルト（11月24日：レアル–PSV；フェイエノールト–ポルト）`); at the box inner width 386.5px the 4 items took 13 lines vs the core's 11, and the column-break cascade wasted a further ~400px. Fix: dropped the pure-repeat parenthetical from all 4 items (lead + Japanese gloss kept, nothing else removed). Final build: `flow[P1-headline] ended col 2/2 y=1243`.
5. **P8-keys overflow (build 1: `FLOW OVERFLOW [P8-keys] col 3 y=2552 need 16 bottom 2560`, flow ended y=2590).** 14 answer notes wrapped to 2 lines in the 422.5px answers column. Fix: shortened 6 notes to one line each (keys untouched): #2 `火曜日、PSVはマドリードでレアル・マドリードとアウェーで対戦` → `火曜日、PSVはマドリードでアウェー戦`; #11 `シンタクラースは先週末グラーフェとアムステルダムに到着した` → `シンタクラースは先週末、両都市に到着した`; #62 `間違い：フェイエノールトは日曜日にアヤックスと対戦する` → `誤り：日曜日の相手はアヤックス`; #64 `正しい：ヘーレンフェーンはフェイエノールトに5–3で勝った` → `正しい：ヘーレンフェーンが5–3で勝利`; word-order notes abbreviated de-style: #97/#133 `主語＋動詞＋時間` → `主＋動＋時間`, #134 `主語＋動詞＋目的語＋場所` → `主＋動＋目的語＋場所`, #135 `主語 + 動詞 + 時間 + 目的語` → `主＋動＋時間＋目的語`. The P6 word-order notes #98/#99/#100 keep the full-word form (W47 pattern). `map-ja.json` values were re-synced for all shortened strings. Final build: zero FLOW OVERFLOW; `flow[P8-keys] ended col 3/3 y=2488 (bottom 2560)`.
6. P7 readers' corner: disclosure `本当の手紙も優秀作もまだ届かず — 例です。VOL.6に。` (2 lines at 20pt) + invitation `編集部の見本の手紙です。手紙と作文をお寄せください。VOL.6 に掲載！` (2 lines). Letters-box stack ends 1927.5px, 9.5px above the ZINNEN rule (y=1937); verified visually — box bottom clear of the rule.
7. E-section directions: 137/138 `日本語に訳す` (Dutch→Japanese), 139/140 `オランダ語に訳す` (Japanese→Dutch). 139/140 bodies translated to Japanese; keys stay Dutch.
8. Footer `De Lucerna　オランダ語週刊 VOL.5　本文はオランダ語　解説は日本語` (full-width-space separators) + `Nページ（全8ページ）`; gloss prefix `解説 — `.
9. Gate-script corrections (in `gates_nl.py`, my own scratch tool — not a shared tool, not the edition): (a) p8_compare expectation corrected from [137,138,139,140] (copied from the ja family, where all four keys are Chinese sentences) to [137,138] for the nl family — verified against the W47 shipped nl-ja (`p8.py compare` also [137,138]) and the core-nl 139/140 keys (frozen Dutch sentences). (b) s11 `·`-in-footer check changed from per-file-line to per-`<text>`-element: nl SVGs are a single line, so the line-based check false-positived on the 14 legitimate `·` separators (bridges, directory, options) that the core itself carries. Footer elements contain no `·`.

## 5. Readers' corner — honest note

No real reader letters / best P8 texts are known to have arrived (F-MAIL rule: only letters the user sends directly count; none received at cut-off). The corner prints a clearly labelled editor's example (`Anna (voorbeeldbrief van de redactie)`) PLUS on-page disclosure in Dutch (`Ter perse: nog geen echte brieven of beste pagina-8-teksten binnen — daarom dit voorbeeld; belofte naar VOL.6.`) and Japanese (`本当の手紙も優秀作もまだ届かず — 例です。VOL.6に。`) plus invitation line. Promise carried forward to VOL.6. If real letters arrive later, the corner must be rebuilt. W48 promises honoured in the issue: Champions League Tue 24 Nov Real Madrid–PSV + Feyenoord–FC Porto (preview — see core KIT §4 debt, no invented result), Sun 29 Nov Feyenoord–Ajax (preview), Pakjesavond 5 Dec preview, letters + best essay (editor's example + disclosure, rolls to VOL.6).

## 6. Build / reproduce commands

Build dir `production/2026-w48/2026-w48-nl-ja/` (applied from core-nl by `hidden_files/w48/scratch-fanout-nl/apply48nl.py` with `map-ja.json`; `svglib.py` copied verbatim from W47 nl-ja):

```
cd ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-ja
~/workspace/weekly-git/tools/venv/bin/python run.py      # one process: content12 -> 34 -> 56 -> 7 -> 8
~/workspace/weekly-git/tools/venv/bin/python render.py   # cards + print PDF (cairosvg + pypdf)
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg De-Lucerna-VOL5-nl-ja-web.pdf
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/export_fanout48.py . ja
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/goals/lucernaread-social-media-operations/hidden_files/w48/scratch-fanout-nl/gates_nl.py ~/workspace/weekly-git/production/2026-w48/2026-w48-nl-ja ja
```

Deliverables in the edition dir: `De-Lucerna-VOL5-nl-ja.pdf` (print, 18,019,347 bytes, sha256 `ee4b7b0f038d437e6689235995636ac021f516c719cf7e23c305f0747336b388`), `De-Lucerna-VOL5-nl-ja-web.pdf` (web, 1,910,945 bytes, sha256 `5014e56c58b5f041c4b6a30c9b90a2153770479b4fb9aa5ca857d61358adbc03`; < 7 MB), `svg/`, `cards/`, `WEEKLY-KIT.md`, `ABSTRACT.txt`, `2026-w48-nl-ja.text.md` (47,425 bytes, sha256 `0b6f3dae314fad8ad3df9f0f9a88dda8dea7e0f5a06dda67a25431dd4d21bc7b`, exported from the production source, never from PDF).

Geometry notes (final build, `run.py` log): P1 headline flow ends col 2 y=1243 (bottom 1828); P1-extra ends y=2298 (bottom 2300); P1 quiz ends col 3 y=2491 (bottom 2560). P2 feature ends col 1 y=1062; P2-ex ends col 3 y=2323 (bottom 2580). P3 feature ends col 1 y=809; P3-ex ends col 2 y=2436 (bottom 2580). P4 feature ends col 1 y=845; P4-ex ends col 2 y=2406 (bottom 2580). P5 main ends col 1 y=1337; P5-ex ends col 2 y=2317 (bottom 2580). P6 main ends col 1 y=1062; P6-ex ends col 3 y=1926 (bottom 2580). P7 columns end A2 1190 / B1 1252 / B2 1371 (bottom 1560); P7 col3 ends 1956.5; P7 photo ends 1891.8; letters-box stack ends 1927.5 (< 1937 ZINNEN rule). P8 exercises end col 3 y=778 (bottom 1252); P8 pen photo placed at (1439.5, 794.41), ends 1091.86; P8 answers flow ends col 3 y=2488 (bottom 2560). No FLOW OVERFLOW / HEAD TOO WIDE in the final build (build 1 had the §4.4/§4.5 overflows, fixed at source and re-rendered).

## 7. Self-check record (builder, 2026-11-17)

- **`.text.md` full read-through: zero issues.** All 150 exercises read end-to-end (cross-checked mechanically against the core: Dutch bodies identical except 139/140 reader-language source sentences; all 150 keys identical except 137/138 by design — see `consistency48.py` log); E-section directions correct (137/138 Dutch→Japanese, 139/140 Japanese→Dutch); disclosure + invitation correct; 8 golden quotes with (Pagina N); no Chinese residue (the single `国` is in `全国到着`, correct Japanese shinjitai); writing ex 150 correct (99 words).
- **150-key verification vs registry (mechanical):** `p8.py extract` keys from the printed P8 SVG compared against the core via `p8.py compare` — CLEAN, keydiff [137, 138]. **Zero mismatches.**
- **8-card visual pass (rendered PNGs, all viewed):** P1 clean (masthead, kicker [36,8], lead strip, numbers box after the §4.4 fix, agenda, directory, word of the week, 1912 photo, quiz 7–10); P2 clean (sint-oud photo, WIST JE DAT, EN JIJ, four-word boxes, exercises 11–28); P3 clean (gracht photo, SINTERKLAAS IN CIJFERS, exercises 29–46); P4 clean (Kinderdijk photo, HET PROGRAMMA, exercises 47–64); P5 clean (strand photo, ZO KIJK JE ROBINSON, exercises 65–82); P6 clean (OEFENDATA chart bars 42/31/15/12, VOOR OF TEGEN, exercises 83–100); P7 clean (A2/B1/B2 columns, PAS OP, HET WOORD, BRIEVEN box ends above the ZINNEN rule, 8 golden sentences, VOLGENDE WEEK); P8 clean (exercises 113–150 continuous, answers 1–150 complete including 150. ✓ fully above the footer, pen photo, model text 99 words). No overflow, no overlap, no residue.
- **SVG-extracted text read-through:** leftover_zh gate 0 marker chars; freeze-diff added CJK 3555 (Japanese explanation layer, expected).

## 8. Gate outputs (final build, 2026-11-17)

`gates_nl.py` (11/11 PASS; JSON `hidden_files/w48/scratch-fanout-nl/gates-ja.json`):

- Builder self-check: TOTAL 150, by page 10/18/18/18/18/18/12/38, A2 46 / B1 73 / B2 31, model essay 99 words, zero FLOW OVERFLOW / HEAD TOO WIDE warnings (final build; build 1 had the P1-headline and P8-keys overflows fixed in §4.4/§4.5).
- `occlusion_audit.py svg/`: selftest OK, **0 flags**.
- `p8.py extract --total 150`: noted set **150/150**; compare vs core: **CLEAN**, keydiff [137, 138].
- Freeze repro (clean-dir re-run of `run.py`, direct sha256): **8/8 MATCH**.
- Freeze diff vs core-nl: added CJK 3555 (Japanese explanation layer, expected); added Latin strings 78 (explanation layer, expected).
- nl checks: 8 golden Dutch quotes BARE exactly 1× each; kinsoku 0; P6 chart bar widths [168, 124, 60, 48].
- Web vs print text layer (PyMuPDF): all 8 pages, 6411/6411 words, multiset diff **0**.
- P8 answer font size: min **10.125pt** (floor 9.75pt).
- P8 chips: core = edition {A2: 8, B1: 24, B2: 3}.
- §1.1 SVG audit: paper `#fbfaf6` ×8, no gold/brick, no `·` in footer elements, VOL.5 (no VOL.4).
- Leftover Chinese: 0 marker chars in literals + text.md.
- Render: final build lock acquired 02:09:13 UTC 2026-11-17 (available 1303 MB ≥ 500 MB gate), lock released 02:10:15 UTC immediately after the render, verified gone (owner.txt removed before rmdir). No EPERM / Disk quota exceeded; no other line's processes touched; no W43/W45/W46/W47 files touched.
- `.text.md` re-exported from source after the §4.4/§4.5 fixes: 47,425 bytes; 142 single-exercise lines + 2 match headers + 8 match items = 150; 8 golden lines; 6 gloss lines.

## 9. Delivery note

Files only, in `production/2026-w48/2026-w48-nl-ja/`. No push, no insert, no `lint.mjs --write`, no Discord, no chat dumps. NOT inserted into the weekly repo — coordinator inserts serially. The core §4 verification debt (Germany–Netherlands / round-13 / Champions League / Klassieker scores) is an open item for a post-2026-11-29 patch decision (parent/coordinator).

## 10. §1.1 visual-spec audit (final build, against the shipped SVGs/cards)

- Palette/fonts: newsprint `#fbfaf6` page, cloth-green `#37402f` header bands, olive `#46581f` accents, cream `#f0eee5` boxes; Newsreader for Dutch target text, Noto Serif/Sans CJK JP for Japanese explanations (incl. the UnifrakturMaguntia masthead) — confirmed on all 8 rendered cards.
- Layout: 8 pages, 1950×2700, 4 columns; masthead `De Lucerna` + kicker `オ ラ ン ダ 語 週 刊　VOL.5　DE KLASSIEKER　PAKJESAVOND` on P1; every page carries the footer strip (`De Lucerna　オランダ語週刊 VOL.5　本文はオランダ語　解説は日本語` + `Nページ（全8ページ）`, N = 1–8, verified on all cards) and the level kicker in the top band.
- Images: one PD/CC0 image per page (P1–P5, P7, P8 photos + P6 program-drawn OEFENDATA chart), each with a caption and a credit line naming the source; no image carries text; no halftone.
- Reader-facing cleanliness: no internal labels, no week/language codes, no repo links, no SOP/proofread wording anywhere on the pages (checked in the full print text); the readers' corner example is explicitly labelled as an editor's example in both languages.
- P8 answers zone ≥ 9.75pt floor: measured 10.125pt min (see §3/§8).
- Cover-relevant: P1 headline 34 chars ≤ 56; the P1 lead and the 6 secondary stories are the cover inputs (cover.json is the coordinator's step, not this build's).
