# FIX3-LOG — W51 2026-w51-pt-ja (round-3 fix, 2026-12-08/09)

Agent: fix-pt-ja-r3-dec08. Base: `proofread-round3-independent.md`
(round 3, Verdict NOT FINAL — 9 issues, one defect class). Nothing else
was altered. No commit, push or publication (out of scope); core-pt not
touched; no other edition touched; nothing deleted; no git operations.

## 1. Defect (round 3, one class — Japanese kinsoku 禁則処理)

The renderer (`svglib.wrap`, greedy, no kinsoku handling) wrapped 9
Japanese explanation strings so that closing punctuation landed alone at
a line start (。、、) or an opening bracket ended a line (（). All 9 are
in the Japanese explanation layer; no Portuguese text is affected.
Round 1 and round 2 missed this class (no gate checks kinsoku).

## 2. Root cause

`wrap()` packs tokens greedily to the column width with no rule against
a line beginning with closing punctuation or ending with an opening
bracket. When a string's length lands exactly on the wrap boundary, the
final `。` (or a `、` after a Latin token) spills onto its own line.
Fix per instance: shorten/reword the string so the wrap moves; the
wrapper itself was left unchanged (a wrapper change would touch every
edition sharing the code — out of scope for a single-edition fix).

## 3. Method — simulate before editing

Before touching any source, every current string was run through the
renderer's own `wrap()` (`kinsoku_sim.py`, imports `svglib` only — no
content module was ever imported directly). The simulation reproduced
all 9 reported orphans exactly, including the negative control: the
Q92 line (`92. A — ...`) wraps clean on one line, which is why the
proofreader flagged only Q127 for the shared note string.

Three proofreader suggestions were REJECTED by simulation (not by taste):
- Q90 `送信` → `送る`: same length (2 chars), wrap unchanged — still orphaned.
- Q32 `第4のろうそくは20日、紫色に灯る`: net 0 chars, wrap unchanged — still orphaned.
- B1 bridge tail-only (`単数・複数で`): fixes the lone `。` but the
  line-start `、` survives — the L2/L3 break is upstream of the tail, so
  an upstream shortening was needed as well.
- Q128 `トマス・ナストが` → `ナストが` (−4): moves `（1881年` up but
  leaves `）` starting line 2 — a NEW violation. Rejected.

Chosen fixes were all verified clean in simulation first, then confirmed
on the real SVGs after render (§5).

## 4. Source changes (7 strings, 5 files — in-map only)

