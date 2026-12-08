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

---

# FIX-LOG — W51 zh-tw-de correction (VOL.8), correction build 8

- Date: 2026-12-08. Fix agent: corr-zh-tw-de-dec08 (subagent, parent orchestrator).
- Source: core-zh-tw FINAL (build 9, round-6 independent proofread FINAL,
  0 issues). This edition's build 7 was already LIVE on the remote and
  carried all three defects below (coordinator-verified on disk before
  editing). Three core fixes ported to this edition; nothing else changed.
- Method: `diff` of the fixed core build-9 sources against this edition's
  files + grep of all edition files for each old value. Outside the three
  fixes, all differences are the expected ZH→DE explanation layer. No other
  file touched; core directory untouched (freeze baseline re-hashed core
  SVGs before and after: unchanged).
- No commit / push made. No `lint --write`. No Discord.

## Pre-edit check — no exercise key/stem depends on the fixes (except the fix itself)

- 冬至: P7 teaser only; no key uses 12月21日 / 12月22日.
- Hi-Life: P5/P7/P8 keys use 249 / 231 / 100,000 only (same as cascade
  check). No key or stem uses 12月1日 / 12月9日 (sale date).
- Spoonbill: the two keys that change ARE the fix (content56.py:190 B2
  單選 B→C, content56.py:210 B2 完成句子 三分之一→四分之一,
  content8.py:49 B2 單選 B→C). No OTHER exercise depends on the old
  value: the only other spoonbill refs are the P6 band title (no fraction),
  ex. 完成句子 七股 (hotspot, unaffected), content8.py:26 marathon
  (unaffected). P8 keys regenerate from the registry, so keys 90/128 and
  the fill-in key update automatically.
- Build-7 cascade fixes verified intact BEFORE editing: Bocchi 11月13日
  (content56.py:28, :114), 工展會/張國榮展 2027年1月4日 (:29, :115),
  Monet caption AIC 1906 (content34.py:96-97).

## Fix (a) — 冬至 (content7.py:141)

- Old: 「下週：冬至12月21日、平安夜8年最大滿月12月24日……」
- New: 「下週：冬至12月22日、平安夜8年最大滿月12月24日……」
- Solstice instant 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time
  (CWA, Taipei Astronomical Museum, Hong Kong Observatory).
  No German note carries the date (P7 teaser is Chinese-only; grep for
  Wintersonnenwende: 0 hits).
- Untouched on purpose: 平安夜8年最大滿月12月24日.
- Residual grep (whole edition, all files): 「冬至12月21日」 — 0 hits.

## Fix (b) — Hi-Life 福袋開賣 (content56.py, 3 spots)

| Item | Old | New |
|---|---|---|
| 福袋, para L32 | 萊爾富2027羊年福袋12月9日開賣 | 萊爾富2027羊年福袋12月1日開賣 |
| 福袋, gloss L34 (DE) | sind seit 9. Dez. im Verkauf | sind seit 1. Dez. im Verkauf |
| 福袋小檔 L123 | 開賣：12月9日，一袋249元 | 開賣：12月1日，一袋249元 |

- Facts: applealmond.com table (福袋 249元 12/1 開賣; 發財卡 100元 12/9),
  CTEE 2026-12-03, vocus unboxing, Dcard (registration from Dec 9).
- Untouched on purpose: 序號登錄12月9日到2027年2月17日 /
  2027年2月19日開獎 (L33); WTT香港總決賽12月9日到13日
  (content34.py:160, different fact); 大館聖誕樹12月1日 (L29).
- Residual grep (whole edition, all files): 「12月9日開賣」 /
  "seit 9. Dez." / 「開賣：12月9日」 — 0 hits.

## Fix (c) — 黑面琵鷺 (6 spots)

