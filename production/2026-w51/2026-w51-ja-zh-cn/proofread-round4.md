**Verdict: FINAL — 0 issues.**

# Proofread round 4 — 2026-w51-ja-zh-cn (independent, fresh eyes)

Edition: `production/2026-w51/2026-w51-ja-zh-cn/` (Japanese target, Simplified Chinese readers, VOL.8, Dec 14–20, 2026).
Source: `production/2026-w51/core-ja/`, independent round-7 FINAL — 0 issues.
This round: on the corrected render (Method C font fix, FIX2), 2026-12-11 ~05:51–07:30 UTC.
Scope: fresh FULL independent proofread of the corrected render — entire `.text.md` read, all 150 answers checked against the core and against fresh external sources, all 8 cards viewed, fonts re-verified by `pdffonts` AND by an independent per-layer pixel check, line-break scan re-run, all gates re-run, dedup eye check done by me on p1/p5/p7.
Method: every builder/fix-agent claim re-measured on disk in my own scratch
(`hidden_files/w51/scratch-proof-ja-zh-cn-r4-dec10/`); `run.py` re-run only in a scratch copy of the edition (never in the edition dir, never touching installed files); core-ja content files never run directly (P8 compare and freeze diff only read core-ja's shipped SVGs); `append_answers.py` never run; no commit/push/staging/insert/index.json/weekly-direct contact of any kind.
This proofer did NOT build the edition or the fix.

## 1. SHA / size verification — all four match the brief (re-verified by me, twice: at start and at end of this round)

| File | Brief SHA | On-disk SHA (start) | On-disk SHA (end) | Size |
|---|---|---|---|---|
| `2026-w51-ja-zh-cn.text.md` | `17e95fec…a109ad` | `17e95fec8fd6d94e947c106706dd0897fa7144b49238fce87c51eef257a109ad` | identical | 52,425 B |
| print `Lucerna-VOL8-ja-zh-cn.pdf` | `8c4cef3d…b2251` | `8c4cef3db9cd0dcc64322205d55284b38aa6b142879caad2ff63cb97f87b2251` | identical | 1,046,553 B |
| web `Lucerna-VOL8-ja-zh-cn-web.pdf` | `62488b9e…47269` | `62488b9eabaf20795751272a905be4ab9c4077d2145aa70895e10e7b04147269` | identical | 1,994,470 B |
| `ABSTRACT.txt` | `23f2b6b7…75155e8` | `23f2b6b7afe8e21e7d34847eb61b86398d81c541b355b36c9e807e22275155e8` | identical | 323 B |

Installed print SHA equals the fix scratch's `print-slim2.pdf` SHA; installed web SHA equals the fix scratch's `web-slim.pdf` SHA — the installed PDFs are exactly the fix agent's slim outputs. The published baseline PDFs in the proof scratch (`build-pristine/`) carry the pre-fix SHAs (`472de928…` print / `efdd28ce…` web), matching FIX2-LOG. `text.md` is byte-identical to the published file (SHA unchanged): NO text change in this correction, and no Answers appendix was added (0 occurrences of "appendix"; the P8 keys section 1–150 is the edition's own content, present in the published file too).

## 2. Census confirmation (from the proof scratch `census.json`, read by me)

- CORE **4,516 occurrences / 505 distinct**; READER **2,358 / 477 distinct**; overlap **209 chars** (core 2,671 occ / reader 1,273 occ); **87 overlap chars in the JP–SC differing set**; reader differing 747 occ / 159 distinct; core differing 1,842 occ / 247 distinct. Confirmed from `census.json` fields (`core_han_total` 4516, `core_han_distinct` 505, `reader_han_total` 2358, `reader_han_distinct` 477, `overlap_distinct` 209, `overlap_core_occ` 2671, `overlap_reader_occ` 1273) and `CENSUS.md` (87 differing overlap chars). Both layers contain Han, so Method C (per-layer tagging) was the right call — per-character routing could not have worked.

## 3. Fonts — independently re-verified

### 3.1 `pdffonts` (both PDFs, run by me)

