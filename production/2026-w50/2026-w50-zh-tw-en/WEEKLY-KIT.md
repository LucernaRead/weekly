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

## Delivered files (sync fix, build 10, 2026-12-05 — supersedes the Dec 1 values below)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-en.pdf` (print) | 9466936 | `e2853db71aa6ac7a9128b46ec5beb2a79a91f3b58086ac52a449daef1ccf75ad` |
| `Lucerna-VOL7-zh-tw-en-web.pdf` (web, text layer) | 1807190 | `b2780dc6a9b843f3c4f524883385ea8f65a4ac96649787584b0f6e00d736d82d` |
| `2026-w50-zh-tw-en.text.md` | 51724 | `cf5202550640b17259399cb29a260a63330aa73cbd84d05eb6346cc806f2de82` |

Dec 1 (pre-sync-fix, superseded): print 9466939 `e5e0ffae1ff2eb4c81feb56729cd461f9feb525f46acbb7247235d667e33dbfe`;
web 1807201 `c54865dbf3e5b587cbda833c4e03c4d3805610cb3a285ac8aa8308019b45de78`;
text.md 51724 `e2f5edf7d032b71c061d57734d27918bdd7e04c5bc1b044589a5586c7fde64ef`.
Full sync record: `hidden_files/w50/scratch-zh-tw-en-sync-fix/SYNC-LOG.md`.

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

## Delivered files (this continuation run, 2026-12-01)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL7-zh-tw-en.pdf` (print) | 9466939 | `e5e0ffae1ff2eb4c81feb56729cd461f9feb525f46acbb7247235d667e33dbfe` |
| `Lucerna-VOL7-zh-tw-en-web.pdf` (web, text layer) | 1807201 | `c54865dbf3e5b587cbda833c4e03c4d3805610cb3a285ac8aa8308019b45de78` |
| `2026-w50-zh-tw-en.text.md` | 51724 | `e2f5edf7d032b71c061d57734d27918bdd7e04c5bc1b044589a5586c7fde64ef` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — build 10, 2026-12-05)

- `p1-front.svg` `8a04c4c609bcf5b552e9aa352d57677c90ed863056e78f80872ef264c60722b9`
- `p2-life.svg` `06c9b1f965d10f8a14e398ccdc649cc127be0dd459e4a17960f60e8f0d4d15c5`
- `p3-culture.svg` `09a446ca5a9c09d16a7baf41b0d15e8b3e3cae7a817bdf12f1cc2a4910dc63ac`
- `p4-sport.svg` `06209b0f5163c1eb00ba20a43c49fa28bc691ff7b57d61e698d6a38cda9e5a17`
- `p5-youth.svg` `e3a0d3b9b9acbd79b5aa59f4b7b9f78bf63640aaa56e147ff29907d0f892ea71`
- `p6-deep.svg` `9c9b6a6995a1e92b68a671973960b7c5c53c0cc9d3963d6314fe067df2bb3dc0`
- `p7-lang.svg` `5daf05e3e0227a8f1998654f6b6be752f4074ad12cb43efd1d55aa5ca390f98b`
- `p8-test.svg` `5cb3f82958b4b87afa09e3dbbecfa927faf7a9a302c5bccf427510bee1ac2ec3`

(Dec 1 values for p2/p3/p5 superseded: p2 `78e71ea921a626aa67727b1c69544540c5e4ce2bedaa599450cc89d98721309a`,
p3 `7bf31e450810bef191697513f8137d11699d9eb6f8a1cf8951cf45222ee450a0`,
p5 `06f0087da2c5169a7bf71dccfa7e0d2b621edc515ee6fc05c475241d505095c6`.)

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
