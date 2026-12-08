# FIX-LOG — W51 zh-tw-en (VOL.8), cascade fix (core build 6 + build 7)

- Date: 2026-12-07. Fix agent: w51-cascade-zh-tw-en (subagent, parent
  orchestrator).
- Source: core-zh-tw FINAL (independent proofread round 4, 0 issues) —
  cascade of core fix build 6 (P5 dates) + fix build 7 (P3 Monet caption)
  into this edition. Only `content56.py` (7 spots) and `content34.py`
  (2 spots) changed; nothing else in the target layer touched; `svglib.py`
  untouched; core directory untouched; no commit / push made.
- Scratch: `hidden_files/w51/scratch-cascade-zh-tw-en-dec07/`
  (apply script, freeze/run/gate/render logs, print/web text dumps).

## Pre-edit verification

- Diff core vs this edition (`content56.py`, `content34.py`): apart from
  the two fixes below, the ONLY differences are the English explanation
  layer (glosses, ex notes, match-set notes, bylines, grey prompts) and
  the `OUT` path — i.e. the fan-out layer itself, by design. No other
  Chinese target-text difference exists.
- Exercise-dependency check (grep-verified BEFORE editing):
  - No exercise stem/key/note depends on any of the three dates:
    Bocchi / 11月13日 / 張國榮 / 萊爾富開賣 date appear only in the
    article paras, glosses and timeline fiche boxes; exercises assert
    only 福袋 price (249元), draw date (2月19日), 頭獎 and 芙莉蓮 venue.
  - No exercise depends on the caption year 1906 (only the caption
    itself). ex. 66 note 「Monet's 《睡蓮》 (Water Lilies) is on show at
    the Fubon Art Museum.」 stays TRUE (the Toledo *Water Lilies* IS
    exhibited at Fubon) — unchanged, as in the core fix.
- Untouched-correct items verified after the edit (still present):
  DoReMi 展 12月4日 (para + fiche), 大館聖誕樹 12月1日, 工展會
  12月12日, 序號登錄 12月9日, 2月19日開獎, WTT 決賽日 12月13日,
  健康幣 12月1日 (P2), 50嵐 ex. 16 option B 12月1日.

## Fix (a) — P5 three dates (`content56.py`)

1. Bocchi 展 start 12月4日 → 11月13日 (3 spots):
   - Para: 「《孤獨搖滾！》動畫展12月4日起在啟德雙子匯。」
     → 「《孤獨搖滾！》動畫展11月13日起在啟德雙子匯。」
   - English gloss: "the Bocchi the Rock! animation show from Dec 4 at
     Kai Tak Twin Towers" → "from Nov 13 at Kai Tak Twin Towers"
     (DoReMi "from Dec 4" in the same gloss untouched).
   - Timeline fiche: 「孤獨搖滾：12月4日起，啟德雙子匯」
     → 「孤獨搖滾：11月13日起，啟德雙子匯」.
2. 張國榮展 「風華70・設計共鳴」 end 展到12月13日 → 展到2027年1月4日
   (para only; no gloss/fiche/exercise mentions it).
3. 萊爾富福袋 on-sale 12月1日 → 12月9日 (3 spots):
   - Para: 「萊爾富2027羊年福袋12月1日開賣」 → 「萊爾富2027羊年福袋12月9日開賣」.
   - English gloss: "went on sale Dec 1: NT$249 a bag"
     → "went on sale Dec 9: NT$249 a bag".
   - Timeline fiche: 「開賣：12月1日，一袋249元」 → 「開賣：12月9日，一袋249元」.