- Print: JP + SC faces in both families — `NotoSansCJKjp-Bold`, `NotoSansCJKjp-Regular`, `NotoSansCJKsc-Regular`, `NotoSansCJKsc-Bold`, `NotoSerifCJKjp-Bold`, `NotoSerifCJKjp-Regular`, `NotoSerifCJKsc-Regular` — all embedded + subset, plus Newsreader + UnifrakturMaguntia. No Serif SC Bold face (no bold serif Han in this edition, same as the proof FAT). **0 KR, 0 TC.**
- Web: JP + SC faces in both families and both weights (`LucernaNotoSansCJKJP/SC`, `LucernaNotoSerifCJKJP/SC`, regular + bold; 17 SC subsets, 31 JP subsets — per-page subsetting). **0 KR, 0 TC.**

### 3.2 Per-layer pixel check — re-run by me on the installed slimmed print vs the published print

I adapted the proof's `pixel_check.py` (paths only: PROOF → installed print PDF, PUB → `build-pristine` published print) and re-ran all 19 rows. Every row reproduces the proof's n and verdict exactly:

| char | family | layer | installed n | installed verdict | published verdict |
|---|---|---|---|---|---|
| 字 | serif | core | 43 | JP (43/43) | JP (51/51) |
| 字 | serif | reader | 8 | SC (0/8) | JP (51/51) |
| 第 | serif | core | 17 | JP (13/17, by mean) | JP (23/27) |
| 第 | serif | reader | 10 | SC (0/10) | JP (23/27) |
| 流 | serif | core | 48 | JP (48/48) | JP (58/58) |
| 流 | serif | reader | 10 | SC (0/10) | JP (58/58) |
| 今 | serif | core | 39 | JP (39/39) | JP (46/46) |
| 今 | serif | reader | 7 | SC (0/7) | JP (46/46) |
| 本 | serif | core | 26 | JP (25/26) | JP (36/37) |
| 本 | serif | reader | 11 | SC (0/11) | JP (36/37) |
| 高 | serif | core | 20 | JP (14/20, by mean) | JP (22/28) |
| 高 | serif | reader | 8 | SC (0/8) | JP (22/28) |
| 空 | sans | reader | 44 | SC (0/44) | JP (44/44) |
| 写 | sans | reader | 5 | SC (0/5) | JP (9/9) |
| 部 | sans | reader | 1 | SC (0/1) | JP (8/8) |
| 第 | sans | reader | 27 | SC (0/27) | JP (47/47) |
| 版 | sans | reader | 13 | SC (0/13) | JP (40/40) |
| 第 | sans | core | 20 | JP (20/20) | JP (47/47) |
| 版 | sans | core | 27 | JP (27/27) | JP (40/40) |

**Installed core rows all JP: True. Installed reader rows all SC: True. Published all JP: True.**
Same-char-different-face-per-layer confirmed by me in the same family: 字/第/流/今/本/高 serif and 第/版 sans — each char reads JP in the core layer and SC in the reader layer. All six serif reader rows are unanimous SC; the large-n sans reader rows are unanimous too (空 0/44, 第 0/27, 版 0/13). 部 sans reader n=1 is consistent but weak on its own, not load-bearing — same as the proof. Full rows in `pixel_check.json` / `pixel_check.log` in my scratch.

## 4. The full text — read entire `.text.md` (4,374 lines), all 150 answers verified

