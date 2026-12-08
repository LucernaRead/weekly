# FIX-LOG — W51 zh-tw-ko (VOL.8), independent round 1 → fix round (build 4)

Date: 2026-12-07. Fix agent: fix-zh-tw-ko-dec07. Independent proofread round 1
(`proofread-round1-independent.md`) returned NOT FINAL — 1 issue. Fixed in the
render path (no source-note change), rebuilt, all gates re-run, fix verified in
the PRINTED output (glyph measurement + cards). No commit, no push. A FRESH
independent proofreader follows — this fix round does NOT self-certify FINAL.

## Issue 1 — P8 key 52 note: eaten space, `WTT홍콩` → `WTT 홍콩`

Source (`content34.py:199`, ex-note for Q52) already read correctly:
`WTT 홍콩 총결승은 12월 9일부터 13일까지 카이탁 체육관에서 열린다.`
The space was present in the source and in the SVG (`52. A — WTT ` trailing
space, next run `홍콩` at x=618.7) but missing in the render (gap 0.8 pt vs
2.3–2.5 pt normal; no space glyph in the PDF content stream). D2 class.

### Root cause (measured, not guessed)

`Page.text()` in this edition's `svglib.py` measured run x-positions with PIL
(raqm kerning); CairoSVG draws each `<text>` letter-by-letter with NO
kerning/GPOS, and strips trailing whitespace. A space after a Latin token
before Hangul lands as the TRAILING space of a Latin run, so PIL's kerned
width under-measures what CairoSVG draws and the next run starts too far
left, collapsing the space. Measured (Newsreader Regular, venv Pillow 13):

- `52. A — WTT ` at 13pt: kerned 80.23 vs unkerned 82.31 px, deficit 2.08 px
  = 1.56 pt → gap 2.3 pt − 1.56 ≈ 0.8 pt. Exactly the proofreader's number.
- `58. 13 — WTT ` at 13pt: deficit 1.12 px = 0.84 pt → gap survived (~1.5 pt),
  which is why key 58 was not flagged.
- `. WTT ` at 18pt (P4 gloss): deficit 1.56 px = 1.17 pt against a 4.39 px
  space advance → ~2.1 pt gap survived, which is why the identical P4 phrase
  kept its space. Same defect, size-dependent visibility.

This edition's `svglib.py` lacked the D2 fix the ko core applied to its own
copy on 2026-12-07 (core-ko `FIX-LOG.md`); the shared template still carries
the defect (flagged for the coordinator, out of scope here). The parent core
(core-zh-tw) also lacks it — this fix is scoped to this edition only.

### Fix

`svglib.py`, `Page.text()`, marked "D2 fix (2026-12-07, ported from core-ko
svglib.py)" (inserted after the D1 leading-space block, before `if t:`):
for a run ending with ASCII space(s) that has non-space content, advance
`cur` by the UNKERNED width (sum of per-character `getlength`), which equals
the drawn visible width plus a full space advance for the stripped trailing
space(s). Only runs ending with a space are affected; all other runs keep
kerned advance; `wrap()` untouched, so no line reflows.

```python
trail = len(t) - len(t.rstrip(" "))
if trail and t.strip(" "):
    _f = _pil(kind, bold, cls, size)
    w = sum(_f.getlength(ch) for ch in t)
```

No source file changed: `content34.py:199` untouched (already correct),
no other content file touched. `svglib.py` is the only file changed
(+21 lines, D2 block + comment).

### Verification in print

- SVG: P8 `홍콩` x 618.7 → 620.8 (+2.08 px, exactly the deficit);
  P8 key 58 `결승일은` x 625.5 → 626.6 (+1.12 px); P4 gloss `홍콩`
  x 1258.8 → 1260.4 (+1.56 px).
- Glyph gap (PyMuPDF char-level, BOTH PDFs, identical): P8 key 52 T ink ends
  463.2 pt, 홍 starts 465.6 pt, **gap 2.37 pt, space glyph present** (was
  0.8 pt, none). Key 58: 2.39 pt, space glyph present. P4 gloss: 3.29 pt
  (was ~2.1 pt), space glyph present.
