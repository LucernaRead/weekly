# Independent proofread — round 3 — W51 zh-tw-es, correction build 8

- Edition: `production/2026-w51/2026-w51-zh-tw-es` (correction of the PUBLISHED edition; ports core build 9's three fixes only)
- Proofreader: independent (did not build or fix this edition). Round from scratch, 2026-12-08.
- Prior rounds in this directory: `proofread-round1.md`, `proofread-round1-independent.md`, `proofread-round2-independent.md` — none overwritten.
- Scratch/logs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-es-r3-dec08/` (`run-r3.log`, `checks-r3.log`, `freeze-r3.log`, `freeze-diff-r3.log/.json`, `p8-extract-r3.log/.json`, `p8-compare-r3.log/.json`, `occlusion-r3.log/.json`, `boxtitle-r3.log`, `spill-r3.log`, `print-plain.txt`, `web-plain.txt`, `print-layout.txt`, `print-p8-bbox.html`, `reg-r3.json`, `text-flat.txt`, `p1–p8.flat.txt`, `prec-plain.txt`, `old-plain-r3.txt`, `layout-diff-old-new.txt`).

## 1. SHAs and sizes — all match

| File | Bytes | SHA-256 (expected → measured) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12,060,873 | `bee6e8b06ba8926f4c00fa7ee83cd8a9642bdb8f6137b91c541011c82dbc9705` ✓ |
| `Lucerna-VOL8-zh-tw-es-web.pdf` | 2,170,938 | `46d117cf2a0709fe8ffda9771d5a65dcac4765a2290f56ed90a2a6b24e7ba444` ✓ |
| `2026-w51-zh-tw-es.text.md` | 56,354 | `74ab4061e283d61ac37dfa75abca318be6ddbfdd693b7e9cfdafa04681be0367` ✓ |
| `ABSTRACT.txt` | 365 | `b8e656b8cd3dc437ff6deb8ffcdd29dfc0683c00f903f1dd6a8ab1b2bd03d947` ✓ (unchanged) |

SVG hashes vs KIT §5 (correction build 8) — all 8 match exactly:
`p1-front ef88ff01…`, `p2-life 6c75137f…`, `p3-culture 06753340…`, `p4-sport 6b00e33b…`, `p5-youth b80bc9ea…`, `p6-deep bda8da3c…`, `p7-lang e9832eb9…`, `p8-test c77201ac…` (full hashes in `freeze-r3.log`).

p1–p4 byte-identical to the pre-correction build: current p1–p4 hashes equal `old-hashes.txt` (`scratch-corr-zh-tw-es-dec08/old-hashes.txt`) and the cascade-build SVGs; only p5–p8 changed (p5 `a5f7c2a2…`→`b80bc9ea…`, p6 `b9fefaf9…`→`bda8da3c…`, p7 `541743e3…`→`e9832eb9…`, p8 `96524791…`→`c77201ac…`). Pre-correction PDFs verified by hash before diffing: print `71521d87…` (12,060,939 B), web `aef8efc3…` (2,170,989 B) in `scratch-corr-zh-tw-es-dec08/freeze-baseline/build-copy/`.

## 2. The three fixes — verified in source + text.md + registry + rendered cards + BOTH PDF text layers

All counts below were re-run by me on flattened text (`.text.md` and SVG `<text>` runs joined, `tr -d '\n'` for CJK dates — the overlay flickers, so every grep was re-run; PDF text is authoritative and agrees everywhere).

### Fix 1 — 冬至 (P7 teaser, `content7.py:141`)
- P7 preview `冬至12月22日` ×1 in SVG flat, text.md flat, print PDF flat, web PDF flat. `12月21日` 0× everywhere.
- `平安夜8年最大滿月12月24日` ×1, untouched, in all four layers (P7 card viewed: teaser reads 「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！」).
- Fresh check 2026-12-08: Wikipedia 冬至 / Taipei Astronomical Museum / timeanddate — solstice instant 2026-12-21 20:50 UTC = **2026-12-22 04:50 Taipei time**, Tuesday. Dec 22 correct; Dec 21 is the UTC date, wrong for Taiwan. Teaser also correctly implies 平安夜 Dec 24 = Thursday (verified `date -d`, Asia/Taipei).

### Fix 2 — Hi-Life 福袋 (`content56.py:32, :34, :123`)
- Para: 「萊爾富2027羊年福袋12月1日開賣」 (`content56.py:32`); gloss 「salen a la venta el 1 de dic.: 249 NT$ cada una,」 (`:34`); fiche 「開賣：12月1日，一袋249元」 (`:123`). `12月1日開賣` ×1, `el 1 de dic.` ×1 (gloss) in SVG/text.md/both PDFs. `12月9日開賣` 0×, `el 9 de dic.` 0× everywhere.
- Registration and draw untouched: 「序號登錄12月9日到2027年2月17日，2027年2月19日開獎。」 (`content56.py:33`) intact in all layers.
- Remaining `12月9日` in the whole edition: exactly 2 — WTT finals 「WTT香港總決賽12月9日到13日」 (P4, correct — see §4) and the registration above (correct). Remaining `9 de dic.` hits: exactly 3 — P7 ×1, P8 ×2 — all verified substrings of `19 de dic.` (Dec 19: marathon-eve breakfast run / Braves–Pilots / ex. 59 key). No stray Dec 9 anywhere.
- Fresh check 2026-12-08: the 249元福袋 vs the 100元發財卡 are different products with different launch dates — applealmond (2027 萊爾富福袋整理): 「249 元羊年福袋已於 12 月 1 日率先開賣，百元發財卡及 3C 福袋的正式活動則於 12 月 9 日登場」; table: 羊年福袋 249元 12/1 限量10萬袋 / 發財卡 100元 12/9 限量100萬張. Corroborated by the Dec 3 vocus unboxing (福袋 already bought Dec 3, before Dec 9) and 工商時報 (發財卡 Dec 9–Feb 14; 序號最後登錄 Feb 17; TSMC Dec 3 close 2,315元 → 1張 ≈ 231萬元, matching 「約231萬元」). The Dec 1 date is correct; the earlier core build-6 change to Dec 9 had confused the 福袋 with the 發財卡. P5 card viewed: para, gloss and fiche all read Dec 1; no overflow.

### Fix 3 — 黑面琵鷺 (`content56.py:147, :149, :190, :210, :231`; `content8.py:49–50`)
All 6 locations verified in source, SVG, text.md, registry and both PDFs:
1. Para `content56.py:147`: 「全球約四分之一的黑面琵鷺選擇在台南過冬。」
2. Gloss `content56.py:149`: 「Alrededor de una cuarta parte de las espátulas de cara negra del mundo pasa el invierno en Tainan; …」
3. P6 B2 單選 ex. 90 (`content56.py:190`): key `C`, note 「Una cuarta parte de las espátulas inverna en Tainan.」; options unchanged (A. 二分之一 / B. 三分之一 / C. 四分之一).
4. P6 B2 完成句子 ex. 97 (`content56.py:210`): key 「四分之一」, same note.
5. Fiche `content56.py:231`: 「黑琵：全球約四分之一在台南過冬」.
6. P8 B2 單選 ex. 128 (`content8.py:49`): key `C`, same note; options unchanged.
- Counts (SVG flats / text.md flat / print PDF flat / web PDF flat — identical in all four): 「四分之一」 5× (P6 para, P6 ex. 90 option C, P6 fiche, P8 ex. 128 option C, P8 key 97 — plus the two key notes counted under 「Una cuarta parte」); 「三分之一」 exactly 2×, both the MCQ distractor option B (ex. 90 P6, ex. 128 P8); 「Una cuarta parte」 ×3 (gloss is lowercase 「una cuarta parte」 ×1 on P6; capital ×3 = keys 90/128 + key note 97); 「Un tercio」 0× everywhere.
- Gloss reflow: P6-main flow now ends y=457 (was 431, bottom 860) — +1 line, still 403 px clear of the bottom; P6 card viewed in full: the 5-line gloss sits cleanly inside its box, no overflow, no collision with the fiche below.
- Fresh check 2026-12-08: HKBWS, 2026 International Black-faced Spoonbill Census (released Mar 20, 2026; census Jan 9–11, 2026): global **7,746** (record high, +9.4%); Taiwan **4,719** (60.9%); Tainan **2,034**. Arithmetic: 2,034 ÷ 7,746 = **26.26% ≈ 四分之一**. The old 三分之一 is the superseded 2025 census (2,439 ÷ 7,081 = 34.44% — still quoted in Tainan City's Oct 2026保育季 release, which lags the March 2026 census). Corroborated by 3doorhotel's 2026 guide ("Roughly one in four winters in Tainan") and detouredit (Global 7,746; Taiwan 4,719; Tainan 2,034, Chiayi 1,515). Fix correct.

### Prior fixes intact
- Bocchi 「11月13日」 ×2, both P5 (para + fiche 「孤獨搖滾：11月13日起，啟德雙子匯」).
- Leslie / 工展會 「2027年1月4日」 ×3, all P5 (para ×2, fiche 「工展會：12月12日到2027年1月4日」).
- P3 Monet caption 「芝加哥藝術學院」 ×1 (`content34.py:96`: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」) — P3 card viewed; the pictured 1906 Water Lilies is the Art Institute of Chicago's, correctly distinguished from the Fubon show's ~1922 Water Lilies.

## 3. Gates — all re-run by me from scratch

| Gate | Result |
|---|---|
| `run.py` | TOTAL **150** (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), rc=0, **zero warnings** (`run-r3.log`). Flows: P1-lead 1666, P1-quiz 2130, P2-main 1763, P3-main 2357, P4-main 826, P4-ex 1919, P5-main 2259, **P6-main 457** (bottom 860), P6-ex 1966, P7 teaser 2478.23, P8-keys 2516 (bottom 2560). Regenerated SVGs byte-identical to shipped (all 8 hashes re-verified after the run). |
| `checks.py` | **CHECKS PASS**, rc=0 — 8 P7 quotes exactly 2×; `SIMP_ONLY_HITS []`; P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` exact (`checks-r3.log`). |
| `freeze.py baseline` | **8/8 SVGs byte-identical** on re-run from a scratch copy (`freeze-r3.log`). |
| `freeze.py diff` vs the TRUE pre-correction build | rc=0. p1–p4 **+0/−0**; p5 **+3/−3** (福袋 9→1 ×3); p6 **+9/−8** (para + fiche 三→四, gloss tercio→cuarta parte + reflow); p7 **+1/−1** (21→22); p8 **+4/−4** (keys 90/128 B→C, notes, fill key 三→四). Added CJK: only 「四」 ×3. All added/removed strings are exactly the three fixes + their reflow lines (`freeze-diff-r3.json`). Note: the corr scratch's `freeze-baseline/svg/` already holds build-8 SVGs (diffing against it gives 0/0 — misleading); I diffed against the cascade-build SVGs, whose hashes match `old-hashes.txt` exactly. |
| `p8.py extract --total 150` | **150/150 noted** (`p8-extract-r3.log`). |
| `p8.py compare` vs core build 9 | **CLEAN**, missing [] extra 0 **keydiff []** — edition keys match core build 9 exactly (`p8-compare-r3.log`). |
| `occlusion_audit.py` | rc=0, **0 flags**, 0 NEW vs core; self-test 6 classes fired, clean controls silent (`occlusion-r3.log`). |
| `boxtitle_check.py` | 49 titles, 744 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal** (`boxtitle-r3.log`). |
| `spill_sweep.py` | 42 boxes, 160 candidates, **0 SPILL**, 160 OBSERVE (`spill-r3.log`). |
| D2 eaten-space scan | **0 leading-space / 206 trailing-space** runs (non-bare text nodes, ASCII space) — byte-identical to the pre-correction build; core build 9 reports 0 / 298 by the same method. Trailing runs are structural (following runs absolutely positioned). |
| Print/web PDF text | `-layout` diff is exactly **one line**: the pre-existing P1 masthead spacing column (`Lucerna VOL.8` line, one space). Plain diff vs the TRUE pre-correction PDFs is exactly the three fixes (Hi-Life ×3, spoonbill ×6 incl. gloss reflow, 冬至 ×1) — nothing else. New plain text reproduces the corr agent's `print-plain.txt`/`web-plain.txt` byte-for-byte (diff 0). |
| P8 last baseline, MEASURED from PDF span origins | Lowest content word on P8 (print PDF `-bbox`): 「睡蓮」 yMax 1910.27 pt; SVG baseline y=2543.28 px = **1907.46 pt**; footer baseline y=2624 px = **1968.0 pt**; clearance **60.54 pt**. Matches the builder's claim, re-measured, not taken from the flow cursor. Footer words sit at y 1953–1971 pt; no content approaches the footer. |

## 4. Full end-to-end read

- **All 150 keys vs registry:** registry dumped from a fresh `run.py` pass (`reg-r3.json`, TOTAL 150) and compared key-by-key against `p8.py extract` output. 149/150 match exactly. The single difference is ex. 150 (the writing exercise): registry key `(開放題，範文如下)` vs P8 note `✓` + the 140-character model answer printed above the key zone — by design (no letter key; P8 reads `150. ✓ Tarea abierta — respuesta modelo impresa arriba (140 caracteres)`). Key balance after the fix: A 27 / B 25 / C 27 (MCQ letters).
- **Arithmetic (all checked by hand):** 32−17=15 (ex. 23); 40+5=45 (ex. 24); 249+249=498 (ex. 77); 10×5=50 (ex. 78); 9,000+19,000=28,000 (ex. 49); 500−400=100 (ex. 42); Dec 15→16 = 1 day (ex. 41); Dec 16→20 = 4 days (ex. 60); Dec 14→15 = 1 day (ex. 84); Dec 14→20 = 6 days (ex. 86/126). All correct. Model answer 140 chars per run log; counted in the P8 flat — the printed model answer matches the registry text.
- **Weekday pairs** (`date -d`, Asia/Taipei): Dec 12 Sat ✓ （週六, 工展會）; Dec 14 Mon ✓ （週一, 流星雨/台中嘉年華）; Dec 15 Tue ✓ （週二, 沙丘）; Dec 16 Wed ✓ （週三, 復聯）; Dec 18 Fri ✓ （週五, 劉德華）; Dec 19 Sat ✓ （週六, 勇士/早餐跑）; Dec 20 Sun ✓ （週日, 馬拉松）; Dec 30 Wed ✓ （週三, 50嵐）; Dec 31 Thu ✓ （週四, LINE）; Dec 22 Tue (冬至, no weekday stated in the edition); Dec 24 Thu (平安夜, no weekday stated).
- **Facts fresh-checked 2026-12-08** (in addition to the three fixes in §2): Geminids — Taipei Astronomical Museum: peak Dec 14 (Mon) ~22:00, ZHR ~150, moonset ~21:30 (edition: 21:33), radiant culmination ~02:00 Dec 15, parent 3200 Phaethon, ~35 km/s, fireballs; 平安夜 Dec 24 = largest full moon since 2018 ("8年最大滿月" ✓). Taipei Marathon — official regs via taiwanwhatson: Sun Dec 20, 06:30, full 9,000 / half 19,000, ~28,000, World Athletics Gold Label; breakfast run Dec 19, ~12,000. Dune/Avengers — Wikipedia + trade press: Dune Taiwan Dec 15, Avengers Taiwan Dec 16, both US Dec 18; Taiwan IMAX to Dune, Avengers on Disney's INFINITY VISION; Villeneuve "deeply disappointed". Andy Lau — Wikipedia: About Life, Hong Kong Coliseum, Dec 18, 2026–Jan 10, 2027, 20 shows (18–21, 23–26, 28–31 Dec; 2–5, 7–10 Jan). Monet — Fubon: Dec 12, 2026–Apr 13, 2027, 57 works by 53 artists, Toledo Museum of Art; presale 400元 / full 500元. WTT Finals Hong Kong — Dec 9–13, Kai Tak Arena, 16 singles / 8 mixed doubles. LINE — Taiwan official blog via Manager Today/Wealth: FB-only accounts without a phone number must bind by Dec 31, 2026 23:59 Taiwan time or be deleted; one phone number per account; bind inside the LINE App only. No factual discrepancy found anywhere in the edition.
- **All 8 rendered cards viewed in full** (`cards/p1-front.png` … `p8-test.png`): P1 clean; P2 clean (weather box still TO-FILL — see §5); P3 clean; P4 timeline dots Dec 16/17/19/20, no dot Dec 18 ✓; P5 Hi-Life para/gloss/fiche all Dec 1, no overflow; P6 gloss reflow clean, spoonbill para/fiche/options correct, timeline dots Dec 14/15/16/18/20 ✓; P7 teaser Dec 22, error clinic and reader corner clean; P8 all 150 items + keys legible, answer zone ends 60.54 pt above the footer. No occlusion, no spill, no clipped text observed on any page.

## 5. Non-defects / open items (do not block)

- **`.text.md` export header is the shared template, not a defect.** Header `# VOL.8 · Traditional Chinese text · Spanish explanations` + `## Page N — …` headings; every zh-tw sibling carries the identical template, differing only in the reader-language word (verified against zh-tw-de/en/fr/it/ja/ko/nl/pt/ru). The 8 page headings are present at lines 3, 540, 1451, 2536, 3477, 4490, 5253, 6050.
- **P2 weather box TO-FILL (Dec 14–20 daily temperatures) is still open** — same as the core, recorded in FIX-LOG as the fill round's item, not a defect of this correction. The Spanish note correctly says the fill follows the CWA weekly forecast.
- **Process note (not a defect):** the corr scratch's `old-print.txt`/`old-web.txt` are -layout extracts of an older cascade stage (pre-round-1 Monet/Bocchi fixes), not of the immediate pre-correction build; the true pre-correction PDFs live in `scratch-corr-zh-tw-es-dec08/freeze-baseline/build-copy/` (hashes match `old-hashes.txt`). All old-vs-new comparisons in this round used those true pre-correction files. Also, one of my registry-dump runs was interrupted by a service restart mid-execution; it was re-run cleanly afterwards and the SVGs were re-verified byte-identical.

## 6. What was NOT done
Nothing fixed in the edition; no commit, push, lint, or Discord. No file overwritten except this new report.

**Verdict: FINAL — 0 issues.**
