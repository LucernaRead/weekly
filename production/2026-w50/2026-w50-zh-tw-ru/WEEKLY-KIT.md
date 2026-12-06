# Lucerna Weekly — VOL.7 Traditional Chinese × Russian (W50 zh-tw-fanout-E)

## Edition identity

- **Pairing:** zh-tw × ru — Traditional Chinese text, explanations in Russian.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-ru`. Edition dir: `production/2026-w50/2026-w50-zh-tw-ru/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　ТАЙВАНЬ И ГОНКОНГ`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　Объяснения на русском` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.
- **ru structure note:** unlike nl/pt, this edition keeps the CJK section labels frozen and translates only the gloss (e.g. `耶誕演唱會小表　Концерт`); the serif layer is CJK (target text) and the Russian sits in the sans explanation layer. The TO-FILL placeholder texts are the core's English (untranslated, same length as the core).

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` build 10 (pre-fill round6 zero findings; fix5 2026-12-05: 《雙囍》 competition awards 3項, tied with 《功夫》,並列本屆最多; light-show 18:00/6點). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Russian; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were patched in place from the Nov-30 fan-out-B/C base (delta map `map-ru-b10.json`, 240 entries) to core build 10, then fixed in the fit/layout rounds (see "Fix record" below). Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 147-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (core build-11 sync, render 2026-12-06 13:07–13:08 UTC — supersedes the FIX 1 values below)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-ru.pdf` (print) | 9656819 | `fc5450e201f0a66a9dad411932f55b5065bcee192a3c8ea0d5fb505e5e1506c8` |
| `Lucerna-VOL7-zh-tw-ru-web.pdf` (web, text layer) | 2002211 | `71e87eff8892697691779fde83839373ba0305807f1c55fab1f77fefd0938649` |
| `2026-w50-zh-tw-ru.text.md` | 66463 | `10fb554dee49344208e03d02a9757d48661932f2b743e862de492b1f907803b1` |

- Previous (FIX 1 re-render, 2026-12-06 08:28 UTC): print 9653062 `e6983eaaa519128e8a7ded1b4c469757f99a8df2ce4eb076475b02d0b079c2e0`, web 1993904 `504081a2c65a850b0c8d65e42683f4c2c3cc929efcccffb28e9fb18e1f7e1cba`, text.md 65216 `04e1c5b89bd8f0154db8da8a09ea8cc05972d2388745a956d041d48286b3c9f9`.

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## Core build-11 sync (2026-12-06)

Synced to core-zh-tw build 11 (filled 2026-12-06 08:57 UTC; core print
9,679,312 B SHA `73b69c5f…160946f`, web 2,023,427 B SHA `303485af…55f4415c`).
Three TO-FILL boxes filled verbatim from the core (27 source edits,
`apply_sync.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`):

- P2 weather box (370 → 492): CWA Dec 7–12 forecast + Dec 13 outlook; box
  title drops （待補）; Russian gloss rewritten.
- P4 results box (300 → 896): TPBL Dec 2/4/5 results + squash finalists
  (11 items); 「你呢？」 box + HBL note shifted +578px (offsets 318 → 896 —
  the yy line too; the first en run missed it and was caught in diff review).
  Dec 6 games + squash finals stay as pending lines for the evening sync.
- P5 live box (350 → 757): Dec 5 concert-night live reports + AAA Day 1
  (5 items); orphan fix 首度擴大為雙日 → 首度雙日. Ashin Dec 6 + AAA Day 2
  stay as pending lines for the evening sync.

