# FIX1-LOG — 2026-w50-ru-de: P1 LINEX B1 fix (rule y=1856 → 1880 + row +12px)

- Date: 2026-12-05 (fix + re-render ~20:38–20:41 UTC; gates ~20:41–20:44 UTC)
- Agent: fix1 agent (not the build agent, not the round-1 proofreader).
- Work dir: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-de-fix1/`
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ru-de/`
- Scope: round-1 blocking item B1 ONLY. No other source, content, or data touched.
  Not changed: P7 golden-quote data (O1, core shared data — next core revision),
  Q69 (core adjudicated), B-map German gloss wording (O3 suggestion only).
  TO-FILL 8 + M4 tense switch: recorded only, NOT filled (production day 2026-12-07).

## What was wrong (B1, round 1 — verified real)

- P1 «СЛОВО НЕДЕЛИ» box: the full-width rule `p.hline(MX, RIGHT, 1856, LINE, 1.2)`
  (`content12.py:108`) ran straight through German gloss line 2
  `Mannschaften derselben Stadt.` (ink box [87.4, 1855.4, 1862.6, 1856.6]).
  Confirmed by occlusion audit (1 LINEX flag) + 2× crop visual check in round 1.
  The W47 move 1844 → 1856 was not enough for the 2-line German gloss.

## What changed (content12.py only, 7 coordinates — ru-en/es/fr fix2 pattern)

| Line | Before | After | What |
|---|---|---|---|
| 108 | `p.hline(MX, RIGHT, 1856, LINE, 1.2)` | `p.hline(MX, RIGHT, 1880, LINE, 1.2)` | rule below the gloss (comment updated: fix1, was 1856) |
| 111 | `iy = 1874` | `iy = 1886` | Red Square image top (+12; caption follows `iy + 320` automatically) |
| 117 | `Flow(..., 1874, 2300, tag="P1-snow")` | `Flow(..., 1886, 2300, ...)` | P1-snow flow start +12 |
| 123 | `p.rect(bx, 1874, CW, 430, ...)` | `p.rect(bx, 1886, CW, 430, ...)` | КОРОТКО box top +12 (bottom 2304 → 2316) |
| 124 | `p.text(bx + 22, 1914, "КОРОТКО", ...)` | `p.text(bx + 22, 1926, "КОРОТКО", ...)` | КОРОТКО title +12 |
| 130 | `byy = 1944` | `byy = 1956` | КОРОТКО items start +12 |
| 135 | `qy = 2312` | `qy = 2324` | quiz rule + title + flow +12 (quiz end 2491 → 2503) |

- Moving only the rule was not viable: at y=1880 it would cross the image top
  (iy was 1874). The whole row below moved +12px, exactly as ru-en fix2
  (verified against `2026-w50-ru-en/content12.py` lines 109–136 before editing).
- Bottom-room after the shift: КОРОТКО bottom 2316, quiz end 2503 — both inside
  the 2560/2580 limits; quiz rule at 2324 keeps the 8px gap under the box (2316).
- Rule-to-gloss clearance after fix: gloss line-2 ink ends 1862.6, rule at 1880
  (+17.4px); image top 1886 is 6px below the rule.
- `py_compile` OK on the edited file; no other file edited; no old coordinate
  (1856/1874/1914/1944/2312) remains in the P1 block.

## Re-render (under the shared render lock)

- Lock: `hidden_files/w50/render.lock.d`, 1 s foreground polling, token
  `ru-de-fix1-52193`; held at start by `ru-ja-fix1-20261205T202520Z-pid-31536`;
  **acquired attempt 46 at 20:38:57 UTC**; memory at take **3247 MB** (≥500 MB gate).
- Render ran 20:38–20:40:55 UTC, `DRIVER-EXIT=0`; lock released by the script trap
  (`LOCK RELEASED: ru-de-fix1-52193`; owner.txt later held by another agent, not us).
- `run.py`: **150 exercises**, 0 FLOW OVERFLOW / HEAD TOO WIDE.
  Flow ends moved exactly as predicted: P1-snow y=2161 → 2173, P1-quiz y=2491 → 2503.
  All other flow ends unchanged (P1-headline 1849, P2–P8 identical to build round).
