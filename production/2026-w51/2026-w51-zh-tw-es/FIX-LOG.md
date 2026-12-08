# FIX-LOG — W51 zh-tw-es cascade (core build 7 → this edition)

- Date: 2026-12-07. Fix agent: cascade-zh-tw-es (subagent, parent orchestrator).
- Source: core-zh-tw build 7 (independent proofread round 4: **Verdict: FINAL — 0 issues**).
  This cascade ports the core's two fixes only: the P5 dates (core build 6) and the
  P3 Monet caption (core build 7). Nothing else changed.
- No commit / push made. Core directory untouched. `svglib.py` untouched.
- Scratch/logs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-es-dec07/`
  (`diff-content56.txt`, `diff-content34.txt`, `run-cascade.log`, `freeze-cascade.log`,
  `checks-cascade.log`/`checks-final.log`, `p8-extract.log`, `p8-compare.log`,
  `occlusion.log`, `boxtitle.log`, `spill.log`, `render-cascade.log`,
  `render-cascade-inner.log`, `webpdf-cascade.log`, `export-cascade.log`,
  `print.txt`, `web.txt`, `print-plain.txt`, `web-plain.txt`, `old-web.txt`,
  `old-webpdf.log`, `svg-before.txt`, `svg-after-run1.txt`).

## Diff adjudication (task item 2)

- `diff content56.py` (306 lines) and `diff content34.py` (315 lines) vs the core were
  read line by line. The ONLY factual deltas are the two fixes below. Every other
  diff line is the es↔en explanation-layer rendering of the same fact (Spanish
  glosses / exercise notes / section heads / bylines / box second lines /
  `instr="Completar"` / `"Relacionar"`), with identical target text, stems,
  options, keys, numbers and dates. None of that layer was touched or ported.
- Step-3 check (before editing): no exercise key or stem depends on the three
  dates or the caption year — P5 keys cover Wrapped dates (12月2–3日), 藍莓 likes,
  Frieren location, 工展會門票 10元, 福袋 price 249 / 頭獎 TSMC, fill-ins
  周杰倫/窮/芙莉蓮/900/249/2月19日（開獎日，不變）; the match set carries no
  Bocchi/Leslie/福袋開賣 date. Ex. 66's note
  「莫內《睡蓮》在富邦美術館展出。」 (es: «Nenúfares» de Monet se expone en
  el Museo Fubon.) stays true and untouched — the Toledo *Water Lilies* IS
  exhibited at Fubon; only the pictured AIC canvas is not that version.

## Fix (a) — P5 dates (`content56.py`, 7 spots)

| # | Where | Old | New |
|---|---|---|---|
| a1 | para L28 | 《孤獨搖滾！》動畫展12月4日起在啟德雙子匯。 | 《孤獨搖滾！》動畫展11月13日起在啟德雙子匯。 |
| a1 | gloss L30 | «Bocchi the Rock!» desde el 4 de dic. en Kai Tak. | «Bocchi the Rock!» desde el 13 de nov. en Kai Tak. |
| a1 | 動漫展小檔 L114 | 孤獨搖滾：12月4日起，啟德雙子匯 | 孤獨搖滾：11月13日起，啟德雙子匯 |
| a2 | para L29 | 張國榮紀念展「風華70・設計共鳴」展到12月13日。 | 張國榮紀念展「風華70・設計共鳴」展到2027年1月4日。 |
| a3 | para L32 | 萊爾富2027羊年福袋12月1日開賣 | 萊爾富2027羊年福袋12月9日開賣 |
| a3 | gloss L34 | Las bolsas de la suerte 2027 de Hi-Life salen a la venta el 1 de dic.: | … salen a la venta el 9 de dic.: |
| a3 | 福袋小檔 L123 | 開賣：12月1日，一袋249元 | 開賣：12月9日，一袋249元 |

- Untouched (verified present after the fix): DoReMi 展 12月4日起 (para + gloss
  `desde el 4 de dic. en el mismo lugar` + 動漫展小檔); 大館聖誕樹 12月1日到
  2027年1月3日; 工展會 12月12日; 序號登錄 12月9日到2027年2月17日,
  2027年2月19日開獎 (stem, fill-in key `2月19日`, match note, 福袋小檔,
  Spanish summary `Sorteo: 19 de feb. de 2027`).

## Fix (b) — P3 Monet caption (`content34.py:96-97`)

- Old: 「莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。」
  / "Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)"
- New: 「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"
- Old sentence `真跡正在富邦美術館展出` is 0× in the new sources, SVGs, text
  export and both PDFs (joined-text check; the raw SVG/text is fragmented
  across wrapped `<text>` nodes, so the check joins nodes first).

## Build procedure

- `run.py` ran ONLY in the scratch copy (`build/`), with `OUT` repointed to the
  scratch `svg/` in all 5 content modules (the modules hardcode an absolute OUT
  path to the edition dir; the repointing is what stops the scratch run from
  rewriting the edition SVGs — verified: edition SVG hashes unchanged after the
  scratch run). Only `p3-culture.svg` + `p5-youth.svg` were copied back, after a
  text-node diff proved the ONLY changes are the two fixes plus line re-wrapping
  (p3: 1 changed block; p5: 11 changed blocks, all inside the three date
  passages + their Spanish gloss reflow). All Python via
  `tools/venv/bin/python` (Pillow 13.0.0); system python3 never used.
- Text export re-done from the new SVGs (`export_zhtw_textmd.py svg
  2026-w51-zh-tw-es.text.md "VOL.8 · Traditional Chinese text · Spanish explanations"`).
- The same 8 edits were then applied to the edition's own `content56.py` /
  `content34.py` (exec Python exact-string replacements, same as the sibling
  cascade editions de/en/it/ru, whose sources carry the new dates) so the
  shipped SVGs are reproducible from the edition sources. Proof:
  `freeze.py baseline --build <edition dir> --core-svg <edition svg>` = 8/8
  byte-identical, and the run left the shipped SVGs and PDFs unchanged.

## Gates (final build, 2026-12-07)

| Gate | Result |
|---|---|
| `run.py` (scratch) | TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), rc=0, 0 overflow; P3-main ends 2357 (same as core), P5-main 2259, P8-keys flow 2516 |
| `checks.py` (edition) | CHECKS PASS; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (re-run of the scratch build reproduces the shipped SVGs); p3 new `06753340…`, p5 new `a5f7c2a2…`, other 6 unchanged |
| `p8.py extract --total 150` | 150/150 noted |
| `p8.py compare` vs core | CLEAN, missing [] extra 0 keydiff [] |
| `occlusion_audit.py` (+ `--core`) | selftest OK (6 classes fired, clean controls silent); 0 flags; 0 NEW vs core |
| `boxtitle_check.py` | 49 titles, 743 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 42 boxes, 158 candidates, 0 SPILL, 158 OBSERVE |
| Font minima (PyMuPDF, both PDFs) | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt |
| P8 last baseline (SVG text nodes, NOT flow cursor) | y = 2543.28 < 2560 (last key-note baseline; flow cursor 2516 is not the measure) |
| TO-FILL in SVGs | 1 (P2 weather box, unchanged) |
| Print/web text | Content-identical; see adjudication below |
| 8 cards viewed | P1–P8 all viewed in full — no overflow, overlap, cut-off or occlusion; new caption + all three dates in place on P3/P5; P8 keys end inside the page with the footer clear |

## Print/web text adjudication (NOT byte-identical — pre-existing, out of scope)

- `pdftotext -layout`: the new pair differs in exactly ONE line (line 7, P1):
  the masthead wordmark "Lucerna" sits one `-layout` column further right in the
  web PDF (subset-font metrics) than in print (system font). Character content
  and order are identical on all 8 pages; P3/P5 are byte-identical between
  print and web apart from the intended content changes themselves.
- Proof it predates this cascade: the pre-cascade web PDF was rebuilt from the
  round-2 freeze-baseline SVGs (`old-web/old-web.pdf`, 2,168,031 B — the exact
  pre-cascade size) and its `-layout` line 7 is identical to the NEW web PDF's
  line 7; P1's SVG is byte-identical before/after, and the print side renders
  deterministically from it. Fixing it would mean touching P1 or the shared
  `webpdf.py`/font pipeline — both out of scope for this cascade (task item 2).
- `pdftotext` (plain): differs only in the P1 top-strip reorder (`香港` line 7
  vs 17 + blank lines) — the exact diff the KIT already documents, byte-for-byte
  the same diff as the pre-cascade pair (round-2 `print.txt`/`web.txt`).
  The core's own build-7 pair shows the same class in plain mode (top-strip
  date + `TAIWAN AND HONG KONG` reorder); its "byte-identical" claim is the
  `-layout` mode, which the core passes and this edition misses by the one P1
  spacing column above.

## Render (lock-gated)

- Lock queue (each holder checked, none touched): ru-pt → ru-en → ja-en →
  zh-tw-ru → ru-it → ru-ko → zh-tw-de → ja-en → en-ko → en-pt → ru-de →
  zh-tw-en → en-es → this agent. First driver (pid 50908) was killed by a
  runtime restart ~19:40Z and restarted (pid 1872); after ~35 min of 120 s
  polls missing the lock under high concurrency, switched to a 10 s tight
  poll at 19:55Z (per the 2026-11-17 lesson) and claimed the lock at
  20:00:44Z (pid 11340, 1356 MB available). `render.py` RC=0 (20:01:32Z),
  `webpdf.py` RC=0 (20:03:29Z), lock released 20:03:29Z (next holder
  `fix-fr-es-boxtitle-dec07` claimed it at 20:03:30Z).

## Old → new files

| File | Old (pre-cascade, measured at start) | New (cascade build) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12,058,440 B, `618d063baeaccacf12dc72ad1c9dd3106b90318f5652bba02acce212f778ff1d` | 12,060,939 B, `71521d87325613b86731a788558621294e789a83c53c69e9dd89eb0a5b85645d` |
| `Lucerna-VOL8-zh-tw-es-web.pdf` (web) | 2,168,031 B, `abf451028d74e2eb998317c7c461811253c96988f8051433dd1b3c2ef3b44fe8` | 2,170,989 B, `aef8efc3abf75009437430038cb38d4daa2885afeb626f282aaeb1bfa7dcd6ed` |
| `2026-w51-zh-tw-es.text.md` | 56,276 B, `0c466110b98c091dc443160508e5c1372f873611bf05d216a4bb2143ea65fcf8` | 56,325 B, `3512ca7c7e8213a7acfc14c7291cdc49c468793978dfbcf137170687602e4878` |
| `svg/p3-culture.svg` | `27c6b92406da67d335e91f0344e9caa3313f0420a115b7e0aaf2b8785db9c9bc` | `067533403852162878e75921b727146853dc1c352ca0e82a2f5059c69bc5f9ea` |
| `svg/p5-youth.svg` | `aae4eb2e856f1ffcf124adcd71468170584fc716e561a3a41d3230c71deea10c` | `a5f7c2a2276afa5a87ea0bbbba596362c81f501ff0645ab770c1f380b3e56a5f` |

- Note: KIT §3/§5 listed older SHAs (`9ec37873…` / `d8019454…` / `b6012478…`,
  p8 `686c7384…`) from the fan-out build, already stale since the round-1 fix
  (`semifinales` → `segunda ronda` changed p8 + both PDFs + the text export).
  KIT §3/§5 are updated to the cascade build now; the shipped p8 SVG hash is
  `965247914a8d4432240fe3cb9109fb4f1107efddfa4aa522c65a88d07adffac6`
  (unchanged by this cascade — p8 was not rebuilt with new content).

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA forecast
  ~Dec 13) is unchanged and still open, same as the core.

# FIX-LOG — W51 zh-tw-es correction build 8 (core build 9 → this edition)

- Date: 2026-12-08. Fix agent: corr-zh-tw-es-dec08 (subagent, parent orchestrator).
- Source: core-zh-tw build 9 (independent proofread round 6: **Verdict: FINAL — 0 issues**).
  This correction ports the core's three fixes only: 冬至 Dec 22, Hi-Life 福袋 Dec 1,
  黑面琵鷺 四分之一. Nothing else changed.
- **Build numbering (explicit):** the highest numbered build recorded in the KIT /
  FIX-LOG before this correction is core build 7 (FIX-LOG title "cascade (core
  build 7 → this edition)"); the cascade build itself was recorded without a
  number. Incrementing the highest recorded number gives **build 8** for this
  correction build of the edition. It ports core build 9's fixes; the edition
  build number (8) and the core build number (9) are independent counters.
- No commit / push made. Core directory untouched. `svglib.py` untouched.
- Scratch/logs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-corr-zh-tw-es-dec08/`
  (`run-corr.log`, `checks-corr.log`, `freeze-corr.log`, `freeze-diff-corr.log` /
  `freeze-diff-corr.json`, `p8-extract-corr.log` / `.json`, `p8-compare-corr.log` /
  `.json`, `occlusion-corr.log` / `occlusion-selftest.log` / `occlusion.json`,
  `boxtitle-corr.log`, `spill-corr.log`, `d2-corr.log`, `export-corr.log`,
  `render-corr.log`, `render-driver.sh`, `render-corr-inner.log`,
  `webpdf-corr.log`, `fonts-p8baseline.log`, `print.txt`, `web.txt`,
  `print-plain.txt`, `web-plain.txt`, `old-print.txt`, `old-web.txt`,
  `old-hashes.txt`, `new-hashes.txt`, `svg-new.txt`, `svg-after-copy.txt`).

