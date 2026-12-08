# FIX-LOG — W51 zh-tw-de cascade (VOL.8), cascade build 7

- Date: 2026-12-07. Fix agent: cascade-zh-tw-de-dec07 (subagent, parent orchestrator).
- Source: core-zh-tw FINAL (build 7, round-4 independent proofread FINAL, 0 issues).
  Two core fixes cascaded to this edition; nothing else changed.
- Method: `diff core-zh-tw/content56.py content56.py` + `diff
  core-zh-tw/content34.py content34.py` — outside the two fixes, all
  differences are the expected EN→DE explanation layer. No other file
  touched; `svglib.py` untouched (no D2 patch here, core's not copied over).
- No commit / push made. Core directory untouched (freeze baseline re-hashed
  core SVGs before and after: unchanged).

## Pre-edit check (step 3) — no exercise key/stem depends on the fixes

- Bocchi / Leslie / lucky-bag dates: P5 keys are 周杰倫 / 窮 / 芙莉蓮 /
  900 / 249 / 2月19日; match items cite Frieren 11月24日 only; P7/P8
  lucky-bag keys use 249 / 231 / 100,000 only. No key or stem uses
  11月13日, 12月4日 (Bocchi), 12月13日, 2027年1月4日 (Leslie),
  12月1日 / 12月9日 (lucky bag).
- Monet caption year 1906: appears only in the caption (content34.py:96-97).
  Ex. 66 key is 「睡蓮」; its note 「莫內《睡蓮》在富邦美術館展出。」
  (DE: "Monets 《睡蓮》 ist im Fubon Art Museum zu sehen.") stays true —
  the Toledo *Water Lilies* IS exhibited at Fubon — and is untouched.
- Core build-5 fixes (ex. 114 key A, ex. 134 key 20) were already present in
  this edition; verified, not re-applied.

## Fix (a) — P5 dates (content56.py, 7 spots)

| Item | Old | New |
|---|---|---|
| Bocchi 動畫展, para L28 | 《孤獨搖滾！》動畫展12月4日起在啟德雙子匯 | 《孤獨搖滾！》動畫展11月13日起在啟德雙子匯 |
| Bocchi 動畫展, gloss L30 | die Bocchi-the-Rock!-Ausstellung ab 4. Dez. in Kai Tak | die Bocchi-the-Rock!-Ausstellung ab 13. Nov. in Kai Tak |
| Bocchi 動畫展, 動漫展小檔 L114 | 孤獨搖滾：12月4日起，啟德雙子匯 | 孤獨搖滾：11月13日起，啟德雙子匯 |
| 張國榮展, para L29 | 張國榮紀念展「風華70・設計共鳴」展到12月13日 | 張國榮紀念展「風華70・設計共鳴」展到2027年1月4日 |
| 萊爾富福袋, para L32 | 萊爾富2027羊年福袋12月1日開賣 | 萊爾富2027羊年福袋12月9日開賣 |
| 萊爾富福袋, gloss L34 | sind seit 1. Dez. im Verkauf | sind seit 9. Dez. im Verkauf |
| 萊爾富福袋, 福袋小檔 L123 | 開賣：12月1日，一袋249元 | 開賣：12月9日，一袋249元 |

- Untouched on purpose: DoReMi 展 12月4日起 (L28, L113); 工展會
  12月12日; 大館聖誕樹 12月1日到2027年1月3日; 序號登錄 12月9日 /
  2027年2月19日開獎 (already consistent with the fix).
- Residual grep (whole edition, all files): Bocchi 12月4日 / 福袋 12月1日 /
  「展到12月13日」 / "seit 1. Dez." / "ab 4. Dez. in Kai Tak" — 0 hits.

## Fix (b) — P3 Monet caption (content34.py:96-97)

- Old: 「莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。」
  / "Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)"
- New: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"
- Residual grep: 「真跡正在富邦美術館展出」 — 0 hits in the whole edition.

## Re-render + re-verify (cascade build 7)

- `run.py` ran ONLY in the scratch copy
  (`hidden_files/w51/scratch-cascade-zh-tw-de-dec07/ed/`, OUT repointed
  there). Edition SVGs re-hashed after the run: all 8 identical to KIT §5
  build-6 values — the scratch run wrote nothing into the edition.
  TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38;
  by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1);
  zero FLOW OVERFLOW / HEAD TOO WIDE.
- SVG text-node diff (scratch vs edition): only p3 + p5 differ, and only in
  the caption / date lines above (reflow fragments of the same lines).
  Only `svg/p3-culture.svg` and `svg/p5-youth.svg` copied back.
  New SVG hashes: p3 `6d585b4284eb00a836f591b17c4798a78c586f419cb3e3b6a7f209ab6265a8dd`,
  p5 `2310801a2ec9ecb0e85350f4cbec6a314c9cbceef2cc8759026a11e6893527c3`;
  p1/p2/p4/p6/p7/p8 byte-identical to build 6.
