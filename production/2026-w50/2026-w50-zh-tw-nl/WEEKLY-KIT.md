# Lucerna Weekly — VOL.7 Traditional Chinese × Dutch (W50 zh-tw-fanout-E)

## Edition identity

- **Pairing:** zh-tw × nl — Traditional Chinese text, explanations in Dutch.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-nl`. Edition dir: `production/2026-w50/2026-w50-zh-tw-nl/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　TAIWAN AND HONG KONG`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　荷蘭語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` build 10 (pre-fill round6 zero findings; fix5 2026-12-05: 《雙囍》 competition awards 3項, tied with 《功夫》,並列本屆最多; light-show 18:00/6點). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Dutch; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were patched in place from the Nov-30 fan-out-B/C base (delta map `map-nl-b10.json`, 236 entries) to core build 10, then fixed in the fit/layout rounds (see "Fix record" below). Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 147-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (core build-11 sync, render 2026-12-06 12:44–12:45 UTC — supersedes the FIX 1 values below)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-nl.pdf` (print) | 9050959 | `27da07a3a8d9e1d32d6345e14748e0ff37a7abcaa30e1089447995169f598f96` |
| `Lucerna-VOL7-zh-tw-nl-web.pdf` (web, text layer) | 1750253 | `e8bc9c9877f224973f9a1ffce0abd7101430a175086cd6ef79b8933e6345c7de` |
| `2026-w50-zh-tw-nl.text.md` | 55457 | `6b30b4c6421720ecf89a59f9009eabd1cc9632eac79cb59509debfe1d8b73317` |

- Previous (FIX 1, render 2026-12-06 07:45 UTC): print 9044195 `5203218d5d1cd07be41fd61bf8daea54d4b576da74ddb218a03d4d8e7cd999ed`, web 1739105 `4a80ae734ec92435909a6c4b7b73c35e68cdf8688a51dd5d335496173a99bf02`, text.md 54510 `96692ad3c385cb17f021bd6f7ff18f891c08e451455f5ed3b8bc11c86920f5fd`.

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## Core build-11 sync (2026-12-06)

Synced to core-zh-tw build 11 (filled 2026-12-06 08:57 UTC; core print
9,679,312 B SHA `73b69c5f…160946f`, web 2,023,427 B SHA `303485af…55f4415c`).
Three TO-FILL boxes filled verbatim from the core (25 source edits,
`apply_sync.py`, all counts asserted; nl P2/P5 titles carry no （待補）, only
the P4 title second part changes `Results to fill` → `Results`; log:
`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`):

- P2 weather box (370 → 492): CWA Dec 7–12 forecast + Dec 13 outlook; Dutch
  gloss rewritten.
- P4 results box (300 → 896): TPBL Dec 2/4/5 results + squash finalists
  (11 items); 「你呢？」 box + HBL note shifted +578px (offsets 318 → 896 —
  the yy line too; the first en run missed it and was caught in diff review).
  Dec 6 games + squash finals stay as pending lines for the evening sync.
- P5 live box (350 → 731): Dec 5 concert-night live reports + AAA Day 1
  (5 items); orphan fix 首度擴大為雙日 → 首度雙日. Ashin Dec 6 + AAA Day 2
  stay as pending lines for the evening sync.

Gates (rendered 2026-12-06 12:44–12:45 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync-dec06/`): lock acquired 12:29:34
instantly; memory gate waited ~15 min (spike to 525MB at 12:44:15); run.py
TOTAL 150 RC=0; checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated
PASS (added CJK set EMPTY after 荷蘭語 allowance; cjk_added_total multiset
{荷:8, 蘭:8, 語:7, 王:1, 海:1, 神:1, 劉:1, 若:1, 英:1, 阿:1, 信:1} — the
name chars already occur in the core; latin_added_total 603); p8 extract
150/150, compare CLEAN (keydiff=[]); occlusion 0 flags (selftest OK);
boxtitle 48 titles / 794 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
169 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks PASS (8 pages,
min font 9.75pt both PDFs, pdftotext 114473 B = 114473 B, text multiset
identical); SVG check vs true pre-sync baseline: only p2/p4/p5 changed,
p1/p3/p6/p7/p8 byte-identical (p7 `de45b9ac…` = FIX 1 final).