| Item | Old | New |
|---|---|---|
| Spoonbill, para L147 (content56.py) | 全球約三分之一的黑面琵鷺選擇在台南過冬 | 全球約四分之一的黑面琵鷺選擇在台南過冬 |
| Spoonbill, gloss L149 (DE) | Etwa ein Drittel aller Schwarzgesichtlöffler … | Etwa ein Viertel aller Schwarzgesichtlöffler … |
| B2 單選 L190 (content56.py) | key "B", "Etwa ein Drittel der Löffler überwintert in Tainan." | key "C", "Etwa ein Viertel der Löffler überwintert in Tainan." |
| B2 完成句子 L210 (content56.py) | key "三分之一", "Etwa ein Drittel …" | key "四分之一", "Etwa ein Viertel …" |
| 數字一覽 L231 (content56.py) | 黑琵：全球約三分之一在台南過冬 | 黑琵：全球約四分之一在台南過冬 |
| B2 單選 L49 (content8.py, P8) | key "B", "Etwa ein Drittel der Löffler überwintert in Tainan." | key "C", "Etwa ein Viertel der Löffler überwintert in Tainan." |

- Facts: 2026 census (HKBWS, released Mar 20, 2026): global 7,746,
  Taiwan 4,719, Tainan 2,034 → 26.3% ≈ 四分之一. The 1/3 figure is the
  superseded 2025 census.
- Distractor option B (三分之一) STAYS in both MCQs (content56.py:191
  opts, content8.py:50 question line) — only the keys changed B→C and
  the article/gloss/fiche/statement texts changed to 四分之一 /
  ein Viertel. The exercise statements assert the fact, so they change
  with it (same as the fixed core, whose statements read 四分之一).
- Residual grep (whole edition, all files): "三分之一" / "ein Drittel" —
  2 hits, both the intended distractor option B (content56.py:191,
  content8.py:50). "四分之一" / "ein Viertel" — 5 Chinese + 4 German
  occurrences, all intended.

## Re-render + re-verify (correction build 8)

