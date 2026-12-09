# FIX2-LOG — W51 ko-ru round-2 fix (build 4 → build 5)

Date: 2026-12-08 (UTC 23:11–23:27). Fix agent: fix-ko-ru-r2-dec08.
Scope: round-2 report `proofread-round2.md` (verdict NOT FINAL — 2 issues).
Coordinator ruling: issue 1 (Q130 "AAA를 봐요") is a deliberate distractor —
NOT a defect, NOT touched, NOT re-argued. Only issue 2 below was fixed.
Core `core-ko` is FINAL — untouched. No commit, no publish, no Discord,
nothing in `weekly-direct`.

## Defect (round-2 issue 2, real)

- P2 flu sentence date range off by one day: `48주(11월 23~29일)`.
- Root cause: ISO Mon–Sun week used; KDCA surveillance weeks are Sun–Sat.
  KDCA week 48 = 11월 22~28일 (Busan bulletin `2026년 48주차(2026.11.22. ~
  2026.11.28.)`; KDCA week-48 bulletin 2026.12.04; 47주 = 11월 15~21일).
- All other figures in the sentence verified correct and untouched
  (48.2, 6주 연속, 3.7배, 1,356, 708). No exercise depends on this date.

## Fix location (one line only)

- `content12.py:172`: `48주(11월 23~29일)` → `48주(11월 22~28일)`.
- The string occurs in exactly two files: `content12.py:172` (map source) and
  `2026-w51-ko-ru.text.md:197` (regenerated export); 0 occurrences in SVG.
  Only the map source was edited by hand; text.md was regenerated.

## Rebuild

- `run.py` (no lock held): rc=0, TOTAL 150, levels A2 50 / B1 73 / B2 27,
  by page 10/18/18/18/18/18/12/38, 0 FLOW OVERFLOW / HEAD TOO WIDE.
- Text export `export_text_fanout.py`: 65,236 bytes, 150 exercises,
  registry keydiff vs core [137, 138, 139] (unchanged, by design).
- Render lock (WAITER protocol, `tools/render.lock.d/owner.txt`,
  noclobber claim, never `mkdir lock.d`, never touched another holder's
  lock): waited through fanout-ko-fr-dec08 (23:12:09Z) and
  fanout-pt-en-dec08 (23:16:32Z); claimed attempt 66 at 23:18:58Z;
  memory available 1159 MB (≥500 MB gate). `render.py` rc=0 (23:22:57Z),
  `webpdf.py` rc=0 (23:24:13Z). Lock released 23:24:14Z after verifying
  owner.txt still contained my own marker. `run.py` was NOT run while
  holding the lock.

## Gates (re-run, build 5)

- **pdftotext print vs web**: byte-identical, 110,412 bytes each.
  Print text: `22~28일` present, `23~29일` count 0 (both PDFs).
- **freeze.py diff** (`--strict-cjk`, rc=1 — expected): P2 +232/−84 strings
  (was +231/−83); all other pages identical to round-2 counts.
  String-level vs round-2 freeze-diff.json: **page 2 only** —
  added `('22~28', 1)`, removed `('23~29', 1)`; all other pages +0/−0.
  P8 added CJK still 24, same adjudicated set (Korean quotes in Russian
  key notes). rc=1 is the expected strict-cjk outcome, not a failure.
- **p8.py compare**: CLEAN — core 150 noted, edition 150 noted,
  missing [], extra 0, keydiff [137, 138, 139].
- **occlusion_audit.py** (real run; the first invocation mistakenly passed
  `--selftest`, which runs ONLY the synthetic selftest — caught and re-run
  without it): selftest OK, **0 flags**.
- **boxtitle_check.py**: 126 titles, 1291 body lines, **0 DEFECT**.
- **spill_sweep.py**: 56 boxes, 459 candidates, **0 SPILL**, 459 OBSERVE.
- **key-in-article**: 150 parsed, answers 1–150 continuous, per-page
  10/18/18/18/18/18/12/38. The 2 reported fails are the same two items
  round-2 already adjudicated (Q42 key `1000` vs article `1,000원` —
  thousands-separator formatting; Q59 key `확정했어요` — past-tense
  transform of stem `확정해요`). No new misses.
- **P8 true last baseline**: 2518.2 px (footer band starts 2596 px);
  P8 answer min font 9.975 pt (≥ 9.75). Identical to round-2.
- **ABSTRACT.txt**: unchanged (same SHA as build 4; flu figure 48,2 needs
  no date, abstract untouched).
- **P2 card viewed**: `48주(11월 22~28일)` prints correctly; layout
  unchanged, no overflow/overlap.

## New artifacts (build 5)

- Text `2026-w51-ko-ru.text.md`: 65,236 bytes,
  SHA-256 `03f9e6628ce07af937342c043d0a12319f93f2c7e53d98590f24f80b99151cfd`
- Print PDF `Lucerna-VOL8.pdf`: 53,750,178 bytes,
  SHA-256 `1be3e8b803037543662448def2a9464caa1760f40938370b5e70fed4d3605281`
- Web PDF `Lucerna-VOL8-web.pdf`: 2,349,462 bytes,
  SHA-256 `9a06b4c36c0e82ce3753f0f21f48c3402c4a22350b43cea66f2ec22f3035cddf`
- `ABSTRACT.txt`: 607 bytes (unchanged),
  SHA-256 `67f5817b6c1f924462bed40ebd0f5df34f79e5d54c04184237beebf56b932ee6`

## Not touched (per dispatch)

- Q130 "AAA를 봐요": deliberate distractor per coordinator ruling — unchanged.
- Core `core-ko`: untouched. No other edition, no `weekly-direct`,
  no commit, no publish, no Discord.

## Scratch

`/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-ko-ru-r2-dec08/`
(`build-fix2.log`, `render-fix2.log`, `render_driver.sh`, `run_gates.sh`,
`gates-fix2.log`, `freeze-diff-fix2.json`, `p8-compare-fix2.json`,
`occlusion-fix2.json`, `print-fix2.txt`, `web-fix2.txt`,
`export_text_fanout.py`, `key_in_article.py`, `compare_freeze.py`.)
