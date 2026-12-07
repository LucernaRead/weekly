# FIX-LOG — 2026-w51-ru-nl (Dutch fan-out build, 2026-12-07)

Build fixes applied during the fan-out (all to the translation map +
`apply_map.py` + edition sources + build copy, then re-run; all gates
re-verified green after each fix). No target (Russian) content was
changed — every fix below touches only the Dutch explanation layer or
Dutch furniture.

## 1. Spanish remnant in the P8 model-essay note

- Caught by freeze adjudication (BAD_ADDED 1).
- `({NWORDS} palabras)` → `({NWORDS} woorden)` — the model-essay note
  in content8.py carried the Spanish word from the ru-es map template.
- Fixed in the map script, re-applied, re-adjudicated PASS
  (bad_added=0).

## 2. Boxtitle overflows from long Dutch appendages

- Gates initially 1 FAIL, boxtitle_check 4 DEFECT (all Dutch furniture,
  none in the core):
  - P1 `СЛОВО НЕДЕЛИ　HET WOORD VAN DE WEEK` →
    `СЛОВО НЕДЕЛИ　HET WOORD`
  - P7 `ФРАЗЫ НЕДЕЛИ (…)　ZINNEN VAN DE WEEK (LETTERLIJK UIT DE
    ARTIKELEN VAN DIT NUMMER)` →
    `ФРАЗЫ НЕДЕЛИ (letterlijk uit de artikelen van dit nummer)`
    (W50 precedent: Dutch gloss inside the Russian title, no second
    head)
  - P1 `НЕДЕЛЯ В ЦИФРАХ　DE WEEK IN CIJFERS` (+99.4px; also caused 2
    TEXTX occlusion flags) → `НЕДЕЛЯ В ЦИФРАХ　IN CIJFERS`
  - P1 `В ЭТОМ НОМЕРЕ　IN DIT NUMMER` (+39.4px) →
    `В ЭТОМ НОМЕРЕ　INHOUD`
  - P6 `ЗА И ПРОТИВ　VOOR EN TEGEN` (+3.4px) →
    `ЗА И ПРОТИВ　VOOR/TEGEN`
- After the fixes: gates 17/17 PASS, occlusion audit 0 flags,
  boxtitle_check only the 2 inherited core defects (see §4).

## 3. Spill: P2 words-list example

- `een gratis ansichtkaart op het Manegeplein` measured 378.7px vs
  378.5px available (0.2px over → wrapped below the word card,
  +8.76px SPILL).
- Fixed: `gratis ansichtkaart op het Manegeplein` (343.0px).
- After the fix: spill_sweep 0 SPILL.

## 4. Observed, NOT fixed (inherited core geometry)

- P5 box title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` ink ends +40.3px past
  its cream box edge (x=1902.3 vs 1862). Byte-identical in the FINAL
  core (same x/y/size); `boxtitle_check.py` flags it identically on
  core and edition. W50 precedent: observe, do not fix in the fan-out.
- P1 `[BODY]` `2026 ` +16.7px (top-strip date line vs the tool's 1862
  frame) — identical in the core; same handling.
- P7 Pushkin portrait band-crop cuts the top of the head — identical
  in the core (image + caption copied byte-identical).

## 5. Not a fix: palladium date (known core error, already fixed)

- The task brief said the core's P6 palladium paragraph
  (content56.py:130) wrongly said the paper came out on 2 December
  2026 in Nature Communications, with a core fix "in flight".
- Observation: the fix had already landed in the working-tree core
  before the copy — the current core line 130 reads "О работе сообщили
  2 декабря: она вышла в журнале Nature Communications 11 сентября."
  (announced 2 Dec; published 11 Sept — correct). The edition line
  130 is byte-identical to the current core. No cascade patch is
  needed for this edition. (The ru-es sibling still carries the old
  wrong text.) The core's own `proofread-round3.md:113` still cites
  the old wrong date in its notes, but the source itself is fixed.

## 6. Build incident (no product impact)

- First render-driver launch (pid 29962) ran the UNADAPTED ru-es
  `render_lock.sh` (adapt script's count assertion failed but the
  `nohup sh` line still executed). Killed within ~2 minutes, before
  acquiring the lock (ru-ja held it) — no harm, nothing rendered into
  the ru-es build. Adapted correctly afterwards (count-tolerant
  replacements) and relaunched as pid 30303, which acquired the lock
  19:03:15 UTC and completed 19:06:27 UTC.
- `scratch/edition-svg.sha256` was written before the final
  boxtitle/spill re-run and went stale (5 hashes differed); recomputed
  from the current edition SVGs after the final render. Build-copy
  SVGs == edition SVGs 8/8. The hashes in WEEKLY-KIT.md §5 are the
  current ones.
