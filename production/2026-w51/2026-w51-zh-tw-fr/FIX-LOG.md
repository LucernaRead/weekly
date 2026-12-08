# FIX-LOG — 2026-w51-zh-tw-fr (VOL.8)

## Cascade fix — build 5 (2026-12-08, fix agent cascade-zh-tw-fr-dec08)

- Source: core-zh-tw build 6 (P5 dates) + build 7 (Monet caption), both
  already verified against fresh sources by the core fix agents and
  confirmed by the core's independent round-4 proofread (Verdict FINAL,
  0 issues). This edition's round-1 proofread had flagged only the P5
  dates and missed the Monet caption; the caption was fixed anyway — it
  was present-and-wrong in this build (verified on disk before editing).
- Scope: target-language strings ONLY, copied byte-identical from the
  core files. French explanations untouched per cascade scope (see
  "Known residual" below). No exercise key, note, or other file touched.
  DoReMi 12月4日起 untouched (correct as-is). No commit/push from this
  directory; insert/publish is the coordinator's step.
- Scratch (logs, hashes, gate outputs):
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-fr-dec08/`.

### Changes

1. `content56.py:28` — Bocchi the Rock! exhibition start
   - Before: `《孤獨搖滾！》動畫展12月4日起在啟德雙子匯。`
   - After: `《孤獨搖滾！》動畫展11月13日起在啟德雙子匯。`
   - Source: core-zh-tw `content56.py:28` (Klook official Nov 13–Dec 13,
     2026; Dec 4 is the DoReMi start, not Bocchi's).
2. `content56.py:29` — Leslie Cheung 「風華70・設計共鳴」 end
   - Before: `張國榮紀念展「風華70・設計共鳴」展到12月13日。`
   - After: `張國榮紀念展「風華70・設計共鳴」展到2027年1月4日。`
   - Source: core-zh-tw `content56.py:29` (HKDI official news 30.10.2026,
     extended until 4 January 2027).
3. `content56.py:32` — Hi-Life 2027 lucky-bag on-sale
   - Before: `萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。`
   - After: `萊爾富2027羊年福袋12月9日開賣，一袋249元、限量10萬袋。`
   - Source: core-zh-tw `content56.py:32` (WalkerLand activity period
     Dec 9, 2026–Feb 14, 2027). Registration window (Dec 9–Feb 17) and
     draw date (Feb 19, 2027) already correct, untouched.
4. `content56.py:114` — Anime-file Fiche, Bocchi line
   - Before: `"孤獨搖滾：12月4日起，啟德雙子匯",`
   - After: `"孤獨搖滾：11月13日起，啟德雙子匯",`
   - Source: core-zh-tw `content56.py:114`.
5. `content56.py:123` — Lucky-bag-file Fiche, on-sale line
   - Before: `"開賣：12月1日，一袋249元",`
   - After: `"開賣：12月9日，一袋249元",`
   - Source: core-zh-tw `content56.py:123`.
6. `content34.py:96-97` — Monet caption (P3, under `monet.jpg`)
   - Before: `「莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。」`
     / `"Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)"`
   - After: `「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」`
     / `"Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"`
   - Source: core-zh-tw `content34.py:96-97`, verbatim. Year NOT changed
     to c. 1922: the pictured work IS the Art Institute of Chicago 1906
     canvas (signature "Claude Monet 1906" verified on the image; AIC
     record 16568, ref 1933.1157). Only the false "on display at Fubon"
     claim is removed. The Fubon show exhibits the Toledo c. 1922
     version, not this one; the Apr 13, 2027 end date was correct and
     stays true of the exhibition (see Fiche Monet, unchanged).
   - No exercise key depends on the caption (grep-verified): ex. 37 note
     「莫內《睡蓮》來台北了。」 stays true (the Toledo *Water Lilies*
     IS exhibited at Fubon); all other Monet keys assert exhibition
     facts (57件 / 500元 / 富邦美術館), all still true. No exercise key
     depends on any of the three P5 dates either (grep-verified).

### Deliberately NOT changed

- French explanation layer (`content56.py:30,34` Notes boxes and all
  other `f.gloss` / `Notes` text): cascade scope is target-language
  strings only. Consequence: the two P5 French Notes boxes still print
  the old dates — see "Known residual".
- `content56.py:113` Fiche DoReMi line (`12月4日起，同場地`): correct.
- `content56.py:33` registration window / draw date: already correct.
- `content34.py:27` exhibition paragraph (Fubon show, Dec 12–Apr 13,
  2027, 57 Toledo loans) and Fiche Monet: correct, untouched.
- P2 weather box TO-FILL: core open item, untouched.

### Render

- Lock `tools/render.lock.d`: first attempt interrupted by a runtime
  service restart (~07:47Z; lock claimed 07:47:51Z, run.py never started
  — SVG hashes verified identical to pre-fix afterwards). Re-claimed
  07:48:52Z (owner.txt agent cascade-zh-tw-fr-dec08, pid 1906), released
  ~08:01Z after run.py RC=0, render.py RC=0, webpdf.py RC=0, export RC=0.
  Free memory 929 MB available at claim (≥500 MB gate).
- `run.py`: RC=0, zero warnings, TOTAL 150 (A2 44 / B1 74 / B2 32).
- SVG hash diff vs pre-fix: ONLY p3-culture.svg and p5-youth.svg changed
  (p3 `93135368…` → `ebd5a7b4…`; p5 `9a750358…` → `fd7365b0…`);
  all other 6 SVGs byte-identical. No content module rewrote any other
  edition's SVGs (OUT paths are this edition's own `svg/` dir).
- Rendered (all 8 pages): print `Lucerna-VOL8-zh-tw-fr.pdf`
  12,058,803 B, SHA-256
  `272420099bbe9840ff1d79371cc7a3d5d9856f32b416145f670934a72716df17`;
  web `Lucerna-VOL8-zh-tw-fr-web.pdf` 2,170,878 B, SHA-256
  `6da43aacd3bc65e1c691ec65bc0b9597a2b763a22c9ce702f803d744981ca390`
  (51,354 text bytes); text export `2026-w51-zh-tw-fr.text.md`
  55,742 B, SHA-256
  `1e6b940650169d6dd435d3fa3e0497f40fb6ec9f093a073368d001aac6a59e8d`;
  ABSTRACT.txt unchanged (307 B, SHA-256
  `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048`).

### Verification

- Byte-compare: all six changed strings grep-verified identical to the
  core build-7 files; joined-SVG-text check confirms all six corrected
  sentences in the rendered p3/p5 SVGs and all four old strings absent
  from every SVG and both PDF text layers. Print-PDF text counts:
  `11月13日` ×2, `12月9日` ×4, `2027年1月4日` ×3,
  `並非富邦美術館展出的版本` ×1; web PDF identical counts.
- Gates (all `tools/venv/bin/python`, logs in scratch dir):
  - `run.py` TOTAL 150, 0 overflow/too-wide.
  - `checks.py` PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact).
  - `freeze.py baseline` 8/8 byte-identical; core SVGs re-hashed unchanged.
  - `freeze.py diff --strict-cjk` vs core: RC=1, adjudicated PASS —
    added CJK = 16, all 法/語 (badge + footer, same as build 4); added
    Latin 494 vs 493 in build 4 (+1 is a reflowed P5 line from the
    corrected dates, not new content). No Chinese target text changed.
  - `p8.py extract --total 150`: 150/150.
  - `p8.py compare` vs core: CLEAN, missing=[] extra_count=0
    uncertain=[] keydiff=[].
  - `occlusion_audit.py`: 0 flags (selftest OK).
  - `boxtitle_check.py`: 49 titles, 748 body lines, 0 DEFECT, 0 OBSERVE.
  - `spill_sweep.py`: 42 boxes, 0 SPILL, 159 OBSERVE (same adjudicated
    class as build 4).
  - Print-vs-web `pdftotext`: sorted-multiset identical; raw files differ
    by 1 extra blank line in web (1193 vs 1192 — known masthead
    reading-order artifact, same class as build 4 and core build 7).
- P8 last baseline MEASURED (PDF span origin / SVG text y, not flow
  cursor): last content span origin y = 1906.62 pt (2542.2 px in SVG);
  footer spans at 1968.00 pt; gap 61.38 pt. No footer intrusion.
- Visual: `cards/p3-culture.png` viewed — new caption in place under the
  image (3 lines), no overflow; `cards/p5-youth.png` viewed — all five
  P5 fixes in place, no overflow/overlap/footer intrusion.
- Self-proofread round 2 (full round, this build): read all 8 pages'
  visible text end-to-end (7,395 lines) + viewed P3/P5 cards. Verdict:
  **0 issues.** All 150 keys re-verified against stems and articles;
  weekdays re-checked against the calendar; arithmetic re-checked
  (32−17=15, 40+5=45, 249+249=498, 10×5=50, 500−400=100,
  9,000+19,000≈28,000). See KIT "Self-proofread round 2" section.

### Known residual (NOT fixed — needs a coordinator decision)

- The two P5 French Notes boxes still carry the OLD dates and now
  contradict the corrected Chinese text on the same page:
  `content56.py:30` — « Bocchi the Rock ! » à partir du 4 déc. à Kai Tak
  (should be 13 nov.); `content56.py:34` — Hi-Life lucky bags
  « en vente depuis le 1er déc. » (should be 9 déc.). Left unchanged
  because the cascade brief scopes the fix to target-language strings
  only ("changing ONLY those strings, not the French explanations").
  The fresh independent proofread will almost certainly flag these;
  fixing them is a one-line French-gloss edit each (no reflow risk:
  both Notes boxes have room), but it is outside this agent's brief.

## Open

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator will dispatch it; this agent's round 2 was self-proofread,
  not independent).
- P2 weather box TO-FILL (core open item, unchanged).

---

## Addendum — build 6: French-notes dates + P7 dongzhi (2026-12-08, fix agent followup-fix-zh-tw-fr-dec08)

- Scope: fixes the build-5 "Known residual" (two P5 French Notes boxes
  contradicting the corrected Chinese text) plus the P7 teaser 冬至
  date found by the ko independent proofread. Exactly three string
  changes, nothing else. No commit/push from this directory;
  insert/publish is the coordinator's step.
- Scratch (logs, hashes, gate outputs): same directory as build 5,
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-fr-dec08/`
  (build-6 files suffixed `6`: `run6.log`, `render6.log`,
  `webpdf6.log`, `export6.log`, `checks6.log`,
  `freeze-baseline6.log`, `freeze-diff6.log`, `freeze-diff6.json`,
  `p86-extract.log`, `p86.log`, `occlusion6.log`, `boxtitle6.log`,
  `spill6.log`, `shas6.txt`, `svg-hashes-pre-fix-build6.txt`,
  `svg-hashes-post-fix-build6.txt`, `print6.txt`, `web6.txt`,
  `build6-render.sh`).

