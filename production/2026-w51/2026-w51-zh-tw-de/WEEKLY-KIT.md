# Lucerna Weekly — VOL.8 Traditional Chinese × German (W51 zh-tw-de)

## Edition identity

- **Pairing:** zh-tw × de — Traditional Chinese text, explanations in German.
- **Issue week:** Monday 2026-12-14 to Sunday 2026-12-20 (VOL.8; from `production/volumes.json`, already allocated).
- **Slug:** `2026-w51-zh-tw-de`. Edition dir: `production/2026-w51/2026-w51-zh-tw-de/`.
- **Masthead:** Lucerna (no article — Chinese is article-less), UnifrakturMaguntia 147pt.
- **Top strip (P1):** left `VOL.8　繁體中文版`, centre `台灣　香港　TAIWAN UND HONGKONG`, right `2026年12月14日至12月20日` (top strip translated into German; core prints `TAIWAN AND HONG KONG`).
- **Edition line (P1, 27pt bold, OLIVE):** `繁體中文週報　VOL.8　流星雨　雙片對決　馬拉松` (same as core).
- **Badge line (P1, 16pt, GREY):** `繁體中文正文　德語講解` — the reader-language name is the only new Chinese in this edition (see freeze adjudication below).
- **Format:** 8 pages (a multiple of 4), 1462.5×2025 pt (1950×2700 px), 4 columns, newsprint paper #fbfaf6. Same layout, images, charts and exercise registry as the zh-tw core.
- **Traditional Chinese is natively produced for the Taiwan/Hong Kong ecosystem.** It is not converted or transcoded from any Simplified edition; Simplified and Traditional are independent editions that are never translated into each other. No zh-cn text was copied or converted anywhere in this build.

## Fan-out method

- Core `production/2026-w51/core-zh-tw/` is frozen (FINAL: proofread rounds 1–3; print 12,309,881 B SHA `3af8b7bd…42ca84`, web 2,414,336 B SHA `8f38234f…4507`, rendered 2026-12-07 12:55–12:57 UTC). This edition changes **only the explanation layer**: glosses, exercise notes, box second lines, P8 key notes, badge, footers and section labels are rewritten in German; all Traditional Chinese target text, exercise stems, numbers, dates and facts are byte-identical to the core.
- Sources were translated with `apply_de.py` (scratch `apply_de.py`, then `apply_fix1.py` / `apply_fix2.py`), then fixed in the round-1 fix round (see "Fix record" below). Content modules run only via the single one-process driver `run.py`, never standalone.
- `.text.md` is exported from this edition's own SVG text layer (source-side, never from PDF) and contains the full P8 answer keys (Page 8 — Test and keys, keys 1–150 + 140-character model answer).

## Measured totals (registry, reproduced across reruns)

- **Total exercises: 150.**
- **By level:** A2 44 · B1 74 · B2 32 (registry).
- **By page:** P1 10 · P2 18 · P3 18 · P4 18 · P5 18 · P6 18 · P7 12 · P8 38.
- **By type:** 單選 67 · 完成句子 54 · 配對 16 · 完形單選 12 · 寫作 1 (registry).
- **Images per page:** P1 0, P2 1, P3 1, P4 1, P5 1, P6 0, P7 1, P8 1 — 6 photos total, same verified files as the core.
- **Charts (same as core):** P4 timeline dots cx 188.0, 483.88, 1075.62, 1371.5; P6 timeline dots cx 188.0, 385.25, 582.5, 977.0, 1371.5 (`checks.py` PASS).
- **MCQ key balance (recounted from the registry, build 9):** 79 MCQs (單選 67 + 完形單選 12): **A 27 / B 25 / C 27** — matches the core build-9 KIT figure; the build-8 B→C moves at ex. 90 and ex. 128 are reflected (both keys C in the registry and in the P8 extract).
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (10-share split build 9, rendered 2026-12-08 13:01–13:02 UTC)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print) | 12081624 | `bd2a7ac05261e126c14f11b8b29d1737864c350602d2727a4ec943d17734266f` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (web, text layer) | 2195428 | `018989e25a317c0650dcf8308c18737e3973e5e0afb1a2ddd9b2662e578a6f67` |
| `2026-w51-zh-tw-de.text.md` | 55670 | `e473f0d34883aabe9156fa6d2a4357869d9f586f9e11c82766194a8276e4eb19` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory. Unchanged by build 9 (SHA `3fe2c26673ab2cd95643a6fbbd56870f38fcf552a18dc82207869d83390b627c`).