## Defect verification (before editing — all three confirmed present)

- 冬至12月21日 ×1 (`content7.py:141`); no Spanish note/gloss carries the date.
- 12月9日開賣 ×1 (`content56.py:32` para) + `el 9 de dic.` ×1 (`:34` gloss) +
  開賣：12月9日 ×1 (`:123` fiche).
- 三分之一 4× in `content56.py` (`:147` para, `:191` MCQ distractor option B,
  `:210` 完成句子 key, `:231` fiche) + 1× in `content8.py` (`:50` P8 MCQ
  distractor option B); `un tercio` / `Un tercio` in the gloss (`:149`) and
  the three key notes (`:190`, `:210`, `content8.py:49`).
- Cascade state verified intact before editing: Bocchi 11月13日, Leslie /
  工展會 2027年1月4日, P3 Monet caption AIC 1906.

## Fix (1) — 冬至 (`content7.py:141`, P7 teaser)

- Old: 「下週：冬至12月21日、平安夜8年最大滿月12月24日、…」
- New: 「下週：冬至12月22日、平安夜8年最大滿月12月24日、…」
- Solstice instant 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time
  (CWA, Taipei Astronomical Museum, Hong Kong Observatory — coordinator-verified).
  The adjacent 「平安夜8年最大滿月12月24日」 is correct and unchanged. No
  Spanish note carries the date; nothing else on P7 touched.