### Changes

1. `content56.py:30` — Bocchi the Rock! French gloss date
   - Before: `« Bocchi the Rock ! » à partir du 4 déc. à Kai Tak`
   - After: `« Bocchi the Rock ! » à partir du 13 nov. à Kai Tak`
   - The DoReMi `à partir du 4 déc.` in the SAME gloss is correct and
     untouched (verified still present, 1×, in source, SVG and PDF).
2. `content56.py:34` — Hi-Life lucky-bag French gloss date
   - Before: `Les lucky bags 2027 de Hi-Life sont en vente depuis le 1er déc.`
   - After: `Les lucky bags 2027 de Hi-Life sont en vente depuis le 9 déc.`
3. `content7.py:141` — P7 teaser 冬至 date (coordinator scope addition;
   ko independent proofread finding — the solstice instant is
   2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time; CWA:
   「2026年臺灣時間12月22日4時50分為「冬至」」; the core's source
   used the UTC date. A core fix is being done in parallel.)
   - Before: `下週：冬至12月21日、平安夜8年最大滿月12月24日、…`
   - After: `下週：冬至12月22日、平安夜8年最大滿月12月24日、…`
   - 平安夜12月24日 correct, untouched. No weekday stated, so only
     the date changes.
- Leslie: NO French note mentions the Leslie date (verified — only the
  already-fixed target text at `content56.py:29`). Nothing to change.