FIX 1 survival (verified post-render, text.md + SVG text layer, joined-text
check): all 6 restored Chinese core blocks present — P2 L1 天氣變冷了…,
P3 L1 你最想去哪一個聖誕小鎮…, P4 L1 本週四場比賽…, P4 HBL提醒 (comma
version, 1×; period version 0×), P5 L1 12月12日兩場大秀…, P7 延期披露…
+ 編輯範例，不是真實來信。; P7 box-height `+30` correction present in
content7.py. Visual QA: P2/P4/P5 cards read at full resolution — weather /
results / live boxes filled with Dutch glosses, no overflow or clipping;
「你呢？」 box correctly below the results box; HBL note at P4 foot; P7
readers' corner unchanged from FIX 1.

## SVG sources (sha256, for freeze reproduction — FIX 1, 2026-12-06)

- `p1-front.svg` `1f66a8d7d30142d851cccb61c1f0fbeaf0f8e0b37411718fb08ffb8b144abd18` (unchanged)
- `p2-life.svg` `69d9f15daf45d0d9568e7346c0c24fa967ce94028728804b49a27106a7936258` (build-11 sync)
- `p3-culture.svg` `95e93a41fd540138e700d398cd2b7e6455d1b60215f31101ed66db351a8cbb02`
- `p4-sport.svg` `92fd159f6bd25cd6a32bb57ecb5959a6d36ba5e8ba995c3ad98dbbd9d57e705c` (build-11 sync)
- `p5-youth.svg` `29f70b6eea736003aa105f4cfee12ec7294c16e5bd168c963fdda6ab1ea0f019` (build-11 sync)
- `p6-deep.svg` `3802d8471519f6d3968851b3669c888436c92697bd75f7cd378868f31f7a9c85` (unchanged)
- `p7-lang.svg` `de45b9ac08eed08bbfb95b8993a43e802c88b401d21827497b8a11f216e23889`
- `p8-test.svg` `6e188824c539a2db307bba5f95e8f46502e73a09dc4c9f9601935d5c6abf2c41` (unchanged)

