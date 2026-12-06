# FIX1-LOG — 2026-w50-ru-es (fanout-A fix1)

Fix agent: W50 ru 家族 fanout-A fix1. Date: 2026-12-05 (UTC).
Scope: one source defect only — `content8.py:116` P8 bilingual title overlap.
No other source line changed by fix1. No commit, no push, no `lint --write`.

## Defect (render4, 2026-12-05 15:20 UTC)

- `gates.py` 16/17 PASS; only failure `same-baseline ink collisions = 0`:
  1 collision, P8 y=1302, left title vs right note, ink overlap 476.2px
  (threshold 3.0px). True defect, not a gate false positive.
- Root cause: `content8.py:116` put the full Russian clause
  `ОТВЕТЫ — по страницам: найдите номер задания` + the full Spanish clause
  `SOLUCIONES — ORDENADAS POR PÁGINA; BUSCA EL NÚMERO DE EJERCICIO` on one
  line, 25pt bold, 1696.5px wide (MX 88 → 1784.5). Line 117 right note,
  19.5pt, 668.6px wide (RIGHT 1862, starts 1193.4) → overlap ~476.2px.

## Fix (2026-12-05 ~16:38 UTC, before re-render)

- `content8.py:116` → B-style, as in ru-pt / ru-de / ru-it:
  `p.text(MX, 1302, "ОТВЕТЫ — SOLUCIONES — ORDENADAS POR PÁGINA; BUSCA EL NÚMERO DE EJERCICIO", 25, "sans", True, OLIVE)`
  (Russian clause `по страницам: найдите номер задания` + U+3000 separator
  deleted; the reader-language clause kept verbatim.)
- `content8.py:117` untouched.
- Pre-verified with svglib (same measurement as gates.py): new title
  1157.2px (MX 88 → 1245.2); right note starts 1193.4 → advance gap
  63.2px (> 3px threshold; ~59px ink gap). `py_compile` OK.

## Re-render (2026-12-05 17:57–18:01 UTC)

- `bash render_one_ru_A.sh 2026-w50-ru-es` (bash, NOT sh — the script's
  `rc=${PIPESTATUS[0]}` dies under dash). Lock: attempt 1 (16:41:23–17:21:45
  UTC) timed out after 40 min (480 rounds, LOCK TAKE FAILED rc=2; holders
  zh-cn-sync-b-fix5-it → zh-cn-sync-a-de → zh-tw-sync-a → zh-cn-sync-a-en →
  zh-cn-sync-a-es → it-pt-slim5); attempt 2 (17:22:04 UTC) was killed by a
  runtime restart ~17:55 UTC before acquiring the lock (no effect — no render
  log was ever created, no render/take_lock process survived); attempt 3
  (17:55:32 UTC) acquired the lock at attempt 24 (~2 min, after ko-ru-fix1
  released). Memory at take: 1203 MB (≥ 500 MB gate). Lock released by trap
  on exit.
- `run.py`: OK. 150 exercises (A2 46 / B1 79 / B2 25; by page
  10/18/18/18/18/18/12/38; model essay 89 words; 0 FLOW OVERFLOW /
  HEAD TOO WIDE). By type: Completar 54, Opción múltiple 55,
  Emparejamiento 20, Frases 12, Transformación 4, Parafrasear 4, Redacción 1.
- `gates.py`: **17/17 PASS** — `same-baseline ink collisions = 0`,
  no new overlap. P1 top-strip gap 138.5px; margins 47.0/18.2/35.0/32.0.
- `render.py`: cards P1–P8 PNG 1950×2700 (8,849,068 B total);
  print PDF `Lucerna-VOL7-ru-es.pdf` 20,552,515 B.
- `webpdf.py`: `Lucerna-VOL7-ru-es-web.pdf` 2,840,631 B, 57,884 text bytes.
- RENDER OK, script rc=0.

## Post-render gates (`check_edition_ru_A.sh`, 2026-12-05 18:01–18:05 UTC)

- §1 text.md: 63,816 B, 284 blocks, 8 pages, answers 1–150 present;
  `Фото:` 0=0, `Картина:` 0=0, match label `Emparejamiento` 5=5,
  `Страница N` refs 8=8.
- §2 freeze baseline: 8/8 SVGs byte-identical; core SVGs unchanged.
- §3 freeze diff: removed=671 added=334, **bad_removed=11 bad_added=0** →
  FAIL (see Legacy-1 below).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=[] keydiff=[].
- §5 occlusion audit: selftest OK; **1 flag** [LINEX] P1
  `la misma ciudad.` → FAIL (see Legacy-2).
- §6 boxtitle: **1 DEFECT, 1 OBSERVE** (66 titles, 741 body lines) → FAIL
  (see Legacy-3).