### Render

- Lock `tools/render.lock.d`: heavily contended this morning (holders
  ko, then es-de, then es-pt in sequence). First claim attempt by a
  short-lived shell (09:14:00Z, pid 32404) was superseded 1 s later by
  another agent's claim (`w51-fix-zh-tw-ja-dongzhi-dec08`, pid 46536)
  — that agent's claim logic evidently treats a dead pid as stale
  regardless of age; this agent never touched another holder's lock
  and re-waited. Build-6 driver (`build6-render.sh`) claims with a
  long-lived shell whose pid stays alive for the whole render: claimed
  09:21:07Z (owner.txt agent followup-fix-zh-tw-fr-dec08, pid 47736),
  released 09:31:21Z after run.py RC=0, render.py RC=0, webpdf.py RC=0,
  export RC=0. Free memory 963 MB available at claim (≥500 MB gate).
- `run.py`: RC=0, zero warnings, TOTAL 150 (A2 44 / B1 74 / B2 32);
  all flow ends identical to build 5 (P5-main 2259, P7-b1 1383,
  P8-keys 2272).
- SVG hash diff vs build 5: ONLY p5-youth.svg and p7-lang.svg changed
  (p5 `fd7365b0…` → `23c6385f68078ccdc96d45e22724bed7634cd433a8b18bbeab456b0a6ff7df29`;
  p7 `4a656565…` → `5ca08cfb4cdb5491133e6f1bc645be3e75b88c71f5de671c0dfdb13abaee32d8`);
  all other 6 SVGs byte-identical. Edition SVGs re-hashed after all
  gates: unchanged since render. Freeze baseline re-hashed the core
  SVGs before/after: unchanged.
- Rendered (all 8 pages): print `Lucerna-VOL8-zh-tw-fr.pdf`
  12,058,795 B, SHA-256
  `05851468efde62760676c3a6e2545afc6da0d04d9971fbf1f7ed70bf83ca69c8`;
  web `Lucerna-VOL8-zh-tw-fr-web.pdf` 2,170,872 B, SHA-256
  `fa22edd9b9c801481fb0bf50238aaecc8c5471ae7eb6a8c6fb9a708f4c037551`
  (51,352 text bytes); text export `2026-w51-zh-tw-fr.text.md`
  55,740 B, SHA-256
  `2f78ac46ff4855faff3ae56d50046829ed372d108f159270c36cb28f20e229d7`;
  ABSTRACT.txt unchanged (307 B, SHA-256
  `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048`).

### Verification

- Byte-compare: all three changed strings grep-verified in source
  (old strings 0×, new strings 1× each; DoReMi `à partir du 4 déc.`
  still 1×; `冬至12月21日` 0× in all edition `.py` files; 平安夜
  `12月24日` intact).
- Joined-SVG-text check (space-joined text nodes): p5 Bocchi new 1× /
  old 0×, DoReMi 4 déc. 1×, Hi-Life new 1× / old 0×; p7 冬至12月22日
  1× / 12月21日 0×, 平安夜12月24日 1×.
- Print-PDF text counts: `13 nov.` ×1 (Bocchi gloss, line 1254),
  `9 déc.` ×1 in the Hi-Life gloss (line 1519; other `9 déc.` hits are
  `19 déc.` basketball dates), `11月13日` ×2, `12月9日` ×4,
  `2027年1月4日` ×3 (identical to build 5), `冬至12月22日` ×1,
  `冬至12月21日` ×0. Web PDF identical counts. The two remaining
  `1er déc.` hits are P2/P8 Health Coins lines, unrelated.
- Gates (all `tools/venv/bin/python`, logs in scratch dir):
  - `run.py` TOTAL 150, 0 overflow/too-wide.
  - `checks.py` PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact).
  - `freeze.py baseline` 8/8 byte-identical; core SVGs re-hashed unchanged.
  - `freeze.py diff --strict-cjk` vs core: RC=1, adjudicated PASS —
    diff log byte-identical to build 5's: added CJK = 16, all 法/語
    (badge + footer); added Latin 494. No Chinese target text changed.
  - `p8.py extract --total 150`: 150/150.
  - `p8.py compare` vs core: CLEAN, missing=[] extra_count=0 uncertain=[]
    keydiff=[].
  - `occlusion_audit.py`: 0 flags (selftest OK).
  - `boxtitle_check.py`: 49 titles, 748 body lines, 0 DEFECT, 0 OBSERVE.
  - `spill_sweep.py`: 42 boxes, 0 SPILL, 159 OBSERVE (same adjudicated
    class as build 5).
  - Print-vs-web `pdftotext`: content multiset identical; sorted diff
    is exactly 1 extra blank line in web (1193 vs 1192 blank lines —
    known masthead reading-order artifact, identical to build 5).
