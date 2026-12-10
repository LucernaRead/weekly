# FIX6-LOG — W51 pt-ja, kinsoku round-6 fixes (published-edition correction, second round), 2026-12-10

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-pt-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-pt-ja-r6-dec09/`
Basis: FIX5 build (round 6 proofread, NOT FINAL — 2 kinsoku issues). Core:
core-pt round-3 FINAL, **not touched** (freeze baseline 8/8 reproduces the
shipped core SVGs byte-identically; all core-pt `*.py` mtimes still
2026-12-07). No insert, no commit, no push, no index.json change. A fresh
full proofread round (round 7) follows; the correction publish is a
separate agent's job.

## Defects (2, round-6 proofreader adjudicated as real issues)

Both are JIS X 4051 line-head kinsoku violations (W3C JLReq): a dependent
character stranded at line head by a mid-word wrap in the Japanese
explanation layer. Precedent: fr-ja round 2 treated a small-kana line
start as a real issue.

1. **P3 photo caption** — `リッチー` split as `リッチ` + `ー`: visual line
   y=692.95 started `ーが公演する。` (previous line y=667.3 ended
   `…ライオネル・リッチ`).
2. **P6 section-A instruction** — `ましょう` split as `まし` + `ょう`:
   visual line y=2087.22 was `ょう。` (previous line y=2057.5 ended
   `…選びまし`).

## Starting SHAs verified (before any edit — matched the brief exactly)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,956 | `e82f0b32452883db0fe77df43e8bb1376b64062a1fdf898a046bc4154f877caa` |
| `Lucerna-VOL8.pdf` (print) | 12,756,384 | `979e13277cf899dd0f2631b7f98b787f2ce465c788efa08daeb7cbb99f8f0b24` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 785,816 | `49a19cb0012fee617dbc5d87d2fe5e37093d33f7cd674eab06478000a07a818a` |
| `ABSTRACT.txt` | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` |

Pre-fix backups (text.md, ABSTRACT.txt, both PDFs, content34.py,
content56.py, all 8 SVGs) in `scratch-fix-pt-ja-r6-dec09/backup/`.

## Fix — reword the two Japanese source strings only

Both candidates were chosen by simulating the edition's own
`svglib.wrap()` offline (`sim_wrap_fix6.py`, `search_p3_fix6.py`,
`search_p3_fix6b.py` — PIL-measured, same size/width as the build) and
then confirmed on a trial render before touching the shipped files.
The simulator reproduces the shipped FIX5 wraps exactly, so its
predictions were trusted — and the trial render matched them line for
line.

### P6 — adopted the proofreader's suggested form (brief §修复内容)

- `content56.py:198`
- Old: `上の二つの表を見て、正しい答えを選びましょう。`
- New: `上の二つの表を見て、正しい答えを選んでください。`
- Sim (bridge, sans 20.5, w 422.5): old wraps `…選びまし` / `ょう。`
  (BAD); new wraps `…選んでく` / `ださい。` (clean).
- Meaning identical (polite request form; the other four
  `…選びましょう。` section bridges on P2–P5 are different strings and
  were NOT touched — `選びましょう` still occurs 4× in the new text.md,
  all of them the untouched bridges).

### P3 — reworded the caption head so リッチー no longer straddles the break

- `content34.py:28`
- Old: `2021年ブダペストでのコンサート：舞台の光とサングラスの歌手——今週、サンパウロではスレイヤー、ロベルト・カルロス、ライオネル・リッチーが公演する。`
- New: `2021年ブダペストでのコンサート：舞台の光とサングラスをかけた歌手——今週、サンパウロではスレイヤー、ロベルト・カルロス、ライオネル・リッチーが公演する。`
- Change: `サングラスの歌手` → `サングラスをかけた歌手` ("the singer
  wearing sunglasses" instead of "the sunglasses' singer"; same
  meaning, same photo description, +3 chars). All three artist names
  keep their separators; no information lost.
- Why this form: the search tried 63+ candidates. Single-char deletions
  only fix the break by deleting a `、`/`・` between artist names
  (`スレイヤーロベルト・カルロス`, `ロベルトカルロス`,
  `ライオネルリッチー` — all bad Japanese). Deleting `今週、` or `舞台の`
  also passes the sweep but loses meaning and splits `公演` across the
  break instead. The chosen +3 form keeps every word intact, keeps
  リッチー whole on one line, and leaves no orphan line.
