# Independent proofread — W51 zh-tw-de, build 9 (round 5)

- **Edition:** `2026-w51-zh-tw-de` (VOL.8, Traditional Chinese text, German explanations)
- **Round:** 5th proofread round, first independent round on build 9; fresh from scratch per SOP §8 rule 4. I did not build this edition. Nothing below is copied from the builder's self-proofread (`proofread-round4-self.md`) or the fix log — every gate was re-run and every fact re-checked by me.
- **Date:** 2026-12-08 (UTC). Proofreader: independent subagent `proof-zh-tw-de-b9-r5-dec08`.
- **Scratch:** `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-de-b9-r5-dec08/` (all logs cited below live there).
- **Scope of the build under review:** the Hi-Life 10-share mechanism split in `content56.py` only (para :32, gloss :34, fiche lines 123–128, fiche box 470 → 570), mirroring FINAL core-zh-tw build 10. No key changed.

## 1. SHA verification (all verified with `sha256sum`, not copied)

| File | Bytes | SHA-256 | Claimed | Result |
|---|---|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print) | 12,081,624 | `bd2a7ac05261e126c14f11b8b29d1737864c350602d2727a4ec943d17734266f` | same | ✓ MATCH |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (web) | 2,195,428 | `018989e25a317c0650dcf8308c18737e3973e5e0afb1a2ddd9b2662e578a6f67` | same | ✓ MATCH |
| `2026-w51-zh-tw-de.text.md` | 55,670 | `e473f0d34883aabe9156fa6d2a4357869d9f586f9e11c82766194a8276e4eb19` | same | ✓ MATCH |
| `ABSTRACT.txt` | 322 | `3fe2c26673ab2cd95643a6fbbd56870f38fcf552a18dc82207869d83390b627c` | same (unchanged) | ✓ MATCH |

SVG SHAs (all 8 match WEEKLY-KIT.md build-9 values exactly):
`p1-front 9f7e6fe3…e52cb`, `p2-life b094ef15…6ffe`, `p3-culture 6d585b42…5a8dd`,
`p4-sport c5fe480f…b6`, `p5-youth 4f8c6fec…fccc`, `p6-deep 65eb69a9…780`,
`p7-lang c83e0356…fe4`, `p8-test 9522e5dd…c56`.

## 2. Gates (all re-run by me, fresh)

