# Lucerna Weekly — VOL.8 Traditional Chinese × Portuguese (W51 zh-tw-pt)

## Edition identity

- **Pairing:** zh-tw × pt — Traditional Chinese text, explanations in Portuguese.
- **Issue week:** Monday 2026-12-14 to Sunday 2026-12-20 (VOL.8; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w51-zh-tw-pt`. Edition dir: `production/2026-w51/2026-w51-zh-tw-pt/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre `台灣　香港　TAIWAN E HONG KONG`, right `2026年12月14日至12月20日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松` (same as core).
- **Badge line (P1, 16pt, GREY):** `TEXTO EM CHINÊS TRADICIONAL　EXPLICAÇÕES EM PORTUGUÊS` — the reader-language name is the only new Latin text on the masthead (same convention as W50 pt).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w51/core-zh-tw/` (FINAL build 10; print 12,315,130 B SHA `ebc735e36c97225c12de5697d9c2795d76f9f72e6e6ced42ee7d888c6fa43f6c`, web 2,421,652 B SHA `ffb21ae664c6ad0f96b5275ee293f37047b905e34fb3301e2b62768872af15ea`; build history in the core's WEEKLY-KIT.md / FIX-LOG.md). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in Portuguese; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core — except the cascade build-5 fixes below, which copy the core build-6/7 corrections (P5 dates, Monet caption, 冬至) verbatim, including the two Portuguese gloss dates the coordinator's correction required, and the cascade build-6 fixes below, which copy the core build-9 corrections (Hi-Life 12月1日, spoonbill 四分之一) with the Portuguese notes/glosses corrected to match (um quarto).
- Translation map `map6.json` (237 entries) in `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-tw-pt-dec07/`; applied to 7 files (content12/34/56/7/8.py, bslib4.py, render.py) via exec Python replacements only — never muse.write/muse.edit on .py sources. Line-based checker over the 5 content files: 197 explanation strings translated, 581 target strings byte-identical, 0 missed, 0 corrupt.
- Fit/layout rounds (maps 4–6): build 1 overflowed P3-main (+386px), P4-main (+260px), P8-keys (+29px) and 2 too-wide P7 heads; build 2 fixed P4/heads; build 3 fixed P3-main (2357, exactly the core's number) and P8-keys (2487/2560); build 4 fixed 7 occlusion flags + 4 boxtitle defects + 2 spills, all from longer Portuguese in fixed-height rects (shortened "E tu?" boxes P2/P4, weather title, P5 file titles, lucky-bag grey line, P6 "3 perguntas" title). All gates green on build 4.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 140-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **MCQ key balance (registry, 79 MCQs: 單選 67 + 完形單選 12): A 27 / B 25 / C 27** — balanced; recount verified from the registry in build 7 (ex. 90 + ex. 128 B→C from build 6, ex. 114 B→A from core build 5, all reflected; matches core build 9/10).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots `[188.0, 483.88, 1075.62, 1371.5]`; P6 timeline dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` (`checks.py` PASS).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (build 7, 2026-12-08 — cascade from core build 10)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-pt.pdf` (print) | 11,691,777 | `d5c432063d9340f724728eba4237ea56f21b175399d9895f8940742b33a4ae3d` |
| `Lucerna-VOL8-zh-tw-pt-web.pdf` (web, text layer) | 2,100,963 | `880e53711e7100331285c781933ad033ecb18a9d3b215720d35e5965660c2305` |
| `2026-w51-zh-tw-pt.text.md` | 57,115 | `7b008b5ee5550d6d85ed8d8b0cf63addee84ed374b562eb05db75c3d4d007e0a` |
| `ABSTRACT.txt` (unchanged from build 5) | 299 | `80f9b41c18422cc0d7062147ac0fc0139bd6cbdc8f7bff09bb1b0273b9de4cc1` |

- Build 7 changes vs build 6: only `content56.py` (Hi-Life 10-share mechanism split: para :32 + PT gloss :34 + fiche :126–128 incl. 現金獎 line, 二獎「開卡立即抽」, draw line → 「登錄抽開獎」; fiche box 470 → 570). Only `svg/p5-youth.svg` changed; p1–p4, p6–p8 byte-identical. `svglib.py` untouched (D2 + D3 fixes preserved; SHA `af4ba6c13197c6f03023222ec6a0b8e0470ec88fc4c3fad203eb52a43572b7c1`). Full change log: `FIX-LOG.md` (cascade build-7 section).
- 8 SVG hashes (build 7): p1 `bfbf08a6b8f76e96d89735d76b9e1b5e157c5982bb0f2a060186c1e7b4d15133`, p2 `a84b639c7eb558fa3ee089fa5954ef5495ebb61672a6ee16ff2e910d51acef97`, p3 `292dbb89dd8d89725e2170a0c62a7fb45ec4573ceb3bb27758e2d49494093a9a`, p4 `a756e1ebc387742b441e539386d1f57c935944e5afe058f9f971c89afdae7a72`, p5 `6e046e31473317711c47daca9920685f835324067bd338055db0e97a41384901`, p6 `3d54ef5a3861d8280c5be209f5c6d930d91c4816f26e4762c90d931012a815f9`, p7 `e26fdd8f374f7fbc1108115e42dbdf8f1e63b4a3285fdbaeb6a0024e00406e82`, p8 `2d20dc0026d5783cf8c17f401f54ad6d67e8546f9a66df41107c775d3ed0f25d`.

## Delivered files (build 6, 2026-12-08 — cascade from core build 9)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-pt.pdf` (print) | 11,689,926 | `4e30508a70b72922ffb449898f72fd7d4f77cdcfbbf100410ff8ee2da55a8877` |
| `Lucerna-VOL8-zh-tw-pt-web.pdf` (web, text layer) | 2,092,315 | `4eef4f29b02dd9c6df450f5e39f7c85ca85f15014a8bf086a4af46ad56eddc4d` |
| `2026-w51-zh-tw-pt.text.md` | 56,819 | `44e53b68a0ca8ac9329cc2ba18310591cedcb55cc951d288591d2f7555aab111` |
| `ABSTRACT.txt` (unchanged from build 5) | 299 | `80f9b41c18422cc0d7062147ac0fc0139bd6cbdc8f7bff09bb1b0273b9de4cc1` |

- Build 6 changes vs build 5 (build-5 products: print 11,689,946 B SHA `d9a39a44…87f4df`, web 2,092,331 B SHA `38cdd3b8…1f050`, text 56,818 B SHA `09fd1639…559a0`): only `content56.py` (Hi-Life 12月1日 in 3 locations incl. PT gloss; spoonbill 四分之一 in 5 locations incl. PT gloss/notes: para, gloss, P6 B2 單選 key B→C, P6 B2 完成句子 key, fiche) and `content8.py` (P8 B2 單選 key B→C + note). Only `svg/p5-youth.svg`, `svg/p6-deep.svg`, `svg/p8-test.svg` changed; p1–p4, p7 byte-identical. `svglib.py` untouched (D2 + D3 fixes preserved; SHA `af4ba6c13197c6f03023222ec6a0b8e0470ec88fc4c3fad203eb52a43572b7c1`). Full change log: `FIX-LOG.md` (cascade build-6 section).
- 8 SVG hashes (build 6): p1 `bfbf08a6b8f76e96d89735d76b9e1b5e157c5982bb0f2a060186c1e7b4d15133`, p2 `a84b639c7eb558fa3ee089fa5954ef5495ebb61672a6ee16ff2e910d51acef97`, p3 `292dbb89dd8d89725e2170a0c62a7fb45ec4573ceb3bb27758e2d49494093a9a`, p4 `a756e1ebc387742b441e539386d1f57c935944e5afe058f9f971c89afdae7a72`, p5 `6c17c93994c8f0c06557dc921c9f02bfd9a35c2e441d36b18cda0a23bd326596`, p6 `3d54ef5a3861d8280c5be209f5c6d930d91c4816f26e4762c90d931012a815f9`, p7 `e26fdd8f374f7fbc1108115e42dbdf8f1e63b4a3285fdbaeb6a0024e00406e82`, p8 `2d20dc0026d5783cf8c17f401f54ad6d67e8546f9a66df41107c775d3ed0f25d`.

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.
- proofread-round1.md (self round 1, 0 findings): see file in this directory.
- proofread-round4-cascade.md (self round 4, cascade build 5, 0 findings): see file in this directory.

## Gates (build 7, all green — re-run 2026-12-08 after the cascade)

- **run.py:** rc=0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends: P1-lead 1666/1935, P1-quiz 2130/2560, P2-main 1763/2560, P3-main 2357/2560, P4-main 852/1020, P4-ex 1919/2560, P5-main 2507/2560 (was 2259 — the longer para/gloss), P6-main 457/860, P6-ex 1966/2560, P7-a2 1378/1560, P7-b1 1543/1560, P7-b2 1520/1560, P8-ex 856/1050, P8-keys 2487/2560 (flow cursor; MEASURED P8 last baseline is SVG y=2557.3 / PDF span origin y=1918.0 pt, footer at 1968.0 — identical to build 6, see FIX-LOG).
- **checks.py:** PASS.
- **freeze:** 8/8 SVG byte-identical (baseline reproduction).
- **freeze diff --strict-cjk (core-vs-edition):** rc=1 as in all prior rounds — only Portuguese furniture CJK added (29 total: 葡/萄/牙/語; per-page counts identical to build 6: P5 still just 牙/語). Adjudicated, same as W50.
- **freeze diff build 6 → build 7:** p1–p4, p6–p8 +0/−0 strings; p5 +27/−8 — added/removed strings are exactly the fixed items (現金獎 / 登錄抽開獎 / 開卡立即抽 / 當場揭曉 + PT gloss split fragments; removed: 登錄序號可以 / 及 / 開獎：). The 4 added Latin strings are the new PT gloss fragments — expected for a content fix, adjudicated as in build 6.
- **p8.py extract:** 150/150; **compare** core-vs-edition: CLEAN, missing=[] extra_count=0 keydiff=[].
- **occlusion audit:** selftest OK (all 6 planted classes fired), **0 flags**.
- **boxtitle:** 0 DEFECT (49 titles, 818 body lines — was 810, the longer para/gloss/fiche lines).
- **spill sweep:** 0 SPILL (42 boxes, 175 candidates, 175 OBSERVE — was 171; the +4 are the same P5 OBSERVE entries shifted down by the reflow, no fiche-box candidates at all; tool noise, also present in core runs).
- **D2 eaten-space scan:** byte-identical space-run sets build 6 vs build 7 (314 leading / 586 trailing in each — tspan-split artifacts; no new run introduced).
- **Print vs web PDF:** `pdftotext -layout` output **byte-identical** (116,474 bytes each).
- **Old-vs-new extracted text:** only P5 differs (the fixed strings + the P5 flow reflow: same exercise texts at lower y positions); P6–P8 print text byte-identical to build 6.
- **Junction re-measure (rendered cards):** P8 key 103 `muitas vezes 火流星` 7 px, key 56 `defrontam os 領航猿` 6 px, key 141 `de dezembro, 小美` 5 px; P5 gloss `A feira 工展會` 8 px; marginal key 79 unchanged at 3 px. Full scan: 484 spaced junctions, min 3 px, below-4px count exactly 1 (the marginal). Non-P5 junctions identical to build 6. No regression.
- **Proofread:** build 7 self-proofread `proofread-round6-self.md` (fix agent, 0 open findings). Build 6 is a cascade of the core build-9 fixes (core round 6 independent proofread FINAL, 0 issues); core build 10 passed its own round-7 self-check. A fresh independent proofread still follows.

## Gates (build 6, all green — re-run 2026-12-08 after the cascade)

- **run.py:** rc=0, TOTAL 150, zero FLOW OVERFLOW / HEAD TOO WIDE. Flow ends: P1-lead 1666/1935, P1-quiz 2130/2560, P2-main 1763/2560, P3-main 2357/2560, P4-main 852/1020, P4-ex 1919/2560, P5-main 2259/2560, P6-main 457/860, P6-ex 1966/2560, P7-a2 1378/1560, P7-b1 1543/1560, P7-b2 1520/1560, P8-ex 856/1050, P8-keys 2487/2560 (flow cursor; MEASURED P8 last baseline is SVG y=2557.3 / PDF span origin y=1918.0 pt, footer at 1968.0 — see FIX-LOG).
- **checks.py:** PASS.
- **freeze:** 8/8 SVG byte-identical (baseline reproduction).
- **freeze diff --strict-cjk (core-vs-edition):** rc=1 as in all prior rounds — only Portuguese furniture CJK added (29 total: 葡/萄/牙/語; per-page counts identical to build 5: P5 still just 牙/語). Adjudicated, same as W50.
- **freeze diff build 5 → build 6:** p1–p4, p7 +0/−0 strings; p5 +3/−3, p6 +3/−3, p8 +5/−4 — added/removed strings are exactly the fixed items (Hi-Life 12月1日 / desde 1 de dezembro; spoonbill 四分之一 / Um quarto; P8 keys 90/128 B→C; key-97 note re-wrapped into two lines, which is the extra +1 on p8). `--strict-latin` rc=1 only because the corrected PT notes are new Latin strings — expected for a content fix, adjudicated.
- **p8.py extract:** 150/150; **compare** core-vs-edition: CLEAN, missing=[] extra_count=0 keydiff=[].
- **occlusion audit:** selftest OK (all 6 planted classes fired), **0 flags**.
- **boxtitle:** 0 DEFECT (49 titles, 810 body lines).
- **spill sweep:** 0 SPILL (42 boxes, 171 candidates, 171 OBSERVE — tool noise, also present in core runs).
- **Print vs web PDF:** `pdftotext -layout` output **byte-identical** (116,001 bytes each).
- **Junction re-measure (rendered cards):** P8 key 103 `muitas vezes 火流星` 7 px (was 6 px — the line moved after the key-97 re-wrap), key 56 `defrontam os 領航猿` 6 px, key 141 `de dezembro, 小美` 5 px; P5 gloss `A feira 工展會` 8 px; marginal key 79 unchanged at 3 px. Full scan: 484 spaced junctions, min 3 px, below-4px count exactly 1 (the marginal). No regression.
- **Proofread:** build 6 is a cascade of the core build-9 fixes (core round 6 independent proofread FINAL, 0 issues); this edition's proofread was HELD at build 5. A fresh independent proofread still follows.

## TO-FILL (carried over from core, 1 item)

- **P2 weather box:** Dec 14–20 daily temperatures, pending the CWA 1-week forecast (~Dec 13). Box title carries `（待補）`; grey line ends `TO-FILL após a previsão semanal da CWA.` No temperatures invented. This is the core's only TO-FILL; the count matches the core (1 = 1).

## Carried over unchanged

- **Ex. 71 key** (`年度回顧本地榜單，___稱霸。` → 周杰倫): unchanged per task instruction — the 周杰倫 vs MrBeast ambiguity noted in core round 3 is NOT a defect.
- **F-MAIL editor's example + disclosure** (P7 readers' corner): carried over, with the VOL.7 promise rolling to VOL.9.
- **All other facts, numbers, dates, exercise stems, keys and model answer** (140 chars, P8 F): byte-identical to the core.

