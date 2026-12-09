# FIX2-LOG — W51 zh-cn-ja kinsoku fix round 2 (R3 Issues 1–2), 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-cn-ja-r3-dec08/`
Basis: `proofread-round3-independent.md` §5–§6 (independent R3, 2026-12-09).
Edition ALREADY PUBLISHED — fix in-map + fresh proofread round (R4) + correction
commit follow. No publish, no commit, no push in this round.
Core `core-zh-cn` untouched (content files still dated 2026-12-07; freeze
baseline re-confirmed the shipped core SVGs unchanged by the run).

## Defects (both in the P1 article paragraph, content12.py:45; wrap core-inherited, fixed in-map)

Both film titles split across the line break with their closing mark 》 (U+300B)
stranded at the head of the next line — a JIS X 4051 line-start-forbidden
closing bracket (Simplified-Chinese line-breaking rules likewise forbid it
at a line start). Shipped lines (R3 §6):

- Issue 1 — P1 col 2 (x=538.5, baseline y=846.7): `童；演唱会电影《五月天5525大电影` /
  `》，也在贺岁档等你。`
- Issue 2 — P1 col 1 (x=88.0, baseline y=1782.7): `贺岁档里，不只有复联5：《偷偷藏不住` /
  `》讲两个年轻人的暗恋；《马兰花开的` / `声音》取材冬奥开闭幕式背后的留守儿`

The third title in the same paragraph, 《马兰花开的声音》, splits as
`《马兰花开的` / `声音》…` — its 》 lands mid-line, NOT a violation; left alone.

## Fix (content12.py:45, one reword clears both)

Simulation with the renderer's own `wrap()` (`sim_fix2.py`; serif 24, width
422.5) reproduced the shipped 5 lines byte-exact, including both violations,
before testing candidates. `wrap()`'s `NO_START` set (svglib.py:256,282)
does NOT contain 》, so candidates were judged on the OUTPUT lines directly,
never on `NO_START`.

- REJECTED C3 (`讲两个年轻人的暗恋` → `讲暗恋`): Issue 2 survives.
- REJECTED C4 (drop `演唱会电影`): Issue 2 survives.
- REJECTED C5 (tail `也在贺岁档等你` → `也在等你`): both survive.
- REJECTED C6 (`两个年轻人` → `两人`): Issue 2 survives.
- REJECTED C8 (`冬奥开闭幕式背后的` → `冬奥背后的`): Issue 2 survives.
- REJECTED C2 (`贺岁档里，不只有复联5：` → `贺岁档：`): clean but leaves an
  orphan `你。` on line 5.
- REJECTED C7 (move the titles to the head of the sentence): clean but
  reorders the sentence awkwardly and still splits 《五月天5525大电影》
  across lines.
- ACCEPTED C1 — `贺岁档里，不只有复联5：` → `贺岁档里，还有复联5：`
  (one-word change, meaning preserved: “还有” = “also has”):
  `贺岁档里，还有复联5：《偷偷藏不住》讲两个年轻人的暗恋；《马兰花开的声音》取材冬奥开闭幕式背后的留守儿童；演唱会电影《五月天5525大电影》，也在贺岁档等你。`

Rendered lines after the fix (SVG line dump + 2× card crops
`fix2-p1-col1.png`, `fix2-p1-col2.png` confirm), still 5 lines:

- col 1 y=1746.3: `贺岁档里，还有复联5：《偷偷藏不住》` — title whole on the line
- col 1 y=1782.7: `讲两个年轻人的暗恋；《马兰花开的声` — starts with 讲
- col 1 y=1819.2: `音》取材冬奥开闭幕式背后的留守儿` — 》 mid-line, fine
- col 2 y=810.2: `童；演唱会电影《五月天5525大电影》，` — title whole on the line
- col 2 y=846.7: `也在贺岁档等你。` — starts with 也