| # | Location | Old → New | Δ |
|---|---|---|---|
| 1 | `content12.py:108` P1 gloss | `映画の初上映：今週は二つの大作が初登場。` → `映画の初上映：二つの大作が初登場。` (drop `今週は`) | −3 |
| 2 | `content34.py:140` P4 E VOCÊ? | `…ポルトガル語で二文書いて編集部に送ろう。` → `…ポルトガル語で二文書いて送ろう。` (drop `編集部に`; destination implied by the reader-submission box) | −4 |
| 3+9 | `content7.py:36` P7 B1 bridge | `マネ・ガリンシャ競技場での決勝を語るときは…単数と複数の両方で。` → `マネ・ガリンシャ競技場の決勝を語るときは…単数・複数で。` (upstream −1 moves the L2/L3 break so L2 ends with `、` and L3 starts with `descontar`; tail −3) | −4 |
| 4 | `content7.py:19` P7 A2 bridge | `…覚えておこう：ブラジルでは…` → `…覚えよう：ブラジルでは…` | −2 |
| 5 | `content8.py:45` + `content56.py:218` Q127/Q92 note | `50.4%＝ウイルス特定済みSRAG死者に占めるコロナの割合。` → `…コロナ割合。` (same string in both files, changed identically; Q92's line was already clean and stays clean) | −1 ×2 |
| 6 | `content56.py:214` Q90 note | `保健省はワクチン接種を促すメッセージをWhatsAppで送信。` → `保健省は接種を促すメッセージをWhatsAppで送信。` (drop `ワクチン`; vaccination clear from the stem) | −4 |
| 7 | `content34.py:77` Q32 note | `第4のろうそくは20日に灯る、紫色。ピンクは13日に灯った。` → `第4のろうそくは20日に灯る紫色。ピンクは13日に灯った。` (drop the `、` after `灯る`; tense untouched) | −1 |
| 8 | `content8.py:47` Q128 note | `トマス・ナストが『メリー・オールド・サンタクロース』（1881年）を描いた。` → `トマス・ナスト氏が『…』（1881年）を描いた。` | +1 |

Notes:
- Q128: `が` → `氏が` (+1) pushes `（1881年）を描いた。` onto line 2
  whole. A line STARTING with `（` is not a kinsoku violation under the
  stated class (line-start bans closing punctuation; line-end bans
  opening brackets), and `（1881年）` stays together; this minimal change
  was preferred over rewording the year before the title.
- NOT changed: the P3 E VOCÊ? box (`content34.py:46`, same `編集部に送ろう。`
  tail, wraps fine — not flagged); Q150 and Q112 (already correct in R3,
  re-verified in §6, untouched).
- Old strings: 0 occurrences remain in `content*.py`; the 8 old source
  strings are absent from `text.md` (checked mechanically, §5).

## 5. Re-export + re-render

- text.md re-exported with the fix2 export script
  (`scratch-fix-pt-ja-q150-export-dec08/export_text_fanout_fix2.py`, copied
  to this scratch as `export_text_fanout_fix3.py`): diff OLD × new is
  exactly 9 lines (the 9 fix locations, §4); 150 exercises; registry
  keydiff vs core `[]`. New size 51,953 B (was 52,010).
- Render under the shared lock (`tools/render.lock.d/owner.txt`): waited
  for holder `fix-pt-nl-r2-dec08` (5 s polling, 13 attempts), claimed as
  `fix-pt-ja-r3-dec08` 23:58:43Z, released 00:01:12Z. Memory available
  1,369 MB (≥500 MB required). Driver: `render_driver_fix3.sh`
  (run.py → render.py → webpdf.py, all under the one lock hold).
- `run.py`: rc=0, **0 FLOW OVERFLOW / 0 HEAD TOO WIDE**, TOTAL 150
  (A2 48 / B1 71 / B2 31), model words 100. Log: `run-fix3.log`.
- SVGs: only `p1-capa`, `p4-esporte`, `p7-lingua`, `p8-avaliacao` changed
  hash; P2/P3/P5/P6 byte-identical. Cards: same four changed.
  P1 col3 ends 1831.5 (was 1861.6), P4 col3 ends 818.0 (was 848.5),
  P7-a2 ends 1220 (was 1249), P7-b1 ends 1154 (was 1184),
  P8-keys ends 2329 (was 2374).

## 6. Verification of the 9 spots (mechanical + visual)

- Kinsoku sweep over the NEW shipped SVGs (`kinsoku_sweep_svg6.py`):
  groups `<text>` by baseline y, splits y-groups into visual lines, plus
  a per-column edge-run check (buckets by column x-range, so a violation
  in one column cannot hide behind another column's text at the same y).
  **1,507 visual lines on 8 pages: 0 violations** — no line starts with
  closing punctuation, none ends with an opening bracket. All 9 fixed
  strings located on clean single lines (Q128's `（1881年）を描いた。`
  whole on line 2). Log: `kinsoku_sweep_fix3d.log`.
  - Two earlier sweep versions caught their own artifacts first: v3's
    50 px gap merged adjacent-column lines at the same y (Q50+Q90,
    Q52+Q92); v4's 10 px gap over-split runs (DejaVu `—` runs are wider
    than the crude estimate). v6 keeps the 50 px line split and closes
    the merged-column hole with the per-column edge-run check; a
    lone-punctuation-element check was tried and discarded after proving
    it flags single-character font RUNS mid-line (e.g. the `。` after
    `R$ 6.00` in `4. 6 — 1口の賭け金はR$ 6.00。`), not lines.
- Visual QC (2× crops of the new cards, in scratch): `qc-p1-gloss.png`,
  `qc-p4-evoce.png`, `qc-p7-b1-bridge.png`, `qc-p7-a2-bridge.png`,
  `qc-p8-col3-q127-q128-q92.png`, `qc-p8-q90.png`, `qc-p8-q32.png`,
  `qc-p8-q92b.png` — all 9 spots viewed, all clean (Q92 needed its own
  crop: it sits in column 2, x=989, not column 3).
- No 10th instance: the sweep above IS the full-edition sweep (all 8
  pages, 1,507 lines) — no further line-edge violation exists.

## 7. Gates (re-run after the fix, on the new artifacts)

- `freeze.py baseline` (edition, from its own sources): **8/8 SVGs
  byte-identical**, rc=0. Log: `freeze-fix3.log`.
- `freeze.py diff` (core → edition, non-strict): rc=0; added CJK
  **3865** (R3: 3884; −19 = exactly the sum of the §4 edits), added
  Latin strings 284 (unchanged). Log: `freeze-diff-fix3.log`.
- `p8.py extract --total 150`: **150/150**. `p8.py compare` vs the
  rebuilt core p8 (`freeze-true/svg/`): **CLEAN, missing=[] extra_count=0
  keydiff=[]**, rc=0. Logs: `p8-extract-fix3.log`, `p8-compare-fix3.log`.
- `three_way_check.py`: (a) registry vs core **150/150**; (b) registry vs
  printed keys **149/150**, mismatch only Q150 (known artifact, same as
  en-ja); (c) key-in-article 64 checked, **0 missing**. Log:
  `three-way-fix3.log`.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**, rc=0. Logs: `occlusion-selftest-fix3.log`,
  `occlusion-fix3.log`.
- `boxtitle_check.py`: 20 titles, 300 body lines, **0 DEFECT, 0 OBSERVE,
  0 marginal** (was 301 lines — the B1 bridge lost a line).
- `spill_sweep.py`: 31 boxes, 81 candidates, **0 SPILL, 81 OBSERVE**
  (was 82 — the P1 gloss lost a line).
- pdftotext print vs web: **byte-identical** (plain 50,803 B; `-layout`
  107,480 B). Both PDFs 8 pages, 1462.5×2025 pt.
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (above the 9.75 pt
  floor), true last baseline (max span origin y) **1968.0 / 2025 pt**
  (57 pt spare).
- Q150/Q112 regression (both PDFs): `150. ✓ モデル文は下（100語）` 1×,
  `Texto modelo abaixo` 0×, Q112 new note 1×, old form 0×. Untouched.
- `WEEKLY-KIT.md`: Deliverables SHAs/sizes updated to the new files
  (the R3 observation — KIT still listed pre-fix2 SHAs — is fixed);
  flow-end positions, freeze-diff totals, boxtitle/spill/export/
  pdftotext numbers updated to the re-measured values; fix3 history
  entry added. No stale SHA or size remains in the KIT (grep-verified).

## 8. SHAs (4 files)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` (NEW) | 51,953 | `078e3009c337dda266bfa055397f513f51e86ab6b491d757bb205c83c70ad4ee` |
| `Lucerna-VOL8.pdf` (NEW) | 12,758,682 | `f62bfb1dc402dbfcb78640ddb28c07f427ff2900d702d4875c8846d96b626a0a` |
| `Lucerna-VOL8.web.pdf` (NEW) | 1,368,022 | `e2e8ef883151aa7aa2d4e49e9d979deb991af6e62eb8fe5e4fa587d4e7ad8874` |
| `ABSTRACT.txt` (UNCHANGED) | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` |

Previous (pre-fix3): text.md `b52f912b…` (52,010 B); print
`710786b6…` (12,761,019 B); web `794b69b7…` (1,370,271 B).
Core-pt untouched: shipped `core-pt/svg/p8-avaliacao.svg` still
`aba91276bff825bb831611f54aad4929fd25d943b347f75c31d325ea6ffaa985`
(R3-verified value); core file mtimes all pre-date this fix.

## 9. Next step

After this fix, a NEW full independent proofreading round (round 4,
SOP §8.4) is required on the new render — this log is not a FINAL.

Scratch for this fix:
`hidden_files/w51/scratch-fix-pt-ja-r3-dec08/` (simulation scripts +
logs, export script, render driver + logs, sweep scripts + logs, gate
logs, SHA snapshots, QC crops, OLD text.md copy).
