# FIX1-LOG — 2026-w50-ru-en (fanout-A fix1)

Fix agent: W50 ru 家族 fanout-A fix1. Date: 2026-12-05 (UTC).
Scope: one source defect only — `content8.py:116` P8 bilingual title overlap.
No other source line changed by fix1. No commit, no push, no `lint --write`.

## Defect (render4, 2026-12-05 15:20 UTC)

- `gates.py` 16/17 PASS; only failure `same-baseline ink collisions = 0`:
  1 collision, P8 y=1302, left title vs right note, ink overlap 502.6px
  (threshold 3.0px). True defect, not a gate false positive.
- Root cause: `content8.py:116` put the full Russian clause
  `ОТВЕТЫ — по страницам: найдите номер задания` + the full English clause
  `ANSWER KEY — ARRANGED BY PAGE; FIND THE EXERCISE NUMBER` on one line,
  25pt bold, 1578.8px wide (MX 88 → 1666.8). Line 117 right note, 19.5pt,
  693.6px wide (RIGHT 1862, starts 1168.4) → overlap ~498–502.6px.

## Fix (2026-12-05 ~15:58 UTC, before re-render)

- `content8.py:116` → B-style, as in ru-pt / ru-de / ru-it:
  `p.text(MX, 1302, "ОТВЕТЫ — ANSWER KEY — ARRANGED BY PAGE; FIND THE EXERCISE NUMBER", 25, "sans", True, OLIVE)`
  (Russian clause `по страницам: найдите номер задания` + U+3000 separator
  deleted; the reader-language clause kept verbatim.)
- `content8.py:117` untouched.
- Pre-verified with svglib (same measurement as gates.py): new title
  1038.6px (MX 88 → 1126.6); right note starts 1168.4 → advance gap
  41.8px (> 3px threshold; ~38px ink gap). `py_compile` OK.

## Re-render (2026-12-05 16:23–16:31 UTC)

- `bash render_one_ru_A.sh 2026-w50-ru-en` (bash, NOT sh — the script's
  `rc=${PIPESTATUS[0]}` dies under dash). Lock wait 16:00:23–16:23 UTC,
  attempt 279; holders before us: ko-sync-b-ko-nl, then ja-ko-zh-tw-fix1.
  Memory at take: 516 MB (≥ 500 MB gate). Lock released by trap on exit.
- `run.py`: OK. 150 exercises (A2 46 / B1 79 / B2 25; by page
  10/18/18/18/18/18/12/38; model essay 89 words; 0 FLOW OVERFLOW /
  HEAD TOO WIDE). svg/ 8 SVGs (overwrote the render4 run.py product).
- `gates.py`: **17/17 PASS** — `same-baseline ink collisions = 0`,
  no new overlap. P1 top-strip gap 143.2px; margins 47.0/18.2/35.0/32.0.
- `render.py`: cards P1–P8 PNG 1950×2700 (8,754,612 B total);
  print PDF `Lucerna-VOL7-ru-en.pdf` 20,549,567 B.
- `webpdf.py`: `Lucerna-VOL7-ru-en-web.pdf` 2,837,713 B, 57,252 text bytes.
- RENDER OK, script rc=0.

## Post-render gates (`check_edition_ru_A.sh`, 2026-12-05 16:33–16:38 UTC)

- §1 text.md: 63,515 B, 284 blocks, 8 pages, answers 1–150 present;
  `Фото:` 0=0, `Картина:` 0=0, match label `Matching` 5=5,
  `Страница N` refs 8=8.
- §2 freeze baseline: 8/8 SVGs byte-identical; core SVGs unchanged.
- §3 freeze diff: removed=668 added=328, **bad_removed=11 bad_added=0** →
  FAIL (see Legacy-1 below).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=[] keydiff=[].
- §5 occlusion audit: selftest OK; **1 flag** [LINEX] P1
  `from the same city.` → FAIL (see Legacy-2).
- §6 boxtitle: **1 DEFECT, 1 OBSERVE** (66 titles, 739 body lines) → FAIL
  (see Legacy-3).
