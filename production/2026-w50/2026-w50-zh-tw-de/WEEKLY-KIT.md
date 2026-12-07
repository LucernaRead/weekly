# Lucerna Weekly — VOL.7 Traditional Chinese × German (W50 zh-tw-fanout-A)

## Edition identity

- **Pairing:** zh-tw × de — Traditional Chinese text, explanations in German.
- **Issue week:** Monday 2026-12-07 to Sunday 2026-12-13 (VOL.7; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w50-zh-tw-de`. Edition dir: `production/2026-w50/2026-w50-zh-tw-de/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.7　繁體中文版`, centre `台灣　香港　TAIWAN UND HONGKONG`, right `2026年12月7日至12月13日` (top strip translated into German; core prints `TAIWAN AND HONG KONG`).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.7　耶誕演唱會　聖誕市集　大雪` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　德語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w50/core-zh-tw/` is frozen (round3 zero findings; print 9,668,689 B SHA `987c608e…77c60c` at fill time — see core KIT for the final build-7 values). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in German; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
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
| `Lucerna-VOL7-zh-tw-de.pdf` (print) | 9483040 | `ff5dc59e87f1d362b1d0d4c41131cbc27016e82258033070ca79a0e0e1a3e156` |
| `Lucerna-VOL7-zh-tw-de-web.pdf` (web, text layer) | 1835609 | `ec26c6b940181f476804d3a85b4b531fb9d13de8b5972305b19470f9cfb37fd5` |
| `2026-w50-zh-tw-de.text.md` | 54930 | `7ddfcd60f120d2ea61b365a92a07c31cadb0adeec9114fdfaabaccb4e8f9de2b` |

Rendered 2026-12-07 01:48–01:49 UTC (build-12 sync; see "Core build-12 sync" below).
Build-11 (superseded): print 9476465 `eef302a60a0780ab8f2a49e8874fe8802edafe7e1d88266479f9ecb37c569060`;
web 1824376 `ace6365dce2b138b6d3e4eca2cc6c0ec1af224a15af74c51ac5aa8669313c00c`;
text.md 54707 `695c2edde90cfe0b977bc56b2e185100fc21510e758904797fbd6e845896d9e3`.
Note: the on-disk build-10 products (sync-A, 2026-12-05) were never entered in
this KIT — print SHA `860cf9674c202ba1712531761529f046ab576d76ba91bbeb293d71b779766cde`,
web SHA `cf08013db6977f098166834355631e97a0c368c39412f19f8730ee3685a50488`,
text.md SHA `6730985af6ea4f2ecd25a5dcde2ef40a7ae8857dc75a9651a789f4711ec596cc`
(SHAs recorded in `pre-sync-shas.txt` in the sync scratch dir; byte sizes were
not recorded). The Dec 1 table below is therefore two syncs behind, not one.

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## Core build-11 sync (2026-12-06)

Synced to core-zh-tw build 11 (filled 2026-12-06 08:57 UTC; core print
9,679,312 B SHA `73b69c5f…160946f`, web 2,023,427 B SHA `303485af…55f4415c`).
Three TO-FILL boxes filled verbatim from the core (27 source edits,
`apply_sync.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync-dec06/SYNC-LOG.md`):

- P2 weather box (370 → 492): CWA Dec 7–12 forecast + Dec 13 outlook; pointer
  para now "12月9日鋒面通過，東北季風增強，北部轉涼，請見右邊的天氣框。"
  Box title drops （待補）; German gloss rewritten (front passes Dec 9).
- P4 results box (300 → 896): TPBL Dec 2/4/5 results + squash finalists
  (11 items); 「你呢？」 box + HBL note shifted +578px (offsets 318 → 896 —
  the yy line too; the first en run missed it and was caught in diff review).
  Dec 6 games + squash finals stay as pending lines for the evening sync.
- P5 live box (350 → 757): Dec 5 concert-night live reports + AAA Day 1
  (5 items); orphan fix 首度擴大為雙日 → 首度雙日. Ashin Dec 6 + AAA Day 2
  stay as pending lines for the evening sync.

Gates (rendered 2026-12-06 10:08–10:10 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK
set EMPTY after 德語 allowance; cjk_added_total multiset {語:9, 德:3, 《:1,
》:1}); p8 extract 150/150, compare CLEAN (keydiff=[]); occlusion 0 flags
(selftest OK); boxtitle 53 titles / 763 body lines / 0 DEFECT / 0 OBSERVE;
spill 0 SPILL / 167 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 117698 B = 117698 B, text
multiset identical). SVG check vs true pre-sync baseline (recon from pre-sync
sources): only p2/p4/p5 changed; p1/p3/p6/p7/p8 byte-identical. Visual QA:
P2/P4/P5 cards read at full resolution — boxes filled, glosses in place, no
overflow or clipping; 「你呢？」 box correctly below the results box. Memory
gate: free column waited 09:48–10:08 (max 402MB in the window) until a spike
≥500MB; pipeline ran in ~2 min. This sync only — NOT final; independent
re-proof is the coordinator's separate dispatch. Proofread round 1
(`proofread-round1.md`, 未定稿) is unaffected by this sync: Problem 1 (P3
light-show 18:00) and the 《雙囍》 3項 adjudication were already synced in
sync-A and are not touched here; Observation 1 (P7 金句末條德譯壓縮,
non-blocking) is left for round 2/fix; known spill 2 (P2/P5 TO-FILL boxes)
should now clear since the boxes hold filled content at proper heights.

## Core build-12 sync (2026-12-07)

Synced to core-zh-tw build 12 (filled 2026-12-07 00:41 UTC; core print
9,685,731 B SHA `dcf10a21…932c5b`, web 2,034,907 B SHA `144bd1a2…87e494`).
Dec 6 evening fills, verbatim from the core (source edits,
`apply_sync12.py`, all counts asserted; log:
`hidden_files/w50/scratch-zh-tw-sync12-dec06/SYNC-LOG.md`):

- P2 weather box (492 → 532): CWA Dec 6 23:00 forecast — Dec 13 daytime, Taipei lows 19–20°C
  (build 11's 17–20°C corrected); gloss rewritten.
- P4 results box (896 → 958): TPBL Dec 6 scores (海神 109–107 夢想家, 攻城獅 87–78 特攻)
  + Hong Kong squash champions (艾舒比妮 3–2, 阿薩爾 3–0 勝柯爾 — 高爾
  corrected); 「你呢？」 box + HBL note shifted +62px (offsets 914 → 976).
- P5 live box (757 → 731): AAA Day 2 winners (TXT, CORTIS, NMIXX, 朴志訓, 邊佑錫,
  金裕貞) + Ashin solo concert (33 songs, two encores); Stray Kids ticket
  status corrected to 門票還在賣 (P1 title/paras, P5 file + numbers boxes,
  fill-in + MCQ + cloze re-pointed to AAA, keys unchanged B).
- Edition-only fix (round-2 observation 1, this sync): the P7 last golden sentence gloss now covers the full sentence (「先選一件，其他的留到下次」 → "Wähle zuerst eine Sache aus, und lass den Rest für das nächste Mal.", still 1 line at 602px); the P6 "看活動三問" gloss now covers the full sentence too ("…; den Rest siehst du in der Übertragung oder lässt ihn für das nächste Mal.", 4→6 lines, no overflow — gates green). Round-1 light-show 18:00 verified intact in sources (6點/18:00, 0× 19:00/7點 in that context).
Gates (rendered 2026-12-07 01:48–01:49 UTC; logs in
`hidden_files/w50/scratch-zh-tw-sync12-dec06/`): run.py TOTAL 150 RC=0;
checks.py PASS; freeze diff --strict-cjk rc=1, adjudicated PASS (added CJK
2 {'語': 2});
p8 extract 150/150, compare CLEAN (keydiff=[]);
occlusion 0 flags (selftest OK); boxtitle 53 titles /
797 body lines / 0 DEFECT / 0 OBSERVE; spill 0 SPILL /
170 OBSERVE; render.py + webpdf.py + export rc=0; PDF checks
PASS (8 pages, min font 9.75pt both PDFs, pdftotext 117869 B =
117869 B, text multiset identical). SVG check vs true
pre-sync baseline (recon from pre-sync sources): changed p1-front, p2-life, p4-sport, p5-youth, p6-deep, p7-lang, p8-test;
p3-culture byte-identical. p6-deep changes because
the P6 「數字一覽」 box carries the Stray Kids ticket line (門票還在賣 wraps to
2 lines there; identical wrap in core build-12). Memory gate: free column
peaked 509MB during the wait; pipeline ran in ~1 min. This sync only —
NOT final; independent re-proof is the coordinator's separate dispatch.

## SVG sources (sha256, for freeze reproduction — build 12, 2026-12-07)

- `p1-front.svg` `9887503bb29803e2b02e90f7f5b0b6e6ed12c0e1eabb202d8d8530990028b6f1`
- `p2-life.svg` `1fa3a92862c9b718e1ca1c732a4514a28479ae1f2eea2c70d5863a730dba53b9`
- `p3-culture.svg` `41a7300043e19c67361ba206af46038cdb716a14e6ac5355f5a0753c581345e2`
- `p4-sport.svg` `f0c40cc57b76264156dea2707bbaffb760fb77b556e7964bdbe722c110011cbf`
- `p5-youth.svg` `b6a4cea4a6cfccced47edb54f94e884e05fcf8997ea8eb8a7f18a8844feb269f`
- `p6-deep.svg` `c62455208c6ed72b3a4cee4fc050aec6bf7ba1a22c1f384330dafcbaf0799278`
- `p7-lang.svg` `de2854bbdc0ae4d4f821c368b8564d7b6baa23a6813eb0a9286508c3472d56b0`
- `p8-test.svg` `e68b2857b487be5e479fa53789c6180b3310214e2a919130e03e912e6bba6150`

(Build-11 values (2026-12-06 sync): p1-front `a27e5edd357b…`, p2-life `ebb601deb910…`, p3-culture `41a7300043e1…`, p4-sport `ba55cda65c0a…`, p5-youth `891953ed5529…`, p6-deep `ce98e18d9f01…`, p7-lang `2f44ac3ec151…`, p8-test `dd0ed7cf9d10…`.)

(Build-10 values for p2/p4/p5 (sync-A, never entered in this KIT until now):
p2 `bc090f05a95f1fdaab4db628e08f20fdc16616737938d65b3b7f7104f779d4be`,
p4 `63c4dae15013d3b5bee02eb58f9b2bb0c05fb2559ece5f4ae26b9f9ca00ed08a`,
p5 `e464fe10ae80e7ee26d9edeaf7967b6f944f388dbc698cd2b4ce6e5ebb438808`.
Dec 1 values for p2/p5 superseded: p2 `3dd3dda697d51e51bf1f2fb35c07e2716cacb7b885f13db885ecf4422e7ba670`,
p5 `2f6b236a2b82b3ef341d8c09aa77499fd84fb1eb3c4debdebd0a0345d051a171`.)

## Gates (post-render, this run; logs in `hidden_files/w50/scratch-zh-tw-fanout-A/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE (`run-de-cont.log`) |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`verify-de-cont.log`) |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED, see below (`freeze-diff-de.json`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-de.json`) |
| `p8.py compare` vs core | CLEAN, missing [] extra [] keydiff [] (`p8-compare-de.json`) |
| `occlusion_audit.py` | rc=0, 0 flags, self-test OK (`occlusion-de.json`) |
| `boxtitle_check.py` | 0 DEFECT, 0 flags (`boxtitle-de-cont/`) |
| `spill_sweep.py` | 2 SPILL — core-inherited only, see below (`spill-de-cont/`) |
| print/web text (PyMuPDF, position-sorted, per page) | identical on all 8 pages; pdftotext print 49390 B / web 49391 B (web +1 `\n`, same as core precedent) |
| P8 answer-zone min font | 9.75pt (keys), page min 9.75pt |
| TO-FILL occurrences in SVG | 3 (same as core) |

- **Freeze `--strict-cjk` adjudication (no fix):** the only added CJK characters are the reader-language name in the P1 badge furniture (`德/語` — the badge must name the reader language in Chinese) plus wrap fragments of characters already in the core (re-wrapping splits strings differently). Added Latin strings are the translated explanation layer itself, expected for a fan-out. Recorded in scratch `fix-log.md`; the core's own text is untouched.
- **Spill adjudication (inherited from core, STRADDLE rule = OBSERVATION, not defect):** the 2 SPILLs are exactly the core's own spill positions — P2 weather TO-FILL box (y=1753.4) and P5 live-reports TO-FILL box (y=2165.0). The core shipped 定稿 with these; this fan-out reproduces them exactly.

## Visual QA (this run)

- 8-card contact sheet `contact-de.png` (scratch): all 8 pages inspected — masthead, headlines, columns, images, P8 keys in place; no overflow, overlap or missing furniture visible.
- Fixed-region close-ups inspected: P2 right-column 「你呢？」 box (grey para now 2 lines, inside the box), P6 chart gloss (ends inside its column, clear of the 「看活動三問」 box), P4/P5 box titles. No defect found.

## Fix record (gates run 1 → this continuation)

Full record in scratch `fix-log.md` (2026-12-01). Summary:

- boxtitle DEFECTs fixed by shortening the reader-language gloss in bilingual box titles (Chinese part untouched; all new titles ≤ 362.4px vs 400.5px box budget): de had 6 before the fix, 0 after.
- P6 TEXTX fixed by shortening the chart gloss to end ≤ 992px (measured, 20pt sans).
- P2 「你呢？」 grey para compressed to 2 lines (was 4 lines in de/fr, 3 in en/es, spilling below its box); P3 de 「你呢？」 compressed to 3 lines. Chinese para above untouched; the "write to us" idea kept in all 4.
- This continuation re-ran `run.py` + `checks.py` from the fixed sources, re-rendered print + web PDFs, re-exported `.text.md`, and re-ran all gates above (boxtitle 0 DEFECT, spill only the 2 inherited, occlusion 0, p8 CLEAN). No source changes were made in this continuation.

## Reproducible build

Build code lives in `production/2026-w50/2026-w50-zh-tw-de/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the w50 render lock (owner.txt/noclobber protocol, 5s poll, 20min cap; release only after verifying the owner is yours):

```
cd ~/workspace/weekly-git/production/2026-w50/2026-w50-zh-tw-de
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
TMPDIR=<scratch> ~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL7-zh-tw-de-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w50-zh-tw-de.text.md "VOL.7 · Traditional Chinese text · German explanations explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/boxtitle_check.py . --json-dir <scratch>/boxtitle-de-cont
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/spill_sweep.py . --json-dir <scratch>/spill-de-cont
~/workspace/weekly-git/tools/venv/bin/python <scratch>/run_gates.py de
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL7-zh-tw-de.pdf`, web PDF `Lucerna-VOL7-zh-tw-de-web.pdf` (text layer via webpdf.py only), `2026-w50-zh-tw-de.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the fanout-A task. Insert/commit is the coordinator's step (`insert.py --bundle`).
- **Independent proofread round 1** for this edition is a separate dispatch (not done in this run); the builder's self-check + gates above are complete. No round-1 findings exist yet to record here.
