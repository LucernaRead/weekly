# FIX1-LOG — 2026-w50-ru-fr (fanout-A fix1)

Fix agent: W50 ru 家族 fanout-A fix1. Date: 2026-12-05 (UTC).
Scope: one source defect only — `content8.py:116` P8 bilingual title overlap.
No other source line changed by fix1. No commit, no push, no `lint --write`.

## Defect (render4, 2026-12-05 15:20 UTC)

- `gates.py` 16/17 PASS; only failure `same-baseline ink collisions = 0`:
  1 collision, P8 y=1302, left title vs right note, ink overlap 368.2px
  (threshold 3.0px). True defect, not a gate false positive.
- Root cause: `content8.py:116` put the full Russian clause
  `ОТВЕТЫ — по страницам: найдите номер задания` + the full French clause
  `CORRIGÉ — CLASSÉ PAR PAGE ; TROUVEZ LE NUMÉRO D'EXERCICE` on one
  line, 25pt bold, 1565.4px wide (MX 88 → 1653.4). Line 117 right note,
  19.5pt, 716.2px wide (RIGHT 1862, starts 1145.8) → overlap ~368.2px.

## Fix (2026-12-05 ~16:38 UTC, before re-render)

- `content8.py:116` → B-style, as in ru-pt / ru-de / ru-it:
  `p.text(MX, 1302, "ОТВЕТЫ — CORRIGÉ — CLASSÉ PAR PAGE ; TROUVEZ LE NUMÉRO D'EXERCICE", 25, "sans", True, OLIVE)`
  (Russian clause `по страницам: найдите номер задания` + U+3000 separator
  deleted; the reader-language clause kept verbatim, including the French
  typographic space before `;`.)
- `content8.py:117` untouched.
- Pre-verified with svglib (same measurement as gates.py): new title
  1097.6px (MX 88 → 1185.6); right note starts 1145.8 → advance gap
  171.1px (> 3px threshold; ~167px ink gap — the widest of the three fixed
  editions). `py_compile` OK.

## Re-render (2026-12-05 ~18:42–18:45 UTC)

- `bash render_one_ru_A.sh 2026-w50-ru-fr` (bash, NOT sh — the script's
  `rc=${PIPESTATUS[0]}` dies under dash). Lock: single attempt, started
  18:05:11 UTC, acquired at attempt 440 (~36.7 min in, just inside the
  40-min / 480-attempt budget; holders ko-ru-fix1 → ko-pt-render →
  nl-sync-b-ko → zh-cn-sync-c → zh-cn-fr-fix1m01 → zh-tw-fanout-d-it).
  Memory at take: 1525 MB (≥ 500 MB gate). Lock released by trap on exit.
- `run.py`: OK. 150 exercises (A2 46 / B1 79 / B2 25; by page
  10/18/18/18/18/18/12/38; model essay 89 words; 0 FLOW OVERFLOW /
  HEAD TOO WIDE). By type: Compléter 54, Choix 55, Appariement 20,
  Phrases 12, Transformer 4, Reformuler 4, Rédaction 1.
- `gates.py`: **17/17 PASS** — `same-baseline ink collisions = 0`,
  no new overlap. P1 top-strip gap 137.3px; margins 47.0/18.2/35.0/32.0.
- `render.py`: cards P1–P8 PNG 1950×2700 (8,845,161 B total);
  print PDF `Lucerna-VOL7-ru-fr.pdf` 20,553,627 B.
- `webpdf.py`: `Lucerna-VOL7-ru-fr-web.pdf` 2,841,741 B, 58,006 text bytes.
- RENDER OK, script rc=0.

## Post-render gates (`check_edition_ru_A.sh`, 2026-12-05 18:46–18:50 UTC)

- §1 text.md: 63,276 B, 284 blocks, 8 pages, answers 1–150 present;
  `Фото:` 0=0, `Картина:` 0=0, match label `Appariement` 5=5,
  `Страница N` refs 8=8.
- §2 freeze baseline: 8/8 SVGs byte-identical; core SVGs unchanged.
- §3 freeze diff: removed=671 added=337, **bad_removed=11 bad_added=0** →
  FAIL (see Legacy-1 below).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=[] keydiff=[].
- §5 occlusion audit: selftest OK; **1 flag** [LINEX] P1
  `d'une même ville.` → FAIL (see Legacy-2).
- §6 boxtitle: **1 DEFECT, 1 OBSERVE** (66 titles, 742 body lines) → FAIL
  (see Legacy-3).
- §7 text layer: print=58006B web=58006B byte-identical, TO-FILL 8.
- §8 P8 min font 9.75pt (max 34.5pt, spans=997); max text y 1971.4pt ×8.
- §9 edge scan: 8 pages, 0 TOUCH, 0 NEAR (min ≥44.6pt).
- §10 hashes: print
  `51f2f38204ffa1a076cc7778b8d075aa78dccdf015d773e472cfd4d1861898b1`,
  web `1d77d6e73a38af518efaa71fe59ed5cef8a80071ccd4dc302b2272089328cb3a`,
  text.md `b2f915e04783b3d3fdad21c095cced31d69bac5ec1d8c432951a58b5b78d1e79`.
