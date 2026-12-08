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
