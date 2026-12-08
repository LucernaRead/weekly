# Proofread round 3 — INDEPENDENT — 2026-w51-zh-tw-de (Traditional Chinese × German, VOL.8)

- Date: 2026-12-08 ~07:00–08:00 UTC. Proofreader: fresh independent subagent (did NOT build this edition, did NOT do the cascade, did NOT do rounds 1–2, did NOT do correction build 8).
- Scope: correction build 8 of the PUBLISHED edition — the three core fixes (冬至 + Hi-Life + spoonbill) ported from core-zh-tw build 9 (round-6 independent FINAL, 0 issues). A FINAL here leads to a correction publish.
- Method: read `FIX-LOG.md`, `WEEKLY-KIT.md`, round-2 independent report; re-verified the three fixes against **fresh web sources of my own** (not the fix agent's citations); re-ran **every** gate myself from `tools/venv/bin/python` into my own scratch dir; re-derived build-7 SVGs independently by reverting the three fixes in a scratch copy and re-running (byte-exact reproduction, see §1b); read all 5 content modules end-to-end fresh; viewed all 8 rendered cards at full size; re-derived all 150 keys by comparing my own registry dump against the printed P8 keys.
- Scratch logs: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-de-r3-dec08/` (`run-r3.log`, `run-b7-r3.log`, `checks-r3.log`, `freeze-baseline-r3.log`, `freeze-diff-r3.log/json`, `p8-extract-r3.log/json`, `p8-compare-r3.log/json`, `occlusion-r3.log/json`, `boxtitle-r3.log`, `spill-r3.log`, `edge-r3.log`, `edge/2026-w51-zh-tw-de.json`, `reg-keys-r3.json`, `dump-reg-r3.log`, `p8-baseline-r3.log`, `p8-baseline2-r3.log`, `p8-baseline3-r3.log`, `textmd-compare-r3.log`, `print.txt`, `web.txt`, `svg-sha-scratch.txt`, `ed/`, `b7/`).
- No commit, no push, no lint, no Discord, no edition file modified. `run.py` ran ONLY in scratch copies; edition SVGs/PDFs/text.md re-hashed after all work: byte-identical to the build-8 values below (`git status` shows the edition dir untracked, as before — insert is the coordinator's step).

## §0 File SHAs — all match the brief exactly

| File | Bytes | SHA-256 |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print) | 12,079,958 | `c27022207b5df5b7c0a21dc6ca76d6a7922836d55bf382b7ed0a155d786bbe29` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` | 2,192,033 | `b429ae9fcace74672ed20439b90904979fed12a40697a020388413220d4db033` |
| `2026-w51-zh-tw-de.text.md` | 55,443 | `d1333648805d0a1f5111acf317cbfee9e26df3770931d54c2d67963b865f5616` |
| `ABSTRACT.txt` | 322 | `3fe2c26673ab2cd95643a6fbbd56870f38fcf552a18dc82207869d83390b627c` (unchanged) |

Both PDFs 8 pages, 1462.5 × 2025 pt. `pdftotext -layout` print vs web: **byte-identical** (109,568 bytes each, `cmp` clean).

SVG hashes — all 8 match KIT §5 correction-build-8 values exactly:
- p1 `9f7e6fe3…ae52cb`, p2 `b094ef15…36ffe`, p3 `6d585b42…5a8dd`, p4 `c5fe480f…57b6` (byte-identical to build 7);
- p5 `c02c5d68…17f30`, p6 `65eb69a9…15c780`, p7 `c83e0356…2afe4`, p8 `9522e5dd…36c56` (new in build 8).

## §1 Build reproduction

### §1a `run.py` (scratch copy only, OUT repointed)
rc=0, **TOTAL 150** — A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1; **zero FLOW OVERFLOW / HEAD TOO WIDE** (grep 0). Scratch SVGs hash-identical to the shipped edition SVGs (all 8).

### §1b Build-7 reconstruction (independent check of the diff baseline)
I re-derived build-7 SVGs myself: copied the build-8 sources to `b7/`, reverted exactly the 11 changed strings (冬至 22→21; 福袋 12月1日→12月9日 ×3; 四分之一→三分之一 ×3 + ein Viertel→ein Drittel ×3 + keys C→B ×2), re-ran `run.py`. Result: p1–p4 byte-identical to build 8, and p5 `2310801a…3527c3`, p6 `d405119f…3729062`, p7 `266df22a…fb1cacf77c6`, p8 `f63c4b06…73b737` — **exactly the FIX-LOG build-7 values**. The build is deterministic and my build-7 baseline is genuine, not copied from the fix agent.

### §1c `checks.py`
**CHECKS PASS** — 8 phrases exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).