- `run.py` ran ONLY in the scratch copy
  (`hidden_files/w51/scratch-corr-zh-tw-de-dec08/ed/`, OUT repointed
  there). Edition SVGs re-hashed after the run: p1–p4 byte-identical to
  build 7, only p5/p6/p7/p8 differ. TOTAL 150 (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 /
  配對 16 / 完形單選 12 / 寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
- SVG text-node diff (scratch vs build-7 edition): exactly 11 changed
  strings, nothing else — p5: 9→1 ×2 + gloss 9. Dez.→1. Dez.; p6:
  三分之一→四分之一 ×3 (para, gloss, fiche); p7: 21→22; p8: keys 90/128
  B→C + statements ein Viertel, fill-in key 三分之一→四分之一.
  Only `svg/p5-youth.svg`, `svg/p6-deep.svg`, `svg/p7-lang.svg`,
  `svg/p8-test.svg` copied back. New SVG hashes: p5
  `c02c5d686ee2d255aff421abef5101b12c5e3a7c57f5a3d50c81c0b8c6b17f30`,
  p6 `65eb69a966804f4873aa78b3aa6812d70cce4990b634039795bb08338615c780`,
  p7 `c83e0356dbe94cbabfeabd417456e177310a3bba5e3c551b7199a1cb8de2afe4`,
  p8 `9522e5ddd09740773a7df83ce6aa5b79ae0ad3475937e4d592d1f1b9d4136c56`;
  p1/p2/p3/p4 byte-identical to build 7.
- `checks.py`: PASS — 8 phrases exactly 2×; SIMP_ONLY_HITS [];
  chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- `freeze.py baseline` (core build 9): 8/8 SVGs byte-identical, core untouched.
- `freeze.py diff` build 7 → build 8: p1–p4 +0/−0; p5 +3/−3; p6 +3/−3;
  p7 +1/−1; p8 +4/−4 — exactly the changed items (added CJK: 3× 四;
  added Latin: 1. Dez. / ein Viertel strings).
- `p8.py extract --total 150`: 150/150. `p8.py compare` vs core: CLEAN
  (missing=[] extra=0 keydiff=[]).
- `occlusion_audit.py`: selftest OK, 0 flags.
- `boxtitle_check.py`: 49 titles, 803 body lines, 0 DEFECT, 0 OBSERVE,
  0 marginal.
- `spill_sweep.py`: 42 boxes, 159 candidates, 0 SPILL, 159 OBSERVE.
- `pdf_edge_scan.py` (D2): 8 pages, 0 TOUCH, 0 NEAR; min ink distance to
  any edge ≥ 54.0 pt.
- Render (lock 11:49:44–11:52:35Z, agent `corr-zh-tw-de-dec08`, memory
  available 1664 MB): `render.py` rc=0, `webpdf.py` rc=0,
  `export_zhtw_textmd.py` rc=0; lock released immediately after.
  Lock wait history: ~26 min on 5 s tight polling through 8 holders
  (fix-es-pt-stranger → cascade-zh-tw-it → es-ja → cascade-zh-tw-nl →
  fix-es-pt-stranger2 → es-zh-tw-stranger → cascade-zh-tw-ko →
  corr-zh-tw-ru → corr-zh-tw-es → cascade-zh-tw-fr → fix-es-ko-stranger).
  No other holder's lock was ever touched.
- Print PDF `Lucerna-VOL8-zh-tw-de.pdf`: 12,079,958 bytes, SHA-256
  `c27022207b5df5b7c0a21dc6ca76d6a7922836d55bf382b7ed0a155d786bbe29`.
- Web PDF `Lucerna-VOL8-zh-tw-de-web.pdf`: 2,192,033 bytes, SHA-256
  `b429ae9fcace74672ed20439b90904979fed12a40697a020388413220d4db033`.
- Text export `2026-w51-zh-tw-de.text.md`: 55,443 bytes, SHA-256
  `d1333648805d0a1f5111acf317cbfee9e26df3770931d54c2d67963b865f5616`.
  ABSTRACT.txt unchanged (SHA
  `3fe2c26673ab2cd95643a6fbbd56870f38fcf552a18dc82207869d83390b627c`).
- Both PDFs: 8 pages; pdftotext `-layout` byte-identical between print and
  web (109,568 bytes each).
- Text verification (SVG text layer + print + web + .text.md,
  whitespace-normalized): all three layers agree — 冬至12月22日 ×1 /
  12月21日 ×0; 12月1日開賣 ×1 / 12月9日開賣 ×0; 四分之一 ×5 /
  三分之一 ×2 (both distractors). Protected strings intact (序號登錄
  12月9日 ×1, 2月19日開獎 ×1, 12月24日 ×1, 11月13日 ×2, 2027年1月4日
  ×3, 1906 ×2). `.text.md` vs print PDF: pdf-only = `Lucerna` masthead
  wordmark only; md-only CJK/digit = heading digits only; zero CJK
  differences.
- P8 baseline measured on the print PDF span origins (NOT the flow
  cursor): last key span origin y = 1885.20 pt (2514 px of 2700), bbox
  bottom 1887.78 pt (2517 px) — inside the 2560 keys-flow line, 137.22 pt
  clearance to the page bottom; footer at 1968 pt, clear below. Bottom
  crop shows keys 29–150 complete with the footer clear below.
- Visual check: all 4 changed cards viewed at full size — P5 福袋
  para/gloss/fiche all read 12月1日, registration 12月9日 + 2月19日開獎
  intact; P6 spoonbill para/gloss/fiche all read 四分之一, ex. 90
  options keep 三分之一 as distractor B; P7 teaser reads 冬至12月22日 +
  滿月12月24日; P8 keys 90 and 128 read C + ein Viertel, fill-in key
  四分之一, all 150 keys complete with footer clear. No overflow,
  overlap, cut-off text, or occlusion on any changed page.

## Old → new file SHAs

| File | Old (build 7) | New (correction build 8) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print, 12,079,963 → 12,079,958 B) | `28b525822a0c7c54f61a70743b8e8117c6e5cd2e1a0eaf3e03fda437e7faf7fe` | `c27022207b5df5b7c0a21dc6ca76d6a7922836d55bf382b7ed0a155d786bbe29` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (2,192,020 → 2,192,033 B) | `272d86573900edca96eba373dd39042bd5f12dd5dd444f2949c3830240802b30` | `b429ae9fcace74672ed20439b90904979fed12a40697a020388413220d4db033` |
| `2026-w51-zh-tw-de.text.md` (55,443 → 55,443 B) | `2411f13f2e9edaff6deed81b13e46c9134658b3af489bb6b74e7f75f1bb2bf84` | `d1333648805d0a1f5111acf317cbfee9e26df3770931d54c2d67963b865f5616` |
| `svg/p5-youth.svg` | `2310801a2ec9ecb0e85350f4cbec6a314c9cbceef2cc8759026a11e6893527c3` | `c02c5d686ee2d255aff421abef5101b12c5e3a7c57f5a3d50c81c0b8c6b17f30` |
| `svg/p6-deep.svg` | `d405119f564ecdf9542c447de1bd939141eb96410a7d9c7af6ae5916b3729062` | `65eb69a966804f4873aa78b3aa6812d70cce4990b634039795bb08338615c780` |
| `svg/p7-lang.svg` | `266df22aa05feb35dce4c1be97b02d0c320322c65267048a32d8bfb1cacf77c6` | `c83e0356dbe94cbabfeabd417456e177310a3bba5e3c551b7199a1cb8de2afe4` |
| `svg/p8-test.svg` | `f63c4b062e08ca2a8db8eefcb6275c7bf9c2fa37ea39a9b3d44439fa1b73b737` | `9522e5ddd09740773a7df83ce6aa5b79ae0ad3475937e4d592d1f1b9d4136c56` |

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA
  forecast) unchanged, same as core.
