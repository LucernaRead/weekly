# FIX-LOG — W51 zh-cn-ja fan-out edition (VOL.8), 2026-12-08

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fanout-zh-cn-ja-dec08/`
Basis: core-zh-cn round-3 independent proofread FINAL, 0 issues (2026-12-07).
Translation: 287-entry EN→JA explanation-layer map (`map.json`); core layer
verified byte-identical modulo the map (core + map == edition sources exactly).
No commit, no push (fan-out build only).

## Fix 1 — P7 B2 head too wide (build 1 → build 2)

- Build 1 warning: `HEAD TOO WIDE [P7-b2]: B2　十个词，一张快照　スナップショット`.
- Fix (`content7.py:48`): head tail `スナップショット` → `スナップ`.
- Build 2: 0 warnings (no FLOW OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE).

## Fix 2 — P1 word-strip, P1 calendar sub-line, P6 box title (build 2 → build 3)

Gates on build 2 found: occlusion 2 flags, boxtitle 2 DEFECT.

1. **P1 word-strip sentence 3 lines → 2 (occlusion LINEX).** Line 3 baseline
   1846.2 was struck by the row-B rule at y=1844. `content12.py`:
   `「预售」 yùshòu — 前売り券。映画がまだ上映されていないのに、先にチケットを買うことを预售という。`
   → `「预售」 yùshòu — 前売り券。映画の前にチケットを買うこと。`
2. **P1 calendar sub-line overflow +12.2px.** `content12.py`:
   `12月14日—12月20日　12月14日〜20日` → `12月14日—12月20日　12/14〜20`.
3. **P6 box title overflow +93.8px / page edge (occlusion EDGE).** `content56.py`:
   `读新闻三问　ニュースを読むときの3つの質問` → `读新闻三问　3つの質問`.

Build 3: run rc=0, 0 warnings, TOTAL 150; occlusion 0 flags; boxtitle
0 DEFECT (35 titles, 653 body lines).

## Fix 3 — band titles + band sub-line "Level" heads (build 3 → build 4)

Found in the self-proofread full read of the exported `.text.md`: the six
P2–P7 band titles still carried their English gloss and the five band
sub-lines still started with English `Level ...`, while the same map
translates the parallel items (bylines `Reading level` → `レベル`, box
titles `Culture dates` → `文化カレンダー`) and zh-tw-ja translates all
band titles. `Lucerna editors` / `Dec` dates / VOL. / TO-FILL stay
(explicit keepers: publication credit, date data, brand token, marker).

- Band titles (`content12/34/56.py`, `content7.py`): `生活　Life` →
  `生活　暮らし`; `文化　Culture` → `文化　文化`; `体育　Sport` →
  `体育　スポーツ`; `青年　Youth` → `青年　若者`; `深读　Deep read` →
  `深读　深読み`; `词语　Language focus` → `词语　ことば`.
- Band sub-line heads: `Level A2→B1` → `レベルA2→B1` (P2, P3);
  `Level B1` → `レベルB1` (P4, P5); `Level B2` → `レベルB2` (P6).
- Map grew 287 → 293 entries (build_map.py record synced, map.json
  regenerated from the pristine core copy); re-verified
  edition == core + map exactly.
- Build 4: run rc=0, 0 warnings, TOTAL 150; P8-keys ended 2476/2560.

## Gates re-run on build 4 (see WEEKLY-KIT.md §6 for full numbers)

- Freeze baseline: 8/8 SVGs byte-identical.
- Freeze diff --strict-cjk: rc=1 (expected); adjudicated, explanation-layer only.
  Added CJK 4615 (build 3: 4583; +32 = fix3 Japanese); added Latin 152
  occurrences / 113 distinct unexpected keys — no NEW keys vs build 3.
- p8 extract 150/150; p8 compare CLEAN (missing=[], keydiff=[]).
- Spill sweep: 0 SPILL, 106 OBSERVE.
- Occlusion: 0 flags. Boxtitle: 0 DEFECT.

---

# FIX-LOG — W51 zh-cn core (VOL.8), round-2 fixes, 2026-12-07

Core dir: `/home/hatch/workspace/weekly-git/production/2026-w51/core-zh-cn/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-cn-r2-dec07/`
Basis: `proofread-round2.md` (independent round 2, NOT FINAL — 4 issues). All 4 fixed.
No commit, no push (fix round only).

## Facts re-verified against fresh sources before editing (2026-12-07)

- **Dec 14 CBA, 6 games:** scoremania + hollywoodbetslivescores + sapphirebet
  all list the same six for Mon Dec 14, 2026 — 广州–北京北控 (北控 =
  Beijing Royal Fighters), 吉林–浙江广厦 (Zhejiang Lions), 广东–四川,
  北京–福建, 辽宁–天津, 江苏–浙江稠州 (Zhejiang Golden Bulls).
  Sportradar confirms each fixture individually (Round 13).
- **Dec 16 辽宁–北京:** scoremania Dec 16 list + RealGM Beijing Shougang
  schedule (Dec 16 @ Liaoning, 19:35). Beijing's week is four games:
  Dec 14 vs 福建 (home), Dec 16 @ 辽宁, Dec 18 @ 天津, Dec 20 vs 辽宁
  (home) — RealGM lists all four.

## The 4 fixes (all in build sources, via exec Python replacements)

1. **P4 CBA table + Q58 (content34.py).** Table row Dec 14 now lists all
   6 games: 「12月14日星期一：广州–北控，吉林–广厦，广东–四川，北京–福建，
   辽宁–天津，江苏–浙江稠州」. Article sentence updated to match
   (「14日，广州对北控，吉林对广厦，广东主场对四川，北京对福建，辽宁对天津，
   江苏对浙江稠州；」). Q58 key **3 → 6**, note "Six games on Dec 14."
2. **P4 article + Q59 (content34.py).** 「北京队一周打四场：14日对福建，
   16日去辽宁，18日去天津，20日回主场对辽宁。」 Q59 key **3 → 4**,
   note "Beijing play four games this week (Dec 14, 16, 18, 20)."
   Neighbouring keys Q49/Q50/Q53/Q54/Q55/Q57/Q60 untouched (verified
   unchanged in the P8 keys block: 49. A, 50. C, 53. 北京, 54. 江苏,
   55. 北控, 57. 14, 60. 20).
3. **P2 article + P8 key note 12 + KIT §4 (content12.py, WEEKLY-KIT.md).**
   「《冰雪奇缘》的冰雪雕塑，第一次来到哈尔滨。」 (was 「第一次来到中国」,
   unsupported — sources say first in Harbin / first in the park).
   Q12 note: "A Disney Frozen zone, the first in Harbin." KIT §4 framing
   "Frozen zone first in China" → "first in Harbin" (both occurrences).
4. **P7 B1 gloss (content7.py).** 「大结果是说把小快乐、小收获也叫“大结果”，
   反着说。」 (was the invented "AI给出的大答案"). Paired 不烧心 gloss
   left as-is. No exercise tests this gloss. B2 column's five AI words
   do not include 大结果 — no change needed there.

## Build / render record

- `run.py`: clean, no overflow/warnings. TOTAL 150 (A2 60 / B1 64 / B2 26;
  by page 10/18/18/18/18/18/12/38; writing model 132 chars). Only
  p2/p4/p7/p8 SVGs changed vs round-1 baseline (p1/p3/p5/p6 byte-identical).
- Render lock: at claim time the shared lock
  (`tools/render.lock.d`) was held by fanout-zh-tw-de-dec07 (owner.txt
  13:59:59Z, PID 71857). Owner PID verified dead, no render process
  running, no render output produced by that holder. Waited per the
  rule; at 14:30:22 UTC owner.txt was 1823 s (>30 min) old with PID
  still dead, so the stale lock was removed and the guarded chain
  claimed immediately. My render ran 14:30–14:40 (available 1367 MB,
  ≥500 MB gate), lock released cleanly (LOCK-RELEASED, exit 0).
- `.text.md` re-exported from the fixed SVGs (46,462 B, 3837 lines).

## New artifacts

- Print PDF `Lucerna-VOL8.pdf`: **21,614,646 B**,
  SHA-256 `937a40407b33cde86aef6f725150940f8a963c721f0356c600bf68b5faa6fd90`
  (was 21,611,862 B, `a4759bb2…`).
- Web PDF `Lucerna-VOL8-web.pdf`: **2,698,510 B**,
  SHA-256 `630ff065d38a42d22e7e3b74f3f19c4d19b1b381b71e68c3e3da52294558a273`
  (was 2,692,874 B, `80f68367…`). 8 pages, 44,557 text bytes.
- Print-vs-web `pdftotext`: 44,557 bytes each, byte-identical.

## Gates (re-run on the final artifacts)

- Freeze baseline: **8/8** SVGs byte-identical (rebuild reproduces shipped SVGs).
- p8 extract: **150/150**.
- Occlusion audit: selftest OK, **0 flags**.
- TO-FILL ×3 still present (6 mentions in `.text.md`); golden sentences
  all 8 exactly 2× (incl. 「先考这一轮」 2×).

## Fix verification (SVG + print PDF text + card visual)

- (1) P4 table row with all 6 games: in SVG, in print text, and on the
  p4 card — one clean line, no wrap problem, no overlap. Q58 key 6 in
  the P8 keys block (card + print text).
- (2) 「一周打四场…16日去辽宁…」: in SVG, in print text (fragments
  across the pdftotext column interleave), and on the p4 card. Q59 key 4
  in the P8 keys block.
- (3) 「第一次来到哈尔滨」: in SVG, in print text, and on the p2 card.
  Key note 12 "the first in Harbin" in the P8 keys block. No
  "first in China" / "第一次来到中国" remains anywhere in sources, SVGs,
  or print text.
- (4) 大结果 gloss: in SVG, in print text, and on the p7 card
  (B1 column, no overflow). No "AI给出的大答案" remains.

## Round-1 fixes re-verified in the new print

- (a) P5 Q80 option b 「笔试，第一轮考试」 — in print text, SVG, and on
  the p5 card; 「先考这一轮」 exactly 2× (joined `.text.md` count).
- (b) P1 contents row 2 「冰雪大世界开园在即，AI手机」 — in print text
  and on the p1 card, clear of the level tag; occlusion audit 0 flags.
- (c) P6 「三年连降，一共减了131万」 — in print text, SVG, and on the
  p6 card; chart bars unchanged.

## Observation: print PDF size (21.6 MB, NOT a fix-round item)

The `run_build.py` JPEG-passthrough slimming pipeline was **not supposed
to run in this build**. Slimming lives in `tools/run_build.py` (the
scratch-build wrapper); the core build path documented in KIT §6 uses
`render.py` directly, and `render.py` has no slimming step — CairoSVG
embeds full-resolution images and full fonts, so ~21.6 MB is the
expected output of that path (the round-1 print PDF was 21,611,862 B
the same way). Print PDFs are never committed. If a future build wants
slimmed print PDFs, it must go through `run_build.py`; not changed here.

## Nothing left unverified

Every fix spot was verified in the SVG source text, in the print PDF
text, and visually on the re-rendered card. No open items.