- `spill_sweep.py`: **1 SPILL**, 198 OBSERVE (rc=1) — see Legacy-4 below.
- 8-card visual check: P1–P8 coherent; P8 fixed title renders with a wide
  clear gap to the right note (see `scratch-ru-fanout-a-fix1/qc-ru-fr/`).
- NOTE: the check script prints `CHECK rc=0` despite 3 FAIL lines — its
  `FAIL` flag is set inside the `{ ... } | tee` pipeline subshell and lost.
  Count FAIL lines in `check-2026-w50-ru-fr.log` (6 lines = 3 unique FAILs).

## Legacy issues (pre-existing, NOT caused by fix1, NOT fixed here)

Fix1 changed exactly one line (`content8.py:116`, P8 title). The P8 keys flow
starts at fixed y=1328 (`af = Flow(..., 1328, 2560)`), so the title change
cannot shift key layout; P1/P2 files were never touched. All four items below
existed in the A-group fan-out build before fix1 (render4 never ran the
post-render check because gates failed first, so they surface now).

- Legacy-1 — diff adjudication false positive (bad_removed=11). Fragments are
  the same wrap-split heads of P8 matching-key lines as ru-en/ru-es
  (`141. b — `, `142. a — `, `143. d — `, `144. c — `, `25. b — `,
  `28. a — `, `41. a — «`, `75. b — `, `76. d — `, `77. a — `, `78. c — `):
  core splits the line right after the option letter, the edition keeps the
  first word on the same line. The adjudicator's wrap-split rule strips only
  an UPPERCASE option prefix (`KEY_PREFIX ^\d+\.\s[A-Z]\s—`), so lowercase
  a/b/c/d fragments fail it — same regex in the B-group adjudicator. Proven
  false positive by p8 compare CLEAN 150/150 (all keys byte-identical to
  core). Tool fix candidate: `KEY_PREFIX` → `[A-Za-z]` in
  `adjudicate_diff_A.py` (shared tooling, not touched by this round).
- Legacy-2 — occlusion [LINEX] P1 `d'une même ville.`: rule line box
  [87.4, 1855.4, 1862.6, 1856.6] crosses the gloss line's ink — the same box
  as ru-en's `from the same city.` and ru-es's `la misma ciudad.`, i.e. a
  systematic fan-out geometry (the gloss line in the right column at the
  same position in every edition), not language specific. Core-ru scores
  0 flags on the same audit. Cause: P1-headline flow ends y=1849 vs box
  bottom 1838 (11px over); the French gloss line sits 4px above the quiz
  box and the headline rule grazes its descender. Visible on the P1 card:
  the rule passes immediately under `d'une même ville.` with no clearance.
  Fix would need layout surgery in `content12.py` (P1 headline flow) —
  out of fix1 scope; left for coordinator / fix2.
- Legacy-3 — boxtitle P1 [TITLE] DEFECT `LES MÉDIAS` over +6.8px (right),
  regression vs core (−22.0px). Source `content12.py:68`: bilingual box
  title `О ЧЁМ ПИШУТ　LES MÉDIAS`, 27pt bold — the French addition pushes
  it past the cream box's right edge (visible on the P1 card: title ends
  right at/past the box edge). P1 [BODY] OBSERVE `2026 ` +16.7px is
  inherited from core (same +16.7px). Fix would need a shorter title /
  narrower face / wider box — a content decision, out of fix1 scope; left
  for coordinator.
- Legacy-4 — **spill_sweep 1 SPILL (fr-only; en/es 0 SPILL)**. P2 word box
  (538.5, 1618.0, 422.5, 150.0), bottom 1768.0: the French gloss for
  ярмарка, `petites maisons, gourmandises et souvenirs`, wraps to a third
  line and `souvenirs` sits at y=1776.8, **+8.76px BELOW** the box bottom.
  Visually confirmed on the P2 card and in a full-res crop
  (`qc-ru-fr/crop-p2-wordbox.png`): `souvenirs` hangs just below the cream
  box's bottom edge, clear of the `Запомните:` line beneath (no overlap,
  but visibly outside the box). Cause: the French gloss is longer than the
  English/Spanish ones and the word box has a fixed 150px height. Fix would
  need a shorter gloss or a taller box — a content/layout decision, out of
  fix1 scope; left for coordinator / fix2.

## Note — P8 Morozko image (layout, not a change)

P8 keys end y=2216.58, so the Morozko image is drawn (ends 2558.18, 21.8px
above the 2580 flow bottom) — core skips it (keys end 2359.91, no room).
Same conditional code (`content8.py:131-140`), same asset; a layout
consequence of the French answer notes, not a content change. Edge scan
still 0 TOUCH / 0 NEAR.

## Files

- `WEEKLY-KIT.md` (new, this round, ru-pt template, measured values above).
- Logs: `hidden_files/w50/scratch-ru-fanout-a/` (`render-2026-w50-ru-fr.log`,
  `check-2026-w50-ru-fr.log`, `diff-2026-w50-ru-fr.json`,
  `p8-2026-w50-ru-fr.json`, `freeze-2026-w50-ru-fr/`,
  `edge-2026-w50-ru-fr/`); `hidden_files/w50/scratch-ru-fanout-a-fix1/`
  (`spill-2026-w50-ru-fr/2026-w50-ru-fr.json`, `spill-2026-w50-ru-fr.log`,
  `qc-ru-fr/`).
- No git operations in this round (edition dir is untracked; no commit/push).
