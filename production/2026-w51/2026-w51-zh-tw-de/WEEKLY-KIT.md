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
- **Per-page minimum font (PyMuPDF, print and web PDFs identical):** P1 12.0 · P2 11.62 · P3 11.62 · P4 11.62 · P5 11.62 · P6 12.75 · P7 11.62 · P8 9.75. Overall minimum 9.75pt (P8 answer keys at 9.75pt, SOP §1.1 floor); 0 spans below 9.75pt on either PDF.

## Delivered files (cascade build 7, rendered 2026-12-07 19:43–19:47 UTC)

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print) | 12079963 | `28b525822a0c7c54f61a70743b8e8117c6e5cd2e1a0eaf3e03fda437e7faf7fe` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (web, text layer) | 2192020 | `272d86573900edca96eba373dd39042bd5f12dd5dd444f2949c3830240802b30` |
| `2026-w51-zh-tw-de.text.md` | 55443 | `2411f13f2e9edaff6deed81b13e46c9134658b3af489bb6b74e7f75f1bb2bf84` |

- 8 SVGs in `svg/`, 8 full-page PNGs in `cards/` (`p1-front.png` … `p8-test.png`, 1950×2700). Web PDF < 7 MB.
- ABSTRACT.txt (reader-language abstract, single line): see file in this directory.

## SVG sources (sha256, for freeze reproduction — cascade build 7, 2026-12-07)

- `p1-front.svg` `9f7e6fe3dbb7e4deea5a674b1de4d33f80c46ff8fb304c61ac08146721ae52cb`
- `p2-life.svg` `b094ef1527a8f2c5bbf8c4a00ac9a886627c067502f5a39d9b087563c5e36ffe`
- `p3-culture.svg` `6d585b4284eb00a836f591b17c4798a78c586f419cb3e3b6a7f209ab6265a8dd`
- `p4-sport.svg` `c5fe480ffd347334e2dc316ff152995b001b4ca906d289f337f0cd4b28f257b6`
- `p5-youth.svg` `2310801a2ec9ecb0e85350f4cbec6a314c9cbceef2cc8759026a11e6893527c3`
- `p6-deep.svg` `d405119f564ecdf9542c447de1bd939141eb96410a7d9c7af6ae5916b3729062`
- `p7-lang.svg` `266df22aa05feb35dce4c1be97b02d0c320322c65267048a32d8bfb1cacf77c6`
- `p8-test.svg` `f63c4b062e08ca2a8db8eefcb6275c7bf9c2fa37ea39a9b3d44439fa1b73b737`

(Build-5 values, superseded by the round-1 fixes: only `p5-youth.svg` differs — `e8b87ea5d5a498956e5d1af43cad3046ab29f884229c0e8ee6c9227c59935dd8`; all other pages byte-identical between build 5 and build 6.)

(Build-6 values, superseded by the cascade build-7 fixes: only `p3-culture.svg` (`43ddab66…48c3`) and `p5-youth.svg` (`2e53561a…62e3e2`) differ; all other pages byte-identical between build 6 and cascade build 7.)

## Gates (build 6, re-run fresh; logs in `hidden_files/w51/scratch-fanout-zh-tw-de-dec07/`)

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
