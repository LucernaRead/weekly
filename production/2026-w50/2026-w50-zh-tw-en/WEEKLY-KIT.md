# Lucerna Weekly — VOL.7 Traditional Chinese × English (W50 zh-tw-fanout-A)

## Edition identity

- **Pairing:** zh-tw × en — Traditional Chinese text, explanations in English.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-en`. Edition dir: `production/2026-w50/2026-w50-zh-tw-en/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　TAIWAN AND HONG KONG`, right `2026年12月7日至12月13日` (same as core).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　英語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` is frozen (round3 zero findings; print 9,668,689 B SHA `987c608e…77c60c` at fill time — see core KIT for the final build-7 values). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in English; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were rewritten with `apply_fanout.py` (scratch `apply-en.log` / `apply-de-fr-es.log`), then fixed in the gates-run-1 fix round (see "Fix record" below). Content modules run only via the single one-process driver `run.py`, never standalone.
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
| `Lucerna-VOL7-zh-tw-en.pdf` (print) | 9479852 | `c52a7c99ef2605e5bd4b8a52cb2c811ba75f24cee475eb3c705cb170893e9606` |
| `Lucerna-VOL7-zh-tw-en-web.pdf` (web, text layer) | 1829694 | `b3ae90da199a090e8751c9692467e3949da810666c1ed09d6c8a70d104dcc329` |
| `2026-w50-zh-tw-en.text.md` | 52920 | `c0b1f18ed5d518b973e4b91a46cddd7156513e8ce4e5e6219bc77d2fcf8430dd` |

Rendered 2026-12-07 01:33–01:34 UTC (build-12 sync; see "Core build-12 sync" below).
Build-11 (superseded): print 9472218 `d2e41710c4cfac29d639291dda96266e20330d05f0ef70935684489eca52c3ab`;
web 1817387 `7792d5a9ca1d7341d0bfe9f7a367c1628086be5ce0946cb9102375fa949b46a8`;
text.md 52545 `ff7e3a48d1269bccebbc347301e419e8b912c2c95bc9485cabf6e645e89ba407`.
Build-10 (superseded): print 9466936 `e2853db71aa6ac7a9128b46ec5beb2a79a91f3b58086ac52a449daef1ccf75ad`;
web 1807190 `b2780dc6a9b843f3c4f524883385ea8f65a4ac96649787584b0f6e00d736d82d`;
text.md 51724 `cf5202550640b17259399cb29a260a63330aa73cbd84d05eb6346cc806f2de82`.

## Sync fix (build 10, 2026-12-05, zh-tw-en-sync-fix)

Synced to core-zh-tw build 9 (core fix + round 5 定稿, 2026-12-01 20:28).
Four core changes, all applied — verified from the core FIX-LOGs, not from
the Dec 2 attempt (which had edited the sources but never rendered or gated):

1. P3 main text: 「每天晚上7點到11點」→「每天晚上6點到11點」
   (Hong Kong WinterFest light show, HKTB press release 2026-11-30).
2. WinterFest file box: 「燈光秀：19:00到23:00」→「燈光秀：18:00到23:00」.
3. P2 「本週天氣（待補）」 box height 300 → 370 (TO-FILL spill fix).
4. P5 「現場與得獎（待補）」 box height 300 → 350 (TO-FILL spill fix).

Full diff of all five content modules vs core build 9: every differing line
is explanation-layer only (English glosses / notes / bylines); zero
Traditional-Chinese target text differs from the core. Gates re-run after
full re-render (logs in `hidden_files/w50/scratch-zh-tw-en-sync-fix/`):
run.py TOTAL 150 RC=0; checks.py PASS; freeze baseline 8/8 byte-identical;
freeze diff --strict-cjk CLEAN (p3 +2/−2 strings only, added CJK 0, added
Latin 0); p8 extract 150/150, compare vs core CLEAN; occlusion 0 flags
(selftest OK); boxtitle 0 DEFECT, 0 OBSERVE (53 titles); spill 0 SPILL
(39 boxes, 157 OBSERVE); print/web text layers identical on all 8 pages
(pdftotext 47554 / 47555 B); P8 min font 9.75pt on both PDFs; residual sweep
old light-show strings 0 everywhere, new strings ×1 each. 8-card visual QA
passed, changed pages verified at full resolution (P3 light-show lines,
P2/P5 TO-FILL boxes now inside their cream boxes). Sync only — NOT final;
independent re-proof is the coordinator's separate dispatch.

## Core build-11 sync (2026-12-06)

Synced to core-zh-tw build 11 (filled 2026-12-06 08:57 UTC; core print
9,679,312 B SHA `73b69c5f…160946f`, web 2,023,427 B SHA `303485af…55f4415c`).
Three TO-FILL boxes filled verbatim from the core (27 source edits,
`apply_sync.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`):

