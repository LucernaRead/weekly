# Independent proofread — round 6 (fresh, from scratch) — W51 zh-tw-ru, build 7

- Edition: `2026-w51-zh-tw-ru`, correction build 7 (Hi-Life 10-share mechanism split + cash prize)
- Proofreader: independent subagent (did not build this edition). Round 6, fresh full proofread per SOP §8 rule 4.
- Date: 2026-12-08. Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-ru-b7-r6-dec08/`
- Prior round: build 6 round-4 FINAL (0 issues); build 7 changed only content56.py (para :32, gloss :34, fiche lines 126–128, fiche box 470 → 570).

## 1. SHA verification (all verified by me with sha256sum, not copied)

| File | Bytes | SHA-256 | vs claim |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-ru.pdf` (print) | 12,229,581 | `2d25150724e7f29b145c981f62b372dbb4bdbea42b0cff5da32377cd840c20f6` | MATCH |
| `Lucerna-VOL8-zh-tw-ru-web.pdf` (web) | 2,341,029 | `5b3771318ab07a3628a6486a27566ae3e76bc4e2ee64ca61db460de9757a3c12` | MATCH |
| `2026-w51-zh-tw-ru.text.md` | 65,452 | `e11669f6cb814271e4ab241298d2f7ea9c65cb6754f978a366d4584f3af231d5` | MATCH |
| `ABSTRACT.txt` | 587 | `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4` | MATCH (unchanged) |

SVG hashes (sha256sum, first 12 hex): p1 `fd9bd5dfec8c`, p2 `6023b3c2d055`, p3 `6b0717123c65`, p4 `4cad787bfca9`, p5 `77e9a3396964`, p6 `2a9a06a3ec3d`, p7 `02c3bb7c8101`, p8 `6e11e32e6fcd` — all match WEEKLY-KIT.md §3 (correction build 7).

Build-6 baseline (preserved in `scratch-fix-zh-tw-ru-10share-dec08/build6/`) verified before comparison: print `cd9043cd…` 12,227,921 B; web `0789b515…`; text `e41cc850…`; ABSTRACT same hash — all match FIX-LOG.md. Build 6 → build 7: **only p5 SVG differs** (build 6 p5 `31b5be263463…` → build 7 `77e9a3396964…`); p1–p4, p6–p8 byte-identical.

## 2. Gates (all re-run by me, outputs in scratch dir)

