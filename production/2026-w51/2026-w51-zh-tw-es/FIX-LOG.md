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