- Post-edit grep of the whole edition (py + md): old strings 0 residual
  (孤獨搖滾 12月4日 / 展到12月13日 / 福袋 12月1日開賣 / "from Dec 4
  at Kai Tak" / "on sale Dec 1"); new strings present in the rebuilt
  SVGs (para + gloss + fiche each ×1).

## Fix (b) — P3 Monet caption (`content34.py:96-97`)

- Old: 「莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。」
  / "Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)"
- New: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"
- Rationale (from core build 7, verified against artic.edu + Toledo
  eMuseum + travel.taipei): the pictured canvas is the Art Institute of
  Chicago *Water Lilies*, 1906; the Fubon exhibit is the Toledo *Water
  Lilies*, c. 1922. Old caption misidentified the pictured work.
- Post-edit grep: 「真跡正在富邦美術館展出」 0 residual in the whole
  edition (py + md + SVG + print PDF text layer).

## Re-render + re-verify (cascade build)

- run.py (scratch copy only; OUT repointed there by `freeze.py
  baseline`): TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
- SVG text-node diff scratch vs edition: ONLY p3 + p5 differ, and only
  in the changed strings (caption reflow fragments on p3; date fragments
  on p5). Only p3-culture.svg + p5-youth.svg copied back into `svg/`.
- freeze.py baseline: 8/8 SVGs byte-identical (fresh rebuild reproduced
  the copied p3/p5 independently). New hashes: p3 `84bc443eea4fd5fb`,
  p5 `56991e1407c5d62d`; p1/p2/p4/p6/p7/p8 unchanged from build 4.
- checks.py: PASS — 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; chart
  dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0,
  385.25, 582.5, 977.0, 1371.5]`).
- p8.py extract: 150/150. p8.py compare vs core: CLEAN, missing []
  extra 0 keydiff [].
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core: 0.
- boxtitle_check.py: 49 titles, 783 body lines, 0 DEFECT, 0 OBSERVE.
  (782 → 783: the new caption reflows onto one extra body line.)
- spill_sweep.py: 42 boxes, 155 candidates, 0 SPILL (155 OBSERVE,
  adjudicated non-spill — same count as build 4).
- Render (lock-gated): first driver killed by a runtime restart at
  ~19:40Z while polling (never held the lock — nothing orphaned);
  restarted with nohup; waited through holders fanout-ru-pt → ru-en →
  ja-en → cascade-zh-tw-ru → cascade-ru-it → fanout-ru-ko →
  cascade-zh-tw-de → ja-en → cascade-en-ko → cascade-en-pt →
  ru-de-cascade (each checked, none touched); claimed the free lock
  19:57:24Z as `w51-cascade-zh-tw-en` (pid 2255), memory available
  1228 MB; render.py RC=0; webpdf.py RC=0; lock released 19:59:18Z.
- Print PDF `Lucerna-VOL8-zh-tw-en.pdf`: 12,084,559 bytes, SHA-256
  `58d17dbef3c5f09ca1699a661d95fe40f837326a6482faa1174d5c5454323d24`.
- Web PDF `Lucerna-VOL8-zh-tw-en-web.pdf`: 2,194,162 bytes, SHA-256
  `7e3ef1042284bf9894df609ae43f10883576db066ebed03d73a516c115e415c9`.
- Both PDFs: 8 pages; 1462.5×2025 pt; pdftotext `-layout`
  BYTE-IDENTICAL between print and web (114,193 bytes each).
  Font minima per page unchanged:
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans
  below 9.75 pt.
- Text export `2026-w51-zh-tw-en.text.md`: 54,859 bytes (re-exported
  from SVG source), SHA-256
  `093b3e395135c65c375297b5000fa64b8962c6cbbb97ea2e3d0ccdafecebfb1f`;
  old strings 0 residual; new strings present.
- P8 last baseline measured on the rendered card (SVG text layer, NOT
  the flow cursor): last keys baseline y=2543.28 (ex. 74), inside the
  2560 line; the y=2624 nodes are the standard page footer, identical
  on all 8 pages. All 8 pages' last content baselines < 2560.
- Print P3/P5 text layers spot-checked: new caption + all three new
  dates present; old strings 0 in the whole print PDF.
- Visual check: all 8 cards viewed one by one — P3 new caption sits
  cleanly under the Monet image (3 lines + credit), Film file / Over to
  you / Monet file / Concert file boxes unmoved; P5 all three fixes
  visible in para + gloss + both fiche boxes, DoReMi Dec 4 / 大館 Dec 1
  / 工展會 Dec 12 / Feb 19 draw intact; P1/P2/P4/P6/P7/P8 unchanged
  and clean; all footers intact; no overflow, overlap or footer
  intrusion anywhere.

## Old → new file SHAs

| File | Old (build 4) | New (cascade) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-en.pdf` (print) | 12,082,075 B, `aa0bd0f236cdfadd982c53f1dd981ed578dece622f8d22440c21331b313aa1ab` | 12,084,559 B, `58d17dbef3c5f09ca1699a661d95fe40f837326a6482faa1174d5c5454323d24` |
| `Lucerna-VOL8-zh-tw-en-web.pdf` (web) | 2,191,145 B, `eca3aec24037b03aace887a952c54ffe9e28a363543e39052e5617dc64f3a697` | 2,194,162 B, `7e3ef1042284bf9894df609ae43f10883576db066ebed03d73a516c115e415c9` |
| `2026-w51-zh-tw-en.text.md` | 54,809 B, `7452fff99a31a5479762e73301cac377c25e0b874c6dd628cf3cd47b87cabfd6` | 54,859 B, `093b3e395135c65c375297b5000fa64b8962c6cbbb97ea2e3d0ccdafecebfb1f` |