- Logs in `hidden_files/w51/scratch-corr-zh-tw-de-dec08/`:
  `run-corr.log`, `checks-corr.log`, `freeze-baseline-corr.log`,
  `freeze-diff-corr.json/log`, `svg-textdiff.log`, `p8-extract-corr.log`,
  `p8-compare-corr.json/log`, `occlusion-corr.log`, `boxtitle-corr.log`,
  `spill-corr.log`, `edge-corr.log`, `edge/2026-w51-zh-tw-de.json`,
  `render-corr.log`, `render-wait5.sh`, `p8-baseline-corr.log`,
  `p8-baseline2-corr.log`, `p8-bottom.png`, `old-sha.txt`, `new-svg-sha.txt`,
  `print.txt`, `web.txt`.

---

# FIX-LOG — W51 zh-tw-de 10-share split (VOL.8), build 9

- Date: 2026-12-08. Fix agent: fix-zh-tw-de-10share-dec08 (subagent, parent orchestrator).
- Source: core-zh-tw FINAL (build 10, round-8 independent proofread FINAL, 0 issues). This edition's build 8 was dropped from FINAL counts only because of this 10-share error (coordinator-verified before editing). One core fix ported to this edition; nothing else changed.
- Method: `diff` of the fixed core build-10 `content56.py` against this edition's file + grep of all edition files for each old/new value (Chinese target text + German notes). Outside the fix, all differences are the expected ZH→DE explanation layer. No other file touched; core directory untouched (freeze baseline re-hashed core SVGs before and after: unchanged).
- No commit / push made. No `lint --write`. No Discord.

## The truth (re-verified live this round, not taken from the brief)

- applealmond.com/posts/334947 (crawled 2026-12-08 12:45 UTC): 「抽獎分為『序號登錄抽大獎』及『開卡立即抽』兩種方式。」第一重 登錄序號抽台積電股票、萬元現金: 頭獎 台積電股票1張（1,000股）×2名 + 神秘大獎 現金10,000元 ×20名; 「這兩項大獎都必須在指定期限內完成抽獎序號登錄，並等到 2027 年 2 月 19 日統一抽出」. 第二重 開卡立即抽台積電零股、iPhone 18 Pro: 台積電股票10股 ×300名 (+ iPhone 18 Pro, 北海道機票, 黃金, 商品卡); 「與登錄序號抽出的整張台積電股票是不同獎項」; 「不必等到明年 2 月，就可以查看是否抽中」. Registration Dec 9 00:00 – Feb 17 23:59; draw Feb 19, 2027 15:00. The Feb 19 draw covers the registration prizes (1張 + 現金) only.