## Fix (2) — Hi-Life 福袋 (`content56.py:32`, `:34`, `:123`)

| Where | Old | New |
|---|---|---|
| para `:32` | 萊爾富2027羊年福袋12月9日開賣 | 萊爾富2027羊年福袋12月1日開賣 |
| gloss `:34` | … salen a la venta el 9 de dic.: … | … salen a la venta el 1 de dic.: … |
| 福袋小檔 `:123` | 開賣：12月9日，一袋249元 | 開賣：12月1日，一袋249元 |

- Untouched (verified present after the fix): 序號登錄 12月9日到2027年2月17日,
  2027年2月19日開獎 (para `:33`, stem, fill-in key `2月19日`, match note,
  福袋小檔, Spanish summary `Sorteo: 19 de feb. de 2027`); WTT香港總決賽
  12月9日到13日 (`content34.py:160`); the two remaining `19 de dic.`
  occurrences are Dec 19 (marathon breakfast run), not Dec 9.

## Fix (3) — Spoonbill 黑面琵鷺 (6 locations)

| # | Where | Old | New |
|---|---|---|---|
| 1 | `content56.py:147` para | 全球約三分之一的黑面琵鷺選擇在台南過冬 | 全球約四分之一的黑面琵鷺選擇在台南過冬 |
| 2 | `content56.py:149` gloss | Alrededor de un tercio de las espátulas de cara negra del mundo pasa el invierno en Tainan; … | Alrededor de una cuarta parte de las espátulas de cara negra del mundo pasa el invierno en Tainan; … |
| 3 | `content56.py:190` B2 單選 (ex. 90) | key `B`, note `Un tercio de las espátulas inverna en Tainan.` | key `C`, note `Una cuarta parte de las espátulas inverna en Tainan.` |
| 4 | `content56.py:210` B2 完成句子 (ex. 97) | key `三分之一`, note `Un tercio …` | key `四分之一`, note `Una cuarta parte …` |
| 5 | `content56.py:231` fiche | 黑琵：全球約三分之一在台南過冬 | 黑琵：全球約四分之一在台南過冬 |
| 6 | `content8.py:49` P8 B2 單選 (ex. 128) | key `B`, note `Un tercio …` | key `C`, note `Una cuarta parte …` |