## §2 The three fixes — verified in source + SVG text layer + BOTH PDF text layers + .text.md

Counts below are identical across all four layers (SVG joined text nodes, print PDF text, web PDF text = print, `.text.md` with `tr -d '\n'` for wrapped CJK dates). Old-value residuals are 0 everywhere.

### Fix (a) — 冬至 (content7.py:141)
- P7 teaser now reads 「下週：冬至12月22日、平安夜8年最大滿月12月24日……」 (`content7.py:141`). **冬至12月22日 ×1, 12月21日 0×** in every layer. 平安夜12月24日 ×1, untouched. No German note carries the date: `Wintersonnenwende` 0 hits in the whole edition.
- Fresh check: the December solstice instant is 2026-12-21 20:50 UTC (USNO / Royal Observatory Greenwich via timeanddate.com, starwalk.space, multiple sources) = **04:50 on Tuesday 22 December in Taipei (UTC+8)**. 冬至12月22日 is correct for Taiwan readers; the old 12月21日 was the UTC date, wrong for this audience.
- Fresh check of the untouched companion claim: full moon Dec 24, 01:28 UTC, closest full moon since Jan 2, 2018, largest full moon of 2026 (starwalk.space; Smithsonian/Live Science: "closest full moon to Earth since 2018") — "平安夜8年最大滿月" is a fair rounding, correct.

### Fix (b) — Hi-Life 福袋開賣 (content56.py:32, :34, :123)
- Para :32 「萊爾富2027羊年福袋12月1日開賣」; gloss :34 "sind seit 1. Dez. im Verkauf"; fiche :123 「開賣：12月1日，一袋249元」. **12月1日開賣 ×1, 12月9日開賣 0×; "seit 1. Dez." ×3 (P2 Health Coins ×2 + this gloss ×1), "seit 9. Dez." 0×.**
- Untouched and correct: 序號登錄12月9日到2027年2月17日 ×1 (`content56.py:33`), 2027年2月19日開獎 ×1; WTT香港總決賽12月9日到13日 (`content34.py:160`, different fact); 大館聖誕樹12月1日 (`content56.py:29`).
- Fresh check (applealmond.com table, 2026-12-08): 羊年福袋 249元 **12/1** 開賣, 10萬袋; 發財卡 100元 12/9; 3C福袋 799元 12/9; 官方活動 2026/12/9～2027/2/14; 抽獎序號登錄 2026/12/9 00:00～2027/2/17 23:59; 大獎開獎 **2027/2/19 15:00**; 頭獎台積電股票1張（1,000股）2名, 10股 300名. Corroborated by WalkerLand and marketersgo. The edition matches every date and number.
- Spot check of the carried prize value: 台積電股票1張「約231萬元」 — TSMC (2330) closed NT$2,310 on Dec 2, NT$2,315 on Dec 3, intraday high NT$2,335 on Dec 4 (TWSE / Trading Economics); 1張 = 1,000 shares → ≈ NT$2.31M. Correct.

### Fix (c) — 黑面琵鷺 (6 spots)
| Spot | Reads now |
|---|---|
| para `content56.py:147` | 全球約四分之一的黑面琵鷺選擇在台南過冬 |
| gloss `content56.py:149` | "Etwa ein Viertel aller Schwarzgesichtlöffler weltweit überwintert in Tainan" |
| B2 單選 `content56.py:190` | key **C**, "Etwa ein Viertel der Löffler überwintert in Tainan." |
| B2 完成句子 `content56.py:210` | key **四分之一**, "Etwa ein Viertel der Löffler überwintert in Tainan." |
| 數字一覽 `content56.py:231` | 黑琵：全球約四分之一在台南過冬 |
| B2 單選 `content8.py:49` (P8) | key **C**, "Etwa ein Viertel der Löffler überwintert in Tainan." |

- **"四分之一" 5× / "三分之一" exactly 2×** (the two MCQ distractors, `content56.py:191` and `content8.py:50`, both option B); **"ein Viertel" 4× / "ein Drittel" 0×** — in every layer.
- Fresh check (HKBWS, 2026 International Black-faced Spoonbill Census, released Mar 20, 2026): global **7,746**, Taiwan **4,719** (60.9%, record high), Tainan **2,034**. 2,034 ÷ 7,746 = **26.3% ≈ 四分之一**. The 1/3 figure is the superseded 2025 census. Correct.

### Build-7 cascade fixes intact
- Bocchi 11月13日 ×2 (`content56.py:28` para, `:114` 動漫展小檔); 工展會/張國榮展 2027年1月4日 ×3 (`content56.py:29` ×2 — 工展會 and 張國榮展 — plus `:115` fiche); Monet caption AIC 1906 ×2 (`content34.py:96-97`, caption Chinese + German). All confirmed in source, SVG layer, print PDF text, and `.text.md`.

