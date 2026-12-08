# FIX-LOG — 2026-w51-ru-zh-cn (fan-out build, 2026-12-07)

Russian target text is frozen from core-ru (FINAL, round 3, 0 issues).
Every change below touches only the Simplified Chinese explanation layer
(or is documented as inherited from the core and left untouched).
No commit, no push in this round.

## 0. How this edition was built

- Copied core-ru sources byte-identical (`.py` + `assets/`), then applied
  `scratch-fanout-ru-zh-cn-dec07/map.json`: **212 global + 12 scoped**
  replacements, all counts verified in application order before writing
  (`apply_map.py`, adapted from the ru-de sibling's; NOTE_RIGHT inserted
  into `bslib4.py`). Map sources: W50 ru-zh-cn glossary (70 entries reused
  verbatim — type names, furniture, instructions, P8 legend) + 123 fresh
  translations from the Russian core (German sibling as meaning check) +
  19 manual full-line entries (bands, P8 title/legend, footer, PDF name).
- `svglib.py` untouched: `_D5_READER = "cjk"` stays (unlike de "latin").
- The P6 palladium paragraph (`content56.py:130`) was NOT changed: the core
  source as copied already reads «О работе сообщили 2 декабря: она вышла
  в журнале Nature Communications 11 сентября» — correct dates (announced
  2 Dec, published 11 Sep). The core `.py` was edited 18:37 UTC, after the
  ru-de build and 5 minutes before this task started; the shipped core PDFs
  (13:33 build) still print the old wrong sentence. See §4.
- `run.py` ran only in the scratch build-copy, never in the edition dir;
  after each run the edition SVG hashes were verified against WEEKLY-KIT.md
  §5 (8/8 byte-identical every time).
- Render lock: `render_driver.sh` in `scratch-fanout-ru-zh-cn-dec07/`
  (own take/release, 120 s poll ×10 then 5 s tight poll, 40 attempts per
  run). Four driver runs: 18:57:31Z pid 36974 (exhausted 40 attempts),
  19:21:05Z pid 52170 (died silently after attempt 10), 19:43:03Z pid
  3846 (exhausted 40 attempts), 20:05:40Z pid 17411 — claimed the lock
  **20:09:40Z**; `render.py` rc=0 20:11:18Z (8 cards 1950×2700 + print
  PDF); `webpdf.py` rc=0 20:12:32Z; lock released 20:12:32Z. No other
  holder's lock was touched. One stale lock observed during the wait
  (cascade-zh-tw-ru, pid dead, webpdf already finished) — left alone;
  another waiter cleared it and the queue moved on.

## 1. First build — clean

- First `run.py` run (scratch build-copy): **TOTAL 150**, levels A2 41 /
  B1 84 / B2 25, pages 10/18/18/18/18/18/12/38, **0 FLOW OVERFLOW /
  0 HEAD TOO WIDE**. No head/title fix needed (unlike ru-de's
  `СЕЙЧАС ВЫ` fix — the Chinese append `轮到你了` fits).
- First render gates (pre-fix SVGs — no fixes were needed): occlusion
  **0 flags**, spill **0 SPILL**, boxtitle 1 DEFECT + 1 OBSERVE — both
  inherited from the core (see §3). `checks.py` **PASS** on first run.

## 2. Gate results (final artifacts)

- `check_core.py` (build-copy): RC=0 — golden BAD 0, gloss fails 0,
  orphans: 28 line-starts (see §5), same-baseline collisions 0.
- `checks.py`: **CHECKS PASS** — 8 golden quotes 2× each, top strip 1,
  footer 8, TO-FILL 10, forbidden strings 0, page lines 1 each.
- `freeze.py baseline`: **8/8 SVGs byte-identical**, shipped SVGs unchanged
  by the run (hashes in WEEKLY-KIT.md §Measured quantification).
- `freeze.py diff` core vs this edition: removed=585, added=427,
  adjudicated: **bad_removed=0, bad_added=2** — the 2 are wrap fragments of
  translated P7 notes (`метель` from the word-box etymology,
  `чемпионат` from the error-clinic note), not body text. Added CJK 1,918
  characters, all Simplified Chinese explanation layer; added Latin 37,
  all answer letters (a/b/c/d), `H` (section H), `VOL.9`, and the footer
  language line.
- `p8.py extract`: **150/150** noted. `p8.py compare` vs core
  (`--total 150`): **CLEAN**, missing=[] extra_count=0 keydiff=[].
- `occlusion_audit.py`: selftest OK (6 planted classes fired, clean
  controls silent); **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: **1 DEFECT, 1 OBSERVE** — both inherited (see §3).
  71 titles, 749 body lines, 0 marginal. **0 new defects.**
- `spill_sweep.py`: **0 SPILL** (35 boxes, 205 candidates, 205 OBSERVE).
- Print/Web text layer: 8 pages, print=web 59,184 B **byte-identical**
  (plain and layout), TO-FILL 10.
- P8 min font: **9.75 pt** (≥9.75 pt floor; P8 spans=1228, max 34.50 pt).
- P8 last key baseline (measured on the rendered card): **2561.26 px**
  (key 82 line, baseline 1920.94 pt; guide 2560, +1.26 px), footer top
  2604.27 px, **footer clearance 43.1 px**. P5 last content bottom
  2563.08 px, footer clearance ~41 px. No intrusion on either page.