(Build-8 values, superseded by the 10-share split build 9: print 12,079,958 B SHA `c2702220…bbe29`, web 2,192,033 B SHA `b429ae9f…db033`, `.text.md` 55,443 B SHA `d1333648…f5616`.)

## SVG sources (sha256, for freeze reproduction — 10-share split build 9, 2026-12-08)

- `p1-front.svg` `9f7e6fe3dbb7e4deea5a674b1de4d33f80c46ff8fb304c61ac08146721ae52cb`
- `p2-life.svg` `b094ef1527a8f2c5bbf8c4a00ac9a886627c067502f5a39d9b087563c5e36ffe`
- `p3-culture.svg` `6d585b4284eb00a836f591b17c4798a78c586f419cb3e3b6a7f209ab6265a8dd`
- `p4-sport.svg` `c5fe480ffd347334e2dc316ff152995b001b4ca906d289f337f0cd4b28f257b6`
- `p5-youth.svg` `4f8c6fec0721a22b286282db58a705d966473758766967ad2dc6bb7955f0fccc`
- `p6-deep.svg` `65eb69a966804f4873aa78b3aa6812d70cce4990b634039795bb08338615c780`
- `p7-lang.svg` `c83e0356dbe94cbabfeabd417456e177310a3bba5e3c551b7199a1cb8de2afe4`
- `p8-test.svg` `9522e5ddd09740773a7df83ce6aa5b79ae0ad3475937e4d592d1f1b9d4136c56`

(Correction build-8 values, superseded by the 10-share split build 9: only `p5-youth.svg` (`c02c5d68…b17f30`) differs; p1/p2/p3/p4/p6/p7/p8 byte-identical between build 8 and build 9.)

(Cascade build-7 values, superseded by the correction build 8: only `p5-youth.svg` (`2310801a…3527c3`), `p6-deep.svg` (`d405119f…3729062`), `p7-lang.svg` (`266df22a…fb1cacf77c6`) and `p8-test.svg` (`f63c4b06…73b737`) differ; p1/p2/p3/p4 byte-identical between build 7 and build 8.)

(Build-5 values, superseded by the round-1 fixes: only `p5-youth.svg` differs — `e8b87ea5d5a498956e5d1af43cad3046ab29f884229c0e8ee6c9227c59935dd8`; all other pages byte-identical between build 5 and build 6.)

(Build-6 values, superseded by the cascade build-7 fixes: only `p3-culture.svg` (`43ddab66…48c3`) and `p5-youth.svg` (`2e53561a…62e3e2`) differ; all other pages byte-identical between build 6 and cascade build 7.)