## §3 Freeze

- `freeze.py baseline` (core-zh-tw build 9): **8/8 SVGs byte-identical**, core integrity confirmed (shipped core SVGs unchanged by the run).
- `freeze.py diff` build 7 → build 8 (my independently reconstructed build-7 SVGs vs shipped build-8 SVGs): **p1–p4 +0/−0; p5 +3/−3; p6 +3/−3; p7 +1/−1; p8 +4/−4** — exactly the 11 changed strings, nothing else. Added CJK = 3× 四 (the 三→四 substitution, per-page CJK totals unchanged); added Latin = the 1. Dez. / ein Viertel replacement strings. The p5 "+1/−9" style fragments are reflow splits of the same lines ("1" ×2 vs "9" ×2, "des Schafes 2027 sind seit 1. Dez. im Verkauf:" ×1); p8 changes are keys 90/128 B→C with ein Viertel statements + fill-in key 三分之一→四分之一.

## §4 P8 keys — all 150 re-derived

- `p8.py extract --total 150`: **150/150** (noted_set = 1..150 exactly).
- `p8.py compare` vs core build 9: **CLEAN** — missing=[] extra=0 keydiff=[].
- Registry vs printed keys, compared item-by-item from my own registry dump (`reg-keys-r3.json` vs `p8-extract-r3.json`): **149/150 direct match + 1 convention**. The single difference, #150, is the writing item: REG key "(開放題，範文如下)" vs printed "✓" — the same convention as the core (core key 150 is also "✓"; `keydiff=[]` confirms printed keys == core keys entirely), and the model text is printed above the keys (140 Zeichen, in the 120–180 range required by the task).
- Keys verified against their stems/articles by hand during the full read (§8): all correct, including the arithmetic items (249+249=498; 10×5=50; 9,000+19,000≈28,000; 500−400=100; 16→20 = 4 days; 14→20 = 6 days; 15→16 = 1 day; 劉德華 4+4+4+4+4 = 20場).

## §5 Geometry gates