- P8 last baseline MEASURED (PDF span origin / SVG text y, not flow
  cursor): last content span origin y = 1906.62 pt (2542.2 px in SVG);
  footer spans at 1968.00 pt; gap 61.38 pt. No footer intrusion.
  (Identical to build 5.)
- Visual: `cards/p5-youth.png` viewed — Bocchi gloss reads
  `à partir du 13 nov. à Kai Tak`, DoReMi `à partir du 4 déc.` beside
  it, Hi-Life gloss `en vente depuis le 9 déc.`, Chinese target text
  matching (`11月13日起`, `12月9日開賣`); no overflow/overlap/footer
  intrusion. `cards/p7-lang.png` viewed — teaser reads
  `冬至12月22日、平安夜8年最大滿月12月24日`; no overflow.
- Self-proofread round 3 (full round, this build; see KIT): read all 8
  pages' visible text end-to-end (7,395 lines). Verdict: **0 issues.**
  All 150 keys re-verified against stems and articles; weekdays
  re-checked; arithmetic re-checked.

## Open (build 6)

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator will dispatch it; this agent's round 3 was self-proofread,
  not independent).
- P2 weather box TO-FILL (core open item, unchanged).

---

## Addendum — build 7: Hi-Life re-verification + spoonbill (2026-12-08, fix agent cascade-zh-tw-fr-dec08-build7)

- Scope: cascade of core-zh-tw build 9 (independent proofread round 6
  FINAL, 0 issues). Two defects, both core-inherited, fixed in-edition
  only — the core files were never touched. Exactly nine string changes
  across `content56.py` and `content8.py`, nothing else. No commit/push
  from this directory; insert/publish is the coordinator's step.
- Scratch (logs, hashes, gate outputs): same directory as builds 5–6,
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-fr-dec08/`
  (build-7 files suffixed `7`: `run7.log`, `render7.log`,
  `webpdf7.log`, `export7.log`, `checks7.log`,
  `freeze-baseline7.log`, `freeze-diff7.log`, `freeze-diff7.json`,
  `p87-extract.log`, `p87.log`, `occlusion7.log`, `boxtitle7.log`,
  `spill7.log`, `shas7.txt`, `svg-hashes-pre-fix-build7.txt`,
  `svg-hashes-post-fix-build7.txt`, `print7.txt`, `web7.txt`,
  `print7-raw.txt`, `web7-raw.txt`, `build7-render.sh`,
  `build7-driver.log`, `d2_scan7.py`, `d2-scan7.log`,
  `d2v2-print.json`, `d2v2-web.json`, `d2v2-core-print.json`,
  `p8_baseline7.py`, `p8-baseline7.log`).

### Changes

1. `content56.py:32` — Hi-Life 2027 lucky-bag on-sale (revert of the
   build-5 change, which read the WalkerLand activity period as the
   on-sale date)
   - Before: `萊爾富2027羊年福袋12月9日開賣，一袋249元、限量10萬袋。`
   - After: `萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。`
   - Source: core-zh-tw build 9 `content56.py:32`, byte-identical
     (applealmond.com table: 福袋 249元 12/1 開賣; 發財卡 100元 12/9;
     CTEE 2026-12-03; vocus unboxing; Dcard — registration from Dec 9).
2. `content56.py:34` — Hi-Life French gloss date (follows the Chinese
   text back, as in build 5)
   - Before: `Les lucky bags 2027 de Hi-Life sont en vente depuis le 9 déc., …`
   - After: `Les lucky bags 2027 de Hi-Life sont en vente depuis le 1er déc., …`
   - Rest of the gloss unchanged (249 NT$, 100 000 sacs, TSMC draw,
     tirage le 19 fév. 2027).
3. `content56.py:123` — Lucky-bag-file Fiche, on-sale line
   - Before: `"開賣：12月9日，一袋249元",`
   - After: `"開賣：12月1日，一袋249元",`
   - Source: core-zh-tw build 9 `content56.py`, byte-identical.
4. `content56.py:147` — Spoonbill article paragraph
   - Before: `全球約三分之一的黑面琵鷺選擇在台南過冬。…`
   - After: `全球約四分之一的黑面琵鷺選擇在台南過冬。…`
   - Source: core-zh-tw build 9 `content56.py:147`, byte-identical
     (2026 census, HKBWS, released Mar 20, 2026: global 7,746, Taiwan
     4,719, Tainan 2,034 → 26.3% ≈ 四分之一; the 1/3 figure is the
     superseded 2025 census).
5. `content56.py:149` — Spoonbill French gloss
   - Before: `Environ un tiers des spatules à face noire du monde passent l'hiver à Tainan ; …`
   - After: `Environ un quart des spatules à face noire du monde passent l'hiver à Tainan ; …`
6. `content56.py:190` — P6 B2 單選 (ex. 90), key + note
   - Before: `e.ex("B2", "單選", "B", "Un tiers des spatules du monde hivernent à Tainan.",`
   - After: `e.ex("B2", "單選", "C", "Un quart des spatules du monde hivernent à Tainan.",`
   - Options unchanged: A. 二分之一, B. 三分之一 (stays as distractor),
     C. 四分之一. Source key: core-zh-tw build 9 `content56.py:190`.
7. `content56.py:210` — P6 B2 完成句子 (ex. 97), key + note
   - Before: `e.ex("B2", "完成句子", "三分之一", "Un tiers des spatules du monde hivernent à Tainan.",`
   - After: `e.ex("B2", "完成句子", "四分之一", "Un quart des spatules du monde hivernent à Tainan.",`
   - Stem unchanged: `全球約___的黑面琵鷺在台南過冬。`