Gates (rendered 2026-12-06 13:07–13:08 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync-dec06/`): lock acquired 12:59:12
instantly; memory gate waited ~8 min (spike to 691MB at 13:07:03); run.py
TOTAL 150 RC=0; checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated
PASS (added CJK set EMPTY; cjk_added_total multiset {賣:1} — the taught-word
char from FIX 1, already adjudicated in the FIX 1 log; latin_added_total
138); p8 extract 150/150, compare CLEAN (keydiff=[]); occlusion 0 flags
(selftest OK); boxtitle 53 titles / 768 body lines / 0 DEFECT / 0 OBSERVE;
spill 0 SPILL / 173 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 120314 B = 120314 B,
text multiset identical); SVG check vs true pre-sync baseline: only
p2/p4/p5 changed, p1/p3/p6/p7/p8 byte-identical (p7 `ec1f4d1d…` = FIX 1
final).

FIX 1 survival (verified post-render, text.md + SVG text layer, joined-text
check): «тайваньских долларов» 6× in text.md and 6× in SVG (P5 glosses +
P8 keys), «юаней» 0, «ASHIN A:LIVE» 1, «ASHIN LIVE» 0; P7 Chinese words
(text layer, wrap-proof counts per FIX 1 log): 聖誕 8, 市集 11, 燈飾 3,
熱紅酒 3, 壓軸 5, 開場 3, 賣完 4, 最終回 4, 時間軸 4, 取捨 3, 同夜 3,
預算 3 — identical to the FIX 1 text-layer counts. Visual QA: P2/P4/P5
cards read at full resolution — weather/results/live boxes filled with
Russian glosses, no overflow or clipping; 「你呢？」 box correctly below the
results box; P7 Chinese words inline in all three columns.

## SVG sources (sha256, for freeze reproduction — round-7, 2026-12-05; p5/p7/p8 re-rendered by FIX 1, 2026-12-06)

- `p1-front.svg` `0d0dfe8365b70461d0102f5ac20ea9d5055b7a119f5583d8a22d09047d31491c`
- `p2-life.svg` `e515838ab9350bef9e3a229338d2300dfb1dc11dba761a64085b7550f481667e` (build-11 sync)
- `p3-culture.svg` `fed57c161ee4f3e00ccd20bf11c93b60902de6f8b2cb7276754430df5dc75304`
- `p4-sport.svg` `e66128b2f5c4849f2e5c87b033bae6072286183686c957d781bd24ecf966b0c5` (build-11 sync)
- `p5-youth.svg` `b54448dd2ded03d03a3368d2fc0492a87177feeb7d55ff6725875a3a3235043f` (build-11 sync)
- `p6-deep.svg` `fbeabee11c66fa1a927d3ebed2e8fa251c0ae9541ab8e09821c336b079a8b782`
- `p7-lang.svg` `ec1f4d1df9a20bdfdacc220df1467996746bed80e513bc4e7df427d57f84c254`
- `p8-test.svg` `d9b77034e332e1eafb6a0e50086f166ccaed2821256b27195aecf3f112a63f6a`

## Gates (FIX 1 re-render, 2026-12-06 08:28 UTC; logs in `hidden_files/w50/scratch-zh-tw-ru-fix1/`; round-7 values in `hidden_files/w50/scratch-zh-tw-fanout-e/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE |
| `checks.py` | CHECKS PASS |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED, see below (`freeze-diff-ru-fix1.json`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-ru-fix1.json`) |
| `p8.py compare` vs core | CLEAN, missing [] extra [] keydiff [] (`p8-compare-ru-fix1.json`) |
| `p8.py keydist` | single-letter 79 {'B':26,'C':25,'A':28} = core (round-7; unchanged by FIX 1 — no keys changed) |
| `occlusion_audit.py` | rc=0, 0 flags (`occlusion-ru-fix1.json`) |
| `boxtitle_check.py` | 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 0 SPILL (39 boxes, 173 OBSERVE) |
| print/web text (PyMuPDF, position-sorted, per page) | identical on all 8 pages, posdiff=0 msdiff=0; pdftotext print 60815 B / web 60817 B (see below) |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt |
| TO-FILL occurrences in SVG | 3 (same as core build 10) |

- **pdftotext_bytes adjudication (text-ordering artifact, no fix):** print 60815 B vs web 60817 B (diff -2B, outside the gate's ±1B heuristic) — same fontTools subsetting reordering as the round-7 adjudication (P1 «2026年12月7日至12月13日» + «ТАЙВАНЬ И ГОНКОНГ» order differs, content identical). print_web_text passes 8/8, so the text layers match. (+51 B vs round-7 on both PDFs: the restored P7 Chinese words + the longer «тайваньских долларов» glosses/keys.)
- **Freeze `--strict-cjk` adjudication (rc=1, no fix — core-fill drift + 1 taught-word char):** TOTAL added CJK 72. Of these, 71 are the old TO-FILL placeholder strings on P2 (+28), P4 (+18), P5 (+25) — «本週天氣（待補）», «本週賽果（待補）», «現場與得獎（待補）», «請見右邊的待補框», «截稿後補» etc. The core was re-rendered 2026-12-06 08:14 UTC by the separate core-fill work (core now has 0 TO-FILL); round 1 vs core build 10 had added CJK 0. The family sync (later, separate) will align the edition with the filled core. The remaining +1 is P7 {'賣': 1}: FIX 1 teaches 賣完 inline (4th occurrence of 賣; the core teaches 完售 but uses 賣 3× in the same B1 exercise's option/note) — the taught word itself, exactly as round-1 issues 1+2 direct. Full record in `hidden_files/w50/scratch-zh-tw-ru-fix1/FIX1-LOG.md`.
- **Freeze `--strict-cjk` adjudication (round-7, superseded):** measurement artifact — same blob-phantom residual as nl (~55 chars, 1.4%). After the gate-script fixes, "actual - expected" is EMPTY {} — the render removes exactly what the map says; only the expectation's phantoms remain. The render's CJK integrity is independently proven: p8_compare CLEAN, print_web_text 8/8, freeze_repro 8/8.

## Visual QA (FIX 1 run, 2026-12-06)

- Changed pages re-inspected at full resolution (`cards/p5-youth.png`, `cards/p7-lang.png`, `cards/p8-test.png`): P7 — Chinese words inline in all three teaching columns (A2/B1/B2), no overflow, overlap or truncation (flow ends A2 y=1511, B1 y=1542, B2 y=1519, bottom 1560); P5 — «ASHIN A:LIVE» in the article, «тайваньских долларов» in both glosses, TO-FILL box intact; P8 — keys zone ends cleanly, Q68/Q70/Q98/Q127 keys all read «тайваньских долларов», footer «Страница 8 из 8» visible. Unchanged pages (P1–P4, P6) byte-identical SVGs to round-7.
- Round-7 visual QA (unchanged pages): all 8 cards inspected at full resolution: masthead, badge, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible. Verified on the rendered pages: 《雙囍》 3項, tied with 《功夫》,並列本屆最多 (P3 Q29, P3 film file, P8 keys Q29=A/Q38=3/Q119=A); light-show 18:00/6點 (P1 concert 18:00–22:00, P3 "晚上6點到11點"); TO-FILL boxes intact (P2 weather, P4 results, P5 live reports, all inside their cream boxes); P4 schedule line ends clear of the CJK dates; P6 "Главное…" line ends clear of the CJK "第三，預算多少？"; P8 keys zone ends cleanly; P7 preview + footer fully visible.

## Fix record (fanout-E, 2026-12-05)

Full record in scratch `SYNC-LOG.md` (`hidden_files/w50/scratch-zh-tw-fanout-e/`). Summary:

- **Sync to core build 10 (delta):** patched the Nov-30 base in place (9-entry delta map: fix3 light-show 18:00/6點 + fix5 award 3項, Q29 key B→A, Q38 key "4"→"3", Q119 key C→A). The only drift since Nov-30.
- **Fit fixes rounds 1–5 (P8-keys overflow):** the 150-key flow overflowed (Cyrillic notes ~3× CJK length). Shortened the reader-language answer notes (offline simulator `simulate_keys.py` validated exact). Final: ru flow ends y=2330 (was 2603).
- **Layout fixes round 6 (pre-emptive, before first render):** 4 Russian glosses shortened (CJK labels frozen; 'Файл концерта'→'Концерт', 'Погода на этой неделе'→'Погода', 'Файл выставки хризантем'→'Файл хризантем', 'Репортажи с мест и лауреаты'→'Репортажи'), P3/P5/P2 Russian sans prompts shortened, P7 wt 5→4 + lcn 3→2 lines, and P7 B1/B2 flows (ru .para(22) was 42 lines vs nl 30; B1 would overflow ~12px, B2 ~109px — B1 saved 4 lines, B2 saved 5 lines; post-fix total 33 lines).
- **Round 7 (fix4 box-height drift + gate fixes):** P2 weather box 300→370px and P5 live-reports box 300→350px (core build-10 values); wt CJK "不但……而且……" restored (my round-6 wt trim had removed it, causing a real +1 不/但/而/且 in freeze_expected); P4 schedule line shortened (dropped «» quotes + "против"→"—", ends x=1314, clear of CJK at x=1462); P6 "Главное…" line shortened to the topic list (ends x=1115, clear of CJK at x=1462).
- Render + gates re-run after round 7; the 21:16 UTC render is from the round-7 sources (16/18 gates pass; the 2 failures are the documented measurement artifacts above).

## Fix record (FIX 1, 2026-12-06 — round-1 proofread fixes)

Full record in `hidden_files/w50/scratch-zh-tw-ru-fix1/FIX1-LOG.md` (file + line + old → new for every change). Summary — all 4 round-1 issues fixed, no core sync (core fill in progress separately; family sync later must preserve these changes):

- **Issue 1 (MAJOR) — P7 teaching columns had no Chinese vocabulary:** restored the Chinese words inline in the A2/B1/B2 teaching prose (intro para + expl line + definition para), following the core + en sibling pattern; Russian glosses explain, they do not replace. `content7.py` lines 17–19 (A2), 31–33 (B1), 43–45 (B2). 取捨 gloss unified to «выбор». Post-fix P7 text-layer counts: 聖誕 8, 燈飾 3, 熱紅酒 3, 壓軸 5, 開場 3, 最終回 4, 時間軸 4, 取捨 3, 預算 3 — Q101 (燈飾) and Q103 (熱紅酒) now answerable from the taught text. B1 keeps 賣完 (not core's 完售): the ru exercises already test 賣完 («全部賣完了»); round 1 itself lists the B1 words as 壓軸、開場、賣完、最終回.
- **Issue 2 (MINOR) — P7 B1 first sentence listed only 3 words:** fixed with issue 1, `content7.py:31` — now lists all four: 壓軸, 開場, 賣完, 最終回.
- **Issue 3 (MINOR) — NT$ written as «юаней» (6 places):** «юаней» → «тайваньских долларов» in `content56.py:21, :28, :40, :44, :194` and `content8.py:47`. P8 keys (Q68/Q70/Q98/Q127) come from the same REG notes, so fixed by the same edits. Verified 0 «юаней» in SVG/text.md, 6 «тайваньских долларов» in each.
- **Issue 4 (MINOR, core-inherited) — «ASHIN LIVE» → «ASHIN A:LIVE»:** `content56.py:27` (P5 article). Checked P1/P7: no other occurrence in this edition.
- **Unconfirmed observation — 菊展 «去年約45萬人次»:** VERIFIED, left unchanged. picnicstory.tw 2026 guide (sources: Flowers in Taipei official site + Parks Office): «the 2025 edition … visits were close to 450,000 by the final week». The official «60萬» figure is the generic annual claim, not the 2025 actual.
- **Build note:** first build script was SIGTERM-killed 08:05:31 during `webpdf.py` (runtime restart; lock released by trap, no partial output). Resume re-acquired the lock 08:27:32 and completed webpdf + textmd + gates. Render 2026-12-06 08:28 UTC. Freeze `--strict-cjk` rc=1 adjudicated (core-fill drift 71 chars + 1 taught-word char 賣) — see Gates.

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-ru/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 40min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-ru
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-ru-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-ru.text.md "VOL.7 · Traditional Chinese text · Russian explanations"
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-ru.pdf`, web PDF `Lucerna-VOL7-zh-tw-ru-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-ru.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-E task. Insert/commit is the coordinator's step.
- **Independent proofread round 1** (2026-12-06, 4 issues: 1 major + 3 minor) is done; **FIX 1** (this run) fixed all 4, re-rendered, and re-ran all gates — see "Fix record (FIX 1)" and `hidden_files/w50/scratch-zh-tw-ru-fix1/FIX1-LOG.md`. **Round 2 proofread is a separate dispatch** (not done in this run).