- `gates.py` (inside render): **17/17 PASS, FAILURES: none**.
- Scripts: copies of the build-round scripts in this dir (`render_ru_de.sh`,
  `check_ru_de.sh`, `take_lock_1s.sh`, `release_lock.sh`) with SCRATCH repointed
  here; build-round logs untouched. Full log: `render-2026-w50-ru-de.log`.

## Products: before → after (re-measured on disk)

| Product | Before (build + round 1) | After (fix1) |
|---|---|---|
| print `Lucerna-VOL7-ru-de.pdf` | 20,543,323 B, `01486d7aeca7c1dd344b7889650b57ea8b8363e7e49be27a3dd6eec8339f8a8a` | **20,543,319 B, `0698219a4a7e2b6ca13da8fa0845be72d08f9bcf0c32576ed09cb3816550a930`** |
| web `Lucerna-VOL7-ru-de-web.pdf` | 2,831,417 B, `1d8a96752cca697ba8707550405e8039f9d80200d6ba3607e6ca70e1b014af07` | **2,831,408 B, `70426544dbba814d360a91256310d18b0a3617bfc2e00a0cfc608e8b5cea2673`** |
| text `2026-w50-ru-de.text.md` | 63,154 B, `7be8826c04352b12667325462bb6a5b4327c1b375da81dacee91bca9f3444222` | **63,154 B, `7be8826c…` unchanged** (byte-identical re-export; text carries no geometry) |
| cards P1–P8 PNG | 8,757,890 B total | **8,757,903 B total** |

## Gates re-run after fix (`bash check_ru_de.sh`, log `check-2026-w50-ru-de.log`)

- `grep -c '^FAIL:'` = **0**, CHECK-EXIT=0.
- §1 text.md: 63,154 B, 8 pages, 284 blocks, answers 1–150; Фото 0=0, Картина 0=0,
  match label Zuordnen 5=5, Страница N 8=8.
- §2 freeze baseline: **8/8 SVGs byte-identical**, shipped core SVGs unchanged.
- §3 freeze diff core vs edition: removed=650 added=318; B-group adjudicator
  **bad_removed=0 bad_added=0**; added Latin 352 (German layer), added CJK 31 = U+3000 only.
  Identical counts to the build round — no body-text change from the fix.
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=0 keydiff=[].
- §5 occlusion audit: selftest OK (6 planted classes fired);
  **0 flags** (was 1 LINEX = B1). **B1 is gone.**
- §6 boxtitle: **0 DEFECT, 1 OBSERVE** — P1 [BODY] over +16.7px (right), inherited
  from core (`2026 `), unchanged from build/round 1.
- §7 text layer: print=web=**57,570 B byte-identical** (plain + layout); TO-FILL 8.
- §8 P8 min font: **9.75 pt** (spans 1000, max 34.5 pt); max text y 1971.4 pt all 8 pages.
- §9 pdf edge scan: **0 TOUCH, 0 NEAR**; min distances ≥ 44.6 pt.
- §10 spill sweep: **0 SPILL**, 202 OBSERVE (same count as build round; КОРОТКО box
  now listed at y=1886.0, bottom=2316.0, gloss lines above it clear).
- §11 hashes: as in the table above.
- `gates.py` re-run inside render: **17/17 PASS** (see render log).

## Visual confirmation of the fix (this round)

- 2× crop of the new P1 card (`cards/p1-pervaya.png`, x 1400–1900, y 1600–1920):
  German gloss line 2 `Mannschaften derselben Stadt.` is clean — the thin rule
  now runs below the gloss, clear of the glyphs, above the КОРОТКО box.
  Crop saved: `p1-linex-fix1-crop.png` (this dir).
- No other page re-checked visually in this round (round 2 does the full 8-card
  check from scratch per SOP §8 rule 4).

## WEEKLY-KIT.md updates

- §3 fingerprints replaced with the new measured values (old values kept in
  parentheses); flow ends P1-snow 2161 → 2173, P1-quiz 2491 → 2503; Gates
  occlusion line updated to 0 flags; fix1 section added to Production history;
  Status updated (B1 fixed, round 2 still required).

## Status

- B1 fixed, re-rendered, all mechanical gates green, occlusion 0 flags.
- Per SOP §8 rule 4 a new full proofread round (round 2) is required before
 定稿 — to be dispatched separately, not by this agent.
- No commit, no push, no lint, no ledger/run-log touch, no stash, no push-loop
  touch, no other edition touched, no file deleted.