8. `content56.py:231` — 數字一覽 Fiche, spoonbill line
   - Before: `"黑琵：全球約三分之一在台南過冬",`
   - After: `"黑琵：全球約四分之一在台南過冬",`
   - Source: core-zh-tw build 9 `content56.py:231`, byte-identical.
9. `content8.py:49` — P8 B2 單選 (ex. 128), key + note
   - Before: `f.ex("B2", "單選", "B", "Un tiers des spatules du monde hivernent à Tainan.",`
   - After: `f.ex("B2", "單選", "C", "Un quart des spatules du monde hivernent à Tainan.",`
   - Stem/options unchanged (`… A. 二分之一 · B. 三分之一 · C. 四分之一`;
     B stays as distractor). Source key: core-zh-tw build 9
     `content8.py:49`.

### Deliberately NOT changed (verified, not assumed)

- 冬至: `content7.py:141` still `冬至12月22日`, 平安夜
  `12月24日` intact; `冬至12月21日` 0× in all edition `.py` files,
  SVGs and both PDF text layers.
- `content56.py:33` registration window (Dec 9–Feb 17) and Feb 19 draw:
  already correct, untouched. Remaining `12月9日` ×2 in the edition
  are the WTT finals Dec 9–13 (`content34.py:160`) and this registration
  start — both correct.
- Bocchi 11月13日 ×2 (`content56.py:28,114`) and Leslie
  2027年1月4日 ×3 (`content56.py:29,115` + 工展會 range) intact;
  DoReMi `12月4日起` intact.
- The `.text.md` export header (shared export template) is a systemic
  observation, NOT a defect; left as-is per brief.
- Core build 9's text.md H1 fix (double hash) is core-side only; this
  edition's export was re-run with the same invocation as builds 5–6
  and its header is unchanged from build 6.

### Render

- Lock `tools/render.lock.d`: heavily contended (holders es-ko, then
  zh-tw-it, zh-tw-nl, zh-tw-ko in sequence; each checked alive, none
  touched). Claimed 11:44:16Z by the live render shell (pid 60269,
  owner.txt agent cascade-zh-tw-fr-dec08-build7 naming that pid),
  released 11:47:46Z after run.py RC=0, render.py RC=0, webpdf.py RC=0,
  export RC=0. Free memory 1410 MB available at claim (≥500 MB gate).
  Driver: `build7-render.sh` (long-lived shell, 5 s foreground poll).
- `run.py`: RC=0, zero warnings, TOTAL 150 (A2 44 / B1 74 / B2 32);
  all flow ends identical to build 6 (P3-main 2357, P4-main 826,
  P5-main 2259, P7-b1 1383, P8-keys 2272); MCQ key balance now
  A 21 / B 19 / C 27 (two B→C moves, matching the core).
- SVG hash diff vs build 6: ONLY p5-youth.svg, p6-deep.svg and
  p8-test.svg changed
  (p5 `23c6385f…` → `244090e8e238fec7de043ebe4dad3773c73909fe0fa34a36a4a7f0478870bcd2`;
  p6 `b037f998…` → `ddec7c9cd68d6e50c707446414bbde28123c6506bed0d61642f59d9e5fb898c5`;
  p8 `8d8d9ffb…` → `fccc53358ef147027b799675e4a767d42477d7a8f783299081a70d45b34de077`);
  all other 5 SVGs byte-identical. Edition SVGs re-hashed after all
  gates: unchanged since render. Freeze baseline re-hashed the core
  SVGs before/after: unchanged, matching the core build-9 KIT hashes.
- Rendered (all 8 pages): print `Lucerna-VOL8-zh-tw-fr.pdf`
  12,058,774 B, SHA-256
  `5d840d6a7ce766438a79f9ab5d231a6f9c6490ac3f387cb0634591bd4335b07f`;
  web `Lucerna-VOL8-zh-tw-fr-web.pdf` 2,170,860 B, SHA-256
  `c71e7a5d3004837e66057d665286b83243babf1272a4ccc82fc0b145348fec91`;
  text export `2026-w51-zh-tw-fr.text.md` 55,742 B, SHA-256
  `5f4087cde190378c55f6c7b5da95ecdce3b0c8f1dddb7f75a1b49e14af847643`
  (7,395 lines); ABSTRACT.txt unchanged (307 B, SHA-256
  `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048`).

### Verification

- Byte-compare: all four changed Chinese strings grep-verified identical
  to the core build-9 files; all French notes/glosses verified
  (`un quart`/`Un quart`, `1er déc.`).
- Source counts (all `content*.py`): 冬至12月22日 ×1 / 12月21日 ×0;
  12月1日開賣 ×1 / 12月9日開賣 ×0; 開賣：12月1日 ×1 / 12月9日 ×0;
  `en vente depuis le 1er déc.` ×1 / `9 déc.` ×0 (Hi-Life gloss);
  四分之一 ×5 / 三分之一 ×2 (both MCQ distractors);
  `un quart` ×1 / `Un quart` ×3 / `un tiers` ×0 / `Un tiers` ×0;
  11月13日 ×2; 2027年1月4日 ×3; registration
  12月9日到2027年2月17日 ×1; 2027年2月19日開獎 ×1.
- SVG text (no-space concatenation): p5 12月1日開賣 ×1, 開賣：12月1日
  ×1, `1er déc.` ×1, 11月13日 ×2, 2027年1月4日 ×3; p6 四分之一 ×3,
  三分之一 ×1 (distractor), `un quart` ×1; p7 冬至12月22日 ×1,
  平安夜…12月24日 ×1; p8 四分之一 ×2, 三分之一 ×1 (distractor),
  `Un quart` ×3 (`90. C`, `128. C`, question-128 note).