## Open

- KIT §6 line 85 research summary corrected in the same pass
  ("Bocchi from Dec 4" → "Bocchi from Nov 13"); core's own KIT still
  carries the stale line — core file, not touched.
- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA
  forecast ~Dec 13) is unchanged and still open (carried from core).

# Correction build 5 — W51 zh-tw-en (VOL.8), three core-inherited defects

- Date: 2026-12-08. Fix agent: corr-zh-tw-en-dec08 (subagent, parent
  orchestrator).
- Build numbering: the highest build number recorded in WEEKLY-KIT.md /
  FIX-LOG.md is **4**, plus the cascade fix which was never given a build
  number. This correction is therefore recorded explicitly as **build 5**.
- Source: core-zh-tw FINAL (independent proofread round 6, 0 issues) —
  core fix build 8 (冬至 + Hi-Life) + fix build 9 (spoonbill). All three
  defects are core-inherited; this edition was LIVE on the remote carrying
  them. Only `content7.py` (1 spot), `content56.py` (8 spots) and
  `content8.py` (1 spot) changed; nothing else in the target layer touched;
  `svglib.py` untouched; core directory untouched; no commit / push made.
- Scratch: `hidden_files/w51/scratch-corr-zh-tw-en-dec08/`
  (apply script, run/checks/freeze/p8/occlusion/boxtitle/spill/D2 logs,
  render + webpdf driver logs, print/web text dumps, cascade baseline copy).

## Pre-edit verification

- Reference values read from the FIXED core build 9 sources
  (`core-zh-tw/content7.py`, `content56.py`, `content8.py`) — not from
  memory: 冬至12月22日; 福袋12月1日開賣 (para/gloss/fiche);
  四分之一 (para/gloss/fiche/ex. 90 C/ex. 97 四分之一/ex. 128 C).
- Coordinator-verified defect counts on disk before editing: 冬至12月21日
  ×1; 12月9日開賣 ×1 in `content56.py`; 三分之一 4× in `content56.py` +
  1× in `content8.py` — all confirmed by grep.
- Exercise-dependency check (grep-verified BEFORE editing): no exercise
  depends on the 冬至 date (P7 preview line only); no exercise asks the
  福袋 on-sale date (ex. 68 key 「2月19日」 is the draw date, unaffected);
  the spoonbill keys change as listed below (ex. 90, 97, 128) — that IS
  the fix, not a side effect.
- Earlier fixes verified intact BEFORE and AFTER the edit (still present):
  Bocchi 展 11月13日 (para + fiche), 張國榮展 展到2027年1月4日
  (para + fiche), 工展會 2027年1月4日, P3 Monet caption
  「美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  + Art Institute of Chicago credit, 1906.

## Fix 1 — 冬至 date (content7.py:141, P7 VOL.9 preview)

- Old: 「下週：冬至12月21日、平安夜8年最大滿月12月24日、…」
  → New: 「下週：冬至12月22日、平安夜8年最大滿月12月24日、…」
- Solstice instant 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time
  (CWA, Taipei Astronomical Museum, Hong Kong Observatory —
  coordinator-verified). No English note/gloss carries this date (the P7
  preview line is Chinese-only); nothing else to change.
- NOT changed: 「平安夜8年最大滿月12月24日」 (verified correct).
- Post-edit grep: 「12月21日」 0× in the whole edition (py + md);
  「冬至12月22日」 1× (content7.py:141; print text 1×).

## Fix 2 — Hi-Life 福袋 on-sale date (content56.py, 3 spots)

1. `:32` para: 「萊爾富2027羊年福袋12月9日開賣」 → 「萊爾富2027羊年
   福袋12月1日開賣」.
2. `:34` English gloss: "went on sale Dec 9: NT$249 a bag"
   → "went on sale Dec 1: NT$249 a bag".
3. `:123` fiche: 「開賣：12月9日，一袋249元」 → 「開賣：12月1日，
   一袋249元」.