Applied by `apply_fix2.py` (two-stage: exact-occurrence check first, then
write) to `content12.py:45` and to the verbatim paragraph in
`2026-w51-zh-cn-ja.text.md:49` (1 occurrence each). `diff` vs the
before-copies is exactly those 2 lines; text.md line count still 1,417.
Old string `贺岁档里，不只有复联5` now occurs 0× in sources, SVGs,
`.text.md`, and print text (it survives only as a quotation inside the R3
report, which is a record). The map note from FIX1-LOG still applies:
the fan-out `map.json` is gone with the cleaned fan-out scratch, so the
fix was applied to the edition sources directly; the new string above IS
the map entry to use if the map is ever regenerated.

## Build / render record

- Render lock `tools/render.lock.d`: the lock directory was MISSING when I
  arrived (no dir, no owner.txt), while two other agents' drivers
  (fix-nl-ja, fanout-nl-de) spun forever on `lock held (agent: )` — their
  claim write fails without the directory. No live `render.py`/`webpdf.py`
  was running (two short-lived `run.py` processes from other agents
  finished while I watched). Per the task instruction I verified no live
  holder, recreated the directory with `mkdir`, and claimed it immediately
  with my own owner.txt (`fix-zh-cn-ja-r3-dec08`, live PID, 01:44:06Z).
  The lock then worked again for the waiters. Released cleanly 01:48:07Z
  (owner still mine); the empty directory was left in place so the
  waiting drivers can claim normally.
- Memory available 1,610 MB at claim (≥ 500 MB gate).
- `run.py`: clean, 0 warnings (no FLOW OVERFLOW / HEAD TOO WIDE).
  TOTAL 150 (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38;
  writing model 132 chars) — identical to FIX1 build.
- `render.py`: 8 cards + print PDF. `webpdf.py`: 3,442,894 B, 48,256 text
  bytes (was 48,259: −3 bytes = “不只有” 9 bytes → “还有” 6 bytes).
- SVG SHAs: P2–P8 byte-identical to the before-snapshot; ONLY P1 changed
  (`d4a86be5…` → `b470e7f1…`).

## Gates re-run on the fixed artifacts

- Corrected kinsoku sweep (fresh script `kinsoku_sweep_fix2.py` — NOT
  FIX1's sweep): `CANNOT_START` now includes 》 (U+300B) and 〉 (U+3009)
  plus — / – / ― / … and small kana (ぁぃぅぇぉっゃゅょゎ / ァィゥェォッャュョヮヵヶ),
  the gaps in both FIX1's sweep and `wrap()`'s `NO_START`.
  Main pass: **1,194 visual lines** (P1 138, P2 136, P3 126, P4 140, P5 116,
  P6 125, P7 134, P8 279 — identical counts to R3), **14 raw flags, 0 real
  violations**. Strict pass (rounded-y grouping): 1,327 lines, same 14 flags.
  The 14 are exactly R3's 14 adjudicated non-violations at the same sites
  (P4 y=1304 `–四川…` wide-line artifact; P6 y=1512 `…教育部（` wide-line
  artifact; P7 y=2378.8 `))` wide-line artifact; P8 dialogue markers
  y=243.5 / y=343.8 / y=1259.1; P8 `— 第Nページ —` ×8 answer-key headers).
  P4/P6/P7/P8 SVGs are byte-identical to R3's, so R3's crops still depict
  those sites. The 2 R3 violations are gone; no line anywhere in the
  edition starts with 》 or 〉.
- Freeze baseline (`tools/freeze.py baseline`, core-zh-cn): **8/8** SVG SHA
  match; shipped core SVGs unchanged by the run.
- Freeze diff (`tools/freeze.py diff --strict-cjk`): rc=1 (expected:
  Japanese explanations add CJK). **Added CJK 4,610; added Latin 152** —
  identical to FIX1/R3 (the fix is a pure reword inside the core's
  character inventory: 不/只/还 all occur in the core, so the added-CJK
  multiset is unchanged). Adjudication: explanation-layer only, no
  core-article loss.
- p8 extract: **150/150**. p8 compare: **CLEAN**
  (core 150 noted, edition 150 noted, missing=[] extra=0 keydiff=[]).
- Occlusion audit (`tools/occlusion_audit.py`): selftest OK (all 6 planted
  classes fired, clean controls silent), real run **0 flags**.
- Boxtitle (`tools/boxtitle_check.py`): 35 titles, 653 body lines,
  **0 DEFECT, 0 OBSERVE, 0 marginal**.
- Spill sweep (`tools/spill_sweep.py`): **0 SPILL, 106 OBSERVE** (same count
  as R2/R3; closest candidates are neighbouring elements, none a real spill).
- Text layer (print vs web `pdftotext`): **byte-identical**, 48,256 B plain
  each. New string present 1× in both; old string 0× in both.
- P8 baseline (R3's PyMuPDF span-origin script): last body span baseline
  **1892.77 pt**, footer 1968.00 pt, **spare 75.23 pt** — identical to R3.
  P8 min font 9.98 pt (≥ 9.75 required); per-page minima
  [10.50, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.98] — identical to R3.
- D2: the D2 fix (trailing-space run advanced by unkerned width) is
  already present in this edition's `svglib.py:529` (same text as
  core-ko). The changed paragraph contains no spaces and no trailing-space
  run; its only Latin is the digit in `复联5` (unchanged neighbours).
  The re-rendered P1 crops show no collapsed spacing at the CJK↔Latin
  boundary (`复联5：《偷偷藏不住》` renders with the digit clear).
- Full 150-key token-aware check (R3's `keycheck_r3.py`, output paths
  repointed): 128 mechanical pass, 12 automated FAILs, 10 HAND — the 12
  are exactly R3's 3 adjudicated fails (Q39/Q111/Q112, O-7/O-8/O-9,
  non-blocking) plus the 9 R3 hand-resolved as derivable (Q69, Q86, Q100,
  Q101, Q105, Q107, Q109, Q130, Q142 — literal-substring artifacts).
  **No NEW key-in-article failure from the fix.** The 8 T/F keys
  (Q113–120) and Q150 are in the HAND set as in R3, unchanged.