## Gates (build 6, historical — superseded by the correction build-8 gates below; logs in `hidden_files/w51/scratch-fanout-zh-tw-de-dec07/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE, rc=0 (`run-build6.log`) |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`checks-build6.log`) |
| `freeze.py baseline` (core) | 8/8 SVGs byte-identical, core untouched (`freeze-baseline3.log`, run on build 5; core not touched since) |
| `freeze.py diff --strict-cjk` | rc=1 — ADJUDICATED PASS, see below (`freeze-diff6.json/log`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract6.json/log`) |
| `p8.py compare` vs core | CLEAN, missing=[] extra=0 keydiff=[] (`p8-compare6.json/log`) |
| `occlusion_audit.py` | selftest OK, **0 flags** (`occlusion6.json/log`) |
| `boxtitle_check.py` | 49 titles, 803 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle6.log`) |
| `spill_sweep.py` | **0 SPILL**, 159 OBSERVE (`spill6.log`) |
| `render.py` + `webpdf.py` | rc=0, rc=0 (`render6.log`, `webpdf6.log`); lock claimed 15:18:08Z pid 31963 (mem available 1,419 MB), released via trap |
| print/web text (pdftotext, whitespace-normalized multiset) | identical on all 8 pages; print 109,484 B = web 109,484 B |
| `.text.md` vs print PDF text layer | blank-normalized multiset: pdf-only = `Lucerna` masthead wordmark only (exporter strips it, DE precedent); md-only = markdown structure + H1 title; **zero CJK/digit differences** apart from heading digits |
| TO-FILL occurrences in SVG | 1 (P2 weather box, same as core) |

- **Freeze `--strict-cjk` adjudication (same as W50):** multiset-counted added CJK = 20 (德/語 badge + footer name; 《/》 ×2 each on P6/P8 from line re-flow). Set-level check: **edition CJK charset − core CJK charset = ∅** — zero truly new CJK characters. Removed 22 CJK chars are the replaced Chinese explanation layer, expected. Added Latin strings (547) are the German explanation layer itself, expected for a fan-out.
- **Stale-log note:** the previous builder's logs (build 3) showed 1 COVER flag + 3 SPILLs; those were stale — they predate build 4 (13:43), which shortened the P2 F-MAIL text (`LINE-Konto verknüpft? Schreib uns!`, now fitting its box). Fresh build-5/6 gates show 0 flags / 0 SPILL.

## Visual QA (this run)

- 8-card contact sheet (`contact.png` in scratch) + all 8 cards at half size + full-res close-ups of both round-1 fix regions: masthead, headlines, columns, images, P4/P6 timeline charts, boxes and P8 keys all in place; **no overflow, overlap, cut-off text, or occlusion** on any page.
- Fix regions verified at full resolution: P5 `練習例子　Übungsbeispiel` box fits; P5 blueberry gloss `Makrelenhecht (秋刀魚)` fits inside its column. P2 weather box (TO-FILL) and P2 `你呢？` box both fit inside their boxes. P7 Leserecke box (example letter + deferral disclosure + German note) fits.

## Fix record (round 1, this completion — full record in `proofread-round1.md` + scratch `fix-round1.md`)