- `pdftotext -layout`: `WTT 홍콩` ×2 (P4 gloss + P8 key 52), `WTT홍콩` ×0.
- Full build3→build4 text diff (per-page `-layout` vs the independent
  proofreader's build-3 extracts): the ONLY content change in all 8 pages
  is P8 key 52 `WTT홍콩` → `WTT 홍콩`. No bonus restorations, no other
  change. Latin+Hangul abutment scan on the new print text: exactly the 10
  legitimate abutments remain (IMAX관 ×6, IMAX가 ×1, MIRROR는 ×1,
  MrBeast가 ×1, F란 ×1); T홍 is gone; H+L 0.
- Visual: 3× crop `qc-p8-key52.png` — `52. A — WTT 홍콩 총결승은 …` reads
  with a normal space, same width as `HBL 남자부` on the line above.
- Cards: all 8 viewed (p1–p8) — in frame, no overflow, no new defect.
  P4 gloss box shows `WTT 홍콩 총결승은 …` with the space.

## New artifacts (fix round, build 4)

- Print PDF `Lucerna-VOL8-zh-tw-ko.pdf`: 13,534,585 bytes,
  SHA-256 `4040e7384fbb044a7c299c0227c76ffee2349e6d3a01de043da2eae66a9ebd79`
  (was 13,534,573 B, `ec7771bb…`).
- Web PDF `Lucerna-VOL8-zh-tw-ko-web.pdf`: 2,394,065 bytes,
  SHA-256 `004f9a9c901f4a8aa8304ef881f21f06923940908c92e7b11f2c269bc81daac4`
  (was 2,394,050 B, `63c3fe56…`).
- Text export `2026-w51-zh-tw-ko.text.md`: UNCHANGED, 61,896 bytes,
  SHA-256 `5008578ded384d049213b712cd1bc545674bf24d718987ea64cfc6b2bf8a633e`
  (re-exported from build-4 SVGs, byte-identical).
- SVG hashes (build 4; all 8 changed vs build 3 — KIT §5 updated):
  p1 `daa737b1bab475f9…`, p2 `6e1f34d2628fc142…`, p3 `4bff926cceaa37fd…`,
  p4 `13a79f95463bd2d0…`, p5 `9428a235c4700ad7…`, p6 `95d2a4ac7a7dcb39…`,
  p7 `fa6611d7ab90dbcf…`, p8 `6ae8a1f4eff108ff…`.
- `WEEKLY-KIT.md` §5/§6 updated to build-4 hashes, SHAs, and gate results.

## Gates (fix round, all re-run on the rebuilt artifacts)

- `run.py` build 4: TOTAL 150 (A2 44 / B1 74 / B2 32; by page
  P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type
  單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1);
  zero FLOW OVERFLOW / HEAD TOO WIDE. Log `run-build4.log`.
  (First foreground attempt would have exceeded the exec cap; ran detached
  with nohup, ~10.5 min under load.)
- `checks.py`: PASS — 8 quotes exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`). Log `checks-build4.log`.
- `freeze.py baseline`: **8/8** byte-identical (new build-4 SVGs reproduce
  deterministically); core SVGs unchanged by the run. Log
  `freeze-baseline-build4.log`, JSON `freeze-baseline.json`.
- `freeze.py diff --strict-cjk` vs core-zh-tw: rc=1, adjudicated **PASS** —
  5,039 added CJK, 408 distinct, **all Hangul** (top: 이 217, 다 185,
  일 182); 54 added Latin strings, all Korean-note fragments. Identical
  counts to round 1 — the fix changed geometry only, no text.
  Log `freeze-diff-build4.log`, JSON `freeze-diff.json`.
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs core:
  **CLEAN**, missing=[], keydiff=[]. Logs `p8-extract-build4.log`,
  `p8-compare-build4.log`.
- `occlusion_audit.py`: selftest OK, **0 flags**. Log `occlusion-build4.log`.
- `boxtitle_check.py`: 57 titles, 1588 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**. Log `boxtitle-build4.log`. (Builder logged 1589; the
  independent proofreader also measured 1588 — 0 defects either way.)
- `spill_sweep.py`: 42 boxes, 212 candidates, **0 SPILL**, 212 OBSERVE
  (adjudicated non-spill). Log `spill-build4.log`.
- Print vs web: `pdftotext -layout` byte-identical (98,851 bytes each,
  same as build 3). Raw (non-layout) extraction differs only by reading
  order (date line position) + 1 blank line — content identical as a
  sorted multiset; that is the standing CairoSVG-vs-reportlab ordering
  artifact, not a text difference. Font minima (PyMuPDF, both PDFs):
  per-page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt;
  0 spans below 9.75 pt — identical to build 3 and to the core.
- Glyph-gap script: `measure_gap.py` (nearest-neighbour char search;
  first version grouped by y0 and merged P8 columns — rewritten, see log).

## Render-lock notes (fix round)

- Lock was held by a chain of holders for the whole wait; my driver
  (`render-build4.sh`, pid 11925) polled every 120 s and never touched
  another holder's lock: fanout-en-de-dec07 (16:16:06Z) →
  w51-fix-zh-tw-pt-d2 (16:26:19Z) → en-it-w51 (16:38:26Z) →
  fanout-zh-tw-ja-render-dec07 (16:44:46Z) → en-ko-w51 (16:59:05Z) →
  fanout-en-ja-dec07 (17:01:22Z). My lock: claimed 17:03:39Z on attempt 22
  (driver started 16:21:36Z), memory available 1,301 MB at claim (≥500 MB
  gate), released 17:08:37Z after render.py RC=0 + webpdf.py RC=0.
  The lock dir was immediately taken by fanout-de-en-dec07
  (owner.txt `fanout-de-en-dec07 43518 2026-12-07T17:08:41Z`).
- Note for the coordinator: the D2 defect is in the shared svglib template
  (per core-ko FIX-LOG) — every W51 edition installed from it carries the
  same latent defect wherever a Latin token + space precedes Hangul at
  small size. The zh-tw-pt fix agent was rendering a D2 fix in parallel;
  other editions may need the same port.

## Scratch contents

`run-build4.log`, `hashes-before.txt`, `hashes-after-run.txt`,
`render-build4.sh` + `render-build4.log`, `gates-build4.sh` +
`gates-build4.out`, `checks-build4.log`, `freeze-baseline/` +
`freeze-baseline-build4.log` + `freeze-baseline.json`,
`freeze-diff-build4.log` + `freeze-diff.json`, `p8-extract-build4.log` +
`p8-extract.json`, `p8-compare-build4.log` + `p8-compare.json`,
`occlusion-build4.log` + `occlusion.json`, `boxtitle-build4.log`,
`spill-build4.log`, `export-build4.log`, `measure_gap.py`,
`qc-p8-key52.png`, this `FIX-LOG.md`.

---

# CASCADE FIX — core build 7 (2026-12-08), builds 5 → 6

Fix agent: cascade-zh-tw-ko-dec08. Scratch dir:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-ko-dec08/`.
Source of truth: core-zh-tw build 7 (FINAL). No commit, no push; a FRESH
independent proofread follows — this cascade round does NOT self-certify
FINAL.

## Fix 1 — P5 dates, target-language strings (build 5)

Copied byte-identical from `core-zh-tw/content56.py` (target strings only;
Korean explanations untouched in this step):

| File:line | Before | After |
|---|---|---|
| `content56.py:28` | 《孤獨搖滾！》動畫展**12月4日**起在啟德雙子匯。 | 《孤獨搖滾！》動畫展**11月13日**起在啟德雙子匯。 (Dec 4 is the DoReMi start, same venue — not Bocchi) |
| `content56.py:29` | 張國榮紀念展「風華70・設計共鳴」展到**12月13日**。 | …展到**2027年1月4日**。 |
| `content56.py:32` | 萊爾富2027羊年福袋**12月1日**開賣… | 萊爾富2027羊年福袋**12月9日**開賣… |
| `content56.py:114` (動漫展小檔) | 「孤獨搖滾：**12月4日**起，啟德雙子匯」 | 「孤獨搖滾：**11月13日**起，啟德雙子匯」 |
| `content56.py:123` (福袋小檔) | 「開賣：**12月1日**，一袋249元」 | 「開賣：**12月9日**，一袋249元」 |

The two sidebar strings carry the same wrong dates as the article paras
(same P5 date facts, same core strings); fixing only the paras would
have left the sidebars contradicting the articles. Verified after the
edit: `diff core/content56.py edition/content56.py` shows no remaining
date-string differences except the core's own Chinese glosses.

## Fix 2 — Monet caption (build 5)

`content34.py:96-97`, copied verbatim from `core-zh-tw/content34.py:96-97`:

- Before: 「莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。」 / "Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)"
- After: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」 / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"
- Year NOT changed to c. 1922: the pictured work IS the AIC 1906 canvas
  (signature "Claude Monet 1906" verified on the image); only the false
  "on display at Fubon" claim is removed. Caption verified byte-identical
  to core (`diff` of lines 96–97: empty).

## Fix 3 — P5 dates, Korean notes (build 6; coordinator correction)

After build 5 rendered, the coordinator corrected the scope: the Korean
glosses carried the same stale dates (the zh-tw-fr cascade had just shown
this exact trap — French notes still printing old dates after the Chinese
text was corrected). Grep of all Korean notes/glosses for the three P5
dates found exactly two stale strings; both fixed (target-language
strings unchanged from Fix 1):

| File:line | Before | After |
|---|---|---|
| `content56.py:30` (exhibition gloss) | 봇치 더 록! 전시(**12월 4일**부터 카이탁 쌍자타워) | 봇치 더 록! 전시(**11월 13일**부터 카이탁 쌍자타워) (DoReMi 12월 4일부터 같은 장소 kept — correct) |
| `content56.py:34` (lucky-bag gloss) | …럭키백은 **12월 1일** 판매 시작… | …럭키백은 **12월 9일** 판매 시작… |

- Leslie Cheung: **zero Korean mentions anywhere** in the edition
  (grep 장궈룽/장국영/풍화/Leslie/레슬리: none) — nothing to fix.
- Other Korean Dec 1 / Dec 4 / Dec 13 strings left untouched — different
  facts: health-coin exchange Dec 1 (`content12.py:128,176`), WTT final
  Dec 13 (`content34.py:161,199,212`). P8 keys / P7 quotes referencing
  the lucky bag carry no date — no fix needed there.

## svglib.py — D2 patch PRESERVED

This edition's patched `svglib.py` (ko D2 fix: trailing-space runs advance
by unkerned width) was **not** overwritten with the core's unpatched
version; the cascade re-render never touched `svglib.py` (verified: D2
marker still at `svglib.py:449`). Re-verified after the final render
(build 6, BOTH PDFs, PyMuPDF char-level): P8 key 52 T ink ends 463.2 pt,
홍 starts 465.6 pt, **gap 2.37 pt, space glyph present** — exactly the
build-4 value. P8 SVG `홍콩` x = 620.8 (unchanged). `pdftotext -layout`:
`WTT 홍콩` ×2, `WTT홍콩` ×0. Visual 3× crop
`qc-p8-key52-build6.png` (scratch dir): normal space, same width as the
spaces on the line.