- Facts (core build 8, coordinator-verified): applealmond.com table
  (福袋 249元 12/1 開賣; 發財卡 100元 12/9), CTEE 2026-12-03, vocus
  unboxing, Dcard (registration from Dec 9).
- NOT changed: `:33` 「序號登錄12月9日到2027年2月17日，2027年2月19日
  開獎。」 (registration opens Dec 9 — correct) and the Feb 19 draw.
- Post-edit grep: 「12月9日開賣」 / 「福袋12月9日」 / 「開賣：12月9日」
  0×; remaining 「12月9日」 in the edition is only WTT finals Dec 9–13
  (`content34.py`) + registration Dec 9 (`content56.py:33`) — both correct.

## Fix 3 — Spoonbill fraction 三分之一 → 四分之一 (6 locations)

- 2026 census (HKBWS, released Mar 20, 2026): global 7,746, Taiwan
  4,719, Tainan 2,034 → 2,034 ÷ 7,746 = 26.26% ≈ 四分之一. The 1/3
  figure is the superseded 2025 census (2,439 ÷ 7,081 = 34.4%).
1. `content56.py:147` para: 「全球約三分之一的黑面琵鷺選擇在台南過冬。」
   → 「全球約四分之一的黑面琵鷺選擇在台南過冬。」
2. `content56.py:149` English gloss: "About a third of the world's
   black-faced spoonbills winter in Tainan; …"
   → "About a quarter of the world's black-faced spoonbills winter in
   Tainan; …"
3. `content56.py:190` B2 單選 (ex. 90): key `"B"` → `"C"`; note
   "About a third …" → "About a quarter …". Options unchanged
   (A. 二分之一 / B. 三分之一 / C. 四分之一).
4. `content56.py:210` B2 完成句子 (ex. 97): key `"三分之一"` →
   `"四分之一"`; note "About a third …" → "About a quarter …".
5. `content56.py:231` fiche: 「黑琵：全球約三分之一在台南過冬」 →
   「黑琵：全球約四分之一在台南過冬」.
6. `content8.py:49` P8 B2 單選 (ex. 128): key `"B"` → `"C"`; note
   "About a third …" → "About a quarter …". Options unchanged.
- NOT changed: distractor option B. 三分之一 in both MCQ stems
  (`content56.py:191`, `content8.py:50`) — stays as a distractor.
- Post-edit grep: 「三分之一」 only 2× in the edition's .py files (the
  two distractor options); 「全球約三分之一」 0×; 「四分之一」 in para /
  fiche / ex. 90 stem option C / ex. 97 key / ex. 128 stem option C;
  "About a quarter" 4× (gloss + 3 notes); "About a third" 0×.
- MCQ key balance: A 27 / B 27 / C 25 → **A 27 / B 25 / C 27** (same as
  core build 9).

## Whole-edition grep results (all three defect classes, after the fix)

- 「12月21日」 0× (py + md + SVG + print PDF text layer).
- 「12月9日開賣」 / 「福袋12月9日」 / 「開賣：12月9日」 0×.
- 「全球約三分之一」 0×; 「三分之一」 2× (distractors only, print text
  2×, text.md 2×).
- Print text (`pdftotext -layout`): 冬至12月22日 1×; 福袋12月1日開賣 1×;
  全球約四分之一 2× (para + fiche); "About a quarter" 4×;
  keys 90. C / 97. 四分之一 / 128. C all present with quarter notes.
- text.md (re-exported from SVG source): diff vs cascade build is exactly
  12 lines — the 10 changed strings + 2 wrap reflows ('Tainan.' →
  'in Tainan.' on the 128 key line); 四分之一 5×; 三分之一 2×
  (distractors); "About a quarter" 4×; "About a third" 0×.
- Historical proofread records (`proofread-round1-independent.md`,
  `proofread-round2-independent.md`) still say 「冬至 Dec 21」 — left
  as-is; they record what was reviewed then.

## Re-render + re-verify (correction build 5)

- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py: PASS — 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; chart
  dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0,
  385.25, 582.5, 977.0, 1371.5]`).
- SVG hashes vs cascade baseline: p1–p4 byte-identical; p5
  `56991e1407c5d62d` → `bdb6f53ad596c4c3`, p6 `282aa50d26dff9aa` →
  `f96b786791ee715b`, p7 `f39528ea6dfe5a04` → `ae14c6b44d0ae091`, p8
  `33db951792f9e9d9` → `413d499b93c519aa`. Cards p1–p4 byte-identical too;
  p5–p8 changed.
- freeze.py baseline: 8/8 SVGs byte-identical (fresh rebuild reproduced
  the new hashes independently).
- freeze.py diff cascade → build 5: p5 +3/−3 (para '9'→'1', gloss
  Dec 9→Dec 1, fiche '9'→'1'), p6 +3/−3 (para, gloss, fiche 三→四),
  p7 +1/−1 ('21'→'22'), p8 +5/−5 (keys 90 B→C, 128 B→C, notes
  third→quarter, fill-in key 三分之一→四分之一, plus one wrap reflow
  'Tainan.' → 'in Tainan.'); p1–p4 0/0. Added CJK chars: only 「四」 ×3.
- p8.py extract: 150/150. p8.py compare vs core build 9: CLEAN, missing []
  extra 0 keydiff [] — P8 keys now match the fixed core exactly.
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core: 0. (First run
  was mistakenly invoked with `--selftest`, which runs only the synthetic
  selftest; re-ran without it — this log is the real audit.)
- boxtitle_check.py: 49 titles, 783 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 42 boxes, 155 candidates, 0 SPILL (155 OBSERVE, same
  count as cascade, adjudicated non-spill).
- D2 eaten-space scan (`d2_scan.py`, replicated from the core build-9
  scan and validated to reproduce its exact per-file counts on the core's
  own SVGs): 0 leading-space, 251 trailing-space (structural option/date/
  key runs, same class as the core's 298).
- Render (lock-gated): waited through holders cascade-zh-tw-it →
  cascade-zh-tw-pt-b6 → es-ja-fix7 → fix-es-pt → es-ru-fix →
  cascade-zh-tw-ko → corr-zh-tw-ru → corr-zh-tw-es → fix-es-ko
  (each checked alive, none touched); claimed the free lock 11:52:35Z as
  `corr-zh-tw-en-dec08` (pid 61822, long-lived sleeper), memory available
  1245 MB; render.py RC=0 at 11:53:32Z. A runtime restart then killed the
  driver mid-webpdf (sleeper dead, lock stale under my name); the lock was
  then claimed by cascade-zh-tw-ja (pid 1987, alive — not touched; my
  recovery attempt correctly aborted on the changed owner). Re-queued with
  a webpdf-only driver; claimed the free lock 12:00:16Z (pid 2232),
  webpdf.py RC=0 at 12:02:24Z (WROTE 2,194,157 bytes, 50,257 text bytes);
  lock released after (owner.txt matched my pid).
- Print PDF `Lucerna-VOL8-zh-tw-en.pdf`: 12,084,557 bytes, SHA-256
  `1851f5c6bf02d69480a71406e9b534fe545a3da77ba7d597a76c53d385080f46`.
- Web PDF `Lucerna-VOL8-zh-tw-en-web.pdf`: 2,194,157 bytes, SHA-256
  `89ea7b73de2f2507e83f44af1afe3eead76bff5e6a080b3552ac60778a8c0118`.
- Both PDFs: 8 pages; 1462.5×2025 pt; pdftotext `-layout`
  BYTE-IDENTICAL between print and web (114,333 bytes each).
  Font minima per page unchanged:
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans
  below 9.75 pt.
- Text export `2026-w51-zh-tw-en.text.md`: 54,867 bytes, SHA-256
  `fafe6a901a68603ecce5f5f089ea89881dc7688f5754575418e2a5865217c465`
  (re-exported from SVG source, same title arg as the cascade build;
  header is the shared export template, single `#`, unchanged).
  ABSTRACT.txt unchanged (326 bytes, SHA-256
  `cf268d49a3f0b1bbb2181c96d990c56af9354ae97a55d6dad871fa7d50baf7d2` —
  it mentions none of the three defects).