## Gates (FIX 1, this run; logs in `hidden_files/w50/scratch-zh-tw-nl-fix1/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE (A2 44 · B1 74 · B2 32; by page 10/18/18/18/18/18/12/38) |
| `checks.py` | CHECKS PASS |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED, see below (`freeze-diff-final.log`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-final.log`) |
| `p8.py compare` vs core | CLEAN, missing [] extra [] keydiff [] (`p8-compare-final.log`) |
| `occlusion_audit.py` | rc=0, 0 flags (`occlusion-final.log`) |
| pure-CJK element-sequence diff vs core (`cjk_pure_diff.py`) | 6 restored blocks produce ZERO non-equal ops (see below; `cjk-pure-diff-final.log`, `cjk-pure-diff-full.log`) |
| print/web text (PyMuPDF, position-sorted, per page) | identical on all 8 pages; total 32,301 chars each; pdftotext print 50033 B / web 50034 B |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt; per-page mins P1 12.0 · P2–P5/P7 11.62 · P6 12.75 · P8 9.75 |
| TO-FILL occurrences in SVG | 3 (same as core — NOT synced; family sync comes later) |

- **Freeze `--strict-cjk` adjudication (FIX 1):** rc=1, TOTAL added CJK 77 = 23 furniture chars `荷蘭語講解` (exactly the round1 expectation: P1–P6/P8 ×3, P7 ×2) + 54 TO-FILL excess (P2 21, P4 15, P5 18). The 54 are NOT from this fix: the core-fill agent re-rendered `core-zh-tw/svg/` at 2026-12-06 07:38 UTC (mid-task, after round1 ran), replacing the three TO-FILL placeholders with filled text (P2 weather, P4 results, P5 live reports). This edition still carries the placeholders — syncing them is the family sync's job, explicitly out of FIX 1 scope ("Do NOT sync from the core"). Provenance, verified char-by-char: every added CJK string on P2/P4/P5 is a TO-FILL fragment (`氣象署一週預報目前只到`, `日的鋒面會不會報到，截稿後`, `日六場比賽的賽果…截稿後補`, `四場演出的現場情況…` …) or furniture/wrap fragments that net to zero in the char multiset (e.g. `健`/`康幣` split vs core's whole `健康幣`); all 7 restored strings are substrings of BOTH the current core SVG and the edition SVG (byte-identical, joined-text check). The freeze gate's blob/multiset counting cannot detect whole-block deletions (round1 finding, unchanged) — the pure-CJK proof below is the operative check for this fix.
- **Pure-CJK proof the 6 deletions are gone:** per-page element-sequence diff (round1 `cjk_pure_diff.py`, reused). P2 L1 region: only the box title `你呢` (Dutch `En jij?` in the edition) is deleted; the L1 itself is equal. P3/P5 L1: same — only the title. P4: L1 + HBL both equal; deleted spans are the title + the core's echo line (Dutch in the edition). P7: core[757:902] — the whole readers'-corner block (letter + long disclosure + short sentence) — is EQUAL, zero ops. All other non-equal ops are the systematic fan-out pattern (core Chinese explanations → Dutch; section headings/furniture translated; TO-FILL vs filled-core divergence). **No `insert` ops touch the 6 blocks; no restored block is deleted.**
- **Freeze `--strict-cjk` added CJK (pre-fix1 KIT note, kept for reference):** the gate's blob substring counting finds PHANTOM occurrences and counts short keys kept legitimately inside frozen teaching examples / question stems as removed; residual was 55 chars (1.4%) at fanout-E. That measurement artifact is separate from the 77-char accounting above.
- **Freeze `--strict-cjk` added Latin strings:** 599 (was 620 at fanout-E) — the translated explanation layer, expected for a fan-out; fewer now because the restored Chinese L1s replaced Dutch strings.

## Visual QA (FIX 1 run)

- All 8 cards inspected at full resolution (`cards/p1-front.png` … `p8-test.png`); the 5 changed pages (P2/P3/P4/P5/P7) inspected again after the fix: masthead, badge, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible.
- Verified on the rendered pages: P2/P3/P4/P5 "En jij?" boxes now show the Chinese L1 (dark serif 22.5pt) + Dutch echo (grey sans 20pt), both inside their boxes; P4 HBL reminder in Chinese only, 3 lines, clear of the footer; P7 readers' corner shows the full Chinese disclosure (5 lines) + short Chinese sentence (2 lines, grey) + Dutch note (2 lines, grey), all inside the box — box height corrected to 584.5 (last baseline 14.00px above the box bottom, exactly as core/EN); P7 next-week box ends 2616.26, footer clean below it; TO-FILL boxes intact (P2 weather, P4 results, P5 live reports, all inside their cream boxes); P8 keys zone ends cleanly at the page bottom with no overprint; P7 preview + footer fully visible.
- FIX 1 geometry catch (see Fix record): the first P7 box-height formula under-counted by 20px and the Dutch note's last line spilled 6px past the box bottom — caught by numeric geometry check + zoomed visual, NOT by the occlusion audit (0 flags throughout; the audit does not cover body-text-vs-own-box spill). Fixed and re-verified before delivery.

## Fix record (fanout-E, 2026-12-05)

Full record in scratch `SYNC-LOG.md` (`hidden_files/w50/scratch-zh-tw-fanout-e/`). Summary:

- **Sync to core build 10 (delta):** patched the Nov-30 base in place (9-entry delta map: fix3 light-show 18:00/6點 + fix5 award 3項, Q29 key B→A, Q38 key "4"→"3", Q119 key C→A). The only drift since Nov-30.
- **Fit fixes rounds 1–5 (P8-keys overflow):** the 150-key flow overflowed (Latin notes ~3× CJK length). Shortened the reader-language answer notes + 4 heads (offline simulator `simulate_keys.py` validated exact). Final: nl flow ends y=2415 (was 2603).
- **Layout fixes round 6:** 11 box labels shortened (Dutch label pushing the English gloss past the box; all totals now ≤400.5px), P2/P3/P5 prompts + TO-FILL texts shortened to fit their boxes, P7 col3 shortened (lt2 11→6, wt 5→4, lcn 3→2 lines; preview/footer were past the page bottom).
- **Round 7 (fix4 box-height drift):** P2 weather box 300→370px and P5 live-reports box 300→350px (core build 10 values; the Nov-30 base had the pre-fix4 heights). TO-FILL texts restored to full translations.
- **Round 8:** P2 "En jij?" box serif 4→3 + sans 3→2 lines; two labels missed in round 6 ("TPBL-speelschema van de week"→"TPBL-speelschema", "Live en prijzen (nog in te vullen)"→"Live en prijzen"); wt CJK guillemets 「」 restored.
- Render + gates re-run after each round; the 21:51 UTC render is from the round-8 sources (17/18 gates pass; only the freeze_expected measurement artifact fails).

## Fix record (FIX 1 — round1 proofread fix, 2026-12-06)

Full record in `hidden_files/w50/scratch-zh-tw-nl-fix1/FIX1-LOG.md`. Round1 (`proofread-round1.md`, 2026-12-06) found 6 issues, one defect class: six blocks of frozen Chinese core text deleted and replaced with Dutch-only text. All 6 fixed by restoring the blocks byte-identical from `core-zh-tw/` (content `*.py` + `svg/`, verified by substring check against both core sources and the rendered SVGs); Dutch text kept as the second/echo line (HBL box: Chinese only, as in EN).

- **P2 "En jij?" L1** (`content12.py:201`): Dutch L1 → `天氣變冷了，你怎麼保暖？零股新制上路，你會想試試看嗎？寫信告訴我們，來信請見第7版讀者園地。` (core `content12.py:203`). Echo line 202 unchanged.
- **P3 "En jij?" L1** (`content34.py:104`): → `你最想去哪一個聖誕小鎮？菊展最後一週，你會去看嗎？` (core `content34.py:105`). Echo 105 unchanged.
- **P4 "En jij?" L1** (`content34.py:245`): → `本週四場比賽，你最想看哪一場？你支持哪一隊？` (core `content34.py:259`). Echo 246 unchanged.
- **P4 HBL reminder** (`content34.py:247`): Dutch paragraph → `HBL提醒：男子組複賽12月14日到20日在新竹，女子組預賽第二階段12月19日到27日也在新竹，本週還沒開打，下週見。` — **comma ， after the second 新竹, as in the core** (`content34.py:261` + SVG raw bytes + EN sibling); the task brief and round1 report both wrote 。 there, which would have been a fresh freeze violation. No Dutch echo (as in EN).
- **P5 "En jij?" L1** (`content56.py:98`): → `12月12日兩場大秀，你最想去哪一場？耶誕演唱會還是Stray Kids？` (core `content56.py:99`). Echo 99 unchanged.
- **P7 readers' corner** (`content7.py:101-103, 113`): `lt2` Dutch → long Chinese disclosure `延期披露：VOL.6曾預告本期起刊登真實讀者來信和第8版最佳作文；截至截稿，本報未收到可刊登的真實來信與投稿，因此本期仍刊登編輯範例，並繼續公開徵集。你的來信，下一期見。` (core `content7.py:101`); new `lt3` = short Chinese sentence `編輯範例，不是真實來信。承諾順延至VOL.8。` (core `content7.py:100`), drawn 20pt sans GREY as the core renders it; Dutch `lcn` kept as the final grey echo line. (EN translates `lcn` and has no standalone Chinese short sentence; the brief explicitly requires restoring it, and the pure-CJK proof requires its CJK present — round2 to confirm the shape.)
- **P7 box-height correction (caught by this fix, not by round1):** the first `lh` extension (`+10`) under-counted by 20px — `para()` returns last baseline + one line step, so each added para costs lines×28.4 + gap 10 + first-baseline lead 20. The Dutch note's last line spilled 6px past the box bottom (occlusion audit 0 flags throughout — it does not cover body-text-vs-own-box spill; caught by numeric geometry + zoomed visual). Corrected to `+30`: lh 564.5 → 584.5, last baseline exactly 14.00px above the box bottom (same as core/EN). Only `p7-lang.svg` changed in the re-render; P7 col3 ends 1878.26, teaser ends 2616.26.
- **No core sync:** the core fill re-rendered `core-zh-tw/svg/` at 07:38 UTC mid-task (TO-FILL boxes filled: P2 weather, P4 results, P5 live reports). FIX 1 deliberately did NOT sync those — family sync comes later and must preserve these changes. Consequence, adjudicated in Gates: freeze added CJK rose 23 → 77 (the +54 are the TO-FILL placeholders this edition still carries).
- Render + all gates re-run after the fix and after the P7 height correction; final render 2026-12-06 07:45 UTC (see Gates above).

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-nl/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 40min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-nl
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-nl-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-nl.text.md "VOL.7 · Traditional Chinese text · Dutch explanations"
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-nl.pdf`, web PDF `Lucerna-VOL7-zh-tw-nl-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-nl.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-E task. Insert/commit is the coordinator's step.
- **Independent proofread round 1** (`proofread-round1.md`, 2026-12-06) found 6 issues (one defect class: frozen-core Chinese blocks deleted); **FIX 1 (2026-12-06) restored all 6** — see Fix record above. Full change log + gate logs in `hidden_files/w50/scratch-zh-tw-nl-fix1/`.
- **Ready for round 2 proofread** (separate dispatch): all 6 round1 issues fixed + verified (byte-identity, pure-CJK proof, gates, visual). Round2 should confirm two adjudications: (a) HBL comma ， (core) vs period 。 (brief/round1 text); (b) P7 short Chinese sentence restored as its own grey line with the Dutch note kept after it (EN pattern differs — no standalone Chinese short sentence there).