## Builds and artifacts

- **Build 5** (Fix 1 + Fix 2 only; rendered, gates green, then superseded
  the same day by build 6 before any delivery — its PDFs were overwritten
  in place): print 13,537,389 B, SHA
  `ce61d185bcf9993ddeb237cd6968eebd65fb293145a03b2ac9863066cd28619d`;
  web 2,397,630 B, SHA
  `44c72cd05a29ea123fcf5d38835b7d890072c46908ec4d0c142779a0e7c671d0`;
  text.md SHA
  `2264cd1e093f01f6665039441cf4330db74adf5288497af4ba09ecc2a9412a33`.
  SVG hashes build 5: p3
  `8e09223b35f7e7d792d201c2f82326d8e82c7da6800c439e8d70f2d85a7dfc76`,
  p5 `e7b6b22b471a05e5dcf248d2274ff6f325bd65ac652077614b10a0440018f386`;
  p1/p2/p4/p6/p7/p8 identical to build 4.
- **Build 6** (final): print `Lucerna-VOL8-zh-tw-ko.pdf` **13,537,386
  bytes**, SHA-256
  `a39f31be59ad9bec465490bbc14706d9d95f3d55b022273d3c52762e2e826057`;
  web `Lucerna-VOL8-zh-tw-ko-web.pdf` **2,397,619 bytes**, SHA-256
  `11d5818335b20290186990ddf40049eedaddc2eda69e843278a85821db64ef74`;
  text export `2026-w51-zh-tw-ko.text.md` **61,943 bytes**, SHA-256
  `a96d3cd187388994eb91d29369209949b64775ef0e01c47f9bdb1ad5614308d6`;
  ABSTRACT.txt unchanged, 303 bytes, SHA-256
  `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08`.
  SVG hashes build 6: p1 `daa737b1bab475f9…`, p2 `6e1f34d2628fc142…`,
  p3 `8e09223b35f7e7d…` (same as build 5), p4 `13a79f95463bd2d0…`,
  p5 `f12d37aa2fc21b2fa0320d0cc3f2e10b6f3929861660e02623d15ef3f84fbdd3`
  (only p5 changed build 5→6 — the two Korean glosses), p6
  `95d2a4ac7a7dcb39…`, p7 `fa6611d7ab90dbcf…`, p8 `6ae8a1f4eff108ff…`.
- `WEEKLY-KIT.md` §5/§6 updated to build-6 SHAs, hashes, and gate results.

## Gates (build 6, all re-run on the final artifacts; build 5 same lines green)

- `run.py`: TOTAL 150 (A2 44 / B1 74 / B2 32; by page P1 10, P2 18,
  P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; by type 單選 67 / 完成句子
  54 / 配對 16 / 完形單選 12 / 寫作 1); zero FLOW OVERFLOW /
  HEAD TOO WIDE. Log `run-build6.log` (build 5: `run-build5.log`).
- `checks.py`: PASS — 8 quotes exactly 2×; SIMP_ONLY_HITS []; chart
  dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0,
  385.25, 582.5, 977.0, 1371.5]`). Log `checks-build6.log`.
- `freeze.py baseline`: **8/8** byte-identical; core SVGs unchanged by
  the run. Log `freeze-baseline6.log`.
- `freeze.py diff --strict-cjk` vs core-zh-tw: rc=1, adjudicated **PASS**
  — 5,039 added CJK, 408 distinct, **all Hangul** (0 non-Hangul); 54
  added Latin strings, all Korean-note fragments. Identical counts to
  build 4. Log `freeze-diff6.log`, JSON `freeze-diff6.json`.
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs core:
  **CLEAN**, missing=[], keydiff=[]. Log `p8-build6.log`.
- `occlusion_audit.py`: selftest OK, **0 flags**. Log
  `occlusion-build6.log`.
- `boxtitle_check.py`: 57 titles, 1587 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal**. Log `boxtitle-build6.log`. (−1 line vs build 4: the P5
  Korean-gloss reflow after the longer Bocchi date.)
- `spill_sweep.py`: 42 boxes, 214 candidates, **0 SPILL**, 214 OBSERVE
  (adjudicated non-spill; the 2 extra candidates vs build 4 are ABOVE/
  BELOW observes around the P5 福袋小檔 box after the Leslie-date
  reflow — the box's own neighbours, not spills). Log
  `spill-build6.log`.
- Print vs web: `pdftotext -layout` **byte-identical** (98,932 bytes
  each). Font minima (PyMuPDF, both PDFs): per-page [12.0, 11.62,
  11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt —
  identical to build 4 and to the core. P8 last baseline MEASURED (PDF
  span origin, not flow cursor): min 106.5 pt, max 1968.0 pt.
- SVG-hash guard: after `run.py`, only p3/p5 differed from build 4
  (build 5) and only p5 from build 5 (build 6); after `render.py` +
  `webpdf.py`, all 8 SVG hashes unchanged (`SVG HASHES UNCHANGED BY
  RENDER`).

## Self-proofread (build 6)

`proofread-cascade-dec08.md` — **0 issues**. P3 + P5 read in full from
the rendered PDF text (facts, dates, weekdays, Q29–46 and Q65–82 +
match items re-checked against the articles); P3/P5 cards viewed (no
overflow, no overlap, no footer contact); P8 key-52 gap re-verified
above. Full per-page text of P3/P5 archived in the scratch dir
(`page3-text.txt`, `page5-text.txt`).

## Render-lock notes (cascade)

- Build 5: lock claimed 08:12:22Z (pid 6110), memory available 1,933 MB
  at claim; waited through cascade-zh-tw-fr / w51-correct-zh-tw-it /
  fanout-it-pt holders (5 s tight poll); render.py RC=0, webpdf.py RC=0,
  released after render; lock immediately taken by the next agent.
- Build 6: lock claimed 08:38:57Z (pid 21359), memory available 1,012 MB
  at claim; waited through cascade-zh-tw-nl / es-it-w51 holders;
  render.py RC=0, webpdf.py RC=0, released ~08:45:19Z; lock immediately
  taken by fanout-es-de-dec08 (owner.txt `fanout-es-de-dec08 24684
  2026-12-08T08:45:19Z`). Never touched another holder's lock.

## Scratch contents (cascade)

`run-build5.log`, `run-build6.log`, `checks-build5.log`,
`checks-build6.log`, `freeze-baseline/` + `freeze-baseline.log`,
`freeze-baseline6/` + `freeze-baseline6.log`,
`freeze-diff.log`, `freeze-diff.json`, `freeze-diff6.log`,
`freeze-diff6.json`, `p8-build5.log`, `p8-build6.log`,
`occlusion-build5.log`, `occlusion-build6.log`,
`boxtitle-build5.log`, `boxtitle-build6.log`, `spill-build5.log`,
`spill-build6.log`, `render-build5.log`, `render-build6.log`,
`webpdf-build5.log`, `webpdf-build6.log`, `export-build5.log`,
`export-build6.log`, `cascade-render.sh`, `cascade-render6.sh`,
`render-driver.log`, `render-driver6.log`, `svg-hashes-build4.txt`,
`svg-hashes-build5.txt`, `svg-hashes-build6.txt`,
`svg-hashes-after-render.txt`, `shas-build5.txt`, `shas-build6.txt`,
`print.txt`, `web.txt`, `print6.txt`, `web6.txt`, `page3-text.txt`,
`page5-text.txt`, `qc-p8-key52-build6.png`, this `FIX-LOG.md` (appended).

---

# BUILD 7 — independent round 2 fix (2026-12-08): 冬至 12月21日 → 12月22日

Fix agents: fix-zh-tw-ko-dongzhi-dec08 (first agent) +
fix-zh-tw-ko-dongzhi-dec08-completion (completion agent). Scratch dir:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-ko-dongzhi-dec08/`.
Independent proofread round 2 (`proofread-round2-independent.md`)
returned NOT FINAL — 1 issue, the 冬至 date only. No commit, no push;
a FRESH independent proofread (round 3) follows — this fix round does
NOT self-certify FINAL.