- §7 text layer: print=57252B web=57252B byte-identical, TO-FILL 8.
- §8 P8 min font 9.75pt (max 34.5pt, spans=995); max text y 1971.4pt ×8.
- §9 edge scan: 8 pages, 0 TOUCH, 0 NEAR (min ≥44.6pt).
- §10 hashes: print
  `f9dc6a879f4c65f20fe5bdd1ae6b668abe0a0407f07add89afdca822322056ad`,
  web `637cb3fa90d51a6d717623e7758a9813a4c255af34fbb3bb907fd5e6d037c1f8`,
  text.md `ff4d2cf87f0a83a905878fc8c94d641712273f88fe63bcf4950a100fec3e8267`.
- `spill_sweep.py`: **0 SPILL**, 200 OBSERVE (rc=0).
- 8-card visual check: P1–P8 coherent; P8 fixed title renders with a clear
  gap to the right note (see `scratch-ru-fanout-a-fix1/qc-ru-en/`).
- NOTE: the check script prints `CHECK rc=0` despite 3 FAIL lines — its
  `FAIL` flag is set inside the `{ ... } | tee` pipeline subshell and lost.
  Count FAIL lines in `check-2026-w50-ru-en.log` (6 lines = 3 unique FAILs).

## Legacy issues (pre-existing, NOT caused by fix1, NOT fixed here)

Fix1 changed exactly one line (`content8.py:116`, P8 title). The P8 keys flow
starts at fixed y=1328 (`af = Flow(..., 1328, 2560)`), so the title change
cannot shift key layout; P1 files were never touched. All three items below
existed in the A-group fan-out build before fix1 (render4 never ran the
post-render check because gates failed first, so they surface now).

- Legacy-1 — diff adjudication false positive (bad_removed=11). Fragments are
  wrap-split heads of P8 matching-key lines (`141. b — `, `142. a — `,
  `143. d — `, `144. c — `, `25. b — `, `28. a — `, `41. a — «`, `75. b — `,
  `76. d — `, `77. a — `, `78. c — `): core splits the line right after the
  option letter, the edition keeps the first word on the same line
  (verified: edition has `141. b — derby b`). The adjudicator's wrap-split
  rule strips only an UPPERCASE option prefix
  (`KEY_PREFIX ^\d+\.\s[A-Z]\s—`), so lowercase a/b/c/d fragments fail it —
  same regex in the B-group adjudicator. Proven false positive by p8 compare
  CLEAN 150/150 (all keys byte-identical to core). Tool fix candidate:
  `KEY_PREFIX` → `[A-Za-z]` in `adjudicate_diff_A.py` (shared tooling, not
  touched by this round).
- Legacy-2 — occlusion [LINEX] P1 `from the same city.`: rule line box
  [87.4, 1855.4, 1862.6, 1856.6] crosses the gloss line's ink. Core-ru scores
  0 flags on the same audit. Cause: P1-headline flow ends y=1849 vs box
  bottom 1838 (11px over); the English gloss line sits 4px above the quiz
  box and the headline rule grazes its descender. Visible on the P1 card:
  the rule passes immediately under `from the same city.` with no clearance.
  Fix would need layout surgery in `content12.py` (P1 headline flow) —
  out of fix1 scope; left for coordinator / fix2.
- Legacy-3 — boxtitle P1 [TITLE] DEFECT `IN THE NEWS` over +22.8px (right),
  regression vs core (−22.0px). Source `content12.py:68`: bilingual box
  title `О ЧЁМ ПИШУТ　IN THE NEWS`, 27pt bold — the English addition pushes
  it past the cream box's right edge (visible on the P1 card: title ends
  past the box edge). P1 [BODY] OBSERVE `2026 ` +16.7px is inherited from
  core (same +16.7px). Fix would need a shorter title / narrower face /
  wider box — a content decision, out of fix1 scope; left for coordinator.

## Files

- `WEEKLY-KIT.md` (new, this round, ru-pt template, measured values above).
- Logs: `hidden_files/w50/scratch-ru-fanout-a/` (`render-2026-w50-ru-en.log`,
  `check-2026-w50-ru-en.log`, `diff-2026-w50-ru-en.json`,
  `p8-2026-w50-ru-en.json`, `freeze-2026-w50-ru-en/`,
  `edge-2026-w50-ru-en/`); `hidden_files/w50/scratch-ru-fanout-a-fix1/`
  (`spill-2026-w50-ru-en/2026-w50-ru-en.json`, `qc-ru-en/`).
- No git operations in this round (edition dir is untracked; no commit/push).