- Print-PDF text counts (identical in web PDF): 冬至12月22日 ×1 /
  21日 ×0; 12月1日開賣 ×1 / 12月9日開賣 ×0; 開賣：12月1日 ×1;
  四分之一 ×5 / 三分之一 ×2 (distractors); 11月13日 ×2;
  2027年1月4日 ×3; 12月9日 ×2 (WTT + registration only).
- Raw sorted print-text diff build 6 → build 7 shows exactly the nine
  intended line changes plus one pure reflow (`100 000 sacs`
  re-wrapped in the Hi-Life gloss — same words, no content change).
- Gates (all `tools/venv/bin/python`, logs in scratch dir):
  - `run.py` TOTAL 150, 0 overflow/too-wide.
  - `checks.py` PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact).
  - `freeze.py baseline` 8/8 byte-identical; core SVGs re-hashed unchanged.
  - `freeze.py diff --strict-cjk` vs core build 9: RC=1, adjudicated
    PASS — diff log byte-identical to build 6's: added CJK = 16, all
    法/語 (badge + footer); added Latin 494. No Chinese target text
    changed beyond the two intended fixes.
  - `p8.py extract --total 150`: 150/150.
  - `p8.py compare` vs core build 9: CLEAN, missing=[] extra_count=0
    uncertain=[] keydiff=[].
  - `occlusion_audit.py`: 0 flags (selftest OK).
  - `boxtitle_check.py`: 49 titles, 748 body lines, 0 DEFECT, 0 OBSERVE.
  - `spill_sweep.py`: 42 boxes, 0 SPILL, 159 OBSERVE (same adjudicated
    class as build 6).
  - D2 eaten-space scan v2 (adapted from the zh-tw-it D2 script):
    print/web 1353 small-gap adjacencies each, identical sets;
    787 NOSPACE, 566 UNMATCHED, 0 SPACE — no space-intended junction
    eaten. Same verdict profile as the core (0 SPACE). Clean.
  - Print-vs-web `pdftotext`: raw sorted diff is exactly 1 extra blank
    line in web (1193 vs 1192 — known masthead reading-order artifact,
    identical to builds 4–6); `-layout` sorted multisets identical (RC=0).
- P8 last baseline MEASURED (PDF span origin / SVG text y, not flow
  cursor): last content span origin y = 1906.62 pt (2542.2 px in SVG);
  footer spans at 1968.00 pt; gap 61.38 pt. No footer intrusion.
  (Identical to builds 5–6.)
- Visual: `cards/p5-youth.png` viewed — Hi-Life para `12月1日開賣`,
  gloss `depuis le 1er déc.`, Fiche `開賣：12月1日`, registration
  `12月9日到2027年2月17日` intact, Bocchi `11月13日起`, Leslie
  `2027年1月4日`; no overflow/overlap/footer intrusion.
  `cards/p6-deep.png` viewed — para/gloss/Fiche `四分之一`/`un quart`,
  ex. 90 options keep B `三分之一` as distractor, ex. 97 fill stem
  intact; no overflow. `cards/p8-test.png` viewed — question 128 keeps
  B `三分之一` as distractor; keys list `90. C`, `97. 四分之一`,
  `128. C`, all `Un quart` notes; no overflow, keys end well above the
  footer. `cards/p7-lang.png` viewed — teaser reads
  `冬至12月22日、平安夜8年最大滿月12月24日`; no overflow.
- Self-proofread round 4 (focused round, this build; see KIT): changed
  pages (P5/P6/P8) read end-to-end in the print text layer + P5/P6/P7/P8
  cards viewed; P1–P4 byte-identical SVGs. Verdict: **0 issues.**

## Open (build 7)

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator will dispatch it; this agent's round 4 was self-proofread,
  not independent).
- P2 weather box TO-FILL (core open item, unchanged).

## Build 8 — Hi-Life 10-share mechanism split (2026-12-08, fix agent fix-zh-tw-fr-10share-dec08-build8)

Cascade of core build 10 (independent round 8 FINAL, 0 issues). Build 7 was
dropped from FINAL counts only because of this error. Scratch:
`hidden_files/w51/scratch-fix-zh-tw-fr-10share-dec08/` (run8/run8-final,
checks8, freeze-baseline8/diff8, p8-extract8/compare8, occlusion8,
boxtitle8, spill8, d2-scan8, p8-baseline8, shas8, build8-render.sh,
proofread in `proofread-round4-self.md`).

### Build-7 SHAs verified before any change (all matched the brief)

- Print `5d840d6a7ce766438a79f9ab5d231a6f9c6490ac3f387cb0634591bd4335b07f`
  (12,058,774 B); web
  `c71e7a5d3004837e66057d665286b83243babf1272a4ccc82fc0b145348fec91`
  (2,170,860 B); text
  `5f4087cde190378c55f6c7b5da95ecdce3b0c8f1dddb7f75a1b49e14af847643`
  (55,742 B); ABSTRACT
  `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048`
  (307 B). No mismatch — proceeded.

### Truth (re-verified first-hand, not trusted from the brief)

applealmond.com/posts/334947 (published 2026-12-08, crawled 2026-12-08
12:45 UTC): 抽獎分為「序號登錄抽大獎」及「開卡立即抽」兩種方式。
第一重：登錄序號抽台積電股票、萬元現金 — 頭獎 台積電股票1張 2名;
神秘大獎 現金10,000元 20名; 「這兩項大獎都必須在指定期限內完成抽獎
序號登錄，並等到2027年2月19日統一抽出」. 第二重：開卡立即抽台積電
零股、iPhone 18 Pro — 「不必等到明年2月」; 台積電股票10股 300名;
「與登錄序號抽出的整張台積電股票是不同獎項」. 登錄期間 2026/12/9–
2027/2/17; 大獎開獎 2027/2/19 下午3點; 249元羊年福袋 12月1日開賣,
10萬袋. The edition said the serial-number registration draw covers both
prizes — that was the error.