- 2026 census (HKBWS, released Mar 20, 2026): global 7,746, Taiwan 4,719,
  Tainan 2,034 → 2,034 ÷ 7,746 = 26.26% ≈ 四分之一. The 1/3 figure is the
  superseded 2025 census (2,439 ÷ 7,081 = 34.44%).
- NOT changed: distractor option B (三分之一) in the two MCQ stems
  (`content56.py:191`, `content8.py:50`) — options stay as-is per the fix
  brief. After the fix, 「三分之一」 is 0× in article/gloss/fiche/keys/
  answers; the only remaining occurrences are those two distractor options.
- Side effect: the Spanish gloss (`:149`) reflows 7→8 lines (P6-main flow
  431→457, still well within bottom 860); boxtitle body lines 743→744,
  spill candidates 158→160, both 0-defect. MCQ key balance A 27 / B 27 /
  C 25 → **A 27 / B 25 / C 27** (still balanced).

## Build procedure

- `run.py` ran ONLY in the scratch copy (`build/`), with `OUT` repointed to the
  scratch `svg/` in all 5 content modules (the modules hardcode an absolute OUT
  path to the edition dir; the repointing is what stops the scratch run from
  rewriting the edition SVGs — verified: edition SVG hashes unchanged after the
  scratch run, `old-hashes.txt` vs `svg-after-copy.txt`). Only `p5-youth.svg` +
  `p6-deep.svg` + `p7-lang.svg` + `p8-test.svg` were copied back, after a
  joined-text diff proved the ONLY changes are the three fixes plus the P6
  gloss reflow (p5: three `9`→`1`; p6: 三→四 ×2, un tercio→una cuarta parte ×1
  + reflow spaces; p7: `1`→`2`; p8: B→C ×2, un tercio→una cuarta parte ×2,
  三→四 ×1). All Python via `tools/venv/bin/python` (Pillow 13.0.0); system
  python3 never used.
- Text export re-done from the new SVGs (`export_zhtw_textmd.py svg
  2026-w51-zh-tw-es.text.md "VOL.8 · Traditional Chinese text · Spanish explanations"`).
- The same 10 edits were then applied to the edition's own `content7.py` /
  `content56.py` / `content8.py` (exec Python exact-string replacements, each
  asserted to occur exactly once) so the shipped SVGs are reproducible from
  the edition sources. Proof: `freeze.py baseline --build <edition dir>
  --core-svg <edition svg>` = 8/8 byte-identical, and the run left the shipped
  SVGs and PDFs unchanged.

## Gates (correction build 8, 2026-12-08)

| Gate | Result |
|---|---|
| `run.py` (scratch) | TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), rc=0, 0 overflow; P3-main 2357, P4-main 826 (core values), P5-main 2259, P6-main 457, P6-ex 1966, P7 teaser 2478.23, P8-keys flow 2516 |
| `checks.py` (edition) | CHECKS PASS; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (re-run of the scratch build reproduces the shipped SVGs); p5 new `b80bc9ea…`, p6 new `bda8da3c…`, p7 new `e9832eb9…`, p8 new `c77201ac…`, other 4 unchanged |
| `freeze.py diff` old build → build 8 | rc=0; p1–p4 +0/−0; p5 +3/−3; p6 +9/−8; p7 +1/−1; p8 +4/−4. Added CJK: only 「四」 ×3. The 11 "unexpected" added Latin strings are the intended reflow lines / key letters (`90. C — `, `128. C — `, `salen a la venta el 1 de dic.`, gloss reflow) — nothing else |
| `p8.py extract --total 150` | 150/150 noted |
| `p8.py compare` vs core build 9 | CLEAN, missing [] extra 0 keydiff [] |
| `occlusion_audit.py` (+ `--core`) | selftest OK (6 classes fired, clean controls silent); 0 flags; 0 NEW vs core |
| `boxtitle_check.py` | 49 titles, 744 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 42 boxes, 160 candidates, 0 SPILL, 160 OBSERVE |
| D2 eaten-space scan | 0 leading-space / 206 trailing-space runs (non-bare text nodes; identical to the pre-correction build; core build 9 reports 0 / 298 by the same method — trailing runs are structural option/date/key runs, following runs absolutely positioned). No true defect; no source text changed |
| Font minima (PyMuPDF, both PDFs) | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt |
| P8 last baseline (PDF span origins, NOT flow cursor) | 1907.46 pt = SVG 2543.28 px < 2560 (last key-note span, Monet note, unchanged from cascade build); footer at 1968.0 pt, clearance 60.54 pt; identical on print and web PDFs |
| TO-FILL in SVGs | 1 (P2 weather box, unchanged) |
| Print/web text | Content-identical; see adjudication below |