- Sim (caption, serif 19, w 422.5): old wraps `…リッチ` / `ーが公演する。`
  (BAD); new wraps `サングラスをかけた歌手——今週、サンパウロでは` /
  `スレイヤー、ロベルト・カルロス、ライオネル・` / `リッチーが公演する。`
  (clean; the line ending in `・` is a break *after* the middle dot,
  permitted — the sweep flags only line-start closing punctuation and
  line-end opening brackets).

Nothing else changed: no other source string, no core-pt file, no
`svglib.py`, no tool, no other edition. `content56.py:66` (`5ページの記事…選びましょう。`)
is a different string and is untouched.

## Re-render

- Render lock `tools/render.lock.d/`: held by `w51-fix-fr-ko` on arrival
  (claimed 2026-12-10T06:38:22Z); waited, did not touch their lock.
  Lock free at ~06:45Z; claimed 06:53:23Z as `w51-fix-pt-ja-r6`.
  Memory gate (≥500 MB available) failed on first check (425 MB, then
  a steady decline 451 → 284 MB over ~3 min — host memory churn from
  other cells); waited with the lock held and re-polled every 30 s.
  Memory recovered 226 → 604 → 736 MB; trial render started at 744 MB
  available, real render at 605 MB. Lock released 07:02Z after
  `webpdf.py` (directory left in place, `owner.txt` removed).
- Trial run in a scratch build-copy first: `run.py` rc=0, TOTAL **150**
  (A2 48 / B1 71 / B2 31; per page 10/18/18/18/18/18/12/38; model essay
  100 words) — identical flow numbers to FIX5. Trial kinsoku sweep:
  **1,390 visual lines, 0 violations, 0 strict-notes**; the all-lines
  dump differs from FIX5 in exactly 5 lines (3 P3 + 2 P6).
- Real-dir `run.py` rc=0, TOTAL **150**, same flow numbers; 0 FLOW
  OVERFLOW / HEAD TOO WIDE / BOX TITLE TOO WIDE. Shipped SVGs
  byte-identical to the trial SVGs (`diff -r` clean).
- `render.py` rc=0, 8 cards + print PDF **12,757,578 B**.
- `webpdf.py` rc=0, web PDF (pre-slim) **1,365,829 B**, 50,818 text
  bytes; its font report lists only `NotoSansCJKJP` /
  `NotoSerifCJKJP` (+ Newsreader, UnifrakturMaguntia) — 0 SC.
- Shipped into the edition dir: `svg/` (8), `cards/` (8), print PDF,
  web PDF (slimmed, see below). Pre-slim web PDF kept only as
  `scratch-fix-pt-ja-r6-dec09/slim/orig.web.pdf`.

## Gates re-run (all green)

- `verify-pt-ja.py` (FIX5 script, repointed at this scratch): rc=0,
  **33 PASS, 0 FAIL** — TOTAL 150, numbering continuous, SVGs
  byte-identical after the run, SOP 1.1 style audit True, P7 verbatim
  3/3 (≥1x each), 12/12 stale/forbidden strings absent, TO-FILL exactly
  1x (inherited P3 item), CJK on all 8 pages, SVG font families
  Newsreader 1879 + Noto Sans CJK JP 294 + Noto Serif CJK JP 367 +
  UnifrakturMaguntia 1 (**0 SC**), P1 headline 30/56 chars, footer +
  page line on all 8 pages, masthead/subtitle/week header present, P1
  top band no overlap (14 elements), P1 kicker span 1168.4/1774, P6
  olive bars 352.8/347.2, MODEL 100 words, model label (100語) present,
  P8 min font 10.125 pt (floor 9.75), Q98 prints plural, Q150 prints ✓,
  registry freeze vs core keydiff **[98]** only (deliberate), notes
  translated 150/150.
- `freeze.py baseline` (core-pt rebuild): **8/8 SVGs byte-identical**,
  rc=0; core integrity: shipped core SVGs unchanged by the run.
  `freeze.py baseline` (edition, from its own sources): **8/8 SVGs
  byte-identical**, rc=0.
- `freeze.py diff` (true core, rebuilt): rc=0; added CJK **3869**
  (FIX5: 3865 — the +4 is exactly the two rewordings: P3 355→358
  CJK chars, P6 172→173; all other pages identical to FIX5),
  added Latin **286 strings** (unchanged); per page +61/−30, +61/−33,
  +69/−42, +62/−36, +72/−38, +42/−26, +86/−43, +678/−204.
  `freeze.py diff --strict-cjk`: rc=1 (**EXPECTED**, ja-reader
  pattern — the added CJK is the Japanese explanation layer by
  design, same totals 3869/286).
- `p8.py extract`: noted set **150/150**; `p8.py compare` vs the
  rebuilt core p8: **CLEAN** (missing=[] extra_count=0 keydiff=[98] —
  the deliberate FIX4 key).