- `occlusion_audit.py`: selftest OK (all 6 planted classes fired, clean controls silent), **0 flags** (core 0, NEW vs core 0).
- `boxtitle_check.py`: 49 titles, 803 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep.py`: 42 boxes, 159 candidates, **0 SPILL**, 159 OBSERVE (near-edge candidates inside their boxes; the visual check §7 confirms no actual overflow on any page).
- `pdf_edge_scan.py` (D2): 8 pages, **0 TOUCH, 0 NEAR**; min ink distance to any edge ≥ 54.0 pt (top 54.0 / bottom 55.8 / left 65.9 / right 64.4–66.2).

## §6 P8 baseline — re-measured from PDF span origins (NOT the flow cursor)

Measured myself with PyMuPDF on the print PDF, page 8 (1462.5 × 2025 pt):
- Last key row (keys 39/79/118): **origin y = 1906.62 pt, bbox bottom 1909.20 pt** (2545.9 px of 2700). The lowest content ink overall is 「童話奇想曲」 at bbox bottom **1909.43 pt**, same row.
- Keys-flow limit line 2560 px = 1920 pt → **10.57 pt margin, inside the line**.
- Footer top (bbox y0) 1953.21 pt; footer origin 1968 pt → **43.78 pt clearance** from the lowest content ink to the footer. Clearance to page bottom 115.57 pt.
- Key 150 sits at origin y 1692.42 pt in the 4th keys column; all 150 keys complete with the footer clear below (visible on the card, §7).
- **Measurement correction vs the fix agent (not an edition defect):** the FIX-LOG reported "last key span origin y = 1885.20 pt, bbox bottom 1887.78 pt" — that is the *second-to-last* key row (keys 38/78/117); their filter missed the last row (39/79/118). The conclusion still holds (inside the line, footer clear), but the numbers were one row short. My measurement agrees with round 2's independent card measurement (last ink px 2544 ≈ my 2545.9 px).

## §7 Visual check — all 8 cards at full size

Viewed `cards/p1-front.png` … `cards/p8-test.png` each in full: **no overflow, overlap, cut-off text, occlusion, or footer intrusion on any page.**

- P1: masthead, headline, sidebar boxes, quiz strip all clean; footer "Seite 1 von 8".
- P2: rain photo + caption, Fakten box, "你呢？" box, weather box with **TO-FILL retained as-is** (see §9); no overflow.
- P3: Monet image + **new caption in place** under it ("莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。"); all four sidebar boxes fit; no overflow.
- P4: timeline chart with 4 dots (16/17/19/20) and labels correct; basketball photo + caption; schedule box complete.
- P5: **all three build-8 fixes visible in place** — 福袋 para + gloss + 福袋小檔 all read 12月1日; registration 12月9日 + 2月19日開獎 intact; build-7 fixes intact (Bocchi 11月13日, 工展會/張國榮展 2027年1月4日); round-1 fixes in place (練習例子 Übungsbeispiel; Makrelenhecht (秋刀魚)).
- P6: spoonbill para/gloss/fiche all read 四分之一, gloss "Etwa ein Viertel aller"; ex. 90 keeps 三分之一 as distractor B; timeline with 5 dots (14/15/16/18/20); numbers box and "三問" box fit.
- P7: three language columns, Fehlerklinik, Satzmuster, Leserecke (example letter + deferral disclosure), 8 quotes with correct page refs (S. 1/3/4/2/3/3/5/6), **teaser reads 冬至12月22日 + 平安夜8年最大滿月12月24日**; footer "Seite 7 von 8".
- P8: test sections A–F, writing strip with model text (140 Zeichen), keys 1–150 complete in four columns (90 and 128 read C + ein Viertel, fill-in key 97 reads 四分之一), footer clear.

## §8 Full text read (all 5 content modules, fresh)

Read `content12/34/56/7/8.py` end-to-end. Findings: none. Spot notes from the read:

- **Weekdays verified with `date -d` (Asia/Taipei):** 12月12日 Sat, 14 Mon, 15 Tue, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun; 12月30日 Wed, 12月31日 Thu; 12月21日 Mon, 12月22日 Tue; 2027-01-03 Sun, 2027-01-04 Mon; 2027-02-17 Wed, 2027-02-19 Fri; 2027-04-13 Tue — every weekday cited in the edition matches.
- **Geminid facts fresh-checked** (Taipei Astronomical Museum, tam.gov.taipei, 2026/12/14 forecast): max Dec 14 (Mon) ~22:00, ZHR ~150, moonset ~21:30 (21:33 Taipei per CWA), radiant near zenith ~02:00 Dec 15, parent asteroid 3200 Phaethon, fireballs common — all exactly as the edition states.
- **Cross-page consistency:** all dates/numbers cited in exercises, fiches, timelines and the P6 numbers box agree with their articles (Geminiden 14th 22:00 / 150 per hour / moonset 21:33; Dune 15th / Avengers 16th / North America 18th; marathon 20th 06:30 / 9,000 + 19,000; 劉德華 20 shows; MIRROR 14; 張杰 20th; 台中 carnival 14th–Jan 3; HBL 14th–20th / 19th–27th; WTT 9th–13th, final 13th; Health Coins 1,000 / 1.5萬處 / 29.9萬人; 50嵐 +5元 from Dec 30).
- **German layer:** glosses, notes, box second lines and P8 key notes are correct German, consistent with the Chinese text they explain (incl. the three fixed glosses). No English leftovers in the German layer.
- **Section D reading passage (P8)** is internally consistent with P1/P4 (圓山河濱公園, 12月14日 Mon evening, 12月20日 Sun morning, 6:30, 9,000/19,000).
- **P7 quotes:** all 8 verbatim quotes verified against their cited pages (S. 1/3/4/2/3/3/5/6) — each quote appears on the cited page.
- **P7 deferral disclosure** (VOL.7 promise → VOL.9, no real reader letter received) is consistent with the header comment in `content12.py` and the W50 promise list.
- One editorial phrasing noted but **not** a defect: P3 calls 《復聯5》 "《復仇者聯盟》系列重啟後的第一部" — loose but not factually false as a characterisation, and it comes from the FINAL core; no change.

## §9 Open item (carried over, not a defect)

- **P2 weather box TO-FILL ×1** — retained exactly as in the core (Dec 14–20 daily temperatures, pending the CWA weekly forecast). Same known open item as the core build; 1 occurrence in the SVGs, unchanged.

## §10 Systemic observation (not a defect)

- The `.text.md` export header (`# VOL.8 · Traditional Chinese text · German explanations`, `## Page 1 — Front`) is the shared zh-tw export template: verified byte-identical in structure across sibling editions (`2026-w51-zh-tw-en/es/fr` differ only in the reader-language word). `.text.md` vs print PDF text: pdf-only CJK/digit = 0; md-only = 9 digits = the `## Page N` heading digits only; `Lucerna` appears 16× in the PDF text (masthead wordmark) and 0× in the md, as designed. Not a defect; does not block the verdict.

## Findings

None. 0 issues found in this round.

**Verdict: FINAL — 0 issues.**