## Print/web text adjudication (no new divergence — pre-existing, out of scope)

- `pdftotext -layout`: the new pair differs in exactly ONE line (line 7, P1):
  the masthead wordmark "Lucerna" sits one `-layout` column further right in the
  web PDF (subset-font metrics) than in print (system font). Character content
  and order are identical on all 8 pages — byte-for-byte the same diff as the
  cascade build's pair (verified against the cascade `print.txt`/`web.txt`).
- `pdftotext` (plain): differs only in the P1 top-strip reorder (`香港` line 7
  vs 17 + blank lines) — the exact diff the KIT already documents, byte-for-byte
  the same diff as the cascade pair.
- Old-vs-new PDF text (new pair vs the pre-cascade pair in the cascade scratch):
  the only content changes are the cascade fixes (Monet caption, Bocchi
  11月13日, Leslie 2027年1月4日) plus this correction's three fixes; the
  remaining diff lines are single-column `-layout` spacing shifts on
  unchanged lines (same artifact class as the P1 masthead column above).

## Whole-edition grep results (correction build 8, joined-text counts)

- 「冬至12月22日」: SVGs 1×, text.md 1×, print text 1×, web text 1×.
  「冬至12月21日」 0× everywhere. 「平安夜8年最大滿月12月24日」 1× everywhere.
- 「12月1日開賣」 1×, 「開賣：12月1日」 1× (SVGs / text.md / both PDFs);
  「12月9日開賣」 0× everywhere. Remaining 「12月9日」 only WTT finals
  Dec 9–13 + registration Dec 9 – Feb 17, 2027 (both correct). `el 1 de dic.`
  in the Hi-Life gloss; `el 9 de dic.` 0× for Hi-Life (the 3 remaining
  `9 de dic.` hits are substrings of `19 de dic.`, Dec 19).
- 「四分之一」: SVGs 5×, text.md 5×, print text 5×, web text 5× (para, fiche,
  ex. 90 stem option C, ex. 97 fill key, ex. 128 stem option C).
  「三分之一」: 2× everywhere — both distractor option B only.
  「全球約三分之一」 0× everywhere. 「全球約四分之一」 2× (para + fiche).
  `Una cuarta parte` 3× (gloss + keys 90/128); `Un tercio` / `un tercio` 0×.
- Cascade state intact in all four outputs: 「11月13日」 2×, 「2027年1月4日」
  3×, 「芝加哥藝術學院」 1×.

## Render (lock-gated)

- Lock queue (each holder checked alive, none touched): cascade-zh-tw-it-dec08
  → cascade-zh-tw-pt-b6-dec08 → es-ja-w51-fix7-stranger → fix-es-pt-stranger2-dec08
  → cascade-zh-tw-ko-dec08 → corr-zh-tw-ru-dec08 → this agent. 5 s foreground
  poll throughout; claimed the lock at 11:40:56Z (pid 62614, long-lived sleeper,
  1415 MB available). `render.py` RC=0 (11:42:12Z), `webpdf.py` RC=0
  (11:44:16Z, WROTE 2,170,938 bytes, 51,896 text bytes), lock released
  11:44:16Z after verifying owner.txt still named my PID.

## Old → new files

| File | Old (cascade build, measured at start) | New (correction build 8) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12,060,939 B, `71521d87325613b86731a788558621294e789a83c53c69e9dd89eb0a5b85645d` | 12,060,873 B, `bee6e8b06ba8926f4c00fa7ee83cd8a9642bdb8f6137b91c541011c82dbc9705` |
| `Lucerna-VOL8-zh-tw-es-web.pdf` (web) | 2,170,989 B, `aef8efc3abf75009437430038cb38d4daa2885afeb626f282aaeb1bfa7dcd6ed` | 2,170,938 B, `46d117cf2a0709fe8ffda9771d5a65dcac4765a2290f56ed90a2a6b24e7ba444` |
| `2026-w51-zh-tw-es.text.md` | 56,325 B, `3512ca7c7e8213a7acfc14c7291cdc49c468793978dfbcf137170687602e4878` | 56,354 B, `74ab4061e283d61ac37dfa75abca318be6ddbfdd693b7e9cfdafa04681be0367` |
| `ABSTRACT.txt` | 365 B, `b8e656b8cd3dc437ff6deb8ffcdd29dfc0683c00f903f1dd6a8ab1b2bd03d947` | unchanged |
| `svg/p5-youth.svg` | `a5f7c2a2276afa5a87ea0bbbba596362c81f501ff0645ab770c1f380b3e56a5f` | `b80bc9ea39b42a797c7412d2403b4f53c7836807df53c28d7bfcf6486fa13bbb` |
| `svg/p6-deep.svg` | `b9fefaf98f146a6b599f5088f42fb44ebeb12186221ba7fafc8eb6b5a464e41a` | `bda8da3c50e1af2cc2133248afccc17b9d3f99177031d54303d2abaafc9dd014` |
| `svg/p7-lang.svg` | `541743e39528a8ec65afa85d019421adc98b3f3d5fd18b81ed60f7a3fbf0482f` | `e9832eb91448d06d3f3934c400b6009ccef9b23fc693332825ef49d48a0dad0c` |
| `svg/p8-test.svg` | `965247914a8d4432240fe3cb9109fb4f1107efddfa4aa522c65a88d07adffac6` | `c77201aca2df5ee3fbc920ce88e6583dcd6f0f7b5fd47c803b51fd1224228ea9` |
| `svg/p1-front.svg`, `p2-life.svg`, `p3-culture.svg`, `p4-sport.svg` | unchanged | unchanged |