- P2 weather box (370 → 440): CWA Dec 7–12 forecast + Dec 13 outlook; pointer
  para now "12月9日鋒面通過，東北季風增強，北部轉涼，請見右邊的天氣框。"
  Box title drops （待補）; English gloss rewritten (front passes Dec 9).
- P4 results box (300 → 870): TPBL Dec 2/4/5 results + squash finalists
  (11 items); 「你呢？」 box + HBL note shifted +570px (offsets 318 → 888 —
  the yy line too; the first run missed it and was caught in diff review).
  Dec 6 games + squash finals stay as pending lines for the evening sync.
- P5 live box (350 → 705): Dec 5 concert-night live reports + AAA Day 1
  (5 items); orphan fix 首度擴大為雙日 → 首度雙日. Ashin Dec 6 + AAA Day 2
  stay as pending lines for the evening sync.

Gates (rendered 2026-12-06 09:29–09:30 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze baseline (core) 8/8 byte-identical; freeze diff
--strict-cjk rc=1, adjudicated PASS (added CJK set EMPTY after 英語 allowance;
cjk_added_total multiset {英:6, 語:9, 的:1}); p8 extract 150/150, compare
CLEAN (keydiff [29,38,119] — 《雙囍》 3項 keys, expected fan-out text
difference; missing=[] extra_count=0); occlusion 0 flags (selftest OK);
boxtitle 53 titles / 731 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
156 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks PASS (8 pages,
min font 9.75pt both PDFs, pdftotext 107664 B = 107664 B, text multiset
identical). SVG check vs true pre-sync baseline (recon from pre-sync sources):
only p2/p4/p5 changed; p1/p3/p6/p7/p8 byte-identical. Visual QA: P2/P4/P5
cards read at full resolution — boxes filled, glosses in place, no overflow
or clipping; 「你呢？」 box correctly below the results box. Memory gate:
free column waited 09:10–09:29 (123–308MB) until a 613MB spike; pipeline ran
in ~1 min. A runtime restart at ~09:48 killed the confirmation re-run driver
during its memory wait (products already rendered and gated; no re-render
needed — SHAs re-verified on disk). Stale-SVG note: the on-disk pre-sync
p7 (`05cc9fa3…`) matched no record; the true p7 from pre-sync sources is
`5daf05e3…` (round-2-verified), unchanged by this sync. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.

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
- 《雙囍》 fix5 applied to this edition only (8 locations): P3 para + gloss now 3項，與《功夫》並列本屆最多; Q29 key B→A, Q38 key 4→3 + stem, match d, film file, Q119 key C→A. Verified Q29=A, Q38=3, Q119=A; p8 compare keydiff=[] (keys now match core exactly). Other editions already carried 3項 and were not touched for this.
Gates (rendered 2026-12-07 01:33–01:34 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync12-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK
4 {'英': 2, '語': 2});
p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 53 titles /
768 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
156 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 115534 B =
115534 B, text multiset identical). SVG check vs true
pre-sync baseline (recon from pre-sync sources): changed p1-front, p2-life, p3-culture, p4-sport, p5-youth, p6-deep, p7-lang, p8-test;
none byte-identical. p6-deep changes because
the P6 「數字一覽」 box carries the Stray Kids ticket line (門票還在賣 wraps to
2 lines there; identical wrap in core build-12). Memory gate: free column
peaked 599MB during the wait; pipeline ran in ~1 min. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.

## Delivered files (this continuation run, 2026-12-01)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-en.pdf` (print) | 9466939 | `e5e0ffae1ff2eb4c81feb56729cd461f9feb525f46acbb7247235d667e33dbfe` |
| `Lucerna-VOL7-zh-tw-en-web.pdf` (web, text layer) | 1807201 | `c54865dbf3e5b587cbda833c4e03c4d3805610cb3a285ac8aa8308019b45de78` |
| `2026-w50-zh-tw-en.text.md` | 51724 | `e2f5edf7d032b71c061d57734d27918bdd7e04c5bc1b044589a5586c7fde64ef` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — build 12, 2026-12-07)

- `p1-front.svg` `4341be14880a214206bba222825b7d672ca1c1fa9911e0cba59c8c9a9208592f`
- `p2-life.svg` `ed284f1c62f1b9d6e5e2d5ad70af4938f5b824c46d9f3e7cf6aefa7dd8d260a4`
- `p3-culture.svg` `8613cb216365a72b97dc4ca44bf48bb67f48a91c8cb6872195e8cd3494a74068`
- `p4-sport.svg` `3678012dc4db2e38911e25a38eaabb934a3f36f029cb67ada728eefdaeccea50`
- `p5-youth.svg` `9fc03d11717215fb3bbb21cc9d6dc63d5f9b5a24f79a133e9d3279df6816c83b`
- `p6-deep.svg` `9ca4e1f761667e16a4be04f5d6f386967ebc403886dbea461489af1d1a010c14`
- `p7-lang.svg` `3ad86c0efb90d6a81af5ab26fa97ea67ab5ec9c1167ef0676bf01526719dc6b2`
- `p8-test.svg` `acda8a6a12c4714787992625a523e1aa8f3bdbe402874383a93f85dcce606513`