| Gate | Command / tool | Result |
|---|---|---|
| `run.py` registry | scratch copy of the edition sources, OUT repointed to scratch (`svg-r5`), tools venv | **TOTAL 150**, A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; zero FLOW OVERFLOW / HEAD TOO WIDE; rc=0 (`run-r5.log`). Regenerated SVGs byte-identical to the shipped edition SVGs (8/8). |
| `checks.py` | scratch copy, tools venv | **CHECKS PASS** — 8 quotes exactly 2× each; SIMP_ONLY_HITS []; P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]`, both exact (`checks-r5.log`). |
| `freeze.py diff` build 8 → build 9 | build-8 reference = the corr agent's scratch SVGs (`scratch-corr-zh-tw-de-dec08/ed/svg`, p5 hash `c02c5d68…` verified against the fix log's `old-svg-sha.txt`) | **ONLY p5 changed: +28 / −10 strings; p1–p4, p6–p8 +0/−0.** The added/removed strings are exactly the split fragments (para/gloss rewrap + fiche lines `現金獎：`, `登錄抽開獎：`, `開卡立即抽`, `當場揭曉`, German `Beim Öffnen der Karte: sofort 10 TSMC-Aktien (300 Gewinner)`). No other page touched (`freeze-diff-b8b9-r5.json/log`). |
| `freeze.py baseline` vs core build 10 | tools venv | **8/8 identical**, core SVGs re-hashed before/after and unchanged (`freeze-baseline-r5.log`). |
| `freeze.py diff` core → edition `--strict-cjk` | tools venv | rc=1 with added-CJK multiset = 20 — **the known adjudicated effect, unchanged since build 6**: badge/footer `德/語` + `《/》` reflow on P6/P8. My own set-level check: **edition CJK charset − core CJK charset = ∅** (德 ×42, 語 ×2, 《/》 ×84 in the core). Zero truly new CJK characters; no target text added. Same adjudication as recorded in WEEKLY-KIT.md. |
| `p8.py extract --total 150` | tools venv | **150/150** noted (`p8-extract-r5.json/log`). |
| `p8.py compare` vs core | tools venv | **CLEAN, missing=[] extra=0 keydiff=[]** (`p8-compare-r5.json/log`). |
| `p8.py compare` vs build 8 | tools venv | **CLEAN, missing=[] extra=0 keydiff=[]** (`p8-compare-b8b9-r5.json/log`). |
| `occlusion_audit.py` | tools venv | selftest OK (all 6 planted classes fired, clean controls silent); **0 flags** (`occlusion-r5.log`). |
| `boxtitle_check.py` | tools venv | **49 titles, 810 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle-r5.log`). |
| `spill_sweep.py` | tools venv | **42 boxes, 162 candidates, 0 SPILL, 162 OBSERVE** (`spill-r5.log`); fiche box shows zero candidates. |
| `pdf_edge_scan.py` (D2) | tools venv, edition dir | **8 pages, 0 TOUCH, 0 NEAR**; min ink distance to any edge ≥ 54.0 pt (`edge-r5.log`). |
| D2 eaten-space scan | `d2-scan.py` on build-8 vs build-9 SVG trees | Space-run sets **byte-identical build 8 → build 9 (178 leading / 472 trailing)** (`d2-scan-b8.log`, `d2-scan-r5.log`). |
| Print/web text | `pdftotext -layout` | **Byte-identical, 109,986 B each** (`print-r5.txt`, `web-r5.txt`). 8 pages each; per-page min font identical on both PDFs: [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt. |
| `.text.md` vs print PDF text | blank-normalized multiset | pdf-only = `Lucerna` masthead wordmark only; md-only CJK/digit = heading digits only; **zero CJK differences**. |
| TO-FILL in SVG | grep | **1** (P2 weather box, same as core — pending CWA forecast, not a defect of this build). |

## 3. P8 baseline — measured fresh from PDF span origins

Method: my own script (`p8-measure-r5.py`, PyMuPDF, `p8-measure-r5.log`), reading the
origin y of every span on page 8 of the print PDF and of the web PDF, and the
`y` attribute of the corresponding `<text>` nodes in `svg/p8-test.svg`. No flow
cursor, no brief figure was used.

- Last body row (3 columns on one baseline): origin **y = 1906.62 pt**, SVG **y = 2542.16**
  (`39. 17 — Hauptlaterne „童話奇想曲“: 17 Meter hoch.` / `79. a — …` / `118. B — …`).
- Bbox bottom of that row: **1909.20 pt** (Latin spans), max **1909.43 pt** (the CJK span `童話奇想曲`).
- Footer baseline: **1968.0 pt** (`Lucerna 繁體中文週報 VOL.8 繁體中文正文 德語講解 … Seite 8 von 8`).
- Clearance: **61.38 pt baseline-to-baseline** (1968.00 − 1906.62); **58.57 pt** max-bbox-bottom-to-footer
  (1968.00 − 1909.43), 58.80 pt using the Latin-span bottom (1909.20).
- Identical in print and web PDFs (736 spans each, same origins). Last body bottom
  2545.6 SVG units < 2560 keys-flow line. Footer clear.
- This confirms the builder's fresh measurement (1906.62 / 61.4 / 58.8). The build-8 fix
  agent's reported baseline (1885.20 / 1887.78) was the **second-to-last** key row
  (`117. A — …`, origin y = 1885.20, x = 741.75) and was wrong, as the builder flagged.
  The coordinator brief's "43.78 pt clearance" matches **neither** computation from the
  same span origins (61.38 and 58.57/58.80) — it is not reproducible from the PDF.

## 4. Full read (all 8 pages, SVG text layer + cards)

I read the full extracted text of all 8 pages (`svg-text-r5.txt`, 3,986 lines) and
viewed all 8 rendered cards at full size. Findings: none. What was checked:

- **P5 split wording renders correctly everywhere:** para reads
  「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；
  開卡立即抽台積電股票10股（300名），當場揭曉。」; German gloss reads
  「Mit der Seriennummer: 1 TSMC-Aktie (2 Gewinner) und NT$10.000 in bar (20 Gewinner);
  Ziehung am 19. Feb. 2027. Beim Öffnen der Karte: sofort 10 TSMC-Aktien (300 Gewinner).」;
  fiche box reads 頭獎 1張 2名 / 現金獎 1萬元 20名 / 二獎 10股 300名，開卡立即抽 /
  登錄抽開獎 2027年2月19日, plus the German sub-line (top prize only, as in the core).
  The fiche box (570) holds all 6 lines + German line with clean bottom padding.
- **No stale wording anywhere:** `登錄序號可以抽` 0×, `及10股` 0×, `oder 10 Aktien` 0×
  across all edition sources and SVGs. `現金獎` 1×, `登錄抽開獎` 1×, `開卡立即抽` 2×
  (para + fiche), `當場揭曉` 1×.
- **German-note sweep:** the only other German notes touching Hi-Life facts — P7 ex. 106
  (249元), P7 quote 「Der Hauptpreis des Glücksbeutels ist eine Aktie.」 (頭獎 1張, correct),
  P8 ex. 114/123/137 (249元 / 100,000袋) — are all correct and untouched.
- **Protected strings intact** (flattened SVG text): 冬至12月22日 ×1 / 12月21日 ×0;
  12月1日開賣 ×1 / 12月9日開賣 ×0; 四分之一 ×5 / 三分之一 ×2 (both distractors, ex. 90
  option B and ex. 128 option B); 12月24日 ×1; 序號登錄12月9日 ×1; 2月19日開獎 ×2
  (para :32 and :33); 11月13日 ×2; 2027年1月4日 ×3; 1906 ×2 (Monet caption + credit).
- **All 150 keys re-read against stems:** every MCQ option, fill-in, matching set and
  arithmetic was checked. Samples verified by hand: 32−17=15 (ex. 23 B), 40+5=45 (ex. 24 A),
  249+249=498 (ex. 77 B), 10×5=50 (ex. 78 C), 9,000+19,000≈28,000 (ex. 49 B),
  500−400=100 (ex. 42 A), 12/19 has 3 events on the timeline (ex. 59 C),
  12/16→12/20 = 4 days (ex. 60 B), 12/14→12/20 = 6 days (ex. 86 A / 126 C),
  劉德華 4+4+4+4+4 = 20 shows (ex. 33 B). Matching sets 25–28, 43–46, 61–64, 79–82
  all map correctly. Model answer for ex. 150 counted independently: **exactly 140 characters**.
- **Registry keys == P8 printed keys** for 149/150 (`reg-vs-p8.log`): the single difference
  is ex. 150, the open writing task — registry key `(開放題，範文如下)` vs printed `✓`
  ("Offene Aufgabe — Mustertext oben abgedruckt"), by design and identical to the core.
- **P8 keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C** all correct in the
  registry and on the printed page.
- **Visual QA:** no overflow, overlap, cut-off text, or occlusion on any page. P4/P6
  timeline dots sit on the correct dates (P4: 12/16, 12/17, 12/19, 12/20 — no dot 12/18;
  P6: 12/14, 12/15, 12/16, 12/18, 12/20 — no dot 12/17 or 12/19). Images with correct
  credits (Monet 1906 AIC, rain, harbour, books, basketball). Weekdays verified with
  `date -d` (Asia/Taipei): 12/14 Mon, 12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri,
  12/19 Sat, 12/20 Sun, 12/12 Sat, 12/31 Thu, 12/22 Tue, 12/24 Thu.

## 5. Facts re-verified against live sources (not the builder's citations)

- **(a) The 10-share split** — applealmond.com/posts/334947 (re-read live): 「抽獎分為
  『序號登錄抽大獎』及『開卡立即抽』兩種方式。」第一重: 頭獎 台積電股票1張 (2名) +
  現金10,000元 (20名), 「都必須在指定期限內完成抽獎序號登錄，並等到 2027 年 2 月 19 日
  統一抽出」; 第二重: 台積電股票10股 (300名), 「與登錄序號抽出的整張台積電股票是不同獎項」,
  「不必等到明年 2 月，就可以查看是否抽中」. Registration Dec 9 00:00 – Feb 17 23:59;
  draw Feb 19, 2027 15:00. Corroborated by 工商時報 (ctee.com.tw, 1張×2名 + 現金1萬元×20名
  第一重; 10股×300名 第二重開卡立即抽) and marketersgo. The edition's split wording
  matches exactly. ✓
- **(b) 冬至 Dec 22, 2026, Taiwan** — Wikipedia 冬節 (2026年12月22日; solstice
  2026-12-21 20:50 UTC = Dec 22 04:50 Taiwan time) and timejones (December solstice
  Tue 22 Dec 2026, 04:50). ✓
- **(c) Hi-Life 249元福袋 on sale Dec 1** — applealmond price table: 羊年福袋 249元,
  12/1, 10萬袋; 「249 元羊年福袋已於 12 月 1 日率先開賣」. ✓
- **(d) Spoonbill 四分之一** — 2026 census (HKBWS, bird.org.tw, Tainan City Gov):
  global 7,746, Taiwan 4,719, Tainan 2,034. 2,034 ÷ 7,746 = 26.3% ≈ one in four. ✓
- **(e) 平安夜滿月 Dec 24** — Taipei Astronomical Museum via travel.taipei / CNA:
  Dec 24 (Thu) full moon, 09:28 「望」, Earth–Moon distance ~356,738 km,
  「自2018年以來最大滿月」 — i.e. the biggest in 8 years, exactly as the P7 teaser
  「平安夜8年最大滿月12月24日」 states; also the year's largest supermoon. ✓
- **Geminids (P1 headline facts, re-checked too)** — Taipei Astronomical Museum
  (tam.gov.taipei): peak Dec 14 ~22:00, ZHR ~150, moonset ~21:30–21:33, radiant
  culmination ~02:00 Dec 15, parent 3200 Phaethon, ~35 km/s, fireballs common. ✓
- **Unchanged items re-verified:** para :33 (registration Dec 9 – Feb 17, 2027; draw
  Feb 19) intact; ex. 70 registry key C (1張) intact; ex. 76 registry key 2月19日 intact.

## 6. KIT §5 MCQ key balance — recounted from the registry

Fresh recount (`keycount-r5.log`, run in the scratch copy): 79 MCQs
(單選 67 + 完形單選 12): **A 27 / B 25 / C 27**. Matches the builder's claim and the
core build-10 KIT figure (ex. 90 and ex. 128 keys C reflected). ✓

## 7. `.text.md` header — adjudicated, not a defect

Per the settled adjudication, the export header (H1 + `## Page N — <name>` headings)
is the shared `export_zhtw_textmd.py` template. I verified it is structurally identical
across all zh-tw-* siblings (only the reader-language word in the H1 differs:
German / English / Spanish / …). It does not block this verdict and was not rewritten.

## 8. Open item (carried over, not a finding)

- P2 weather box TO-FILL (Dec 14–20 daily temperatures, pending the CWA weekly forecast)
  — same as the core, unchanged by this build.

## Findings

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**