- Three-way key check (`three-way.log`): (a) registry vs core 149/150 —
  only #150, the writing label, legitimately translated
  (`（开放式习题，范文见下）` vs `(открытое задание, образец ниже)`);
  ex. 71 key `трилогия` unchanged. (b) printed keys parsed 150/150,
  missing=[]; registry vs printed 146/149 — the 3 mismatches (137/138/
  139) are the E-section paraphrase keys, where the registry key itself
  contains ` — ` and the parser truncates at the first dash; the printed
  lines carry the full sentences (verified in text + on the P8 card).
  Identical mismatches in the ru-de sibling's three-way log — a known
  parser artifact, not a content error. (c) key-in-article (first word):
  150 checked, missing=[].
- D2 watch: ko's D2 fix is already subsumed in the ru template (`_run_w`
  unkerned sums; see ru-de FIX-LOG.md §4) — no code port. Measured on
  the rendered print PDF (`measure-p8.log`, `d2.log`): 24 Cyrillic↔CJK
  junctions, min inter-script space 2.64 pt, **BAD 0, MARGINAL 0**;
  space chars examined 4135, min inter-ink gap across a space 2.26 pt
  (same as ru-de). The d2_scan_v2.py "DIFFERENT-FONT gap<1pt" count
  (1324) is P1 Russian font-run boundaries only — 0 entries with CJK
  context, all 40 listed on page 1, first entry identical to ru-de's
  (1082, same class). **0 D2 defects.** P8 legend line
  `每道题都有简短解析；✓ 表示作文题` has no `=` sign (zh-tw-ja lesson
  checked).

## 3. Inherited from the core — NOT fixed (Russian text frozen)

- Boxtitle P5 `[TITLE] DEFECT over=+40.3 px (right) 'КТО'` — the title
  `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО`. Running `boxtitle_check.py` on core-ru
  directly reports the identical DEFECT at identical coordinates
  (+40.3 px; core-only run: 2 DEFECT, P1 +16.7 px and P5 +40.3 px).
  On the rendered P5 card the title ink does run past the cream box's
  right edge by that amount — visible, and identical to the core.
  Must not be changed (core text frozen). Reported as: 0 new defects;
  1 inherited core defect.
- Boxtitle P1 `[BODY] OBSERVE over=+16.7 px (right) '2026 '` — same
  observation in the W50 ru-zh-cn build; in a core-only run it shows as
  DEFECT. Inherited from the core.

## 4. Known core error — status at build time (cascade pending at brief time)

- The brief's known error: the P6 palladium paragraph (content56.py:130)
  saying the paper came out on 2 December 2026 in Nature Communications.
  The paper (DOI 10.1038/s41467-026-77431-1) was published 11 September
  2026; 2 December is the Skoltech press-announcement date.
- What I found on disk: the core source I copied (content56.py mtime
  2026-12-07 18:37 UTC, 5 minutes before this task started) ALREADY reads
  «О работе сообщили 2 декабря: она вышла в журнале Nature Communications
  11 сентября» — the correct dates. The cascade fix had already landed in
  the source. I built on it byte-identical, so **this edition prints the
  correct dates** (verified in the rendered P6 card + print PDF text).
- Still stale (core-side, not mine to fix): the shipped core PDFs
  (`Lucerna-VOL8.pdf`, built 13:33 UTC) still print «Работа вышла
  2 декабря в журнале Nature Communications.»; the core WEEKLY-KIT.md
  §2/§3 still cites «опубликовано 2 Dec 2026» / «Nature Communications,
  2 Dec 2026». The cascade agent was re-rendering the core at 18:54 UTC
  (scratch-fix-ru-palladium-dec07) while this build ran.
- The ru-de sibling (built 18:16–18:23 UTC, before the core source fix)
  prints the old wrong sentence — a ru-de matter, not this edition's.

## 5. Non-blocking observations (not defects)

1. `check_core.py` orphan line-starts: 28 (P7: 4, P8: 24) — lines starting
   with Chinese punctuation (`：`/`。`/`，`/`）`) where a note wrapped after
   its Russian headword (e.g. `метель` / `：风雪`). Same class as W50
   ru-zh-cn, which shipped FINAL with 37 such orphans; the check returns
   rc=0 and the lines read fine (headword + gloss split across two lines).
   Not fixed: rewording 24 P8 notes to dodge the wrap would churn the
   explanation layer for no readability gain.
2. P7 Pushkin portrait band-crop (top of head cut) — inherited from W50,
   unchanged since the core.
3. P8 Morozko image IS drawn in this edition (keys end y=2175, room below
   them), while the core skips it (keys end y=2359.91, no room). Same
   conditional code (`content8.py:131-140`), same asset — a layout
   consequence of the shorter Chinese answer notes, not a content change.
   Caption in Russian, as in core. Image ends y=2516.49.
4. P5 flow cursor y=2594 (bottom 2580) — cursor, not ink (identical in
   ru-en/ru-es/ru-de; occlusion 0 flags); measured last content bottom
   2563.08 px on the rendered card, footer clearance ~41 px — no
   intrusion.