- P8 last baseline MEASURED from PDF span origins (PyMuPDF, print PDF):
  last body baseline 1907.46 pt = 2543.28 SVG units (ex. 74, "has over
  900 stalls."); footer baseline 1968.0 pt = 2624.0 SVG units; clearance
  60.54 pt = 80.72 SVG units; last body bottom inside the 2560 line.
  Same 2543.28 as the cascade build. No intrusion.
- Visual check: all 4 changed cards viewed one by one — P5 福袋 Dec 1 in
  para + gloss + fiche, registration Dec 9 / Feb 19 draw intact, Bocchi
  Nov 13 / 工展會 Jan 4 intact; P6 para/gloss/fiche + ex. 90/97 read
  四分之一, distractor B. 三分之一 intact; P7 VOL.9 preview 冬至12月22日
  + 平安夜12月24日; P8 ex. 128 stem (distractor B intact) + keys 90. C /
  97. 四分之一 / 128. C correct; no overflow, overlap or footer intrusion
  anywhere. P1–P4 cards byte-identical to the cascade build (already
  visually checked then).
- KIT updated to build 5 (§2 P6/P7 summaries, MCQ balance, §3 SHAs/sizes/
  SVG hashes, §4 gates, fix record).

## Old → new file SHAs

| File | Old (cascade) | New (build 5) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-en.pdf` (print) | 12,084,559 B, `58d17dbef3c5f09ca1699a661d95fe40f837326a6482faa1174d5c5454323d24` | 12,084,557 B, `1851f5c6bf02d69480a71406e9b534fe545a3da77ba7d597a76c53d385080f46` |
| `Lucerna-VOL8-zh-tw-en-web.pdf` (web) | 2,194,162 B, `7e3ef1042284bf9894df609ae43f10883576db066ebed03d73a516c115e415c9` | 2,194,157 B, `89ea7b73de2f2507e83f44af1afe3eead76bff5e6a080b3552ac60778a8c0118` |
| `2026-w51-zh-tw-en.text.md` | 54,859 B, `093b3e395135c65c375297b5000fa64b8962c6cbbb97ea2e3d0ccdafecebfb1f` | 54,867 B, `fafe6a901a68603ecce5f5f089ea89881dc7688f5754575418e2a5865217c465` |

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA
  forecast ~Dec 13) is unchanged and still open (carried from core).
- Independent proofread + correction publish are the coordinator's steps
  (separate dispatch). Nothing committed or pushed here.

## Cascade fix build 6 (2026-12-08, fix agent fix-zh-tw-en-10share-dec08)

Ported the core build 10 fix (core FINAL, independent proofread round 8,
0 issues) into this edition only — core untouched, published history
untouched. Fixes the round-3 issue (proofread-round3-independent.md §6):
the Hi-Life 10-share mechanism was written as one registration draw.

- Truth (re-verified from the source, not from the brief):
  applealmond.com/posts/334947, fetched 2026-12-08 (crawled 12:45 UTC).
  L42: 「抽獎分為「序號登錄抽大獎」及「開卡立即抽」兩種方式。」第一重
  登錄序號抽: 台積電股票 1 張 (2名) + 現金 10,000 元 (20名), 2027年2月19日
  15:00 開獎, 序號登錄 Dec 9–Feb 17. 第二重 開卡立即抽: 台積電股票 10 股
  (300名), revealed at card opening, no registration; L76: 「與登錄序號抽出
  的整張台積電股票是不同獎項」; FAQ Q3 (L306) confirms both.
- Changes (all in `content56.py`, exact-string replacements via
  `scratch-fix-zh-tw-en-10share-dec08/apply_fix_build6.py`):
  (1) para :32 — split + cash prize, byte-identical to core build 10:
  「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），
  2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」
  (2) gloss :34 — English split: "Register the serial number for a draw
  of 1 TSMC share (2 winners) or NT$10,000 cash (20 winners), drawn Feb 19,
  2027; opening the card is a separate instant draw for 10 TSMC shares
  (300 winners), revealed on the spot."
  (3) fiche — new 「現金獎：1萬元，20名」 line; 「二獎：台積電10股，300名，
  開卡立即抽」; 「登錄抽開獎：2027年2月19日」 (was bare 「開獎：」),
  byte-identical to core build 10.
  (4) English fiche line — split in English: "Top prize: 1 TSMC share
  (2 winners); NT$10,000 cash (20 winners). Registration draw Feb 19,
  2027; instant draw at card opening: 10 shares (300 winners)."
  (5) fiche box 470 → 648. First pass at core's 570 spilled: spill_sweep
  flagged 1 SPILL (English line "Registration draw Feb 19, 2027; instant"
  +2.9 below the box bottom). Measured from the SVG instead of estimating:
  last English baseline 2466.5, box top 1841.6, +23.1 padding (same padding
  as core's 570) → 648. Wording NOT shortened to fit. Box bottom 2489.6,
  footer baseline 2624.0 — no conflict; box is the last in its column.
- NOT touched: para :33 (registration para, correct); ex. 70 key C 1張
  (distractor A. 10股台積電 stays valid — 10 shares is a real prize, just
  not the 頭獎; distractor B. 10萬元 stays valid — cash is 1萬元);
  ex. 76 fill-in key 2月19日 + note "The lucky-bag draw is Feb 19, 2027."
  (the registration draw).
- P5 CASCADE LESSON sweep (all English reader-native notes, grepped for the
  10-share mechanism, Hi-Life dates, 冬至, spoonbill;
  `cascade-sweep-build6.txt` in scratch): only the gloss :34 and the fiche
  English line stated the mechanism — both fixed. All other English
  lucky-bag notes state only price (NT$249) / limit (100,000). 冬至 appears
  only in the VOL.9 preview (12月22日, correct); no English "solstice"
  string exists. Every English spoonbill note says "About a quarter".
  No self-contradiction remains.
- Earlier fixes verified intact in this edition: 冬至12月22日 (NOT Dec 21),
  Hi-Life 249元福袋 on sale Dec 1 (NOT Dec 9), spoonbill 四分之一 (NOT
  三分之一). 平安夜滿月12月24日 verified correct, unchanged.
- MCQ key balance recounted from the registry (79 MCQs): A 27 / B 25 / C 27
  — unchanged; KIT already correct (ex. 90/128 B→C reflected). No KIT fix
  needed for the balance.

## Re-render + re-verify (cascade fix build 6)

- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE (P5-main ends y=2507,
  bottom 2560).
- checks.py: PASS — 8 P7 quotes exactly 2×; SIMP_ONLY_HITS []; chart
  dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0,
  385.25, 582.5, 977.0, 1371.5]`).