- **F1 (P5):** box title `練習例子　Practice example` (English label left untranslated; P2's identical label is `Übungsbeispiel`; W50 has `Übungsbeispiel` on P2+P5) → `練習例子　Übungsbeispiel` (`content56.py:35`).
- **F2 (P5):** blueberry gloss `Saury (秋刀魚)` (English fish name inside a German note) → `Makrelenhecht (秋刀魚)` (`content56.py:26`). Both fixes are explanation-layer only; no target content touched. Rebuilt (build 6, only `p5-youth.svg` changed), all gates re-run green, re-rendered.

## Cascade fix (build 7, 2026-12-07 — full record in `FIX-LOG.md`)

- Ported the two core build-7 fixes: P5 three dates (Bocchi 展 11月13日起、張國榮展展到 2027年1月4日、萊爾富福袋 12月9日開賣；`content56.py` 7 spots incl. glosses + fiches) and the P3 Monet caption (`content34.py:96-97`, AIC 1906 *Water Lilies*, not the Fubon exhibit). No exercise key depends on any of them (verified before editing). Only `p3`/`p5` SVGs changed; all gates re-run green; re-rendered 19:43–19:47 UTC. New print SHA `28b52582…af7fe`, web `272d8657…02b30`, `.text.md` `2411f13f…2bf84` (see §3).

## Correction (build 8, 2026-12-08 — full record in `FIX-LOG.md`)

- Ported the three core build-9 fixes (core round-6 independent proofread FINAL, 0 issues): (1) 冬至 12月21日 → 12月22日 (`content7.py:141` P7 teaser; solstice 2026-12-21 20:50 UTC = 12-22 04:50 Taiwan time); (2) 萊爾富福袋 12月9日開賣 → 12月1日開賣 (`content56.py:32` para, `:34` German gloss `seit 1. Dez.`, `:123` fiche); (3) 黑面琵鷺 全球約三分之一 → 四分之一 (2026 census: global 7,746 / Taiwan 4,719 / Tainan 2,034 = 26.3%): `content56.py:147` para, `:149` German gloss `ein Viertel`, `:190` B2 單選 key B→C + German statement `ein Viertel`, `:210` B2 完成句子 key 三分之一→四分之一 + German statement, `:231` fiche; `content8.py:49` P8 B2 單選 key B→C + German statement. Distractor option B (三分之一) stays in both MCQs; only the keys changed.
- Untouched on purpose: 平安夜滿月 12月24日; 序號登錄 12月9日–2027年2月17日 / 2027年2月19日開獎; WTT 總決賽 12月9日–13日 (`content34.py:160`); build-7 cascade fixes (Bocchi 11月13日, 工展會/張國榮展 2027年1月4日, Monet caption AIC 1906) — all verified intact.
- Only `p5`/`p6`/`p7`/`p8` SVGs changed; p1–p4 byte-identical. New print SHA `c2702220…bbe29`, web `b429ae9f…db033`, `.text.md` `d1333648…f5616` (see §3). All gates re-run green (gates table below).

## 10-share split (build 9, 2026-12-08 — full record in `FIX-LOG.md`)

- Ported the core build-10 fix (core round-8 independent proofread FINAL, 0 issues): the Hi-Life 10-share mechanism split. Build 8 wrongly said the serial-number registration draw covers both prizes; the truth (re-verified live from applealmond.com/posts/334947 this round) is TWO mechanisms: 第一重 登錄序號抽 = 台積電股票1張 (2名) + 現金1萬元 (20名), registration Dec 9–Feb 17, 2027, drawn Feb 19, 2027 15:00; 第二重 開卡立即抽 = 台積電股票10股 (300名), revealed at card opening, no registration, unrelated to Feb 19. Changes in `content56.py`: para :32 (byte-identical to core build 10), German gloss :34 (split in German, incl. NT$10.000 cash prize), fiche :123–128 (added 現金獎：1萬元，20名; 二獎 now 開卡立即抽; draw line now 登錄抽開獎：2027年2月19日), fiche box 470 → 570 (same as core). No key changed. Untouched on purpose: para :33 (registration, correct), ex. 70 (key C 1張; distractor A 10股 stays valid), ex. 76 (key 2月19日), the German fiche sub-line (top-prize draw only, as in the core), and the three build-8 fixes (冬至12月22日, 福袋12月1日開賣, spoonbill 四分之一) — all verified intact.
- Only `p5-youth.svg` changed; p1–p4/p6–p8 byte-identical. New print SHA `bd2a7ac0…4266f`, web `018989e2…6f67`, `.text.md` `e473f0d3…eb19` (see §3). All gates re-run green (gates table below). Self-proofread: `proofread-round4-self.md`, 0 issues (independent round still required per SOP §8 rule 4).

## Gates (correction build 8, re-run fresh; logs in `hidden_files/w51/scratch-corr-zh-tw-de-dec08/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE, rc=0 (`run-corr.log`); zero FLOW OVERFLOW / HEAD TOO WIDE |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`checks-corr.log`); chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` (core build 9) | 8/8 SVGs byte-identical, core untouched (`freeze-baseline-corr.log`) |
| `freeze.py diff` build 7 → build 8 | p1–p4 +0/−0; p5 +3/−3; p6 +3/−3; p7 +1/−1; p8 +4/−4 — exactly the 11 changed strings, nothing else (`freeze-diff-corr.json/log`, `svg-textdiff.log`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-corr.json/log`) |
| `p8.py compare` vs core | CLEAN, missing=[] extra=0 keydiff=[] (`p8-compare-corr.json/log`) |
| `occlusion_audit.py` | selftest OK, **0 flags** (`occlusion-corr.log`) |
| `boxtitle_check.py` | 49 titles, 803 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle-corr.log`) |
| `spill_sweep.py` | **0 SPILL**, 159 OBSERVE (`spill-corr.log`) |
| `pdf_edge_scan.py` (D2) | 8 pages, **0 TOUCH, 0 NEAR** (`edge-corr.log`, `edge/2026-w51-zh-tw-de.json`); min ink distance to any edge ≥ 54.0 pt |
| `render.py` + `webpdf.py` + export | rc=0, rc=0, rc=0 (`render-corr.log`); lock 11:49:44–11:52:35Z, agent `corr-zh-tw-de-dec08` (mem available 1,664 MB), released via trap; waited ~26 min through 11 holders on 5 s polling |
| print/web text (pdftotext `-layout`) | byte-identical, 109,568 B each (`print.txt`, `web.txt`) |
| `.text.md` vs print PDF text layer | blank-normalized multiset: pdf-only = `Lucerna` masthead wordmark only (exporter strips it); md-only CJK/digit = heading digits only; **zero CJK differences** |
| P8 baseline (PDF span origins) | last key span origin y = 1885.20 pt (2514 px of 2700), bbox bottom 1887.78 pt (2517 px) — inside the 2560 keys-flow line; footer at 1968 pt, clear below (`p8-baseline-corr.log`, `p8-baseline2-corr.log`, `p8-bottom.png`) |
| TO-FILL occurrences in SVG | 1 (P2 weather box, same as core) |

- **Visual QA (build 8):** all 4 changed cards viewed at full size — P5 福袋 para/gloss/fiche all read 12月1日, registration 12月9日 + 2月19日開獎 intact; P6 spoonbill para/gloss/fiche all read 四分之一, ex. 90 options keep 三分之一 as distractor B; P7 teaser reads 冬至12月22日 + 滿月12月24日; P8 keys 90 and 128 read C + `ein Viertel`, fill-in key 四分之一, all 150 keys complete with footer clear. No overflow, overlap, cut-off text, or occlusion on any changed page.

## Gates (10-share split build 9, re-run fresh; logs in `hidden_files/w51/scratch-fix-zh-tw-de-10share-dec08/`)

| Gate | Result |
|---|---|
| `run.py` registry | TOTAL 150, ALL DONE, rc=0 (`run-fix9.log`); zero FLOW OVERFLOW / HEAD TOO WIDE |
| `checks.py` | CHECKS PASS, SIMP_ONLY_HITS [] (`checks-fix9.log`); chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| MCQ key balance (registry) | 79 MCQs: **A 27 / B 25 / C 27** — matches core build-9 KIT; ex. 90/128 keys C reflected |
| `freeze.py baseline` (core build 10) | 8/8 SVGs byte-identical, core untouched (`freeze-baseline-fix9.log`) |
| `freeze.py diff` build 8 → build 9 | ONLY p5 (+28/−10 strings); p1–p4, p6–p8 +0/−0 — exactly the split fragments, nothing else (`freeze-diff-fix9.json/log`) |
| `p8.py extract --total 150` | 150/150 (`p8-extract-fix9.json/log`) |
| `p8.py compare` vs core | CLEAN, missing=[] extra=0 keydiff=[] (`p8-compare-fix9.json/log`) |
| `occlusion_audit.py` | selftest OK, **0 flags** (`occlusion-fix9.log`) |
| `boxtitle_check.py` | 49 titles, 810 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle-fix9.log`) |
| `spill_sweep.py` | **0 SPILL**, 162 OBSERVE (`spill-fix9.log`); fiche box shows zero candidates |
| `pdf_edge_scan.py` (D2) | 8 pages, **0 TOUCH, 0 NEAR** (`edge-fix9.log`, `edge/2026-w51-zh-tw-de.json`); min ink distance to any edge ≥ 54.0 pt |
| D2 eaten-space scan | space-run sets byte-identical build 8 → build 9 (178 leading / 472 trailing) (`d2-scan-build8.log`, `d2-scan-fix9.log`) |
| `render.py` + `webpdf.py` + export | rc=0, rc=0, rc=0 (`render-fix9.log`); lock 13:01:56–13:02:55Z, agent `fix-zh-tw-de-10share-dec08` (mem available 1,039 MB), released via trap; waited ~8 min through 3 holders on 5 s polling |
| print/web text (pdftotext `-layout`) | byte-identical, 109,986 B each (`print.txt`, `web.txt`) |
| `.text.md` vs print PDF text layer | blank-normalized multiset: pdf-only = `Lucerna` masthead wordmark only (exporter strips it); md-only CJK/digit = heading digits only; **zero CJK differences** |
| P8 baseline (PDF span origins, re-measured) | last key span origin y = **1906.62 pt** (2542.2 SVG units), bbox bottom 1909.20 pt; footer baseline 1968.0 pt; clearance 61.4 pt baseline-to-baseline (58.8 pt bottom-to-footer); last body bottom 2545.6 SVG < 2560 (`p8-measure-fix9.log`, `p8-measure-web-fix9.log`); identical in print and web, identical to the true build-8 baseline |
| TO-FILL occurrences in SVG | 1 (P2 weather box, same as core) |

- **Visual QA (build 9):** all 8 cards viewed at full size — P5 para/gloss/fiche all read the split wording (現金獎 line, 二獎 開卡立即抽, 登錄抽開獎 2月19日, German gloss with NT$10.000 cash + «Beim Öffnen der Karte: sofort 10 TSMC-Aktien»), fiche box (570) holds all 6 lines + German line with clean bottom padding; P6 spoonbill 四分之一 intact; P7 teaser 冬至12月22日 + 滿月12月24日 intact; P8 keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C correct, all 150 keys complete with footer clear. No overflow, overlap, cut-off text, or occlusion on any page.

## Proofread

- **Round 1** (`proofread-round1.md`): **PASS** — full read of all 8 pages + all 150 keys vs registry; 2 findings (F1, F2 above), both fixed and re-gated; TO-FILL (P2 weather) and F-MAIL example + disclosure carried over; ex. 71 key unchanged (周杰倫）; weekdays/dates verified with `date -d`; model-answer length verified (140 Zeichen).

## Reproducible build

Build code lives in `production/2026-w51/2026-w51-zh-tw-de/` (bslib4.py, svglib.py, run.py, render.py, content12/34/56/7/8.py, checks.py, export_zhtw_textmd.py, assets/). Run with the toolkit venv, holding the render lock (owner.txt protocol — claim only a free lock or a verified-dead holder, release via trap):

```
cd ~/workspace/weekly-git/production/2026-w51/2026-w51-zh-tw-de
~/workspace/weekly-git/tools/venv/bin/python run.py
~/workspace/weekly-git/tools/venv/bin/python checks.py
~/workspace/weekly-git/tools/venv/bin/python render.py
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/webpdf.py svg Lucerna-VOL8-zh-tw-de-web.pdf
~/workspace/weekly-git/tools/venv/bin/python export_zhtw_textmd.py svg 2026-w51-zh-tw-de.text.md "VOL.8 · Traditional Chinese text · German explanations"
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/boxtitle_check.py .
~/workspace/weekly-git/tools/venv/bin/python ~/workspace/weekly-git/tools/spill_sweep.py .
```

Outputs: 8 SVGs in `svg/`, 8 full-page PNGs in `cards/`, print PDF `Lucerna-VOL8-zh-tw-de.pdf`, web PDF `Lucerna-VOL8-zh-tw-de-web.pdf` (text layer via webpdf.py only), `2026-w51-zh-tw-de.text.md`.

## Delivery note

- **Not committed, not pushed, no `lint --write`, no Discord** — per the completion task. Insert/commit is the coordinator's step.