- `checks.py`: PASS — 8 phrases exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- `freeze.py baseline` (core): 8/8 SVGs byte-identical, core untouched.
- `p8.py extract --total 150`: 150/150. `p8.py compare` vs core: CLEAN
  (missing=[] extra=0 keydiff=[]).
- `occlusion_audit.py`: selftest OK, 0 flags.
- `boxtitle_check.py`: 49 titles, 803 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- `spill_sweep.py`: 42 boxes, 159 candidates, 0 SPILL, 159 OBSERVE.
- Render (lock 19:43:22–19:47:42Z, agent `cascade-zh-tw-de-dec07`, memory
  available 2105 MB): `render.py` rc=0, `webpdf.py` rc=0,
  `export_zhtw_textmd.py` rc=0; lock released immediately after.
  Lock wait history: 120 s polling starved for ~22 min while the lock
  churned through 6 holders (fanout-ru-pt → ru-en → ja-en → cascade-zh-tw-ru
  → cascade-ru-it → fanout-ru-ko); switched to 5 s tight polling per the
  AGENTS.md 2026-11-17 lesson (2-min polling repeatedly failing). A runtime
  restart killed the first 5 s waiter before it acquired; restarted, then
  acquired. No other holder's lock was ever touched; the v1 waiter was
  killed with SIGKILL so its EXIT trap could not remove another holder's
  owner.txt.
- Print PDF `Lucerna-VOL8-zh-tw-de.pdf`: 12,079,963 bytes, SHA-256
  `28b525822a0c7c54f61a70743b8e8117c6e5cd2e1a0eaf3e03fda437e7faf7fe`.
- Web PDF `Lucerna-VOL8-zh-tw-de-web.pdf`: 2,192,020 bytes, SHA-256
  `272d86573900edca96eba373dd39042bd5f12dd5dd444f2949c3830240802b30`.
- Text export `2026-w51-zh-tw-de.text.md`: 55,443 bytes, SHA-256
  `2411f13f2e9edaff6deed81b13e46c9134658b3af489bb6b74e7f75f1bb2bf84`.
- Both PDFs: 8 pages; pdftotext `-layout` byte-identical between print and
  web (109,568 bytes each). Raw-mode extraction differs only in blank-line
  placement / top-strip token order (same as the core build-6 precedent).
- Text verification (SVG text layer + print + web + .text.md): all new
  strings present; all old strings 0 residual; protected strings intact
  (DoReMi 12月4日, 大館 12月1日, 工展會 12月12日, 2月19日開獎,
  ex. 66 note). One note: pdftotext raw mode interleaves columns, so the
  「大館12米高聖誕樹12月1日」 sentence reads split there — it is intact in
  the SVG layer and in the .text.md export.
- P8 baseline measured on the rendered card (NOT the flow cursor): last ink
  row px 2544 of 2700 = 2412 pt, inside the 2560 line. The bottom crop shows
  keys 27–150 complete with the footer clear below.
- Visual check: all 8 cards viewed at full size — P3 new caption in place
  under the Monet image, P5 all three date fixes in place (article, glosses,
  both fiches); no overflow, overlap, cut-off text, or occlusion on any page.
  P2 weather box TO-FILL unchanged (known open item, same as core).

## Old → new file SHAs

| File | Old (build 6) | New (cascade build 7) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print, 12,077,455 → 12,079,963 B) | `42777329304b977143a5a508bbed427398373c0ab1694472a208f258668f69d6` | `28b525822a0c7c54f61a70743b8e8117c6e5cd2e1a0eaf3e03fda437e7faf7fe` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (2,188,968 → 2,192,020 B) | `1dc5f2712f5b41a4ebb104a235fae77956bbc05676831c8309f97f60b454d438` | `272d86573900edca96eba373dd39042bd5f12dd5dd444f2949c3830240802b30` |
| `2026-w51-zh-tw-de.text.md` (55,394 → 55,443 B) | `ceaf92945493af882a408636fa7d8dc4db811ae30fdca2f1f1f948266687d93c` | `2411f13f2e9edaff6deed81b13e46c9134658b3af489bb6b74e7f75f1bb2bf84` |
| `svg/p3-culture.svg` | `43ddab669254a97ba29080104cc12ac2357e08c668c8bba0ba2a939398e848c3` | `6d585b4284eb00a836f591b17c4798a78c586f419cb3e3b6a7f209ab6265a8dd` |
| `svg/p5-youth.svg` | `2e53561a1567a0a93a08e2987ab0e536015ea21593967854026d95f71662e3e2` | `2310801a2ec9ecb0e85350f4cbec6a314c9cbceef2cc8759026a11e6893527c3` |

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA
  forecast) unchanged, same as core.
- Logs in `hidden_files/w51/scratch-cascade-zh-tw-de-dec07/`:
  `run-cascade.log`, `checks-cascade.log`, `freeze-cascade.log`,
  `p8-extract-cascade.log`, `p8-compare-cascade.log`,
  `occlusion-cascade.log`, `boxtitle-cascade.log`, `spill-cascade.log`,
  `render-cascade.log`, `p8-bottom.png`, `old-sha.txt`.