- §7 text layer: print=57884B web=57884B byte-identical, TO-FILL 8.
- §8 P8 min font 9.75pt (max 34.5pt, spans=998); max text y 1971.4pt ×8.
- §9 edge scan: 8 pages, 0 TOUCH, 0 NEAR (min ≥44.6pt).
- §10 hashes: print
  `b674c891e12070181754c840daad3eebc93f7b8de4de9e85f6e9338309a7fb50`,
  web `e64a21e6cf804368e9c7a069642921fed9a50b134468b461082a7b5930a7a71e`,
  text.md `c6933ec0c14f52863cb07c0dc4c3e1740f947c54d462da83435d4f59cc94a052`.
- `spill_sweep.py`: **0 SPILL**, 198 OBSERVE (rc=0).
- 8-card visual check: P1–P8 coherent; P8 fixed title renders with a clear
  gap to the right note (see `scratch-ru-fanout-a-fix1/qc-ru-es/`).
- NOTE: the check script prints `CHECK rc=0` despite 3 FAIL lines — its
  `FAIL` flag is set inside the `{ ... } | tee` pipeline subshell and lost.
  Count FAIL lines in `check-2026-w50-ru-es.log` (6 lines = 3 unique FAILs).

## Legacy issues (pre-existing, NOT caused by fix1, NOT fixed here)

Fix1 changed exactly one line (`content8.py:116`, P8 title). The P8 keys flow
starts at fixed y=1328 (`af = Flow(..., 1328, 2560)`), so the title change
cannot shift key layout; P1 files were never touched. All three items below
existed in the A-group fan-out build before fix1 (render4 never ran the
post-render check because gates failed first, so they surface now).

- Legacy-1 — diff adjudication false positive (bad_removed=11). Fragments are
  the same wrap-split heads of P8 matching-key lines as ru-en
  (`141. b — `, `142. a — `, `143. d — `, `144. c — `, `25. b — `,
  `28. a — `, `41. a — «`, `75. b — `, `76. d — `, `77. a — `, `78. c — `):
  core splits the line right after the option letter, the edition keeps the
  first word on the same line. The adjudicator's wrap-split rule strips only
  an UPPERCASE option prefix (`KEY_PREFIX ^\d+\.\s[A-Z]\s—`), so lowercase
  a/b/c/d fragments fail it — same regex in the B-group adjudicator. Proven
  false positive by p8 compare CLEAN 150/150 (all keys byte-identical to
  core). Tool fix candidate: `KEY_PREFIX` → `[A-Za-z]` in
  `adjudicate_diff_A.py` (shared tooling, not touched by this round).
- Legacy-2 — occlusion [LINEX] P1 `la misma ciudad.`: rule line box
  [87.4, 1855.4, 1862.6, 1856.6] crosses the gloss line's ink — the same box
  as ru-en's `from the same city.`, i.e. a systematic fan-out geometry (the
  gloss line in the right column at the same position in every edition), not
  language specific. Core-ru scores 0 flags on the same audit. Cause:
  P1-headline flow ends y=1849 vs box bottom 1838 (11px over); the Spanish
  gloss line sits 4px above the quiz box and the headline rule grazes its
  descender. Visible on the P1 card: the rule passes immediately under
  `la misma ciudad.` with no clearance. Fix would need layout surgery in
  `content12.py` (P1 headline flow) — out of fix1 scope; left for
  coordinator / fix2.
- Legacy-3 — boxtitle P1 [TITLE] DEFECT `LOS MEDIOS` over +9.8px (right),
  regression vs core (−22.0px). Source `content12.py:68`: bilingual box
  title `О ЧЁМ ПИШУТ　LOS MEDIOS`, 27pt bold — the Spanish addition pushes
  it past the cream box's right edge (visible on the P1 card: title ends
  right at/past the box edge). P1 [BODY] OBSERVE `2026 ` +16.7px is
  inherited from core (same +16.7px). Fix would need a shorter title /
  narrower face / wider box — a content decision, out of fix1 scope; left
  for coordinator.

## Note — P8 Morozko image (layout, not a change)

P8 keys end y=2231.27, so the Morozko image is drawn (ends 2572.87, 7.1px
above the 2580 flow bottom) — core skips it (keys end 2359.91, no room).
Same conditional code (`content8.py:131-140`), same asset; a layout
consequence of the Spanish answer notes, not a content change. Edge scan
still 0 TOUCH / 0 NEAR.

## Files

- `WEEKLY-KIT.md` (new, this round, ru-pt template, measured values above).
- Logs: `hidden_files/w50/scratch-ru-fanout-a/` (`render-2026-w50-ru-es.log`,
  `check-2026-w50-ru-es.log`, `diff-2026-w50-ru-es.json`,
  `p8-2026-w50-ru-es.json`, `freeze-2026-w50-ru-es/`,
  `edge-2026-w50-ru-es/`); `hidden_files/w50/scratch-ru-fanout-a-fix1/`
  (`spill-2026-w50-ru-es/2026-w50-ru-es.json`, `spill-2026-w50-ru-es.log`,
  `qc-ru-es/`).
- No git operations in this round (edition dir is untracked; no commit/push).
