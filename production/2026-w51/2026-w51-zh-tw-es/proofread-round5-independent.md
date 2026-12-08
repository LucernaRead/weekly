# Independent proofread — W51 zh-tw-es, build 9 (round 5, from scratch)

- Date: 2026-12-08. Proofreader: independent round-5 agent (did not build this edition).
- Edition: `2026-w51-zh-tw-es`, fix build 9 (ports core-zh-tw build 10, Hi-Life 10-share
  mechanism split only). Builder's self-proofread (`proofread-round4-self.md`,
  "FINAL — 0 issues") was NOT taken as evidence; every gate below was re-run from scratch.
- Scratch/logs: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-es-b9-r5-dec08/`
  (`checks-r5.log`, `run-r5.log`, `freeze-r5.log`, `freeze-diff-r5.log/.json`,
  `p8-extract-r5.log/.json`, `p8-compare-r5.log/.json`, `occlusion-r5.log/.json`,
  `boxtitle-r5.log`, `spill-r5.log`, `d2-r5.log`, `p8baseline-r5b.log`,
  `grep-r5*.log`, `mcq-r5.log`, `export-r5.log`, `print.txt`, `web.txt`,
  `print-plain.txt`, `web-plain.txt`, `svg-before-run-r5.txt`,
  `svg-after-run-r5.txt`, `svg-final-r5.txt`).
- No commit / push / lint run. Core directory untouched. No re-render needed
  (no defect found); the render lock was never claimed.

## 1. SHA verification (measured, not copied)

| File | Bytes | SHA-256 (measured) | Claim | Match |
|---|---|---|---|---|
| `Lucerna-VOL8-zh-tw-es.pdf` (print) | 12,062,535 | `0ec71350687b82e03f8fd8a4fd254410f0d6360397320ba2bcaae9ea971a1220` | same | YES |
| `Lucerna-VOL8-zh-tw-es-web.pdf` (web) | 2,174,303 | `b3382948c66965bc6132ef9c6ceba64af3f0b502c8b7acca73e3ce81d8b6e2e2` | same | YES |
| `2026-w51-zh-tw-es.text.md` | 56,639 | `54953ea54ef5507521186ef7bb1e1ab03348408b4f2a25834c9eaf76454d9432` | same | YES |
| `ABSTRACT.txt` | 365 | `b8e656b8cd3dc437ff6deb8ffcdd29dfc0683c00f903f1dd6a8ab1b2bd03d947` | unchanged | YES |
| `svg/p5-youth.svg` | — | `ddd8e033b3cd4175534579b5866c9ad21faa267faaa0e998523b3ea1f3686727` | `ddd8e033…` | YES |

KIT §3/§5 SHAs match the measured values above; KIT SVG hashes match all 8
measured SVG hashes. ABSTRACT.txt is the Spanish single-line abstract, unchanged.

## 2. Process-note verification (builder's first scratch run wrote through)

- Build-8 freeze baseline reconstructed from the correction scratch
  (`scratch-corr-zh-tw-es-dec08/build/svg/`, hashes identical to
  `scratch-fix-zh-tw-es-10share-dec08/old-hashes.txt`): p1 `ef88ff01…`,
  p2 `6c75137f…`, p3 `06753340…`, p4 `6b00e33b…`, p5 `b80bc9ea…`,
  p6 `bda8da3c…`, p7 `e9832eb9…`, p8 `c77201ac…`.
- Current SVGs: all 7 non-p5 files byte-identical to that baseline; only p5
  changed (`b80bc9ea…` → `ddd8e033…`). The write-through affected p5 only,
  exactly as the builder claimed.
- Shipped p5 is the 580-box version: `content56.py:119`
  `p.rect(rx, by4, CW, 580, fill=BOX)`; spill sweep 0 SPILL (see §3).
- My own scratch runs: `OUT` repointed to the scratch `svg/` in all 5 content
  modules BEFORE running; edition SVG hashes taken before, immediately after,
  and at the end of my runs are identical (`svg-before-run-r5.txt` =
  `svg-after-run-r5.txt` = `svg-final-r5.txt`). No write-through by me.

## 3. Mechanical gates (all re-run by me)

| Gate | Result |
|---|---|
| `checks.py` (edition) | **CHECKS PASS**, rc=0. All 8 phrases 2×; `SIMP_ONLY_HITS []`; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`). |
| `run.py` (scratch, OUT repointed) | TOTAL **150** (A2 44 / B1 74 / B2 32; pages 10/18/18/18/18/18/12/38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1), rc=0, **0 overflow**; P3-main 2357, P4-main 826, P5-main 2507, P6-main 457, P6-ex 1966, P7 teaser 2478.23, P8-keys flow 2516. |
| `freeze.py baseline` | **8/8 SVGs byte-identical** (re-run of the scratch build reproduces the shipped SVGs); shipped SVGs unchanged by the run. |
| `freeze.py diff` build 8 → build 9 | rc=0; p1–p4, p6–p8 +0/−0; p5 **+29/−9**. Added CJK: 46 (the fix text). The 6 added Latin strings are the intended new Spanish gloss reflow lines (`TSMC. Sorteo del registro: 19 de feb. de`, `acción de TSMC (2 ganadores) y 10.000 NT$`, etc.) — nothing else. |
| `p8.py extract --total 150` | **150/150 noted**. |
| `p8.py compare` vs core build 10 | **CLEAN, missing [] extra 0 keydiff []**. Core verified as build 10 (p5 `db78c2ec…`, round-8 independent proofread FINAL). |
| `occlusion_audit.py` (+ `--core`) | selftest OK (6 classes fired, clean controls silent); **0 flags; 0 NEW vs core**. |
| `boxtitle_check.py` | 49 titles, 753 body lines, **0 DEFECT, 0 OBSERVE, 0 marginal**. |
| `spill_sweep.py` | 42 boxes, 163 candidates, **0 SPILL**, 163 OBSERVE. |
| D2 eaten-space scan | 0 leading-space / 206 trailing-space runs (non-bare text nodes; ASCII-space method), **identical to build 8** (same scan on the build-8 SVG set: 0 / 206). The 28 U+3000 leading hits are intentional furniture separators. |
| Font minima (PyMuPDF, both PDFs) | [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt; **0 spans below 9.75 pt** on either PDF. |
| Text export reproduction | Re-ran `export_zhtw_textmd.py` from the shipped SVGs: output SHA `54953ea5…` — **byte-identical** to the shipped text.md. All 150 registry stems and all key notes present in the export (stem-check script). |
| Numbering | Registry numbers 1–150 continuous, no gap or duplicate. |

## 4. P8 last baseline — measured from PDF span origins (NOT flow cursor)

Measured independently with PyMuPDF on page 8 of both PDFs, excluding the
footer furniture (baseline y=1968.0 pt):

- Last key-note span: y = **1907.46 pt = SVG 2543.28 px** (key 37,
  `— «Nenúfares» de Monet se expone en el Museo Fubon.`), < 2560.
- Footer at 1968.0 pt; clearance **60.54 pt**.
- **Identical on print and web PDFs**; cross-checked against the SVG text nodes
  (max y < 2624 is 2543.28, same note). Matches the builder's claimed number exactly.
- (Naive "last span" without excluding the footer gives 1968.00 pt — that is the
  footer itself, `第8版／共8版`, not the keys zone.)

## 5. Cards viewed (all 8, in full)

- P1–P8 all viewed; no overflow, overlap, cut-off or occlusion; keys end inside
  the page with the footer clear on P8.
- P5 (the only changed page): the split para reads in full —
  「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日
  開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」; the Spanish gloss
  reads the same split (`Con el código se sortean 1 acción de TSMC (2 ganadores)
  y 10.000 NT$ en efectivo (20 ganadores); el sorteo es el 19 de feb. de 2027.
  Al abrir la tarjeta se sortean al instante 10 acciones de TSMC (300 ganadores).`);
  the fiche box contains all six lines including 「現金獎：1萬元，20名」,
  「二獎：台積電10股，300名，開卡立即抽」, 「登錄抽開獎：2027年2月19日」,
  and the Spanish summary ending `Sorteo del registro: 19 de feb. de 2027.`
  fully inside the box.
- Spanish-layer sweep for stale wording: `10 acciones` 1× (the instant-draw
  gloss only); `Sorteo: 19 de feb` 0×; `Sorteo del registro` 1×; no stale
  10-share wording remains in any Spanish note/gloss/key.
- P6: 四分之一 in para, gloss (`una cuarta parte`), ex. 90 options, ex. 97 key.
  P7 teaser: 「冬至12月22日、平安夜8年最大滿月12月24日」. P3 Monet caption
  (AIC 1906) intact.

## 6. Whole-edition grep (whitespace-insensitive joined-text counts)

- Split para / gloss / fiche lines: 1× each in SVG and text.md; 1× each in both
  PDFs in plain mode (the `-layout` mode splits them across columns, as the
  builder noted — verified visually on the P5 card instead).
- Old error strings 0× everywhere: 「登錄序號可以抽台積電股票1張」,
  「及10股（300名）。」, `Sorteo: 19 de feb`.
- 「序號登錄12月9日到2027年2月17日」 1×; 「12月1日開賣」 1×,
  「開賣：12月1日」 1×; 「12月9日開賣」 0×.
- 「冬至12月22日」 1×, 「冬至12月21日」 0×; 「平安夜8年最大滿月12月24日」 1×.
- 「四分之一」 5×, 「三分之一」 2× (both MCQ distractor option B only),
  「全球約四分之一」 2×, 「全球約三分之一」 0×; `Una cuarta parte` 3×,
  `Un tercio` / `un tercio` 0×.
- 「11月13日」 2×, 「2027年1月4日」 3×, 「芝加哥藝術學院」 1×, TO-FILL 1×.
- `2月19日`: 19 occurrences in SVG joined text = 19 in PDF (per-page PyMuPDF
  counts P4 11 / P5 3 / P7 2 / P8 3 agree exactly; the plain-mode pdftotext
  count of 18 is a line-break split artifact on one `12月19日`).

## 7. Facts freshly checked against sources (builder's citations not trusted)

- **(a) 10-share split** — applealmond.com/posts/334947 (re-read 2026-12-08):
  two mechanisms. 第一重 登錄序號抽: TSMC 1張 ×2名 + 現金10,000元 ×20名,
  registration Dec 9–Feb 17, 2027, drawn Feb 19, 2027 15:00. 第二重 開卡立即抽:
  TSMC 10股 ×300名, revealed at card opening, no registration
  ("與登錄序號抽出的整張台積電股票是不同獎項"). Corroborated by CTEE
  (ctee.com.tw, 2026-12-03) and 住展雜誌. The edition's wording matches exactly.
  (Also confirms 約231萬元: CTEE — TSMC at NT$2,315 → 1張 ≈ NT$2.315M, "逾231萬元".)
- **(b) 冬至 Dec 22, 2026** — CWA monthly astronomy page:
  "2026年臺灣時間12月22日4時50分為「冬至」". The edition's 12月22日 is correct;
  12月21日 would be the US-local date of the same instant.
- **(c) Hi-Life 249元福袋 on sale Dec 1** — applealmond price table:
  羊年福袋 249元, 12/1, 限量10萬袋. Correct.
- **(d) Spoonbill 四分之一** — 2026 census (HKBWS / Wild Bird Federation Taiwan,
  bird.org.tw): global 7,746, Taiwan 4,719, Tainan 2,034 → 2,034 ÷ 7,746 = 26.26%
  ≈ one in four. "大約每四隻就有一隻在台南過冬" (same source). Correct.
- **(e) 平安夜滿月 Dec 24** — CWA monthly astronomy page: "年度最大滿月
  2026-12-24…12月24日09時28分為望…是今年度最大滿月"; Taipei Astronomical
  Museum (via CNA, 2026-12-03): "24日平安夜…自2018年以來的最大滿月"
  ("8年來最大滿月"). Correct.
- **Unchanged items re-verified**: para :33 (registration Dec 9–Feb 17, draw
  Feb 19) present 1×; ex. 70 (福袋頭獎是什麼？) key **C** 台積電股票1張;
  ex. 76 (福袋2027年___開獎。) key **2月19日** — both confirmed from the
  registry and on the P5/P8 cards.
- **Weekdays** (`date -d`, Asia/Taipei): Dec 14 Mon, Dec 15 Tue, Dec 16 Wed,
  Dec 17 Thu, Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue, Dec 24 Thu,
  Feb 19 2027 Fri — all consistent with the edition's stated weekdays.

## 8. KIT §5 MCQ key balance — recounted from the registry

79 MCQs (單選 67 + 完形單選 12): **A 27 / B 25 / C 27**. Matches the KIT.
No key changed in this build.

## 9. Print/web text comparison

- `pdftotext -layout`: the pair differs in exactly ONE line (line 7, P1) — the
  masthead wordmark "Lucerna" one column further right in web (subset-font
  metrics). Same pre-existing diff as the cascade and build-8 pairs.
- `pdftotext` plain: differs only in the P1 top-strip reorder (`香港` line 7
  vs 17 + blank lines) — the exact diff the KIT already documents.
- No new divergence. Content-identical on all 8 pages.

## 10. Adjudication (settled — not re-litigated)

- The `.text.md` export header (week slug, "production source manuscript
  (build-dir sources)", build source file names, "from the exercise registry",
  "## Page P1" headings) is the SHARED export_text.py template, byte-identical
  in every sibling and already in all published editions. Systemic template
  observation, NOT a defect for this edition. Not rewritten, does not block
  the verdict.

## 11. Open item (pre-existing, same as core — not a defect of this build)

- P2 weather box TO-FILL (Dec 14–20 daily temperatures, after the CWA forecast
  ~Dec 13): 1 occurrence, unchanged, same as the core.

## Issues found

None. 0 issues found in this full round from scratch.

**Verdict: FINAL — 0 issues.**