## Promises (from core, rolling forward)

- German Christmas Market Taoyuan (P3, delivered), HBL playoffs Hsinchu (P4, delivered), Taichung Christmas Carnival (P3, delivered), readers' letters (editor's example + disclosure on P7; real letters still pending — promise rolls to VOL.9).
- Next week (VOL.9, P7 preview): 冬至 Dec 22, 平安夜 8-year largest full moon Dec 24, HBL playoffs follow-up, readers' letters and the best P8 composition.

## Notes

- Render lock: claimed with the corrected single-command + trap procedure (PID 32253), released after render rc=0; verified gone. Web PDF rendered detached (nohup, `webpdf-build4.log`) — webpdf.py takes ~5 min (CJK font subsetting).
- Build 6 render lock: waiter `cascade-zh-tw-pt-b6-dec08` started 11:19:56Z, queued behind two other holders, claimed 11:27:36Z (PID 60767, 2340 MB available), ran `run.py` + `render.py` + `webpdf.py` + text.md export, released 11:29Z after rc=0 throughout; verified gone.
- Build 7 render lock: waiter `cascade-zh-tw-pt-b7-dec08` started 12:55:26Z, queued behind `cascade-fix-zh-tw-ko-10share-dec08` (claimed 12:56:08Z, verified alive — pid 38534 `sleep 3600`, webpdf running; not touched), claimed 12:58:12Z (PID 38197, 1257 MB available), ran `run.py` + `render.py` + `webpdf.py` + text.md export, released 13:00Z after rc=0 throughout; verified gone.
- No commit, no push from this build; insert/publish is the coordinator's step. Nothing outside the work dir + scratch dir was touched.
- `export_zhtw_textmd.py` needs 3 args: `svg <out.md> "<H1>"`; the bare KIT §11 command raises IndexError (known KIT doc bug).