- KIT §3/§5 updated to correction build 8 now. The `.text.md` export header is
  the SHARED export template — a systemic observation, NOT a defect; it was not
  rewritten.

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA forecast
  ~Dec 13) is unchanged and still open, same as the core.
- Nothing published by this agent. A fresh independent proofread and a
  correction publish are the coordinator's next steps.

# FIX-LOG — W51 zh-tw-es fix build 9 (core build 10 → this edition)

- Date: 2026-12-08. Fix agent: fix-zh-tw-es-10share-dec08 (subagent, parent orchestrator).
- Source: core-zh-tw build 10 (independent proofread round 8: **Verdict: FINAL — 0 issues**).
  This correction ports the core's Hi-Life 10-share mechanism split only. Nothing else changed.
- **Build numbering (explicit):** the highest numbered build recorded in the KIT /
  FIX-LOG before this fix is build 8 (correction, core build 9). Incrementing gives
  **build 9** for this fix build of the edition. It ports core build 10's fix; the
  edition build number (9) and the core build number (10) are independent counters.
- No commit / push made. Core directory untouched. `svglib.py` untouched.
- Scratch/logs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-es-10share-dec08/`
  (`run-fix.log` / `run-fix2.log`, `checks-fix.log` / `checks-fix2.log`,
  `freeze-fix.log` / `freeze-fix2.log`, `freeze-diff-fix.json` / `freeze-diff-fix2.json`,
  `p8-extract-fix2.log` / `.json`, `p8-compare-fix2.log` / `.json`,
  `occlusion-fix2.log` / `occlusion-selftest.log` / `occlusion.json`,
  `boxtitle-fix2.log`, `spill-fix.log` / `spill-fix2.log`, `d2-fix.log`,
  `grep-fix.log` / `grep-fix2.log`, `export-fix.log`, `render-fix.log`,
  `render-driver.sh`, `render-fix-inner.log`, `webpdf-fix.log`,
  `fonts-p8baseline.log`, `print.txt`, `web.txt`, `print-plain.txt`, `web-plain.txt`,
  `old-hashes.txt`, `svg-new.txt`, `svg-after-scratch-run.txt`).

## Truth re-verified from source (before editing)

- applealmond.com/posts/334947 (published 2026-12-08): two separate mechanisms.
  第一重 登錄序號抽: TSMC 1張 (2名) + 現金1萬元 (20名); registration Dec 9–Feb 17,
  2027; drawn Feb 19, 2027 15:00. 第二重 開卡立即抽: TSMC 10股 (300名), revealed at
  card opening, no registration, unrelated to Feb 19. The brief's account matches
  the source exactly.

## Defect verification (before editing — confirmed present)

- Build-8 SHAs verified at start (all match the brief): print `bee6e8b0…` 12,060,873 B;
  web `46d117cf…`; text `74ab4061…`; ABSTRACT `b8e656b8…` 365 B.
- The error, in `content56.py`: para `:32` said the serial-number registration draw
  covers both the 1張 and the 10股 prizes; gloss `:34` (Spanish) said the same
  ("Con el código se sortean 1 acción … y 10 acciones …; el sorteo es el 19 de feb.");
  the fiche had no cash line and its draw line ("開獎：2027年2月19日") covered the
  10-share prize too.

## Fix — 10-share mechanism split (`content56.py`, 6 spots + box height)

| # | Where | Old | New |
|---|---|---|---|
| 1 | para `:32` | 登錄序號可以抽台積電股票1張（2名，約231萬元）及10股（300名）。 | 登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。 |
| 2 | gloss `:34` | Con el código se sortean 1 acción de TSMC (2 ganadores) y 10 acciones (300 ganadores); el sorteo es el 19 de feb. de 2027. | Con el código se sortean 1 acción de TSMC (2 ganadores) y 10.000 NT$ en efectivo (20 ganadores); el sorteo es el 19 de feb. de 2027. Al abrir la tarjeta se sortean al instante 10 acciones de TSMC (300 ganadores). |
| 3 | fiche `:126` | — | 現金獎：1萬元，20名 |
| 4 | fiche `:127` | 二獎：台積電10股，300名 | 二獎：台積電10股，300名，開卡立即抽 |
| 5 | fiche `:128` | 開獎：2027年2月19日 | 登錄抽開獎：2027年2月19日 |
| 6 | fiche Spanish summary `:131` | Sorteo: 19 de feb. de 2027. | Sorteo del registro: 19 de feb. de 2027. |
| 7 | fiche box `:119` | 470 | 580 (see below) |

- Para :32 and fiche lines :123–128 are byte-identical to core build 10. The Spanish
  gloss :34 and fiche summary :131 are the Spanish-layer rendering of the same split.
- Box height: core build 10 used 570. At 570 this edition still spilled: spill_sweep
  found 1 SPILL — the Spanish summary's last line '2027.' at +2.9 px below the box
  bottom (the Spanish summary is longer than the core's English line). 570 → 580
  clears it (0 SPILL); wording verbatim, box enlarged only as much as needed.
- Untouched (verified present after the fix): para :33 (序號登錄12月9日到2027年2月17日,
  2027年2月19日開獎); ex. 70 (福袋頭獎是什麼？, key C 台積電股票1張); ex. 76
  (福袋2027年___開獎。, key 2月19日); match set ("Bolsa de la suerte — 249 NT$,
  primer premio: acción de TSMC."). P5 CASCADE LESSON: all Spanish notes re-grepped
  for the same facts (10-share mechanism, Hi-Life dates, 冬至, spoonbill) — the gloss
  :34, fiche summary :131 and the three key notes are the only carriers; no stale
  wording left in the native-language layer.

## Earlier core fixes re-verified intact

- 冬至12月22日 (content7.py:141, P7 teaser; 12月21日 0×); 平安夜8年最大滿月12月24日
  (unchanged); Hi-Life 福袋12月1日開賣 (para + gloss + fiche); spoonbill 四分之一
  5× (para, fiche, ex. 90 option C, ex. 97 key, ex. 128 option C); 三分之一 2×, both
  MCQ distractor option B only; `Una cuarta parte` 3×; `Un tercio` / `un tercio` 0×;
  Bocchi 11月13日 2×; Leslie/工展會 2027年1月4日 3×; P3 Monet caption AIC 1906 1×.

## KIT §5 MCQ key balance — recounted, stale line fixed

- Recounted from the registry (79 MCQs: 單選 67 + 完形單選 12): **A 27 / B 25 / C 27**.
  No key changed in this fix. KIT §3 "Measured totals" still said A 27 / B 27 / C 25
  (stale since build 8, when ex. 90/128 moved B→C); fixed to A 27 / B 25 / C 27 now.
  The KIT Gates table already recorded the correct balance.

## Build procedure

- `run.py` ran ONLY in the scratch copy (`build/`), with `OUT` repointed to the
  scratch `svg/` in all 5 content modules. **Process note:** the first scratch run
  ran BEFORE the repointing (the edition modules hardcode an absolute OUT path to
  the edition dir), so it wrote through to the edition SVGs. Only p5 changed
  (b80bc9ea → 74b1120f, the 570-box version); the other 7 SVGs were byte-identical
  (verified by hash diff). The run was then re-done in the properly isolated scratch
  copy, which reproduced the same p5 deterministically; after the 570 → 580 change
  the final p5 (ddd8e033…) was copied into the edition dir. All Python via
  `tools/venv/bin/python` (Pillow 13.0.0); system python3 never used.
- Text export re-done from the new SVGs (`export_zhtw_textmd.py svg
  2026-w51-zh-tw-es.text.md "VOL.8 · Traditional Chinese text · Spanish explanations"`).
- The same edits were then applied to the edition's own `content56.py` (exec Python
  exact-string replacements, each asserted to occur exactly once) so the shipped SVGs
  are reproducible from the edition sources. Proof: `freeze.py baseline --build
  <edition dir> --core-svg <edition svg>` = 8/8 byte-identical, and the run left the
  shipped SVGs and PDFs unchanged.

## Gates (fix build 9, 2026-12-08)

| Gate | Result |
|---|---|
| `run.py` (scratch) | TOTAL 150 (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), rc=0, 0 overflow; P3-main 2357, P4-main 826 (core values), P5-main 2507, P6-main 457, P6-ex 1966, P7 teaser 2478.23, P8-keys flow 2516 |
| `checks.py` (edition) | CHECKS PASS; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (re-run of the scratch build reproduces the shipped SVGs); p5 new `ddd8e033…`, other 7 unchanged |
| `freeze.py diff` build 8 → build 9 | rc=0; p1–p4, p6–p8 +0/−0; p5 +29/−9. Added CJK: 46 (the fix text). The 6 "unexpected" added Latin strings are the intended new Spanish gloss reflow lines (`TSMC. Sorteo del registro: 19 de feb. de`, `acción de TSMC (2 ganadores) y 10.000 NT$`, etc.) — nothing else |
| `p8.py extract --total 150` | 150/150 noted |
| `p8.py compare` vs core build 10 | CLEAN, missing [] extra 0 keydiff [] |
| `occlusion_audit.py` (+ `--core`) | selftest OK (6 classes fired, clean controls silent); 0 flags; 0 NEW vs core |
| `boxtitle_check.py` | 49 titles, 753 body lines, 0 DEFECT, 0 OBSERVE, 0 marginal |
| `spill_sweep.py` | 42 boxes, 163 candidates, 0 SPILL, 163 OBSERVE (at 570: 1 SPILL, '2027.' +2.9 px below the fiche box; 580 clears it) |
| D2 eaten-space scan | 0 leading-space / 206 trailing-space runs (ASCII-space method; identical to build 8; the 28 full-width-space leading hits are intentional U+3000 furniture separators) |
| Font minima (PyMuPDF, both PDFs) | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt |
| P8 last baseline (PDF span origins, NOT flow cursor) | 1907.46 pt = SVG 2543.28 px < 2560 (last key-note span, Monet note, unchanged from build 8); footer at 1968.0 pt, clearance 60.54 pt; identical on print and web PDFs |
| TO-FILL in SVGs | 1 (P2 weather box, unchanged) |
| Print/web text | Content-identical; see adjudication below |
| 8 cards viewed | P1–P8 all viewed in full — no overflow, overlap, cut-off or occlusion; the new para/gloss/fiche all read correctly on P5 with the fiche box containing the full Spanish summary; P8 keys end inside the page with the footer clear |

## Print/web text adjudication (no new divergence — pre-existing, out of scope)

- `pdftotext -layout`: the new pair differs in exactly ONE line (line 7, P1):
  the masthead wordmark "Lucerna" sits one `-layout` column further right in the
  web PDF (subset-font metrics) than in print (system font). Character content
  and order are identical on all 8 pages — byte-for-byte the same diff as the
  cascade and build-8 pairs.
- `pdftotext` (plain): differs only in the P1 top-strip reorder (`香港` line 7
  vs 17 + blank lines) — the exact diff the KIT already documents, byte-for-byte
  the same diff as the cascade pair.
- Old-vs-new PDF text (new pair vs the build-8 pair): the only content changes are
  this fix's P5 passages; the remaining diff lines are single-column `-layout`
  spacing shifts on unchanged P5 lines (same artifact class as the P1 masthead
  column above). Long strings (the new para, the 二獎 fiche line, the Spanish gloss)
  do not match verbatim in `-layout` text because the layout interleaves the three
  columns — verified instead visually on the P5 card and by joined-text counts in
  the SVGs/text.md (see grep results below).

## Whole-edition grep results (fix build 9, joined-text counts)

- 「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；
  開卡立即抽台積電股票10股（300名），當場揭曉。」: SVGs 1×, text.md 1× (whitespace-
  flattened; `-layout` splits it across columns).
- 「現金獎：1萬元，20名」「二獎：台積電10股，300名，開卡立即抽」「登錄抽開獎：
  2027年2月19日」: SVGs 1×, text.md 1×, print text 1×, web text 1× (the 二獎 line
  is 0× in `-layout` text only — column interleave; visible in full on the P5 card).
- Old error strings 0× everywhere: 「登錄序號可以抽台積電股票1張」「及10股（300名）。」
  「Sorteo: 19 de feb」.
- Spanish split: `Sorteo del registro: 19 de feb. de 2027.` 1×, `10.000 NT$ en efectivo
  (20 ganadores)` 1×, `Al abrir la tarjeta se sortean al instante 10 acciones de TSMC
  (300 ganadores)` 1× — SVGs, text.md, print, web (whitespace-flattened).
- 「12月1日開賣」 1×, 「開賣：12月1日」 1× (SVGs / text.md / both PDFs);
  「12月9日開賣」 0× everywhere. 「序號登錄12月9日到2027年2月17日」 1×.
- 「冬至12月22日」 1×, 「冬至12月21日」 0×; 「平安夜8年最大滿月12月24日」 1×.
- 「四分之一」: SVGs 5×, text.md 5×, print text 5×, web text 5×.
  「三分之一」: 2× everywhere — both distractor option B only.
  「全球約三分之一」 0× everywhere. 「全球約四分之一」 2×.
  `Una cuarta parte` 3×; `Un tercio` / `un tercio` 0×.
- Cascade state intact in all four outputs: 「11月13日」 2×, 「2027年1月4日」 3×,
  「芝加哥藝術學院」 1×, TO-FILL 1×.

## Render (lock-gated)

- Lock queue (holder checked alive, none touched): cascade-zh-tw-pt-b7-dec08
  (pid 38197, started 12:58:12Z) → this agent. 5 s foreground poll throughout;
  claimed the lock at 13:00:08Z (pid 41975, long-lived sleeper, 1486 MB available).
  `render.py` RC=0 (13:00:26Z), `webpdf.py` RC=0 (13:01:00Z, WROTE 2,174,303 bytes,
  52,152 text bytes), lock released 13:01:00Z after verifying owner.txt still named
  my PID (next holder `fix-zh-tw-de-10share-dec08` claimed it at 13:01:56Z).

## Old → new files

| File | Old (correction build 8, measured at start) | New (fix build 9) |
|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12,060,873 B, `bee6e8b06ba8926f4c00fa7ee83cd8a9642bdb8f6137b91c541011c82dbc9705` | 12,062,535 B, `0ec71350687b82e03f8fd8a4fd254410f0d6360397320ba2bcaae9ea971a1220` |
| `Lucerna-VOL8-zh-tw-es-web.pdf` (web) | 2,170,938 B, `46d117cf2a0709fe8ffda9771d5a65dcac4765a2290f56ed90a2a6b24e7ba444` | 2,174,303 B, `b3382948c66965bc6132ef9c6ceba64af3f0b502c8b7acca73e3ce81d8b6e2e2` |
| `2026-w51-zh-tw-es.text.md` | 56,354 B, `74ab4061e283d61ac37dfa75abca318be6ddbfdd693b7e9cfdafa04681be0367` | 56,639 B, `54953ea54ef5507521186ef7bb1e1ab03348408b4f2a25834c9eaf76454d9432` |
| `ABSTRACT.txt` | 365 B, `b8e656b8cd3dc437ff6deb8ffcdd29dfc0683c00f903f1dd6a8ab1b2bd03d947` | unchanged |
| `svg/p5-youth.svg` | `b80bc9ea39b42a797c7412d2403b4f53c7836807df53c28d7bfcf6486fa13bbb` | `ddd8e033b3cd4175534579b5866c9ad21faa267faaa0e998523b3ea1f3686727` |
| `svg/p1-front.svg`, `p2-life.svg`, `p3-culture.svg`, `p4-sport.svg`, `p6-deep.svg`, `p7-lang.svg`, `p8-test.svg` | unchanged | unchanged |

- KIT §3/§5 + Gates table + Fix record updated to fix build 9 now. Self-proofread:
  `proofread-round4-self.md` (NEW file) — **Verdict: FINAL — 0 issues**.

## Open

- P2 weather box TO-FILL (Dec 14–20 daily temperatures after the CWA forecast
  ~Dec 13) is unchanged and still open, same as the core.
- Nothing published by this agent. A fresh independent proofread and a correction
  publish are the coordinator's next steps.