- `run.py`: **TOTAL 150** (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1). Zero FLOW OVERFLOW / HEAD TOO WIDE. P5-main ended 2507/2560 (was 2259 in build 6); all other flows identical to build 6. Re-run reproduced all 8 SVGs byte-identical to the shipped build-7 hashes (log `run-r6.log`). RC=0.
- `checks.py`: **PASS** — all 8 quotes ×2, SIMP_ONLY_HITS [], P4 dots `[188.0, 483.88, 1075.62, 1371.5]`, P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` exact (log `checks-r6.log`). RC=0.
- `freeze.py baseline`: **8/8 SVGs byte-identical** (log `freeze-baseline-r6.log`). RC=0.
- `freeze.py diff` vs core-zh-tw `--strict-cjk`: **TOTAL added CJK characters: 0** on all 8 pages (log `freeze-diff-r6.log`). RC=0.
- `p8.py extract`: **150/150** (log `p8-extract-r6.log`). `p8.py compare` vs core: **CLEAN** (missing=[], extra_count=0, keydiff=[]) (log `p8-compare-r6.log`). RC=0.
- Registry comparison (edition vs core, `reg-edition.json` vs `reg-core.json`): **150/150 tuples identical**.
- `occlusion_audit.py`: selftest OK, **0 flags** (log `occlusion-r6.log`). RC=0.
- `boxtitle_check.py`: **49 titles, 770 body lines, 0 DEFECT, 0 OBSERVE** (log `boxtitle-r6.log`). RC=0.
- `spill_sweep.py`: **42 boxes, 173 candidates, 0 SPILL, 173 OBSERVE** (log `spill-r6.log`). RC=0. Adjudication of the 173 OBSERVE: I re-ran spill_sweep on the preserved build-6 SVGs (168 candidates, 0 SPILL) and diffed the candidate sets — every difference is the same P5 text/boxes shifted down by the P5-main reflow (same ABOVE/BELOW/SIDE classes, neighbouring-column text near box edges, not text inside a box). The fiche box files zero candidates. No spill.
- D2 scan (`d2_scan.py`, sibling script copied to my scratch): **print 1344 / web 1344, zero SPACE verdicts** (2351 NOSPACE + 2529 UNMATCHED per file; logs `d2-print-r6.log`, `d2-web-r6.log`). My run is byte-identical to the builder's build-7 D2 output. Net +9 vs build 6 (1335 → 1344) are all on page 5, all on the changed lines (para :32, fiche lines), all gap 0.0–0.07 pt at junctions where the source has NO space (台積電10股, 1萬元, 2027年2月) — NOSPACE/UNMATCHED, same class as the 1309 pre-existing entries. No eaten space introduced.
- Print/web `pdftotext -layout`: **byte-identical, 117,568 bytes each**.
- Font minima per page (PyMuPDF, print PDF): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt — unchanged from build 6.

## 3. P8 last baseline — measured by me from PDF span origins + SVG text y

- Last content baseline (key 115.B, `IMAX достался «Дюне»…`): **1917.96 pt** (PyMuPDF span origin, page 8) = SVG 2557.28 (max content text y in `svg/p8-test.svg`, footer excluded).
- Footer baseline: **1968.0 pt** = SVG 2624.0.
- **Gap: 50.04 pt.** Inside the 2560 guide, identical to build 6 (p8 SVG byte-identical). No regression.

## 4. Build-7 change verification (source level)

- `content56.py:32` para: 「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」 — byte-identical to core build 10 :32 (diff of :32/:119/:125–128 vs core clean; only :34 differs, as expected: Russian gloss vs core Chinese gloss).
- `content56.py:34` gloss (Russian): registration side = 1 акция TSMC (2 победителя) + 10 000 тайваньских долларов (20 победителей), розыгрыш — 19 февраля 2027 года; instant side = при открытии пакета — сразу 10 акций (300 победителей). Split correct.
- Fiche lines 125–128: 「頭獎：台積電股票1張，2名」 / 「現金獎：1萬元，20名」 (new) / 「二獎：台積電10股，300名，開卡立即抽」 / 「登錄抽開獎：2027年2月19日」. Fiche box 470 → 570 (line 119).
- Stale wording gone: 「登錄序號可以抽」 0×, 「及10股」 0× in all content files.
- Unchanged items verified intact: para :33 (registration Dec 9–Feb 17, Feb 19 draw); ex. 70 registry key C 台積電股票1張 (content56.py:51; P8 key 70. C); ex. 76 registry key 2月19日 (content56.py:68; P8 key 76. 2月19日).
- Cyrillic sweep (grep over all content files): 「10 акций」 1× — only the new gloss :34, on the instant side. 「розыгрыш」/「Розыгрыш」 3× — new gloss :34 (registration side, with cash), ex. 76 note (registration draw date), fiche gloss line 131 (directly under 登錄抽開獎). No Russian note attributes the 10-share prize to Feb 19. No stale Cyrillic wording remains. (content7.py:46/47, content8.py:20/39/68 are price/limit notes only, as the builder recorded.)

## 5. Full text read-through (all 8 SVGs, every text node — `all-text-r6.txt`, 4121 lines)

Read every page's visible text from the SVG sources and cross-checked every exercise against its P8 key and its article. Spot results:

- Numbering continuous 1–150, page/level badges match the registry; all 150 P8 keys agree with stems/articles (recomputed: 32−17=15 ex. 23 B; 40+5=45 ex. 24 A; 500−400=100 ex. 42 A; 249+249=498 ex. 77 B; 10×5=50 ex. 78 C; 9,000+19,000≈28,000 ex. 49/87 B; 12/19 = 3 events ex. 59 C — two matches + breakfast run; 16→20 = 4 days ex. 60 B; 14→20 = 6 days ex. 86 A / 126 C; 15→16 = 1 day ex. 41 B / 84 B).
- Weekdays verified with `date` (Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed, 18 Fri, 19 Sat, 20 Sun, 30 Wed, 31 Thu, Dec 12 Sat, Feb 19 2027 Fri — all match the printed weekday labels.
- P7: three language columns, error clinic (3 items, all correct), 「越……越……」 frame, readers' corner (editor's example + deferral disclosure, Russian note correct), 8 quotes verbatim ×2 (checks.py confirms), VOL.9 preview.
- P8 model text: run.py reports MODEL chars 140; writing prompt 120–180 字; P8 key 150 notes 140 chars — consistent.
- No simplified-only characters (checks.py), no internal labels/codes/week numbers on reader-facing pages, no truncated sentences found, no Russian grammar errors spotted in glosses/notes (agreement, case, dates in genitive: «19 февраля 2027 года» throughout).
- P2 weather box TO-FILL carried over exactly as in the core (no invented temperatures).

## 6. Visual check — all 8 rendered cards opened and looked at

- P1: masthead, badge `繁體中文正文　Объяснения на русском`, glosses, rail, quizzes — clean, no overflow/overlap.
- P2: articles, gloss boxes, weather TO-FILL box, photo + credit — clean.
- P3: Monet image + credit (explicitly not the exhibited version), fiche boxes, match_set — clean.
- P4: timeline chart dots on 16/17/19/20 (none on 18), caption clear of the 本週賽程 box, basketball photo + credit — clean.
- P5: **split wording renders correctly** — para :32 shows both mechanisms with the Feb 19 date on the registration side only and 「當場揭曉」 on the instant side; Russian gloss carries the split; fiche box (enlarged) shows 頭獎 / 現金獎：1萬元，20名 / 二獎：台積電10股，300名，開卡立即抽 / 登錄抽開獎：2027年2月19日, all inside the box, Russian gloss 「Розыгрыш — 19 февраля 2027 года.」 directly under 登錄抽開獎. Ex. 70/76 render correctly. No spill, no crowding.
- P6: timeline chart (dots 14/15/16/18/20), spoonbill 四分之一, 數字一覽 — clean.
- P7: columns, clinic, frame, readers' corner, quotes, VOL.9 preview (冬至12月22日 / 平安夜8年最大滿月12月24日) — clean.
- P8: sections A–F, writing strip + model, all 150 keys, last key well clear of the footer rule — clean.

## 7. Fresh fact checks against sources (re-verified by me, not from the builder's citations)

- (a) **10-share split — CONFIRMED.** Apple Almond, MarketersGo, Blocktempo, CTEE (2026-12-03): two mechanisms — 第一重 登錄序號抽 = 台積電股票1張 (2名) + 現金1萬元 (20名), registration 2026-12-09 00:00 – 2027-02-17 23:59, drawn 2027-02-19 15:00; 第二重 開卡立即抽 = 台積電股票10股 (300名) + iPhone 18 Pro / 北海道機票 / 黃金 / 商品卡, revealed at card opening, no registration. CTEE: 「以台積電3日股價2,315元計算，每張市值逾231萬元」 — edition's 「約231萬元」 is correct. Sources: https://applealmond.com/posts/334947 , https://www.ctee.com.tw/news/20261203701918-431401 , https://www.blocktempo.com/hilife-lucky-card-tsmc-stock-lottery-two-winners-tax-odds/
- (b) **冬至 Dec 22, 2026 — CONFIRMED.** 2026-12-22 Tuesday, 04:50 Taiwan time (Wikipedia 冬節; TimeJones; 中央氣象署曆象資料 via fateguide.tw). Source: https://zh.wikipedia.org/zh-tw/冬節
- (c) **Hi-Life 249元福袋 on sale Dec 1 — CONFIRMED.** 249元羊年福袋 12月1日開賣, 限量10萬袋 (same sources as (a); Apple Almond price table: 羊年福袋 249元 12/1 10萬袋).
- (d) **Spoonbill 四分之一 — CONFIRMED.** 2026 International Black-faced Spoonbill Census (Wild Bird Federation Taiwan / HKBWS, Jan 2026): global 7,746; Taiwan 4,719 (≈61%, record); Tainan 2,034 — the single most important wintering site. 2,034 ÷ 7,746 = 26.3% ≈ one in four. Source: https://www.bird.org.tw/news/5689 , https://www.tainan.gov.tw/News_Content.aspx?n=13370&s=8806673&Create=1
- (e) **平安夜滿月 Dec 24 — CONFIRMED.** Taipei Astronomical Museum (via CNA / travel.taipei): Dec 24 full moon, 09:28 「望」, Earth–Moon distance ≈356,738 km, 「自2018年以來的最大滿月」 — i.e. biggest in 8 years; StarWalk confirms Dec 24, 2026 full moon, largest supermoon of the year. Edition's 「平安夜8年最大滿月12月24日」 is correct. Source: https://travel.taipei/zh-tw/news/details/68454

## 8. KIT §3 MCQ key balance — recounted by me from source

AST over all five content files (79 MCQs: 單選 67 + 完形單選 12): **A 27 / B 25 / C 27** — matches KIT §3 exactly. Script `mcq_balance.py` (copy in scratch dir, log `mcq-r6.log`). No fix needed.

## 9. Adjudicated observation (settled, not a defect)

The `.text.md` export header (week slug, "production source manuscript (build-dir sources)", build source file names, "from the exercise registry", "## Page P1" headings) is the shared `export_text.py` template, byte-identical in every sibling and already in all published editions. Per the task adjudication it is a systemic template observation, NOT a defect for this edition. I did not rewrite the header and it does not block this verdict. (Verified: `.text.md` diff build 6 → build 7 is exactly the fix fragments — para split, gloss split, 現金獎 line, 二獎/登錄抽開獎 lines — nothing else.)

## 10. Scope

No commit, push, lint run, or rebuild performed. No other edition or the core touched. No Discord. `run.py` re-ran the build sources and reproduced the shipped SVGs byte-identically; nothing in the edition dir was edited. The pre-existing `git status` modifications in `production/2026-w50/` are other agents' work, not mine.

**Verdict: FINAL — 0 issues.**