- `three_way_check.py`: (a) registry keys vs core **149/150**, diff
  only Q98 (deliberate); (b) registry vs printed keys **149/150**,
  mismatch only Q150 (registry key `Texto modelo abaixo` vs printed
  `✓` — known artifact); (c) key-in-article 64 checked, **0 missing**.
- Registry diff vs FIX5 (`registry.json` re-dumped): 150 entries,
  **keys identical, page/level identical, 0 entry diffs** — the 150
  answer keys are unchanged by this fix.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent); real audit **0 flags**; core 0 flags; NEW vs
  core 0.
- `boxtitle_check.py`: **0 DEFECT, 0 OBSERVE, 0 marginal** (20 titles,
  300 body lines).
- `spill_sweep.py`: **0 SPILL, 81 OBSERVE** (31 boxes, 81 candidates —
  same as FIX5).
- `style_check.py` (print PDF + svg/): rc=0; 8 pages; P8 min font
  10.12 pt (floor 9.75); badges 141 total, 0 mismatches, Latin-only;
  paper #fbfaf6 present; VOL.4/5 counts 0.
- `pdf_edge_scan.py`: rc=0; **8 pages, 0 TOUCH, 0 NEAR**.
- P8 (PyMuPDF, both PDFs): min font **10.125 pt** (floor 9.75), true
  last baseline (max span origin y) **1968.0 / 2025 pt** (57 pt spare)
  — unchanged from FIX4/FIX5.
- `.text.md` re-export (`export_text_fanout.py`; `core-registry.json`
  re-dumped with `dump_core_reg.py`): fresh export 52,002 B; after
  restoring the known Q150 exporter artifact line to the shipped ✓
  form (it matches the printed P8 text layer in both new PDFs:
  `150. ✓ モデル文は下（100語）` 1×, `Texto modelo abaixo` 0×),
  the diff vs the pre-fix shipped file is **exactly two lines**
  (see below). Numbering: Answers appendix 150 entries, continuous
  1–150; body 138 `EXERCISE:` + 24 `MATCH:` lines (same structure as
  pre-fix); item 150 intact. Registry keydiff vs core **[98]**
  (deliberate). The `append_answers.py` fullwidth-`（` bug was not
  touched (Answers were not re-derived from that path).
- Q150 regression (both PDFs): `150. ✓ モデル文は下（100語）` 1×,
  `Texto modelo abaixo` 0× in print text. Q98 in print text:
  `98. internações` 1×. Untouched.
- Web PDF re-slim (`tools/flate_to_jpeg.py --quality 80`):
  1,365,829 → **786,902 B (57.6%)**; 5/5 DCTDecode (pdfimages +
  pikepdf), 0 Flate; `pdftotext` slim vs print byte-identical (plain
  50,818 B, md5 `e27217d7…`; -layout 107,492 B); render diff
  web-vs-slim worst **0.000333 ≤ 0.0005** (P1 0.000252, P2 0.000000,
  P3 0.000333, P4 0.000000, P5 0.000176, P6 0.000000, P7 0.000135,
  P8 0.000070); 8 pages. See `SLIM-LOG.md` (rewritten for FIX6; the
  FIX5 slim is recorded there as superseded history).

## JP font verification

- Print PDF `pdffonts`: **18 CJKjp subsets, 0 CJKsc**.
- Web PDF `pdffonts` (pre-slim and slimmed): **18 CJKJP subsets, 0 CJKSC**.
- All 8 shipped SVGs: 294 `font-family="Noto Sans CJK JP"` + 367
  `font-family="Noto Serif CJK JP"` elements, **0 SC**.
- Pre-fix print text layer md5 `b41c51d0…` (matches the FIX5-recorded
  value, confirming the backup); new print text md5 `e27217d7…` —
  the difference is exactly the two reworded strings
  (`サングラスをかけた歌手` 1×, `サングラスの歌手` 0×,
  `選びまし` 0×, `選んでく` 1× in the new print text).

## Whole-edition re-sweeps

- Kinsoku (`kinsoku_sweep_fix6.py`, the round-6 sweep script repointed
  at the shipped SVGs; trial run first on the trial build): **total
  visual lines 1,390; 0 violations; 0 strict-notes** (was 0 violations
  + 2 strict-notes in FIX5/round 6 — both notes are gone). The two
  fixed lines in the shipped SVGs:
  1. P3 y=692.95 `リッチーが公演する。` (continuation of y=667.3
     `スレイヤー、ロベルト・カルロス、ライオネル・`).
  2. P6 y=2087.22 `ださい。` (continuation of y=2057.5
     `上の二つの表を見て、正しい答えを選んでく`).