### Changes (`content56.py` only)

- `:32` para rewritten BYTE-IDENTICAL to core build 10: 「福袋一袋249元，
  頭獎是台積電股票：萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。
  登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年
  2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」
- `:34` French gloss split, kept terse (6 lines, measured with
  `bslib4.wrap` at CW; first draft ran 7 lines and was tightened before
  render): 「Les lucky bags 2027 de Hi-Life sont en vente depuis le 1er
  déc., 249 NT$ le sac, 100 000 sacs seulement. Numéro enregistré : 1
  action TSMC (2 gagnants) et 10 000 NT$ en espèces (20 gagnants), tirage
  le 19 fév. 2027 ; à l'ouverture, 10 actions TSMC (300 gagnants), tirage
  immédiat.」
- `:123–128` Fiche: added 「現金獎：1萬元，20名」; 「二獎：台積電10股，
  300名，開卡立即抽」; draw line → 「登錄抽開獎：2027年2月19日」; French
  grey note → 「Lucky bags : 249 NT$, 100 000 sacs. Gros lot : 1 action
  TSMC (2 gagnants). Tirage d'enregistrement le 19 fév. 2027.」; fiche box
  470 → 570 (same as core build 10; box bottom 2411.6, footer line 2596).
- P5 CASCADE LESSON — French notes elsewhere checked for the same facts
  (10-share mechanism, Hi-Life dates, 冬至, spoonbill): content7.py ex. 106
  note (price only), quote gloss 「Le gros lot du lucky bag, c'est une
  action.」 (1張 = une action, correct), content8.py ex. 114/123/137 notes
  (price/count only) — none stale, none changed.
- KIT §5 MCQ key balance recounted from the live registry: 單選 A 21 / B 19 /
  C 27 (unchanged — no key moved; the brief's "A 27 / B 25 / C 27" is the
  core's 單選+完形 count, which this edition also matches: A 27 / B 25 /
  C 27). Ex. 90 C, ex. 97 四分之一, ex. 128 C, ex. 70 C, ex. 76 2月19日.
- Layout note: P5-main flow 2259 → 2507 (para +2 lines, gloss +1 line,
  column reflow). Measured the core build-10 P5-main end in a scratch copy:
  1763 — the edition's P5 flow has always run longer than the core's
  (French glosses; build 7 already ended 2259), so the KIT's earlier
  "P5-main 2259 = core value" line was wrong; corrected in the KIT.
  No overflow (bottom 2560); match_set ends well above the footer on the
  viewed card.

### Deliberately NOT changed (verified, not assumed)

- Para `:33` registration window (Dec 9–Feb 17) and Feb 19 draw: already
  correct, untouched. Ex. 70 (key C 1張) and ex. 76 (key 2月19日) untouched;
  key 76's French note 「Le tirage des lucky bags, c'est le 19 fév. 2027.」
  is unchanged per brief — it names the registration draw, which IS Feb 19.
- 冬至: `content7.py:141` still `冬至12月22日`, 平安夜 `12月24日` intact;
  `冬至12月21日` 0× in all edition `.py` files, SVGs and both PDF text layers.
- Hi-Life 249元福袋 on sale Dec 1: `12月1日開賣` ×1, `12月9日開賣` 0×.
  Remaining `12月9日` ×2 are the WTT finals Dec 9–13 (`content34.py:160`)
  and the registration start — both correct.
- Spoonbill 四分之一 ×5 / 三分之一 ×2 (both MCQ distractors);
  `un tiers`/`Un tiers` 0×. Bocchi 11月13日 ×2 and Leslie 2027年1月4日 ×3
  intact; DoReMi `12月4日起` intact.

### Render

- Lock `tools/render.lock.d`: contended (holders zh-tw-pt, then zh-tw-es in
  sequence; each checked alive, none touched). Claimed 13:02:56Z by the live
  render shell (pid 42657, owner.txt agent fix-zh-tw-fr-10share-dec08-build8
  naming that pid), released 13:04:12Z after run.py RC=0, render.py RC=0,
  webpdf.py RC=0, export RC=0. Free memory 1076 MB available at claim
  (≥500 MB gate). Driver: `build8-render.sh` (long-lived shell, 5 s
  foreground poll).
- `run.py`: RC=0, zero warnings, TOTAL 150 (A2 44 / B1 74 / B2 32); all flow
  ends identical to build 7 except P5-main 2259 → 2507; MCQ key balance
  A 21 / B 19 / C 27 (單選 only).
- SVG hash diff vs build 7: ONLY p5-youth.svg changed
  (p5 `244090e8e238fec7de043ebe4dad3773c73909fe0fa34a36a4a7f0478870bcd2` →
  `a2c8bb0569b5225eb4090726989ed74c7a1a50f77125e4cbfa49db78b761b45e`);
  all other 7 SVGs byte-identical. Edition SVGs re-hashed after all gates:
  unchanged since render.
- Rendered (all 8 pages): print `Lucerna-VOL8-zh-tw-fr.pdf` 12,060,436 B,
  SHA-256 `9ccc6662f7b4e76b26c19dcac38769f5f76270646af2198886809a4bbb1ea691`;
  web `Lucerna-VOL8-zh-tw-fr-web.pdf` 2,174,261 B, SHA-256
  `b8641c6e50a0fb866691cdd3d17b1b3c478898552458bedcd6d8e13e67711151`;
  text export `2026-w51-zh-tw-fr.text.md` 55,995 B, SHA-256
  `6430f79c0de0ca1ad9143ab97c1f3193addc28084a2e6e7f519c1f2462aeef4f`
  (7,431 lines); ABSTRACT.txt unchanged (307 B, SHA-256
  `ddb30e443f369881ebd92092cdf7c26803c3a6de1e59b9edc2e15fd595529048`).