(Build-11 values (2026-12-06 sync): p1-front `8a04c4c609bc…`, p2-life `3573cc204d5f…`, p3-culture `09a446ca5a9c…`, p4-sport `d09bc23b8b50…`, p5-youth `f523b7c1f1a2…`, p6-deep `9c9b6a6995a1…`, p7-lang `5daf05e3e022…`, p8-test `5cb3f82958b4…`.)

(Build-10 values for p2/p4/p5 superseded: p2 `06c9b1f965d10f8a14e398ccdc649cc127be0dd459e4a17960f60e8f0d4d15c5`,
p4 `06209b0f5163c1eb00ba20a43c49fa28bc691ff7b57d61e698d6a38cda9e5a17`,
p5 `e3a0d3b9b9acbd79b5aa59f4b7b9f78bf63640aaa56e147ff29907d0f892ea71`.
Note: the on-disk pre-sync p7 was `05cc9fa3…` (stale, matched no record);
the source-true p7 is `5daf05e3…`, unchanged by this sync — see the build-11
sync section.)

## Gates (post-render, this run; logs in `hidden_files/w50/scratch-zh-tw-fanout-A/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE (`run-en-cont.log`) |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`verify-en-cont.log`) |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED, see below (`freeze-diff-en.json`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-en.json`) |
| `p8.py compare` vs core | CLEAN, missing [] extra [] keydiff [] (`p8-compare-en.json`) |
| `occlusion_audit.py` | rc=0, 0 flags, self-test OK (`occlusion-en.json`) |
| `boxtitle_check.py` | 0 DEFECT, 0 flags (`boxtitle-en-cont/`) |
| `spill_sweep.py` | 2 SPILL — core-inherited only, see below (`spill-en-cont/`) |
| print/web text (PyMuPDF, position-sorted, per page) | identical on all 8 pages; pdftotext print 47554 B / web 47555 B (web +1 `\n`, same as core precedent) |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt |
| TO-FILL occurrences in SVG | 3 (same as core) |

- **Freeze `--strict-cjk` adjudication (no fix):** the only added CJK characters are the reader-language name in the P1 badge furniture (`英/語` — the badge must name the reader language in Chinese) plus wrap fragments of characters already in the core (re-wrapping splits strings differently). Added Latin strings are the translated explanation layer itself, expected for a fan-out. Recorded in scratch `fix-log.md`; the core's own text is untouched.
- **Spill adjudication (inherited from core, STRADDLE rule = OBSERVATION, not defect):** the 2 SPILLs are exactly the core's own spill positions — P2 weather TO-FILL box (y=1753.4) and P5 live-reports TO-FILL box (y=2165.0). The core shipped 定稿 with these; this fan-out reproduces them exactly.

## Visual QA (this run)

- 8-card contact sheet `contact-en.png` (scratch): all 8 pages inspected — masthead, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible.
- Fixed-region close-ups inspected: P2 right-column 「你呢？」 box (grey para now 2 lines, inside the box), P6 chart gloss (ends inside its column, clear of the 「看活動三問」 box), P4/P5 box titles. No defect found.

## Fix record (gates run 1 → this continuation)

Full record in scratch `fix-log.md` (2026-12-01). Summary:

- boxtitle DEFECTs fixed by shortening the reader-language gloss in bilingual box titles (Chinese part untouched; all new titles ≤ 362.4px vs 400.5px box budget): en had 0 before the fix, 0 after.
- P6 TEXTX fixed by shortening the chart gloss to end ≤ 992px (measured, 20pt sans).
- P2 「你呢？」 grey para compressed to 2 lines (was 4 lines in de/fr, 3 in en/es, spilling below its box); P3 de 「你呢？」 compressed to 3 lines. Chinese para above untouched; the "write to us" idea kept in all 4.
- This continuation re-ran `run.py` + `checks.py` from the fixed sources, re-rendered print + web PDFs, re-exported `.text.md`, and re-ran all gates above (boxtitle 0 DEFECT, spill only the 2 inherited, occlusion 0, p8 CLEAN). No source changes were made in this continuation.

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-en/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 20min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-en
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-en-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-en.text.md "VOL.7 · Traditional Chinese text · English explanations explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/boxtitle_check.py . --json-dir <scratch>/boxtitle-en-cont
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/spill_sweep.py . --json-dir <scratch>/spill-en-cont
~/workspace/weekly-git/tools/venv/bin/python <scratch>/run_gates.py en
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-en.pdf`, web PDF `Lucerna-VOL7-zh-tw-en-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-en.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-A task. Insert/commit is the coordinator's step (`insert.py --bundle`).
- **Independent proofread round 1** for this edition is a separate dispatch (not done in this run); the builder's self-check + gates above are complete. No round-1 findings exist yet to record here.