## Issue 1 — P7 VOL.9 preview: 冬至 date wrong for Taiwan

Source (`content7.py:141`, printed P7 下期預告) read:
「下週：冬至**12月21日**、平安夜8年最大滿月12月24日、HBL複賽後續，
還有你們的來信和第8版最佳作文。下週見！」
The error is inherited from the core (`core-zh-tw/content7.py:141`,
byte-identical) — the core needs the same correction separately; this
edition is fixed here. (The core's source,
news.immigration.gov.tw, used the UTC/Americas date.)

Fact (round-2 proofreader): the December solstice instant is
2026-12-21 20:50 UTC = **2026-12-22 04:50 Taiwan time**. Central
Weather Administration: 「2026年臺灣時間12月22日4時50分為「冬至」」.
Taipei Astronomical Museum 2026 almanac: 冬至 Dec 22 04:50. Hong Kong
Observatory likewise Dec 22. No weekday is stated in the preview, so
only the date changes.

### Fix

`content7.py:141`, one character: 冬至12月21日 → **冬至12月22日**.
平安夜12月24日 untouched. No other source file changed. `svglib.py`
D2 patch preserved (not overwritten by the re-render).

## Interruption: runtime restart drain

The first fix agent applied the source fix, regenerated all 8 SVGs
(run.py TOTAL 150), and ran the full SVG-side gate suite — then was
killed by a runtime restart drain at **2026-12-08 09:45 UTC** while
waiting for the render lock (its driver log ends 09:44:56Z, still
waiting on holder cascade-zh-tw-pt-dec08). The print PDF, web PDF,
and text export were never re-rendered; the on-disk PDFs were still
build 6.

The completion agent resumed at ~09:48 UTC from the verified on-disk
state — source fix confirmed by grep, edition SVGs confirmed
byte-identical to `svg-hashes-build7.txt`, SVG gate logs confirmed
complete — and did NOT re-apply the source fix or redo the SVG gates
from scratch. It claimed the lock, rendered, re-ran every gate fresh
on the final artifacts (logs suffixed `7b`), self-proofread, and
updated KIT/FIX-LOG. The previous agent's scratch dir was reused;
its logs were kept, completion logs appended alongside.

## Builds and artifacts

- **Build 7** (final): print `Lucerna-VOL8-zh-tw-ko.pdf`
  **13,537,387 bytes**, SHA-256
  `7ddbf720daf58914da17426e6a7b2d05727856dcb8d4a33e75d489197e3ff199`;
  web `Lucerna-VOL8-zh-tw-ko-web.pdf` **2,397,629 bytes**, SHA-256
  `fe7c59ca8f9414c4885c0950259909376fb3782d7c545df65bdb733827cc5cc4`;
  text export `2026-w51-zh-tw-ko.text.md` **61,943 bytes**, SHA-256
  `206efd9aff91232888555d06fe32d4f1a02acc363ee0aad303b95cbbe29dff96`;
  ABSTRACT.txt unchanged, 303 bytes, SHA-256
  `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08`.
  SVG hashes build 7: only p7 changed vs build 6
  (`17badd9be59b88826b358ddc4356434f345b38f8f98d64240492a70d1ce5fb26`,
  was `fa6611d7ab90dbcf…`); p1/p2/p3/p4/p5/p6/p8 byte-identical to
  build 6.
- `WEEKLY-KIT.md` §3/§4/§5/§6/§14 updated to build-7 SHAs, hashes,
  and gate results (including the corrected VOL.9 preview date,
  Dec 22, in §4 and §14).

## Verification in print

- Print PDF text layer (`pdftotext -layout`, line 718):
  「下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續，
  還有你們的來信和第8版最佳作文。下週見！」
  冬至12月22日 ×1, 冬至12月21日 **×0**, 平安夜…12月24日 ×1.
  Web PDF text layer: identical counts. Print/web text
  byte-identical (98,932 bytes each).
- P7 SVG joined text: 冬至12月22日 ×1, 冬至12月21日 ×0,
  平安夜8年最大滿月12月24日 ×1.
- Text export: the teaser is stored per-character in the SVG, so the
  export lists the nodes in order — 下週：冬至 / 12 / 月 / 22 /
  日、平安夜 / 8 / 年最大滿月 / 12 / 月 / 24 — date 22, and
  12月21日 ×0 anywhere in the file. The joined string cannot appear
  in the export by construction.
- P8 key-52 D2 regression guard (BOTH PDFs, PyMuPDF char-level):
  `WTT 홍콩` ×1, `WTT홍콩` ×0, gap **2.37 pt** (T ink ends 463.2 pt,
  홍 starts 465.6 pt) — exactly the build-4/6 value.