- All 150 questions present (1–150; the 138 individually numbered plus the pairing ranges 25–28, 43–46, 141–144 written as ranges, as in the published edition). P8 answer section contains all numbers 1–150, none missing. Model essay (Q150) is exactly 166 characters including punctuation, as claimed.
- Every answer checked against its article and, where load-bearing, against a fresh external source (see §5). Spot list of the checks I did by hand: Q31 A=42 (20+21+1 special — article agrees, and NHK's announcement agrees); Q60 B 神戸対横浜FM (the only listed Dec-19 card matching; 鹿島対柏 is a Dec-16 postponed match, correctly a distractor); Q98 × (BoJ hike is a reported policy conveyed to the government, not yet decided — the edition hedges correctly); Q113–120 weekdays all match `date -d` (Dec 14 Mon, 16 Wed, 17 Thu, 18 Fri, 19 Sat, 20 Sun, 23 Wed, 24 Thu); Q141–144 pairings c/a/b/d all match the P7 definitions; Q145–149 dialogue forms (見に行く / 始まり / ありません / 見上げ / どういたしまして) all correct; Q90 58−55.2=2.8; Q21 3万〜6万, Q22 2万5000, Q23 1.5, Q24 31 — all match the articles.
- Dates re-checked with `date -d` (Asia/Tokyo): Dec 1 Tue (Lawson 福袋 12月1日火曜日 ✓), Dec 3 Thu, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed, Dec 24 Thu, Dec 31 Thu, 2027-01-09 Sat (Mashle anime S3), 2027-03-19 Fri (Mashle film), 2026-12-09 Wed (kanji deadline), 2026-12-13 Sun (light-up end). All match the printed weekdays.
- TO-FILL: 5, all boxed, in print text, web text, and `.text.md` (kanji winner, Kōhaku songs, ekiden winners, M-1 winner, BoJ result) — same 5 as round 3.
- Chinese explanations: fully Simplified, idiomatic, no machine-translation artifacts, no untranslated Japanese fragments in Chinese text. Traditional-residue scan: the only Traditional-only hit is 會, exactly once, in 「東京會舘」 (Q30 option A) — the venue's official Japanese name, legitimate (same finding as round 3). All other candidate-set hits (週/練/現/義/時/語/報/場) are standard Japanese kanji, not residue.
- ABSTRACT.txt: byte-identical to the round-3 verified text (0 kana, single line + trailing newline, practice-framed, SOP §9 satisfied). Not re-litigated; confirmed unchanged by SHA.
- Red line: 0 hits for 乌克兰/战争/台湾/台海/南海/加沙/以色列/俄罗斯/普京/特朗普/拜登/习近平/共产党/香港/西藏/新疆 in `.text.md`. Japanese domestic politics present (BoJ, cash handouts, LDP–Ishin agreement) — allowed, target is Japan. No Chinese domestic politics. Clean.

## 5. Facts verified against fresh external sources (Dec 7–11, 2026 reporting)

- **VIVANT** (Movie Walker Press / Nikkan Sports / Sponichi, Dec 7–8): Dec 4–6, 3 days, 3.58M admissions, ¥5.8B (¥5.81B), 443 cinemas incl. IMAX 65, day 1 1.18M / ¥1.9B, beat Demon Slayer's ¥5.52B, all-time opening record, drama S2 finale rating 21.8% — every number in the edition matches.
- **M-1** (Dec 3 semifinal reports): record 12,663 entries; semifinal Dec 3; the exact 9 finalists named in the edition (真空ジェシカ、ヤーレンズ、豪快キャプテン、しんみ、ダンビラムーチョ、ミキ、ジョックロック、空前メテオ、アインシュタイン); final Dec 20 (Sun) 18:30, losers' revival same day 15:00, 10 groups total, ¥10M prize — all match. (One source said 30 semifinalists vs another's 31; the edition never states a semifinalist count, and Q66's "31組" is only a distractor — no issue.)
- **Kōhaku** (NHK announcement, Nov 13): 77th, Dec 31 (Thu) 19:20–23:45, red 20 / white 21 / total 41 + special 1, 7 debut acts (=LOVE, CUTIE STREET, Ayumu Imazu, Aぇ! group, EBiDAN, マカロニえんぴつ, モナキ), Inaba Hiroshi solo "タッチ" in the special slot, hosts Ashida Mana / Sakai Masato / Ninomiya Kazunari / Suzuki Naoko — all match.
- **Geminids** (NAOJ ほしぞら情報, Dec 2026): peak Dec 14 ~23:00, moon sets ~21:00, 35–40/hr at 21:00, ~60/hr 00:00–02:00 on Dec 15 — verbatim match with the edition.
- **BoJ** (Kyodo, Dec 6): Dec 17–18 meeting, policy rate 1.25% → 1.5%, ~31 years since 1995, 3rd hike this year / first 3-in-a-year in 37 years, driven by oil prices + yen weakness / upside inflation risk, Ueda's Nov 30 Nagoya speech — verbatim match; the edition's "方針" hedge and Q98 × are correct.
- **ちいかわ** (Oricon, Dec 7): Jul 24 release, 136 days, 13.26M admissions, ¥193.6B, weekend ranking 4th, all-time 12th, re-issued admission gifts — all match.
- **Ekiden** (Resemom / official list, Nov 22–24): men 77th / women 38th, 58 schools each (47 prefectural + 11 regional), Dec 20, Takebishi Stadium Kyoto, women 10:20 / men 12:30, women 5 legs 21.0975 km / men 7 legs 42.195 km, Saku Chosei 29 consecutive — all match.
- **りくりゅう** (Hochi / Oricon, Dec 1): 2026 Buzzword of the Year grand prize; Miura Riku / Kihara Ryuichi, Japan's first pairs gold at Milan-Cortina Feb 2026; top ten also includes 言語化, 酷暑日, ちいかわ（現象） — all match the P7 section.
- **Emperor's Cup** (JFA official, Dec 10): quarterfinals Dec 23 (Wed) — matches Q119 (A 水) and the VOL.9 preview.
- **Supermoon Dec 24**: NAOJ December sky calendar ("24日には2026年中で最も地球に近い満月") — matches the VOL.9 preview.

## 6. All 8 cards viewed (print + web renders)

P1–P8 read visually (cards in the edition dir). No overflow, overlap, clipping, or cut-off text found anywhere. P1 opera-facade photo + caption clean; P3 Kiyomizu photo clean at full view (no watermark/remnant — round 3's 2× re-crop finding stands, and the card is byte-identical to the proof build's); P3 「アナウンサー」 split across the col-1/col-2 break is the known normal kinsoku break cleared by core rounds 4–7; P5 Q72 blank renders with a clean visible gap; P6 chart bars clear of the 『VIVANT』/『鬼滅の刃』 labels; P7 error clinic, reader letter, golden phrases clean; P8 test 113–150 + answers 1–150 + model essay + Tokyo Tower photo clean. P8 max content `<text y>` = 2514.92 (answer line), footer only at 2624.0 — under the 2560 baseline, same as round 3.

## 7. Gates — all re-run by me on the installed files

- **`run.py`** (in a scratch copy of the edition dir; installed files untouched): TOTAL **150** (A2 48 / B1 75 / B2 27; by page 10/18/18/18/18/18/12/38; types 完成句子 50, 单选 51, 词汇配对 12, 造句 8, 判断对错 11, 完形单选 13, 翻译 4, 写作 1). **0 warnings** (no FLOW OVERFLOW / HEAD TOO WIDE). Regenerated SVGs byte-identical to the installed SVGs (`diff -rq` empty). Registry dumped from the scratch copy is byte-identical (as JSON) to the proof's `registry.json`.
- **Freeze diff** (core-ja → installed edition): per-page CJK totals exactly equal (1481/1582/1411/1532/1279/1413/1884/3071); **TOTAL added CJK characters: 0; TOTAL added Latin strings: 0.**
- **P8 extract** (installed p8 SVG): noted set **150/150**. **P8 compare** (core-ja vs installed): **CLEAN** (missing=[], extra=0, keydiff=[]).
- **Three-way check** (my registry + proof core-registry + my P8 extract): (a) registry vs core-ja registry **150/150**; (b) registry vs printed P8 keys **150/150** (Q150 prints `✓` by design); (c) noted set 150/150 both.
- **Occlusion audit** (installed `svg/`): selftest OK; **0 flags**.
- **Boxtitle check** (installed edition): **41 titles, 548 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal** — identical to the proof.
- **Line-break scan** (installed SVGs vs published `build-pristine` SVGs, proof's `line_scan.py` re-run with repointed paths): **1,172 lines in both, 0 mismatched lines.** Family distribution shows the re-facing: sans JP 392 / SC 323, serif JP 1,522 / SC 350 (published: sans JP only, serif JP only). Newsreader element count identical (2,074). **Serif SC appears ONLY on p8** (350 elements — the P8 keys' Chinese notes), exactly as the census predicts. The known kinsoku-oidashi edge did not occur: no line text moved, and my extra check of SC-family line starts shows only genuine reader-segment starts (译注 heads, P7 reader notes, P8 keys) — no SC char stranded at a segment-start line in a JP element.
- **Text identity** (PyMuPDF character multisets, installed vs published): print and web installed PDFs are character-identical to the published PDFs on all 8 pages (p1 1,982; p2 1,962; p3 1,856; p4 2,041; p5 1,739; p6 1,809; p7 2,223; p8 5,127). Installed print vs installed web: identical multisets on all pages; `pdftotext` print vs web is byte-identical. **NO text change in this edition.**
- **Render diff, web slim** (FAT web → installed slimmed web, pdftoppm -r 100): pg-1 0.000311, pg-2 0.000000, pg-3 0.000106, pg-4 0.000000, pg-5 0.000048, pg-6 0.000000, pg-7 0.000000, pg-8 0.000124. **Worst 0.000311 ≤ 0.0005 — PASS** (reproduces the fix agent's numbers exactly).

## 8. Dedup eye check — done by me, p1/p5/p7 (REQUIRED)

I rendered the fix scratch's pre-dedup `print-slim1.pdf` and post-dedup `print-slim2.pdf` (= installed print, SHA-verified) at 200 dpi for pages 1, 5, 7 and compared them myself, full-page side-by-side and 1:1 crops of dense text regions:

- **p1**: full-page pair identical — same text, same JP glyphs, same photo, same layout. 1:1 crop (lead article + 译注 + 数字 box): glyphs crisp and identical top (slim1) vs bottom (slim2). No missing/blank glyphs, no blur, no weight change.
- **p5**: full-page pair identical. 1:1 crop (M-1 article + 译注「記録づくめ 满是纪录」): identical; the reader-layer SC glyphs (满, 录) render cleanly in both.
- **p7**: full-page pair identical. 1:1 crop (Q102–108 + 今年の漢字 box): identical, glyphs crisp.
- Numbers (200 dpi, my own measurement): p1 mean|diff|/255 = 0.001345, p5 = 0.001062, p7 = 0.002930; total ink identical to 4 decimal places on all three pages (e.g. p5 231.5409 vs 231.5409); pixels differing by >10 are 0.5–1.4%, at glyph edges only. Consistent with the fix agent's antialiasing-only adjudication (their 100-dpi numbers were 0.0051/0.0042/0.0056 in the ko-ja FIX2 range).
- **My judgment: NO visible degradation on p1, p5, or p7.** The dedup step does not change anything a reader can see.

## 9. Round-3 findings — all still hold on the new render

Round 3 was FINAL — 0 issues on the pre-fix render; the fix changed only font faces (text byte-identical, line breaks byte-identical per §7). Re-verified on the new render: ABSTRACT.txt unchanged (SHA + content); P1 caption 外観/客席 (外観 1×, 客席 0× in text.md and both PDF text layers); P3 photo clean; P5 D2 junction (Q72) clean blank; P8 baseline 2514.92 < 2560; all dates/weekdays; 5 boxed TO-FILL; red line 0 hits. Nothing in round 3 regressed.

## Observations (non-blocking, not issues)

1. **Print size 1,046,553 B** — 4.7% over the 1,000,000-byte soft target, under 1 MiB. Per the brief this is a coordinator decision, not an issue; the print PDF is excluded from the commit by the file-set rule. Not flagged as an issue. (I verified the size and SHA; I did not re-litigate the fix agent's breakdown.)
2. **Dedup render diff above the 0.0005 gate** (0.0042–0.0056 at 100 dpi, pp. 1–7) — adjudicated antialiasing-only by the fix agent with shift/ink/edge evidence; my own independent eye check on p1/p5/p7 (this round, §8) found no visible degradation, which is the confirmation the fix agent left open. Not an issue.
3. **No Serif SC Bold face on the print PDF** — there is no bold serif Han in this edition (same as the proof FAT); the web PDF has it via per-page subsetting. Not an issue.
4. **P6 has a large white gap** mid-page right (between the feature text and the chart) — whitespace from the core layout, present in the published edition too; not a defect.

## Issue list

None.

**Verdict: FINAL — 0 issues.**