- SVG hashes vs build 5: p1–p4, p6–p8 byte-identical; p5
  `bdb6f53ad596c4c3` → `180e8660269dd2c5`. Cards p1–p4, p6–p8
  byte-identical too; only p5 changed.
- freeze.py baseline: 8/8 SVGs byte-identical (fresh rebuild reproduced
  the new hashes independently).
- freeze.py diff build 5 → build 6: ONLY p5 (+33/−11 strings; added CJK
  46 chars are exactly the split fragments — 現金獎 / 登錄抽開獎 /
  開卡立即抽 / 當場揭曉 etc.); p1–p4, p6–p8 0/0.
- p8.py extract: 150/150. p8.py compare vs build 5: CLEAN, missing []
  extra 0 keydiff []. p8.py compare vs core build 10: CLEAN, missing []
  extra 0 keydiff [] — no key changed anywhere in the 150.
- occlusion_audit.py: selftest OK, 0 flags, NEW vs core: 0.
- boxtitle_check.py: 49 titles, 794 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 42 boxes, 158 candidates, 0 SPILL (158 OBSERVE, same
  count class as build 5; down from 161 — the taller fiche box swallows 3
  edge candidates; no new OBSERVE of concern). First pass at box 570 had
  1 SPILL (see above); final pass at 648 is 0 SPILL.
- D2 eaten-space scan (`d2_scan.py`, same script as build 5): 0
  leading-space, 251 trailing-space (identical total to build 5,
  structural option/date/key runs).
- Render (lock-gated): waited through holders fix-zh-tw-ru →
  cascade-zh-tw-ko → cascade-zh-tw-pt-b7 → fix-zh-tw-nl →
  fix-zh-tw-de → fix-zh-tw-ja (each checked alive, none touched);
  claimed the free lock 13:05:51Z as `fix-zh-tw-en-10share-dec08`
  (pid 44135, long-lived sleeper), memory available 1184 MB; render.py
  RC=0 at 13:06:16Z; webpdf.py RC=0 at 13:07:12Z (WROTE 2,197,620 bytes,
  50,617 text bytes); lock released after (owner.txt matched my pid).
  Note: the lock owner.txt format varies by holder agent ("pid: N" vs
  "pid N" vs single-line "agent pid=N start=..."); my driver was patched
  mid-wait to parse all three (grep -oE 'pid[:= ] *[0-9]+') so a dead
  holder's stale lock is still detectable — never removed a live lock.
- Print PDF `Lucerna-VOL8-zh-tw-en.pdf`: 12,086,284 bytes, SHA-256
  `1dd766bb9c0f4eae8edc75897309f7a01432beff91046678172e79e013a0a741`.
- Web PDF `Lucerna-VOL8-zh-tw-en-web.pdf`: 2,197,620 bytes, SHA-256
  `e99ea2c891d835838d90ccbd0263f0c07c2bdf502cc246df434dda5d66d5426f`.