## New SHAs (before → after)

- text.md `2026-w51-zh-cn-ja.text.md` (49,327 B → **49,324 B**):
  `f9002ea72d32975f3a514d51c6f85e3b52c987dfd233370d38a94d38e6059e21` →
  `7a93405efcab93f7677334d62f7328c62c55ab2d088ebe41a883392179a534f0`
- print `Lucerna-VOL8.pdf` (28,965,714 B → **28,965,581 B**):
  `ad1846fe1f437c21a3d490776b46dcbe16e642940fb572df780e794cb64424ee` →
  `b8d739aa1e1701ace65c058086d224202418b03c0c4131e745353cc41d2b8662`
- web `Lucerna-VOL8.web.pdf` (3,443,009 B → **3,442,894 B**):
  `6eac8a89b6288c7bf010921005c64ecaf590c83849815f7b6fcb63817043da0b` →
  `42e0761c712abaef181ae2b7fadfa0be0dd923c4e690fc5b9588fd47bf2900df`
- ABSTRACT.txt: unchanged (367 B)
  `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a`

## What changed, exactly

- `content12.py:45` and `2026-w51-zh-cn-ja.text.md:49`: one sentence,
  `贺岁档里，不只有复联5：` → `贺岁档里，还有复联5：` (3 chars → 2 chars).
  Everything else in the paragraph is byte-identical; the paragraph still
  wraps to 5 lines. No other source, exercise, key, gloss, or answer
  changed. ABSTRACT.txt unchanged.

## Systemic note (for the coordinator, not this edition)

- The same wrap exists in core-zh-cn P1 and therefore presumably in all 11
  zh-cn fan-outs (R3 §6 scope note stands).
- `wrap()`'s `NO_START` (svglib.py:256,282) still lacks 》, 〉, —, and small
  kana — the renderer's own kinsoku pass cannot catch this class. Adding
  them there (plus to the sweep's `CANNOT_START`) would stop the next
  cycle shipping it. Not changed here: core is out of scope for this fix.
- The render lock directory `tools/render.lock.d/` had been deleted
  (R3 removed the empty dir after releasing, per its log) and two waiter
  drivers were spinning on the broken lock; recreating the directory
  restored it. Whoever releases the lock last should leave the directory
  in place.

## Next steps (not done here)

- A fresh proofread round (R4) follows, then a correction commit. Nothing
  was published, no git operations were run, no index.json was touched.