- Simplified residue (`scan_simplified_fix5.py`, repointed; OpenCC s2t
  + EUC-JP refinement): rendered text (8 SVGs + `.text.md` +
  ABSTRACT.txt, 280 distinct CJK chars, 3,210 occurrences)
  **0 chars, 0 occurrences**. Build sources: 21 s2t-changing chars,
  19 legitimate Japanese kanji in EUC-JP; the 2 not in EUC-JP are the
  same non-rendered code text as FIX5 — `帯` in a `svglib.py` comment
  and `語` in a `gates_core.py` check string (that file is not imported
  by the build). 0 occurrences in any SVG / `.text.md` / ABSTRACT.

## Text diff verification (new .text.md vs pre-fix shipped file)

Exactly two changed lines, nothing else (`text-diff-fix6.txt`):

```diff
325c325
< 2021年ブダペストでのコンサート：舞台の光とサングラスの歌手——今週、サンパウロではスレイヤー、ロベルト・カルロス、ライオネル・リッチーが公演する。
---
> 2021年ブダペストでのコンサート：舞台の光とサングラスをかけた歌手——今週、サンパウロではスレイヤー、ロベルト・カルロス、ライオネル・リッチーが公演する。
735c735
< 上の二つの表を見て、正しい答えを選びましょう。
---
> 上の二つの表を見て、正しい答えを選んでください。
```

## P3/P6 visual check (rendered cards, zoomed crops)

- P3 caption (`qc-p3-caption.png`): 4 lines, last line
  `リッチーが公演する。` — リッチー whole on one line, no ー at line
  head; credit line `Foto: Ruda Jesień / Wikimedia Commons — CC0`
  clean below, no collision.
- P6 bridge (`qc-p6-bridge.png`): `上の二つの表を見て、正しい答えを
  選んでく` / `ださい。` — clean, no small kana at line head.
- Both crops show correct JP glyphs. The all-lines dump proves no other
  visual line in the edition changed (exactly 5 lines differ from FIX5:
  3 P3 + 2 P6).

## New SHAs (FIX6)

| file | bytes | sha256 |
|---|---|---|
| `2026-w51-pt-ja.text.md` | 51,968 | `66e60d34b0b39feb7c995887c80cae5d7dc3b473d1f9a7a5ee9c39ad257478f0` |
| `Lucerna-VOL8.pdf` (print) | 12,757,578 | `1b2a0c7b33f3a64f9280d97140ed0efafeaa39b682ed8ab9ca53f6d47abfdb40` |
| `Lucerna-VOL8.web.pdf` (web, flate-slimmed, shipped) | 786,902 | `dea954f449f6bb699c274f27d35e566aef6e36058de2bd29adddb4f9698789b5` |
| `ABSTRACT.txt` | 493 | `f9c45c0ea598d99c7e5b9bb4cc8d9deed673758c6cd701fcf211350ec1b527ab` (unchanged) |

Web PDF intermediate (webpdf.py output, before flate_to_jpeg — not shipped):
1,365,829 B, sha256 `815e892a799753f5cceb667db6500297b864f4f02697c4c2ae1c71b311a6a54c`,
kept only as `scratch-fix-pt-ja-r6-dec09/slim/orig.web.pdf`.

## Left as-is (inherited from the core / pre-existing, NOT fixed — same as FIX5)

P2 SPILL-free / P4 boxtitle OBSERVE-free state unchanged (boxtitle 0/0/0,
spill 0 SPILL — same as FIX5); P8 short tails Q134 `所` / Q136 `的語` /
Q98 `＋目的語` / Q140 `の動詞` (same Qs as core); 1 TO-FILL item
(P3 Multishow winners, inherited — exactly 1× in text.md and in each
PDF); Q150 registry-vs-print by design; the 2 non-rendered Simplified
code-text chars (`帯` comment, `語` check string). See FIX-LOG.md /
FIX5-LOG.md for the inherited items.

## Next step

After this fix, a NEW full independent proofreading round (round 7,
SOP §8.4) is required on the new render — this log is not a FINAL.
The correction publish (swap the published web PDF) is a separate
agent's job.

Scratch for this fix:
`hidden_files/w51/scratch-fix-pt-ja-r6-dec09/` (backup of pre-fix
files, trial build, render driver + logs, verify/kinsoku/simplified
scripts + logs, gate logs, SHA snapshots, slim work, QC crops). The
trial build-copy and freeze build-copies (regenerable bulk) were
cleared at the end of this fix to save disk; logs and small evidence
files kept.