- Both PDFs: 8 pages; 1462.5×2025 pt; pdftotext `-layout`
  BYTE-IDENTICAL between print and web (114,794 bytes each).
  Font minima per page unchanged:
  [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans
  below 9.75 pt.
- Text export `2026-w51-zh-tw-en.text.md`: 55,248 bytes, SHA-256
  `29c34f871e6a2c8f302da9075501e3aba0db90f10cf515a5139d98df326c120e`
  (re-exported from SVG source, same title arg as build 5; diff vs
  build 5 is exactly the para/gloss rewrap fragments + the new 現金獎
  fiche line + 二獎/登錄抽開獎 lines + the English fiche line).
  ABSTRACT.txt unchanged (326 bytes, SHA-256
  `cf268d49a3f0b1bbb2181c96d990c56af9354ae97a55d6dad871fa7d50baf7d2` —
  it mentions none of the changed facts).
- Whole-edition greps (SVG text layer, flattened): 「及10股」 0×;
  split para verbatim 1×; 「開卡立即抽台積電股票10股（300名）」 1×;
  「現金獎」 1×; 「登錄抽開獎」 1×; bare 「開獎：2027年2月19日」 only
  as the substring of 「登錄抽開獎：2027年2月19日」; 「12月21日」 0×;
  「12月9日開賣」 0×; 「全球約三分之一」 0×; 「三分之一」 only the 2
  distractor options; 「四分之一」 5×; "About a third" 0×;
  "About a quarter" 4×. Remaining 「Dec 9」 2× are both WTT finals
  Dec 9–13 (P4 gloss + P8 ex. 52 note), correct and unrelated.
- P8 last baseline MEASURED from PDF span origins (PyMuPDF, print PDF):
  last body baseline 1907.46 pt = 2543.28 SVG units (ex. 74, "has over
  900 stalls."); footer baseline 1968.0 pt = 2624.0 SVG units; clearance
  60.54 pt = 80.72 SVG units; last body bottom inside the 2560 line.
  Identical to build 5. No intrusion.
- Visual check: all 8 cards viewed one by one — P5 para/gloss/fiche read
  the split wording (Chinese + English) with the 現金獎 line, English
  fiche line inside the taller cream box with clean bottom padding,
  ex. 70 (distractors intact) + ex. 76 (2月19日) intact, registration
  para :33 intact, Bocchi Nov 13 / 工展會 Jan 4 intact; P6 para/gloss/
  fiche + ex. 90/97 read 四分之一, distractor B. 三分之一 intact; P7
  VOL.9 preview 冬至12月22日 + 平安夜12月24日; P8 keys 70. C / 76.
  2月19日 / 90. C / 97. 四分之一 / 128. C correct; P1–P4 byte-identical
  to build 5 (already visually checked then; re-viewed, clean — P2
  headline complete, no stray 「了。」; P3 Monet caption + Art Institute
  credit intact). No overflow, overlap or footer intrusion anywhere.
- Self-proofread: `proofread-round4-self.md` — 0 open findings.
- KIT updated to build 6 (§1 core reference build 10, §2 P5 summary,
  MCQ balance, §3 SHAs/sizes/SVG hashes, §4 gates, fix record).

## Old → new file SHAs (build 5 → build 6)

| File | Old (build 5) | New (build 6) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-en.pdf` (print) | 12,084,557 B, `1851f5c6bf02d69480a71406e9b534fe545a3da77ba7d597a76c53d385080f46` | 12,086,284 B, `1dd766bb9c0f4eae8edc75897309f7a01432beff91046678172e79e013a0a741` |
| `Lucerna-VOL8-zh-tw-en-web.pdf` (web) | 2,194,157 B, `89ea7b73de2f2507e83f44af1afe3eead76bff5e6a080b3552ac60778a8c0118` | 2,197,620 B, `e99ea2c891d835838d90ccbd0263f0c07c2bdf502cc246df434dda5d66d5426f` |
| `2026-w51-zh-tw-en.text.md` | 54,867 B, `fafe6a901a68603ecce5f5f089ea89881dc7688f5754575418e2a5865217c465` | 55,248 B, `29c34f871e6a2c8f302da9075501e3aba0db90f10cf515a5139d98df326c120e` |

## Open (build 6)

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA
  forecast ~Dec 13) is unchanged and still open (carried from core).
- Independent proofread + correction publish are the coordinator's steps
  (separate dispatch). Nothing committed or pushed here.