## Pre-edit check — no exercise key/stem depends on the fix (except the fix itself)

- Build-8 SHAs verified before editing (print `c2702220…`, 12,079,958 B; web `b429ae9f…`; text `d1333648…`, 55,443 B; ABSTRACT `3fe2c266…`) — all matched the brief and WEEKLY-KIT.md §5; no mismatch, work proceeded.
- Ex. 70 (registry) key C 台積電股票1張 — 頭獎 is still 1張; distractor A. 10股台積電 stays valid (a real prize, instant draw, just not the 頭獎); distractor B. 10萬元 stays valid (cash prize is 1萬元, not 10萬元). Ex. 76 (registry) key 2月19日 — registration-draw date, correct. Para :33 (registration Dec 9–Feb 17, 2027; draw Feb 19) unchanged and correct.
- Three earlier core fixes verified intact BEFORE editing: 冬至12月22日 (`content7.py:141`), 萊爾富福袋12月1日開賣 (`content56.py:32`), 黑面琵鷺四分之一 (`content56.py:147, :149, :190, :210, :231`; `content8.py:49`). 平安夜滿月12月24日 untouched on purpose.

## Fix — Hi-Life 10-share split (content56.py, 3 spots + fiche box)

| Item | Old | New |
|---|---|---|
| 福袋, para L32 (byte-identical to core build 10) | 登錄序號可以抽台積電股票1張（2名，約231萬元）及10股（300名）。 | 登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。 |
| 福袋, gloss L34 (DE) | Mit der Seriennummer kann man eine TSMC-Aktie (2 Gewinner) oder 10 Aktien (300 Gewinner) gewinnen; Ziehung am 19. Feb. 2027. | Mit der Seriennummer: 1 TSMC-Aktie (2 Gewinner) und NT$10.000 in bar (20 Gewinner); Ziehung am 19. Feb. 2027. Beim Öffnen der Karte: sofort 10 TSMC-Aktien (300 Gewinner). |
| 福袋小檔 L123–128 | 頭獎：台積電股票1張，2名 / 二獎：台積電10股，300名 / 開獎：2027年2月19日 | + 現金獎：1萬元，20名 / 二獎：台積電10股，300名，開卡立即抽 / 登錄抽開獎：2027年2月19日 |
| 福袋小檔 box L119 | height 470 | height 570 (same as core build 10) |

- German-note sweep (P5 cascade lesson): the only other German notes touching the Hi-Life facts are P7 ex. 106 (249元 price), P7 quote 「Der Hauptpreis des Glücksbeutels ist eine Aktie.」 (頭獎 is 1張, correct), P8 ex. 114/123/137 (249元 / 100,000袋), and P5 ex. 70/76 (頭獎 1張; 2月19日 registration draw) — all correct, all untouched. No stale 10-share wording remains in any German note.
- Untouched on purpose: para :33 (registration); the German fiche sub-line L130 («Glücksbeutel: NT$249, 100.000 Stück. Hauptpreis: 1 TSMC-Aktie (2 Gewinner). Ziehung am 19. Feb. 2027.») — it attaches to the 1-share top prize only, exactly as the core's unchanged English line; ex. 70/76 stems, options and keys; all three build-8 fixes (see above).
- Residual grep (whole edition, flattened SVG text): 「及10股」 0×; 「登錄序號可以抽」 0×; "oder 10 Aktien" 0×; 「現金獎」 1×; 「登錄抽開獎」 1×; 「開卡立即抽」 2× (para + fiche); 「當場揭曉」 1×; 「開獎：2027年2月19日」 only as the substring of 「登錄抽開獎：2027年2月19日」.