- P8 last baseline MEASURED (PDF span origin, not flow cursor):
  min 106.5 pt, max 1968.0 pt — identical to build 6. Font minima
  (PyMuPDF, both PDFs): per-page [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt — identical to
  build 6 and to the core.

## Gates (build 7, all re-run fresh on the final artifacts)

- `run.py` (first agent, `run-build7.log`): TOTAL 150 (A2 44 /
  B1 74 / B2 32; by page P1 10, P2 18, P3 18, P4 18, P5 18, P6 18,
  P7 12, P8 38; by type 單選 67 / 完成句子 54 / 配對 16 /
  完形單選 12 / 寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
  Repro (completion agent, `run-repro7b.log`, scratch copy — note
  `content*.py` hardcode OUT to the edition svg/ dir, so the repro
  wrote into the edition dir): TOTAL 150, same registry; regenerated
  SVGs **byte-identical** to build 7 (deterministic).
- `checks.py` (edition-local, re-run post-render, `checks-build7b.log`,
  RC=0): **PASS** — 8 quotes exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`). The first agent's
  pre-render run (`checks-build7.log`) also PASS.
- `freeze.py baseline` (post-render, `freeze-baseline7b.log`, RC=0):
  **8/8** byte-identical; core SVGs unchanged by the run.
- `freeze.py diff --strict-cjk` vs core-zh-tw (post-render,
  `freeze-diff7b.log`, `freeze-diff7b.json`): rc=1, adjudicated
  **PASS** — TOTAL added CJK characters 5,039, **all Hangul
  syllables** (408 distinct); 54 added Latin strings, all
  Korean-note fragments (LINE, NT$, TSMC, MIRROR, TPBL, HBL,
  INFINITY VISION, VOL.9, P8 key-note prefixes). The 508 CJK
  ideograph occurrences inside added strings are re-segmentation
  artifacts — every one of the 216 distinct ideographs also occurs
  in the core SVGs, so **no new Chinese characters**; the p5
  single-digit flip between the two runs ('1'×2 vs '9'×3, identical
  totals) is the tool's non-deterministic string segmentation, not
  a content change. Identical totals to build 6.
- `p8.py extract --total 150` (post-render, `p8-extract7b.log`, RC=0):
  **150/150**. `p8.py compare` vs core (`p8-compare7b.log`, RC=0):
  **CLEAN**, missing=[], keydiff=[].
- `occlusion_audit.py` (post-render, `occlusion-build7b.log`, RC=0):
  selftest OK, **0 flags**.
- `boxtitle_check.py` (post-render, `boxtitle-build7b.log`, RC=0):
  57 titles, 1587 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**.
- `spill_sweep.py` (post-render, `spill-build7b.log`, RC=0):
  42 boxes, 214 candidates, **0 SPILL**, 214 OBSERVE
  (adjudicated non-spill).
- Print vs web: `pdftotext -layout` **byte-identical** (98,932 bytes
  each). Raw (non-layout) extraction was not re-checked; build-6
  note on the CairoSVG-vs-reportlab ordering artifact still stands.

## Self-proofread (build 7)

`proofread-fix7-dec08.md` — **0 issues**. All 8 cards viewed from
the build-7 render (P1–P8: in frame, no overflow, no overlap, no
footer intrusion); P7 teaser renders 冬至12月22日; P5 cascade dates
intact (福袋 12月9日開賣, 孤獨搖滾 11月13日起); P2 weather box
still （待補） (TO-FILL, pending CWA forecast — unchanged).
Independent proofread round 3 is the coordinator's separate dispatch
(SOP §8) — this fix round does NOT self-certify FINAL.

## Render-lock notes (build 7)

- First agent's driver (`fix-render7.sh`) waited
  ~20 min through followup-fix-zh-tw-fr (pid 47736) / es-ja-w51 /
  fix-zh-tw-nl-dongzhi / cascade-zh-tw-pt holders, 5 s tight poll,
  never touched another holder's lock; killed by the runtime restart
  drain at 09:45 UTC before claiming. Its driver log
  (`render-driver7.log`) ends 09:44:56Z.
- Completion agent's driver (`fix-render7b.sh`, pid 4430, 3600 s
  wait cap): waited through fanout-it-zh-tw / w51-fix-zh-tw-ja /
  cascade-zh-tw-pt / fix-es-de-spill / fix-es-pt-r2 holders; lock
  claimed **09:59:20Z**, memory available **1,681 MB** at claim
  (≥500 MB gate); render.py RC=0, webpdf.py RC=0 (WROTE 2,397,629
  bytes, 54,032 text bytes), export RC=0; released ~10:03Z after
  render + webpdf + export + verification. Never touched another
  holder's lock; the stale-lock exception was never needed (every
  holder PID verified alive while waiting).

## Scratch contents (build 7)

First agent: `fix-render7.sh`, `render-driver7.log`,
`run-build7.log`, `checks-build7.log`, `gates7.sh`,
`freeze-baseline7/`, `freeze-baseline7.log`, `freeze-diff7.log`,
`freeze-diff7.json`, `p8-extract7.log`, `p8-compare7.log`,
`occlusion-build7.log`, `boxtitle-build7.log`, `spill-build7.log`,
`svg-hashes-build6.txt`, `svg-hashes-build7.txt`.
Completion agent: `fix-render7b.sh`, `render-driver7b.log`,
`render-build7b.log`, `webpdf-build7b.log`, `export-build7b.log`,
`shas-build7b.txt`, `svg-hashes-after-render7b.txt`,
`gates7b.sh`, `gates7b.out`, `checks-build7b.log`,
`freeze-baseline7b/`, `freeze-baseline7b.log`, `freeze-diff7b.log`,
`freeze-diff7b.json`, `p8-extract7b.log`, `p8-compare7b.log`,
`occlusion-build7b.log`, `boxtitle-build7b.log`,
`spill-build7b.log`, `verify7b.sh`, `verify7b.out`,
`verify7b.log`, `print7b.txt`, `web7b.txt`, `run-repro7b.log`,
`repro7b.out`, `svg-hashes-repro7b.txt`,
`svg-hashes-after-repro7b.txt`, `repro7b/` (scratch copy of the
build sources used for the run.py repro), this `FIX-LOG.md`
(appended). `print7.txt`/`web7.txt` (first agent's, never written —
the render never ran) do not exist; the completion run's extracts
are `print7b.txt`/`web7b.txt`.

## BUILD 8 — cascade: Hi-Life 福袋 12月1日 + spoonbill 四分之一 (2026-12-08, fix agent cascade-zh-tw-ko-dec08)

Two core-inherited defects ported from core build 9 (FINAL, independent
round 6, 0 issues). Fixed in-edition only; the core was never touched.
No commit / push made. No other edition touched.

### Fix 1 — Hi-Life 福袋 on-sale date: 12月9日 → 12月1日

Defect: the article said 「萊爾富2027羊年福袋12月9日開賣」. Dec 9 is
the 發財卡 (NT$100) on-sale date, not the 福袋's. Verified facts
(applealmond.com table: 福袋 NT$249, 12/1 開賣; 發財卡 NT$100, 12/9;
CTEE 2026-12-03; vocus unboxing; Dcard — registration from Dec 9).
Changes (3 locations, `content56.py`):

1. `:32` para: 「萊爾富2027羊年福袋12月9日開賣」 → 「12月1日開賣」.
2. `:34` Korean gloss: 「12월 9일 판매 시작」 → 「12월 1일 판매 시작」
   (P5 cascade lesson: native-language notes must match the corrected
   text).
3. `:123` fiche: 「開賣：12月9日，一袋249元」 → 「開賣：12月1日，一袋249元」.

NOT changed: `:33` registration 「序號登錄12月9日到2027年2月17日」,
the Feb 19 draw, or the WTT finals Dec 9–13 (`content34.py:160` —
a different fact).

### Fix 2 — Spoonbill fraction: 三分之一 → 四分之一 (2026 census)

Defect: the article said 「全球約三分之一的黑面琵鷺選擇在台南過冬」.
Wrong against the 2026 census; 三分之一 is the superseded 2025 figure
(Tainan 2,439 / global 7,081 = 34.4%). 2026 census (HKBWS, released
Mar 20, 2026): global 7,746, Taiwan 4,719, Tainan 2,034 →
2,034 ÷ 7,746 = 26.3% ≈ 四分之一. (Per core build 9 FIX-LOG; the
coordinator-verified fix is the authority — this agent did not re-fetch
the census sources.) Changes (6 locations):

1. `content56.py:147` para: 「全球約三分之一的黑面琵鷺選擇在台南過冬」
   → 「全球約四分之一的黑面琵鷺選擇在台南過冬」.
2. `content56.py:149` Korean gloss: 「전 세계 저어새의 약 3분의 1이
   타이난에서 겨울을 난다」 → 「약 4분의 1」.
3. `content56.py:190` B2 單選 (ex. 90): key `"B"` → `"C"`; note
   「전 세계 저어새의 약 3분의 1이…」 → 「약 4분의 1」.
4. `content56.py:210` B2 完成句子 (ex. 97): key `"三分之一"` →
   `"四分之一"`; note likewise 3분의 1 → 4분의 1.
5. `content56.py:231` fiche: 「黑琵：全球約三分之一在台南過冬」 →
   「黑琵：全球約四分之一在台南過冬」.
6. `content8.py:49` P8 B2 單選 (ex. 128): key `"B"` → `"C"`; note
   3분의 1 → 4분의 1.

NOT changed: the distractor option B. 三分之一 in the two MCQ stems
(`content56.py:191`, `content8.py:50`) — options stay as-is. After the
fix, 「三分之一」 is 0× in article/gloss/fiche/keys/answers; the only
remaining occurrences are those two distractor options (print text 2×).
Side effect: MCQ key balance A 27 / B 27 / C 25 → **A 27 / B 25 / C 27**.

### 冬至 stays fixed (no regression)

`content7.py:141` untouched: 「冬至12月22日」 ×1 in print/web text,
「冬至12月21日」 ×0 everywhere (source, SVG, PDF text, export —
export stores it per-character: 下週：冬至 / 12 / 月 / 22 / 日, same
as build 7). 「平安夜8年最大滿月12月24日」 ×1, untouched.

### Gates (build 8, all re-run fresh on the final artifacts)

- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py: PASS — all 8 P7 quotes exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6
  `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- freeze.py baseline: 8/8 SVGs byte-identical; core SVGs unchanged by
  the run. freeze.py diff --strict-cjk vs core build 9: rc=1,
  adjudicated PASS — TOTAL added CJK 5,039, all Hangul, 408 distinct
  (top: 이 217, 다 185, 일 182); TOTAL added Latin strings 54
  (Korean-note fragments: LINE, NT$, TSMC, MIRROR, TPBL, HBL, INFINITY
  VISION, VOL.9, P8 key-note prefixes) — totals identical to build 7.
- SVG diff vs build 7: only p5, p6, p8 changed; p1–p4, p7
  byte-identical.
- p8.py extract: 150/150. p8.py compare vs core build 9: CLEAN,
  missing=[], keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags. boxtitle_check.py:
  57 titles, 1587 body lines, 0 DEFECT, 0 OBSERVE.
  spill_sweep.py: 42 boxes, 214 candidates, 0 SPILL, 214 OBSERVE
  (adjudicated non-spill).
- SVG text-layer counts (per-character-joined): p5 「12月1日開賣」 ×1,
  「12月9日開賣」 ×0, 「12월 1일 판매 시작」 ×1, registration ×1,
  draw ×1, fiche 「開賣：12月1日」 ×1; p6 「四分之一」 ×3 (para, MCQ
  option C, fiche), 「三分之一」 ×1 (distractor), 「4분의 1」 ×1
  (gloss), 「3분의 1」 ×0; p8 「四分之一」 ×2 (MCQ option C,
  key 97), 「三分之一」 ×1 (distractor), 「4분의 1」 ×3 (keys 90, 97,
  128), 「3분의 1」 ×0; p7 「冬至12月22日」 ×1, 「冬至12月21日」 ×0.

### Builds and artifacts

- Print PDF `Lucerna-VOL8-zh-tw-ko.pdf`: 13,537,320 bytes, SHA-256
  `498349ab060f17f96e3d84971c00e18afcce08aecbcf1bdacda906683f362a5b`
  (build 7 was 13,537,387 B, `7ddbf720…`).
- Web PDF `Lucerna-VOL8-zh-tw-ko-web.pdf`: 2,397,567 bytes, SHA-256
  `95635f81a3f83ad8a123ff22b8bcb8a78128120d7680fe3de1d73ab9f359b69b`
  (build 7 was 2,397,629 B, `fe7c59ca…`).
- Text export `2026-w51-zh-tw-ko.text.md`: 61,943 bytes, SHA-256
  `4b703eddd0977370758bb439bc0a95c81d20c7e397bc47d8744556a0cac7e996`
  (build 7 was `206efd9a…`, same byte size — the changed strings are
  stored per-character in the SVG, so the export lists the nodes in
  order: 萊爾富 / 2027 / 羊年福袋 / 12 / 月 / 1 / 日開賣;
  下週：冬至 / 12 / 月 / 22 / 日).
  ABSTRACT.txt: 303 bytes, SHA-256
  `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08`
  — unchanged.
- SVG hashes (build 8): p1 `daa737b1bab475f9ec63acca80a97f3d8394aa7b69fb562f3bad7799e97971d7`,
  p2 `6e1f34d2628fc1428906f8ec0c2d658c4defcb4897f828aa31f4c211b4254119`,
  p3 `8e09223b35f7e7d792d201c2f82326d8e82c7da6800c439e8d70f2d85a7dfc76`,
  p4 `13a79f95463bd2d05c02de2f05ef9461682bff20fc80b3b4399712095411fd11`,
  p5 `3e5998d52806f67d9e77cf5de98270a3c13ad9cd7a616f5602b45fe6d29c09af`,
  p6 `b40e5491da10e6edff94b80d52709d122b348aa7787ad03fe9b2d6d759f7164a`,
  p7 `17badd9be59b88826b358ddc4356434f345b38f8f98d64240492a70d1ce5fb26`,
  p8 `8514ca9128674848d54d9e52c04ff1ee1417f2b1f5abb88fe72f860e48e00818`.

### Verification in print

- Print/web pdftotext `-layout` byte-identical (98,932 bytes each).
  Print-text counts: 「12月1日開賣」 ×1 (article; the fiche reads
  「開賣：12月1日」), 「12月9日開賣」 ×0; 「四分之一」 ×5,
  「三分之一」 ×2 (both MCQ distractors); Korean 「4분의 1」 ×4,
  「3분의 1」 ×0; 「冬至12月22日」 ×1, 「冬至12月21日」 ×0;
  「平安夜8年最大滿月12月24日」 ×1; registration
  「序號登錄12月9日到2027年2月17日」 ×1; WTT 「12月9日到13日」 ×1.
  The Korean gloss 「12월 1일 판매 시작」 wraps across two lines in
  the -layout dump (「…12월 1」 / 「일 판매 시작…」) — date intact.
- P8 last baseline MEASURED (PyMuPDF span origins, print PDF):
  min 106.5 pt, max 1968.0 pt — identical to build 7. Font minima
  per page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt,
  0 spans below 9.75 pt — identical to build 7 and the core.
- P8 key-52 D2 guard re-verified in BOTH PDFs (char-level, spans'
  `chars` — this fitz version stores chars on spans, not lines;
  `verify8.sh` was corrected for that): T ink ends 463.2 pt,
  홍 starts 465.6 pt, **gap 2.37 pt, space glyph present** — exactly
  the build-6/7 value. `WTT 홍콩` ×2, `WTT홍콩` ×0. P8 SVG `홍콩`
  x = 620.8, unchanged.

### Self-proofread (build 8)

`proofread-cascade-build8-dec08.md` — **0 issues** (changed pages read
in the rendered print text: P5 福袋 article/fiche/exercises, P6
spoonbill article/gloss/fiche/exercises, P8 spoonbill MCQ + keys 90/97/
128, P7 preview line; counts above). Independent re-proof is the
coordinator's separate dispatch (SOP §8) — this fix round does NOT
self-certify FINAL.

### Render-lock notes (build 8)

Driver `fix-render8.sh` in the scratch dir (sleeper pid 63440 in
`owner.txt`, 5 s tight poll, 3600 s cap). Waited ~10 min through
cascade-zh-tw-it-dec08 / es-zh-tw-stranger-fix-dec08 /
cascade-zh-tw-pt-b6-dec08 / es-ja-w51-fix7-stranger /
cascade-zh-tw-nl-dec08 / fix-es-pt-stranger2-dec08 /
es-ru-fix-stranger-dec08 / es-zh-tw-stranger-fix-dec08 holders, never
touched another holder's lock; the stale-lock exception was never
needed (every holder PID verified alive while waiting). Lock claimed
**11:36:38Z**, memory available **1,658 MB** at claim (≥500 MB gate);
render.py RC=0, webpdf.py RC=0 (WROTE 2,397,567 bytes, 54,032 text
bytes), export RC=0; released ~11:39Z after render + webpdf + export
+ verification (owner.txt matched the sleeper pid).

### Scratch contents (build 8)

Scratch dir:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-ko-dec08/`
— `fix_build8.py` (9 line-targeted, count-asserted edits),
`svg-build7.sha256`, build-7 SVG copies, `run-build8.log`,
`checks-build8.log`, `freeze-baseline8/`, `freeze-baseline8.log`,
`freeze-diff8.json`, `freeze-diff8.log`, `p8-extract8.log`,
`p8-compare8.log`, `occlusion-build8.log`, `boxtitle-build8.log`,
`spill-build8.log`, `svg-build8.sha256`, `fix-render8.sh`,
`render-driver8.log`, `render-build8.log`, `webpdf-build8.log`,
`export-build8.log`, `shas-build8.txt`,
`svg-hashes-after-render8.txt`, `print8.txt`, `web8.txt`,
`verify8.sh`, `verify8.log`, this `FIX-LOG.md` (appended).

## BUILD 9 — cascade: Hi-Life 10-share mechanism split (2026-12-08, fix agent cascade-fix-zh-tw-ko-10share-dec08)

Core-inherited defect ported from core build 9, fixed following core
build 10 (FINAL, independent round-8, 0 issues). Fixed in-edition only;
the core was never touched. No commit / push made. No other edition
touched.

### Fix — Hi-Life 10-share prize mechanism conflated with the registration draw

Defect: the edition said the serial-number registration draw covers
BOTH prizes — para :32 「登錄序號可以抽台積電股票1張（2名，約231萬元）
及10股（300名）」, gloss :34 likewise with 「2027年2月19日開獎」
attached to both, fiche :125–127 「頭獎：台積電股票1張，2名」 /
「二獎：台積電10股，300名」 / 「開獎：2027年2月19日」.

Truth (re-verified first-hand by this agent against
applealmond.com/posts/334947, crawled 2026-12-08 12:45 UTC; CTEE
2026-12-03 per core build 10 FIX-LOG, not re-fetched): TWO separate
mechanisms. 第一重 登錄序號抽大獎 = 台積電股票1張 (1,000股) ×2名 +
現金10,000元 ×20名, registration Dec 9–Feb 17, 2027, drawn Feb 19,
2027 15:00. 第二重 開卡立即抽 = 台積電股票10股 ×300名 (+ iPhone 18
Pro, 北海道機票, 黃金, 商品卡), revealed at card opening, NO
registration needed, unrelated to the Feb 19 draw. applealmond L42:
「抽獎分為「序號登錄抽大獎」及「開卡立即抽」兩種方式」; L56:
「這兩項大獎都必須在指定期限內完成抽獎序號登錄，並等到 2027 年
2 月 19 日統一抽出」; L76: 「與登錄序號抽出的整張台積電股票是不同獎項」;
L306 Q3: 「登錄抽獎的台積電股票大獎為每人 1 張（1,000 股），共 2 名；
開卡立即抽則有台積電股票 10 股，共 300 名」.

Changes (`content56.py`, 6 edits, mirror of core build 10):

1. `:32` para (core build 10 verbatim): 「登錄序號抽台積電股票1張（2名，
   約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽
   台積電股票10股（300名），當場揭曉。」
2. `:34` Korean gloss, same split: 「라이프마트 2027년 양의 해 럭키백은
   12월 1일 판매 시작, 한 봉지 NT$249, 한정 10만 봉지. 일련번호 등록 시
   TSMC 주식 1주(2명)와 현금 NT$10,000(20명) 추첨, 2027년 2월 19일
   추첨한다; 카드 개봉 즉시 TSMC 주식 10주(300명) 추첨.」 Cash as
   NT$10,000 (KIT §2 convention: NT$ never 원 for NT$).
3. Fiche: new line 「現金獎：1萬元，20名」 between 頭獎 and 二獎;
   二獎 → 「二獎：台積電10股，300名，開卡立即抽」.
4. Fiche: 「開獎：2027年2月19日」 → 「登錄抽開獎：2027年2月19日」.
   The Feb 19 line now attaches to the registration prizes only.
5. Fiche box height 470 → 570 (`content56.py:119`), as core build 10
   measured (two added fiche lines; spill_sweep 0 SPILL). Wording NOT
   shortened to fit.
6. Korean fiche line unchanged: 「럭키백: NT$249, 10만 봉지. 1등: TSMC
   주식 1주(2명). 추첨은 2027년 2월 19일.」 — names only the top prize
   and its Feb 19 draw, stays true (same call as core build 10 for its
   English fiche line).

NOT changed: `:33` registration 「序號登錄12月9日到2027年2月17日，
2027年2月19日開獎」; ex. 70 (registry) 「福袋頭獎是什麼？」 key C
台積電股票1張 (頭獎 is still 1張); ex. 76 「福袋2027年___開獎。」 key
2月19日 (registration draw date); the other instant-draw prizes
(iPhone 18 Pro, 北海道機票, 黃金, 商品卡) NOT added (minimal split per
core build 10; the edition never claimed them). Exercise impact: NO key
changed. The ex. 70 distractor A. 10股台積電 stays valid (a real instant
prize, just not the 頭獎); distractor B. 10萬元 stays valid (cash prize
is 1萬元, not 10萬元, and not the 頭獎).

P5 cascade lesson (whole-edition grep for 10股 / 10주 / 2月19日 /
2월 19일 / 현금 / 개봉 / 登錄序號 / 일련번호): the only Korean notes
touching the mechanism are the fixed `:34` gloss, the correct ex. 76
note (「럭키백은 2027년 2월 19일에 추첨한다」), the fiche Korean line
(top prize + Feb 19 only, true), and ex. 70's note (「럭키백 1등은 TSMC
주식 1주다」). P8 Korean key notes about 福袋 state only the NT$249
price. No stale wording left in any native-language note.

### Record correction — P8 spoonbill MCQ is ex. 128, NOT ex. 122

Documentation error only (flagged by independent round-3 proofread §0):
the "122" label in FIX-LOG §BUILD 8, KIT §3.4/§5/§6, and the build-8
self-proofread is wrong. Ex. 122 is the Monet ticket-price MCQ
(「莫內展全票幾元？」, key C, unchanged since build 6); the spoonbill
P8 MCQ is registry ex. 128. Fixed 3 spots in FIX-LOG §BUILD 8, 3 spots
in WEEKLY-KIT.md, 2 spots in `proofread-cascade-build8-dec08.md`
(count-asserted replacements in `fix_labels9.py`). The independent
round-3 proofread was NOT edited — it is the record that documented the
mislabel. The edition itself was correct everywhere; only the fix
record's number was wrong.

### Earlier core fixes intact (no regression)

- 冬至 Dec 22 (`content7.py:141` untouched): 「冬至12月22日」 ×1 in
  print/web text, 「冬至12月21日」 ×0 everywhere. 「平安夜8年最大滿月
  12月24日」 ×1, untouched.
- Hi-Life 福袋 Dec 1: 「12月1日開賣」 ×1, 「12月9日開賣」 ×0. Remaining
  「12月9日」 only registration Dec 9–Feb 17 + WTT finals Dec 9–13.
- Spoonbill 四分之一: 「四分之一」 ×5, 「三分之一」 ×2 (both MCQ B
  distractors). Korean 「4분의 1」 in gloss + keys 90/97/128.
- MCQ key balance (registry recount, 79 MCQs): **A 27 / B 25 / C 27** —
  unchanged from build 8; KIT §5 already said this and needed no fix.

### Gates (build 9, all re-run fresh on the final artifacts)

- run.py: TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 /
  寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py: PASS — all 8 P7 quotes exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6
  `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- freeze.py baseline: 8/8 SVGs byte-identical; core SVGs unchanged by
  the run. freeze.py diff --strict-cjk vs core build 10: rc=1,
  adjudicated PASS — TOTAL added CJK 5,052, all Hangul, 408 distinct,
  0 non-Hangul (top: 이 217, 다 185, 일 182); TOTAL added Latin
  strings 56 (Korean-note fragments). Delta vs build 8 (+13 CJK, +2
  Latin) is exactly the new gloss words (현금/개봉/즉시/추첨/명/주/식/
  카드 + NT$10,000 + one more TSMC) — no other page moved.
- SVG diff vs build 8: only p5 changed (`3e5998d5…` →
  `c688b166…`); p1–p4, p6–p8 byte-identical.
- p8.py extract: 150/150. p8.py compare vs core build 10: CLEAN,
  missing=[], keydiff=[].
- occlusion_audit.py: selftest OK, 0 flags. boxtitle_check.py:
  57 titles, 1605 body lines, 0 DEFECT, 0 OBSERVE.
  spill_sweep.py: 42 boxes, 212 candidates, 0 SPILL, 212 OBSERVE
  (adjudicated non-spill).
- SVG text-layer counts (per-character-joined): p5 new para verbatim ×1,
  「現金獎：1萬元，20名」 ×1, 「二獎：台積電10股，300名，開卡立即抽」 ×1,
  「登錄抽開獎：2027年2月19日」 ×1, 「及10股」 ×0, 「12月1日開賣」 ×1,
  「12月9日開賣」 ×0; Korean 「현금」「개봉」「즉시」「NT$10,000」 ×1 each.

### Builds and artifacts

- Print PDF `Lucerna-VOL8-zh-tw-ko.pdf`: 13,539,217 bytes, SHA-256
  `e4c738310ccb153dfa9028d0ade9cf433303d4b11a56b8ff9a5bea976a28ce91`
  (build 8 was 13,537,320 B, `498349ab…`).
- Web PDF `Lucerna-VOL8-zh-tw-ko-web.pdf`: 2,401,448 bytes, SHA-256
  `985bdbca6f45e8041099ec972ad5f8ebc9d1fe8e7bba3b3f4b2b434598ba399d`
  (build 8 was 2,397,567 B, `95635f81…`).
- Text export `2026-w51-zh-tw-ko.text.md`: 62,203 bytes, SHA-256
  `3d53924256e1562737a05c289dc27e36764204a4ec654ff9b5b0fd083ed0a1ca`
  (build 8 was `4b703edd…`, 61,943 B — diff is exactly the para/gloss
  rewrap + the new 現金獎 fiche line).
  ABSTRACT.txt: 303 bytes, SHA-256
  `963c73927dbd9820c4fc221eda273264ecb8bbaa9baca527091802dec7b17c08`
  — unchanged.
- SVG hashes (build 9): p1 `daa737b1bab475f9ec63acca80a97f3d8394aa7b69fb562f3bad7799e97971d7`,
  p2 `6e1f34d2628fc1428906f8ec0c2d658c4defcb4897f828aa31f4c211b4254119`,
  p3 `8e09223b35f7e7d792d201c2f82326d8e82c7da6800c439e8d70f2d85a7dfc76`,
  p4 `13a79f95463bd2d05c02de2f05ef9461682bff20fc80b3b4399712095411fd11`,
  p5 `c688b16651771bdeb0d3107dd7daff985119a1965db487e96785de62bc047ae6`,
  p6 `b40e5491da10e6edff94b80d52709d122b348aa7787ad03fe9b2d6d759f7164a`,
  p7 `17badd9be59b88826b358ddc4356434f345b38f8f98d64240492a70d1ce5fb26`,
  p8 `8514ca9128674848d54d9e52c04ff1ee1417f2b1f5abb88fe72f860e48e00818`.

### Verification in print

- Print/web pdftotext `-layout` byte-identical (99,156 bytes each;
  build 8 was 98,932 — +224 from the longer fiche/gloss). Print-text
  counts: new para reads in full across wrapped lines; 「開卡立即抽
  台積電股票10股」 ×1, 「登錄抽開獎：2027年2月19日」 ×1 (bare
  「開獎：2027年2月19日」 only as its substring), 「及10股」 ×0;
  「12月1日開賣」 ×1, 「12月9日開賣」 ×0; 「四分之一」 ×5,
  「三分之一」 ×2 (both MCQ distractors); 「冬至12月22日」 ×1,
  「冬至12月21日」 ×0; 「平安夜8年最大滿月12月24日」 ×1; registration
  「序號登錄12月9日到2027年2月17日」 ×1; WTT 「12月9日到13日」 ×1.
- P8 last baseline MEASURED (PyMuPDF span origins, both PDFs
  identical): lowest key-content baseline 1917.5 pt (key 117's note,
  3rd column, 9.75 pt) — identical to build 7/8 and to round-2/round-3
  independent measurements. Footer rule 1947.0 pt, footer text 1968.0
  pt — 29.5 pt clear. Font minima per page [12.0, 11.62, 11.62, 11.62,
  11.62, 12.75, 11.62, 9.75] pt, 0 spans below 9.75 pt — identical to
  build 8 and to the core.
- P8 key-52 D2 guard re-verified in BOTH PDFs (rawdict chars): T ink
  ends 463.2 pt, 홍 starts 465.6 pt, **gap 2.37 pt, space glyph present**
  — exactly the build-6/7/8 value. `WTT 홍콩` ×2, `WTT홍콩` ×0. D2 scan:
  no `T홍` anywhere; all Latin↔Hangul abutments are the known legitimate
  ones.
- Cards: all 8 viewed in full — p1-front, p2-life, p3-culture, p4-sport,
  p5-youth, p6-deep, p7-lang, p8-test — all in frame, no overflow, no
  overlap, no footer contact. P5 shows the split para/gloss/fiche with
  the 現金獎 line and the enlarged fiche box containing the Korean line.

### Self-proofread (build 9)

`proofread-round4-self.md` — **0 issues** (changed page read in the
rendered print text: P5 福袋 article/gloss/fiche, P6 spoonbill
article/gloss/fiche/exercises, P8 spoonbill MCQ + keys 90/97/128, P7
preview line; counts above). Independent re-proof is the coordinator's
separate dispatch (SOP §8) — this fix round does NOT self-certify FINAL.

### Render-lock notes (build 9)

Driver `fix-render9.sh` in the scratch dir (sleeper pid 38534 in
`owner.txt`, 5 s tight poll, 3600 s cap). Waited ~2.5 min for the
fix-zh-tw-ru-10share-dec08 holder (pid 36796, sleep 3600); at 12:56:07Z
the holder pid was verified dead and the lock removed only after
re-reading owner.txt in the same command (stale-lock exception, per the
rule); never touched a live holder's lock. Lock claimed **12:56:08Z**,
memory available **1,293 MB** at claim (≥500 MB gate); render.py RC=0,
webpdf.py RC=0 (WROTE 2,401,448 bytes, 54,251 text bytes), export RC=0;
released 12:58:12Z after render + webpdf + export + verification
(owner.txt matched the sleeper pid).

### Scratch contents (build 9)

Scratch dir:
`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-ko-10share-dec08/`
— `fix_build9.py` (6 line-targeted, count-asserted edits),
`fix_labels9.py` (122→128 label corrections),
`svg-build8.sha256`, build-8 SVG copies + PDFs + text.md + ABSTRACT in
`build8/`, `run-build9.log`, `checks-build9.log`,
`freeze-baseline9/`, `freeze-baseline9.log`, `freeze-diff9.json`,
`freeze-diff9.log`, `p8-extract9.log`, `p8-compare9.log`,
`occlusion-build9.log`, `boxtitle-build9.log`, `spill-build9.log`,
`svg-build9-pre.log`, `keybalance9.log`, `fix-render9.sh`,
`render-driver9.log`, `render-build9.log`, `webpdf-build9.log`,
`export-build9.log`, `shas-build9.txt`, `svg-build9.sha256`,
`memory-build9.txt`, `print9.txt`, `web9.txt`, `verify9.sh`,
`verify9.log`, this `FIX-LOG.md` (appended).
