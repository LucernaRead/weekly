# Lucerna Weekly — VOL.7 Traditional Chinese × Portuguese (W50 zh-tw-fanout-E)

## Edition identity

- **Pairing:** zh-tw × pt — Traditional Chinese text, explanations in Portuguese.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-pt`. Edition dir: `production/2026-w50/2026-w50-zh-tw-pt/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　TAIWAN E HONG KONG`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　葡萄牙語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` build 10 (pre-fill round6 zero findings; fix5 2026-12-05: 《雙囍》 competition awards 3項, tied with 《功夫》,並列本屆最多; light-show 18:00/6點). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Portuguese; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were patched in place from the Nov-30 fan-out-B/C base (delta map `map-pt-b10.json`, 236 entries) to core build 10, then fixed in the fit/layout rounds (see "Fix record" below). Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 147-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 779.75, 1371.5; P6 timeline dots cx 188.0, 385.25, 977.0, 1174.25, 1371.5 (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (fanout-E, round-9 sources, render 2026-12-05 22:47–22:51 UTC)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-pt.pdf` (print) | 9026926 | `527f91a77f3567567ba69e754e10cf39b7757331e0334298cd529324ecd36c3e` |
| `Lucerna-VOL7-zh-tw-pt-web.pdf` (web, text layer) | 1716546 | `b8af4e35ccb0d33af04918171b485f00eb7eef71e81a08990da7d2fb1aeb8779` |
| `2026-w50-zh-tw-pt.text.md` | 54717 | `870d19740018b372d477794088bcb31f530817d9ef0efba213f3c39ad6ad2bda` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — round-9, 2026-12-05)

- `p1-front.svg` `9ed1b4763f4f500575e205d57900ca9ac1750e0f7b67810b618766edfdceea2f`
- `p2-life.svg` `e80732371de313df09dd98ca9cc6a0231e620c747a724fcf651c2e472327323a`
- `p3-culture.svg` `27fed16d7d0516e07f3cda77b9de15df1863e8c15f306c393c8f237952f36fad`
- `p4-sport.svg` `e6c41b2e01f57859d77ab10f70b83524f9b497d65c81d2f50bec567e0f48dacf`
- `p5-youth.svg` `122e45e53a9cb741a89c3507273ec162b56becc42c6622c6986743f7eb44b1f1`
- `p6-deep.svg` `434c4f518d046ec549ea8bcd0bbfdeb0a966b89be3e034dc5d7bea2318a38d75`
- `p7-lang.svg` `1df0ab9df7ee803d10da0adde077df11b68183a748dda5f6f0ddc07ca58ea539`
- `p8-test.svg` `9f1a4f0c0b141b0b32a704d546d75683ef1409371463340f86edaa9d99d269cd`

## Gates (post-render, this run; logs in `hidden_files/w50/scratch-zh-tw-fanout-e/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE |
| `checks.py` | CHECKS PASS |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED, see below (`freeze-diff-pt.json`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-pt.json`) |
| `p8.py compare` vs core | CLEAN, missing [] extra [] keydiff [] (`p8-compare-pt.json`) |
| `p8.py keydist` | single-letter 79 {'B':26,'C':25,'A':28} = core |
| `occlusion_audit.py` | rc=0, 0 flags (`occlusion-pt.json`) |
| `boxtitle_check.py` | 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 0 SPILL |
| print/web text (PyMuPDF, position-sorted, per page) | identical on all 8 pages; pdftotext print 50297 B / web 50298 B |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt |
| TO-FILL occurrences in SVG | 3 (same as core) |

- **Freeze `--strict-cjk` adjudication (measurement artifact, no fix):** the residual is byte-identical to the nl edition's (`REMOVED MISMATCH (actual - expected): {'語': 1}`, `REMOVED MISMATCH (expected - actual): {'。': 6, '日': 3, '月': 2, '展': 2, '十': 2, '，': 1, '四': 1, '最': 1, '起': 1, '城': 1, '行': 1, '第': 1, '到': 1, '是': 1, '典': 1}`) — the same expectation-side phantoms, not a pt source defect. Mechanism per the nl KIT: the gate's expectation is computed by blob substring counting over the core's concatenated `<text>` blob, which finds PHANTOM occurrences (a map key spanning two unrelated adjacent elements) and counts short keys kept legitimately inside frozen teaching examples / question stems as removed. The render's CJK integrity is independently proven: p8_compare CLEAN, print_web_text 8/8, freeze_repro 8/8, net-added CJK matches (31 added CJK chars, all 葡萄牙語 — see below).
- **Freeze `--strict-cjk` added CJK:** the only added CJK characters are the reader-language name in the P1 badge + footers (`葡/萄/牙/語`, 31 chars total: 葡 8, 萄 8, 牙 8, 語 7 — the badge must name the reader language in Chinese) plus wrap fragments. Added Latin strings (619) are the translated explanation layer itself, expected for a fan-out.
- **Gates blind spot found by visual QA (round 9):** the round-8 P6 timeline heading ran past the right page edge (see Fix record) while spill_sweep reported 0 spills. The heading is a single `p.text` line, not a box, and the spill sweep does not catch it. Fixed by shortening the heading; re-QA confirms. Worth a tooling note for the next cycle: long single-line headings need a width check.

## Visual QA (this run)

- All 8 cards inspected at full resolution (`cards/p1-front.png` … `p8-test.png`): masthead, badge, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible.
- Verified on the rendered pages: 《雙囍》 3項, tied with 《功夫》,並列本屆最多 (P3 Q29, P3 film file, P8 keys Q29=A/Q38=3/Q119=A); light-show 18:00/6點 (P1 concert 18:00–22:00, P3 "晚上6點到11點"); TO-FILL boxes intact (P2 weather, P4 results, P5 live reports, all inside their cream boxes); P8 keys zone ends cleanly at the page bottom with no overprint; P7 preview + footer fully visible.
- Round-8 QA found one defect (P6 timeline heading clipped at the right edge, final word "linha" missing); round-9 fix re-QA'd at full resolution — heading now reads in full and ends well clear of the edge. Final verdict: 8/8 clean.

## Fix record (fanout-E, 2026-12-05)

Full record in scratch `SYNC-LOG.md` (`hidden_files/w50/scratch-zh-tw-fanout-e/`). Summary:

- **Sync to core build 10 (delta):** patched the Nov-30 base in place (9-entry delta map: fix3 light-show 18:00/6點 + fix5 award 3項, Q29 key B→A, Q38 key "4"→"3", Q119 key C→A). The only drift since Nov-30.
- **Fit fixes rounds 1–5 (P8-keys overflow):** the 150-key flow overflowed (Latin notes ~3× CJK length). Shortened the reader-language answer notes + 4 heads (offline simulator `simulate_keys.py` validated exact).
- **Layout fixes round 6:** box labels shortened (Portuguese labels pushing the English gloss past the box), P2/P3/P5 prompts + TO-FILL texts shortened to fit their boxes, P7 col3 shortened (preview/footer were past the page bottom).
- **Round 7 (fix4 box-height drift):** P2 weather box 300→370px and P5 live-reports box 300→350px (core build 10 values; the Nov-30 base had the pre-fix4 heights). TO-FILL texts restored to full translations.
- **Round 8 (`fix_pt_round8.py`, 4 repl., ~21:15 UTC):** (1) P2 "E tu?" box serif 4→3 lines ("...gostarias de experimentá-las? Escreve-nos!" → "...experimenta-as!") — the sans last line had fallen below the box bottom into the weather box (spill 2 + occlusion p2). (2) f.box title "Exemplo de exercício　Practice example" (450.5px, over 45.8) → "Exercício　Practice example" (318.8px) in content12.py:130 and content56.py:29 (boxtitle 2 + occlusion p5 'Practice example' over 'AAA'). (3) wt CJK guillemets 「」 restored around "不但……而且……" (round-6 wt trim had dropped them).
- **Round 9 (2026-12-05 ~22:37 UTC, this run):** P6 timeline heading clipped at the right page edge — `content56.py:137` "Linha do tempo de 7 a 13 de dezembro　Uma semana numa linha — todas as datas importantes numa só linha" (27pt bold) rendered as "…numa so", final word "linha" missing (SVG text x=619.2 ran past the 1950px page edge; spill_sweep=0 did not catch it). Fix: shorten the subtitle to "Uma semana numa linha — as datas importantes". Re-rendered 22:47–22:51 UTC under the render lock (1s foreground poll; free-memory gate ≥500MB — first attempt 22:37 failed the post-lock re-check at 309MB free and released the lock; `render_one.sh` patched to wait holding the lock, relaunched 22:44, lock acquired 22:45 at 743MB free). Gates re-run after the fix: 17/18 (only the freeze_expected artifact fails, same residual as round 8); P6 re-QA'd at full resolution.
- Render + gates re-run after each round; the 22:47–22:51 UTC render is from the round-9 sources (17/18 gates pass; only the freeze_expected measurement artifact fails).

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-pt/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 1s foreground poll, 40min cap; free-memory gate ≥500MB before the driver starts, waiting while holding the lock if needed; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-pt
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-pt-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-pt.text.md "VOL.7 · Traditional Chinese text · Portuguese explanations"
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-pt.pdf`, web PDF `Lucerna-VOL7-zh-tw-pt-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-pt.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-E task. Insert/commit is the coordinator's step.
- **Independent proofread round 1** for this edition is a separate dispatch (not done in this run); the builder's self-check + gates above are complete. No round-1 findings exist yet to record here.

## Proofread record — independent round 1 (2026-12-05)

Report: `proofread-round1.md` in this edition dir. Full independent proofread (SOP §8), round-9 products only; no products modified, no render, no commit/push, no `lint --write`.

- **Conclusion: 定稿 (final). Blocking items: none.**
- **Products (SHA-256 re-measured at start and end of proofreading, identical both times):**
  - print `Lucerna-VOL7-zh-tw-pt.pdf` (9,026,926 B): `527f91a77f3567567ba69e754e10cf39b7757331e0334298cd529324ecd36c3e`
  - web `Lucerna-VOL7-zh-tw-pt-web.pdf` (1,716,546 B): `b8af4e35ccb0d33af04918171b485f00eb7eef71e81a08990da7d2fb1aeb8779`
  - text `2026-w50-zh-tw-pt.text.md` (54,717 B): `870d19740018b372d477794088bcb31f530817d9ef0efba213f3c39ad6ad2bda`
- **Gates independently re-run (all pass except the adjudicated freeze_expected artifact):** checks.py PASS; freeze baseline 8/8 SVGs byte-identical; freeze diff `--strict-cjk` rc=1 as expected — added CJK 31 = only 葡/萄/牙/語 (P1 badge + footers); freeze_expected residual byte-identical to nl's (expectation-side phantom, not a pt defect); p8 extract 150/150, compare vs core CLEAN (keydiff [], missing [], extra []); key distribution A 28 / B 26 / C 25 = core; occlusion 0 flags, 0 new vs core; boxtitle 0/0; spill 0 (39 boxes, 159 candidates); print==web text layer token-level 0 posdiff / 0 msdiff on all 8 pages; pdftotext print 50,297 B / web 50,298 B (diff: one extra blank line in web); page minima print = web [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75]; TO-FILL 3 = core 3; §1.1 paper #fbfaf6, VOL.7 count 10 = core 10; shipped `.text.md` reproduces byte-identically from SVG export.
- **150 questions checked item by item (scripted REG-vs-P8, `reg_vs_p8_r1.py`, registry parsed from the freeze build-copy sources):** 0 key mismatches; 單選/完形單選 keys all in {A, B, C}; 4 配對 groups each cover a–d; levels A2 44 / B1 74 / B2 32; types 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; per page P1 10, P2–P6 18, P7 12, P8 38. Model answer (Q150) 147 characters (band 120–180). All dates/weekdays re-verified with `date` (Asia/Taipei); all arithmetic re-computed. Q51 stem byte-identical to core build 10, key C.
- **Visual QA, all 8 cards at full resolution:** 8/8 clean. **P6 round-9 fix verified with a 2× zoomed crop:** the timeline heading "Linha do tempo de 7 a 13 de dezembro — Uma semana numa linha – as datas importantes" is complete and ends well clear of the right edge (round-8 clipping fixed). Timeline labels verified against the SVG as 菊展閉幕 (4× 閉幕 / 0× 開幕 in both pt and core).
- **Facts re-verified against fresh 2026-12-05 sources** (Golden Horse 63, Stray Kids Taipei + Hong Kong, Christmasland, German Christmas Market, WinterFest, chrysanthemum show, Avatar collector's edition, TPBL, HK Squash Open, boat show, AAA, Dec 5 concerts, Ashin, 大雪, 零股 rules, HBL, El Niño ONI 2.5 / CWA winter outlook, December new rules, CWA weekly forecast). All confirmed; see the report §5.
- **Non-blocking observations (10, report §7):** Golden Horse 3-award competitive-count note; 「去年菊展累計約45萬人次」 not independently verified (article text only, no question tests it); Stray Kids Taipei sold-out status time-sensitivity; 菊展花藝課「每週末」 wording (official: 指定週末); 天氣「12月2日起轉偏東南風」 wording (CWA puts the SE turn at Dec 5); Dome major-event 14:00–22:00 window (event confirmed on the official calendar, exact hours not separately confirmed); Portuguese "dólares" for NT$ (consistent in-edition); P5 note abridging the Disney choir; P1 masthead 2.6 pt print-vs-web shift (same in core — systematic producer artifact); 劉若英「最終回」 = official "Final Call" branding.
- **TO-FILL (3, same as core, not blocking):** P2 weather actuals (Dec 7–13 + Dec 9–10 front), P4 results (Dec 2/4/5/6 games + Squash Open), P5 live reports (Dec 5 shows + Ashin Dec 6 + AAA winners).