## Re-render + re-verify (10-share split build 9)

- `run.py` ran ONLY in the scratch copy (`hidden_files/w51/scratch-fix-zh-tw-de-10share-dec08/ed/`, OUT repointed there). Edition SVGs re-hashed after the run: p1–p4/p6–p8 byte-identical to build 8, only p5 differs. TOTAL 150 (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); zero FLOW OVERFLOW / HEAD TOO WIDE.
- SVG text-node diff (scratch vs build-8 edition): ONLY p5 (+28/−10 strings — the core split's +28/−8 plus 2 extra removed German-gloss rewrap fragments); p1–p4, p6–p8 +0/−0. Only `svg/p5-youth.svg` copied back. New SVG hash: p5 `4f8c6fec0721a22b286282db58a705d966473758766967ad2dc6bb7955f0fccc`; p1/p2/p3/p4/p6/p7/p8 byte-identical to build 8.
- `checks.py`: PASS — 8 phrases exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- MCQ key balance (recounted from the registry): 79 MCQs (單選 67 + 完形單選 12): **A 27 / B 25 / C 27** — matches the core build-9 KIT figure; the build-8 B→C moves at ex. 90 and ex. 128 are reflected.
- `freeze.py baseline` (core build 10): 8/8 SVGs byte-identical, core untouched.
- `p8.py extract --total 150`: 150/150. `p8.py compare` vs core: CLEAN (missing=[] extra=0 keydiff=[]).
- `occlusion_audit.py`: selftest OK, 0 flags.
- `boxtitle_check.py`: 49 titles, 810 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal.
- `spill_sweep.py`: 42 boxes, 162 candidates, 0 SPILL, 162 OBSERVE (fiche box shows zero candidates; +3 vs build 8 are SIDE/ABOVE observes on the longer para/gloss rewrap, same non-spill class).
- `pdf_edge_scan.py` (D2): 8 pages, 0 TOUCH, 0 NEAR; min ink distance to any edge ≥ 54.0 pt.
- D2 eaten-space scan: space-run sets byte-identical build 8 → build 9 (178 leading / 472 trailing runs in both).
- Render (lock 13:01:56–13:02:55Z, agent `fix-zh-tw-de-10share-dec08`, memory available 1,039 MB): `render.py` rc=0, `webpdf.py` rc=0, `export_zhtw_textmd.py` rc=0; lock released via trap (owner.txt matched my pid). Lock wait history: ~8 min on 5 s tight polling through 3 holders (fix-zh-tw-ru-10share → cascade-zh-tw-pt-b7 → fix-zh-tw-es-10share). No other holder's lock was ever touched.
- Print PDF `Lucerna-VOL8-zh-tw-de.pdf`: 12,081,624 bytes, SHA-256 `bd2a7ac05261e126c14f11b8b29d1737864c350602d2727a4ec943d17734266f`.
- Web PDF `Lucerna-VOL8-zh-tw-de-web.pdf`: 2,195,428 bytes, SHA-256 `018989e25a317c0650dcf8308c18737e3973e5e0afb1a2ddd9b2662e578a6f67`.
- Text export `2026-w51-zh-tw-de.text.md`: 55,670 bytes, SHA-256 `e473f0d34883aabe9156fa6d2a4357869d9f586f9e11c82766194a8276e4eb19` (diff vs build 8 is exactly the para/gloss rewrap fragments). ABSTRACT.txt unchanged (SHA `3fe2c26673ab2cd95643a6fbbd56870f38fcf552a18dc82207869d83390b627c`).
- Both PDFs: 8 pages; pdftotext `-layout` byte-identical between print and web (109,986 bytes each). Font minima per page unchanged: [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt.
- `.text.md` vs print PDF: pdf-only = `Lucerna` masthead wordmark only; md-only CJK/digit = heading digits only; **zero CJK differences**.
- P8 baseline measured on the print PDF span origins (PyMuPDF, `p8-measure.py`, same script as the core build-10 fix): last body span origin y = **1906.62 pt** (2542.2 SVG units), text `39. 17 — Hauptlaterne „`, bbox bottom 1909.2 pt; footer baseline 1968.0 pt; clearance 61.4 pt baseline-to-baseline (58.8 pt bottom-to-footer); last body bottom 2545.6 SVG < 2560. Identical in the web PDF and identical to the true build-8 baseline. NOTE: the task brief's "43.78 pt clearance" matches neither the baseline-to-baseline (61.4 pt) nor the bottom-to-footer (58.8 pt) computation from the same span origins; the numbers above are my own fresh measurement.
- Text verification (SVG text layer + print + web + .text.md, whitespace-normalized): all layers agree — 冬至12月22日 ×1 / 12月21日 ×0; 12月1日開賣 ×1 (Chinese para; the German gloss says «seit 1. Dez.») / 12月9日開賣 ×0; 四分之一 ×5 / 三分之一 ×2 (both distractors); 12月24日 ×1. Protected strings intact (序號登錄 12月9日, 2月19日開獎, 11月13日, 2027年1月4日, 1906).
- Visual check: all 8 cards viewed at full size — P5 para/gloss/fiche all read the split wording, fiche box (570) holds all 6 lines + German line with clean bottom padding, ex. 70/76 intact; P6 spoonbill 四分之一 intact; P7 teaser 冬至12月22日 + 滿月12月24日 intact; P8 keys 70. C / 76. 2月19日 / 90. C / 97. 四分之一 / 128. C correct, all 150 keys complete with footer clear. No overflow, overlap, cut-off text, or occlusion on any page.
- Self-proofread: `proofread-round4-self.md` — 0 issues. (Independent round still required per SOP §8 rule 4.)

## Old → new file SHAs

| File | Old (build 8) | New (build 9) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-de.pdf` (print, 12,079,958 → 12,081,624 B) | `c27022207b5df5b7c0a21dc6ca76d6a7922836d55bf382b7ed0a155d786bbe29` | `bd2a7ac05261e126c14f11b8b29d1737864c350602d2727a4ec943d17734266f` |
| `Lucerna-VOL8-zh-tw-de-web.pdf` (2,192,033 → 2,195,428 B) | `b429ae9fcace74672ed20439b90904979fed12a40697a020388413220d4db033` | `018989e25a317c0650dcf8308c18737e3973e5e0afb1a2ddd9b2662e578a6f67` |
| `2026-w51-zh-tw-de.text.md` (55,443 → 55,670 B) | `d1333648805d0a1f5111acf317cbfee9e26df3770931d54c2d67963b865f5616` | `e473f0d34883aabe9156fa6d2a4357869d9f586f9e11c82766194a8276e4eb19` |
| `svg/p5-youth.svg` | `c02c5d686ee2d255aff421abef5101b12c5e3a7c57f5a3d50c81c0b8c6b17f30` | `4f8c6fec0721a22b286282db58a705d966473758766967ad2dc6bb7955f0fccc` |

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA forecast) unchanged, same as core.
- Logs in `hidden_files/w51/scratch-fix-zh-tw-de-10share-dec08/`:
  `run-fix9.log`, `checks-fix9.log`, `keycount.py`, `freeze-baseline-fix9.log`,
  `freeze-diff-fix9.json/log`, `p8-extract-fix9.json/log`,
  `p8-compare-fix9.json/log`, `occlusion-fix9.log`, `boxtitle-fix9.log`,
  `spill-fix9.log`, `edge-fix9.log`, `edge/2026-w51-zh-tw-de.json`,
  `d2-scan-build8.log`, `d2-scan-fix9.log`, `render-fix9.log`,
  `render-wait5.sh`, `p8-measure.py`, `p8-measure-fix9.log`,
  `p8-measure-web-fix9.log`, `print.txt`, `web.txt`, `textmd-fix9.log`,
  `old-sha.txt`, `new-sha.txt`, `old-svg-sha.txt`, `new-svg-sha.txt`.
