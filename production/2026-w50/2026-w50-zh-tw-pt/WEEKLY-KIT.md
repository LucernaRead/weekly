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

## Delivered files (core build-12 sync, 2026-12-07 — supersedes the build-11 values below)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-pt.pdf` (print) | 9039824 | `e567cda8faa33e06f1a33290867bdf2b0271be873bb57cd2b11ced980a669521` |
| `Lucerna-VOL7-zh-tw-pt-web.pdf` (web, text layer) | 1737923 | `29bc813fcf3bf43de10934898fe2f46ddfbf57711abc89ae9e4706592376866f` |
| `2026-w50-zh-tw-pt.text.md` | 55813 | `cd13682887f367732b0335a7ada137851a7e34e051ee3b711238429e4ef4ed8d` |

- Previous (build-11 sync, 2026-12-06): print 9033348 `2f732bf229558ccd6cf69764eceabb391509d4abfcf3d060958f6403cab69471`, web 1726767 `d800fbd3b970b97bf96723803f811d3002adab11c711bbb141d10aee5128ec60`, text.md 55730 `c0fc43d7fbdfeaf6fec680b196cff6d549321487a59a4506f0074af40c632f44`.

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## Core build-11 sync (2026-12-06)

Synced to core-zh-tw build 11 (filled 2026-12-06 08:57 UTC; core print
9,679,312 B SHA `73b69c5f…160946f`, web 2,023,427 B SHA `303485af…55f4415c`).
Three TO-FILL boxes filled verbatim from the core (25 source edits,
`apply_sync.py`, all counts asserted; pt P2/P5 titles carry no （待補）, only
the P4 title second part changes `Results to fill` → `Results`; log:
`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`):

- P2 weather box (370 → 518): CWA Dec 7–12 forecast + Dec 13 outlook;
  Portuguese gloss rewritten.
- P4 results box (300 → 896): TPBL Dec 2/4/5 results + squash finalists
  (11 items); 「你呢？」 box + HBL note shifted +578px (offsets 318 → 896 —
  the yy line too; the first en run missed it and was caught in diff review).
  Dec 6 games + squash finals stay as pending lines for the evening sync.
- P5 live box (350 → 757): Dec 5 concert-night live reports + AAA Day 1
  (5 items); orphan fix 首度擴大為雙日 → 首度雙日. Ashin Dec 6 + AAA Day 2
  stay as pending lines for the evening sync.

Gates (rendered 2026-12-06 12:57–12:58 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync-dec06/`): lock acquired 12:46:50
instantly; memory gate waited ~10 min (spike to 555MB at 12:57:11); run.py
TOTAL 150 RC=0; checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated
PASS (added CJK set EMPTY after 葡萄牙語 allowance; cjk_added_total
multiset {葡:8, 萄:8, 牙:8, 語:7, 王:1, 海:1, 神:1, 劉:1, 若:1, 英:1, 阿:1,
信:1} — the name chars already occur in the core; latin_added_total 626);
p8 extract 150/150, compare CLEAN (keydiff=[]); occlusion 0 flags (selftest
OK); boxtitle 48 titles / 780 body lines / 0 DEFECT / 0 OBSERVE; spill
0 SPILL / 159 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks PASS
(8 pages, min font 9.75pt both PDFs, pdftotext 112830 B = 112830 B, text
multiset identical); SVG check vs true pre-sync baseline: only p2/p4/p5
changed, p1/p3/p6/p7/p8 byte-identical. Visual QA: P2/P4/P5 cards read at
full resolution — weather/results/live boxes filled with Portuguese glosses,
no overflow or clipping; 「你呢？」 box correctly below the results box.


## Core build-12 sync (2026-12-07)

Synced to core-zh-tw build 12 (filled 2026-12-07 00:41 UTC; core print
9,685,731 B SHA `dcf10a21…932c5b`, web 2,034,907 B SHA `144bd1a2…87e494`).
Dec 6 evening fills, verbatim from the core (source edits,
`apply_sync12.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync12-dec06/SYNC-LOG.md`):

- P2 weather box (440 → 480): CWA Dec 6 23:00 forecast — Dec 13 daytime, Taipei lows 19–20°C
  (build 11's 17–20°C corrected); gloss rewritten.
- P4 results box (870 → 932): TPBL Dec 6 scores (海神 109–107 夢想家, 攻城獅 87–78 特攻)
  + Hong Kong squash champions (艾舒比妮 3–2, 阿薩爾 3–0 勝柯爾 — 高爾
  corrected); 「你呢？」 box + HBL note shifted +62px (offsets 888 → 950).
- P5 live box (705 unchanged): AAA Day 2 winners (TXT, CORTIS, NMIXX, 朴志訓, 邊佑錫,
  金裕貞) + Ashin solo concert (33 songs, two encores); Stray Kids ticket
  status corrected to 門票還在賣 (P1 title/paras, P5 file + numbers boxes,
  fill-in + MCQ + cloze re-pointed to AAA, keys unchanged B).
Gates (rendered 2026-12-07 06:05–06:06 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync12-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK 4 {'葡': 1, '萄': 1, '牙': 1, '語': 1});
p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 48 titles /
808 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
159 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 113216 B =
113216 B, text multiset identical). SVG check vs true
pre-sync baseline (recon from pre-sync sources): changed p1-front, p2-life, p4-sport, p5-youth, p6-deep, p7-lang, p8-test;
p3-culture byte-identical. p6-deep changes because
the P6 「數字一覽」 box carries the Stray Kids ticket line (門票還在賣 wraps to
2 lines there; identical wrap in core build-12). Memory gate: free column
peaked 551MB during the wait; pipeline ran in ~1 min. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.
## SVG sources (sha256, for freeze reproduction — build 12, 2026-12-07)

- `p1-front.svg` `6caf0b004bcf852cddbc757c5cb074edaaa84cc93ddc5248592a13cdad8e1825`
- `p2-life.svg` `4c79a6d3714af9251c822530c15b53695f80526cd39a9fe135cb9f4269482a48` (build-12 sync)
- `p3-culture.svg` `27fed16d7d0516e07f3cda77b9de15df1863e8c15f306c393c8f237952f36fad`
- `p4-sport.svg` `e65c152a1ebffb908f0244b3ef05585b666b00c291fd0d199b063ed8b246d7b1` (build-12 sync)
- `p5-youth.svg` `f6ae0b3eb2c60878f7deacd415b209dbb3a0d1acb51dbd5e93d25636062f796b` (build-12 sync)
- `p6-deep.svg` `46fb7c407a00cc5b45ff877a5b4e133b48795df8107e1969a5d16e2af8bf0397`
- `p7-lang.svg` `b81407f231897ddeef335709ad5ea9560b8239183f053de193b3f7eeb4f857c8`
- `p8-test.svg` `4f12c6cd1e35e6f1bd967a5288ebb4ee9382554bee390a5b4b715a2c5c12cdb2`

(Build-11 values (2026-12-06 sync): p1-front `a27e5edd357b…`, p2-life `ebb601deb910…`, p3-culture `41a7300043e1…`, p4-sport `ba55cda65c0a…`, p5-youth `891953ed5529…`, p6-deep `ce98e18d9f01…`, p7-lang `2f44ac3ec151…`, p8-test `dd0ed7cf9d10…`.)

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