### Verification

- Byte-compare: para + fiche lines grep-verified identical to core build 10
  files; French gloss/fiche note verified in source and SVG.
- Source counts (all `content*.py`): 冬至12月22日 ×1 / 12月21日 ×0;
  12月1日開賣 ×1 / 12月9日開賣 ×0; 開賣：12月1日 ×1; 四分之一 ×5 /
  三分之一 ×2 (both MCQ distractors); `un quart` ×1 / `Un quart` ×3 /
  `un tiers` ×0 / `Un tiers` ×0; 11月13日 ×2; 2027年1月4日 ×3; registration
  12月9日到2027年2月17日 ×1; 2027年2月19日開獎 ×1; 現金獎 ×1;
  登錄抽開獎 ×1; 開卡立即抽 ×1.
- SVG text (no-space concatenation): p5 登錄抽開獎：2027年2月19日 ×1,
  現金獎：1萬元，20名 ×1, 二獎：台積電10股，300名，開卡立即抽 ×1, new para
  ×1, 及10股（300名）。 ×0, `Tirage le 19 fév` ×0, `Numéro enregistré` ×1,
  冬至12月22日 ×1; fiche box rect y=1841.6 h=570 (bottom 2411.6).
- Print-PDF text counts (identical in web PDF): 冬至12月22日 ×1 / 21日 ×0;
  12月1日開賣 ×1 / 12月9日開賣 ×0; 四分之一 ×5 / 三分之一 ×2
  (distractors); 11月13日 ×2; 2027年1月4日 ×3; 12月9日 ×2 (WTT +
  registration only); 登錄抽開獎 ×1; 現金獎 ×1; 開卡立即抽 ×1;
  `Tirage d'enregistrement` ×1; 平安夜 ×1; 12月24日 ×1.
- Raw sorted print-text diff build 7 → build 8 shows exactly the intended
  line changes (para/gloss rewrap, fiche lines, French note) plus 10 blank
  lines from the P5 reflow; -layout diff is confined to P5 rows.
- Gates (all `tools/venv/bin/python`, logs in scratch dir):
  - `run.py` TOTAL 150, 0 overflow/too-wide.
  - `checks.py` PASS (8 quotes 2×, SIMP_ONLY_HITS [], chart dots exact).
  - `freeze.py baseline` 8/8 byte-identical; core build-10 p5 `db78c2ec…`
    reproduced; core SVGs re-hashed unchanged.
  - `freeze.py diff --strict-cjk` vs core build 10: RC=1, adjudicated
    PASS — added CJK = 16, all 法/語 (badge + footer); added Latin 495
    (+1 vs build 7, gloss rewrap).
  - `p8.py extract --total 150`: 150/150.
  - `p8.py compare` vs core build 10: CLEAN, missing=[] extra_count=0
    uncertain=[] keydiff=[].
  - `occlusion_audit.py`: 0 flags (selftest OK).
  - `boxtitle_check.py`: 49 titles, 755 body lines, 0 DEFECT, 0 OBSERVE.
  - `spill_sweep.py`: 42 boxes, 0 SPILL, 161 OBSERVE (build 7's 159 plus 2
    reflow shifts of the same adjudicated class; diff vs build 7 shows
    only y-shifts).
  - D2 eaten-space scan v2: print/web 1362 small-gap adjacencies each,
    identical sets; 0 SPACE — no space-intended junction eaten.
  - Print-vs-web `pdftotext`: raw sorted diff is exactly 1 extra blank
    line in web (1203 vs 1202 — known masthead reading-order artifact,
    identical to builds 4–7); `-layout` sorted multisets identical (RC=0).
- P8 last baseline MEASURED (PDF span origin / SVG text y, not flow
  cursor): last content span origin y = 1906.62 pt (2542.2 px in SVG);
  footer spans at 1968.00 pt; gap 61.38 pt. No footer intrusion.
  (Identical to builds 5–7.)
- Visual: all 8 cards viewed. `cards/p5-youth.png` — split para + French
  gloss (6 lines, in the Notes box) + Fiche with 現金獎 / 二獎開卡立即抽 /
  登錄抽開獎 lines + French `Tirage d'enregistrement` note, all inside the
  taller cream box with clean bottom padding; ex. 70 stem + options intact,
  ex. 76 fill stem intact; no overflow/overlap/footer intrusion.
  `cards/p6-deep.png` — para/gloss/Fiche `四分之一`/`un quart`, ex. 90
  options keep B `三分之一` as distractor, ex. 97 fill stem intact.
  `cards/p7-lang.png` — teaser reads
  `冬至12月22日、平安夜8年最大滿月12月24日`; ex. 106 price-only note.
  `cards/p8-test.png` — keys list `70. C`, `76. 2月19日`, `90. C`,
  `97. 四分之一`, `128. C`; keys end well above the footer. P1–P4
  byte-identical SVGs, viewed to confirm nothing moved.
- Self-proofread round 5 (this build; file `proofread-round4-self.md`):
  P5 read end-to-end in the print text layer + all 8 cards viewed.
  Verdict: **0 issues.**

## Open (build 8)

- Fresh independent proofread still required per SOP §8 rule 4 (the
  coordinator will dispatch it; this agent's round 5 was self-proofread,
  not independent).
- P2 weather box TO-FILL (core open item, unchanged).
