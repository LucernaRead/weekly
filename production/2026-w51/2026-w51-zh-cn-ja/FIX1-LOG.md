# FIX1-LOG — W51 zh-cn-ja kinsoku sweep fixes (verification round), 2026-12-09

Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w51/2026-w51-zh-cn-ja/`
Scratch: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-kinsoku-zh-cn-ja-dec08/`
Basis: kinsoku sweep brief `brief-kinsoku-ko-ja-zh-cn-ja-dec08.md` (parent decision
2026-12-09 00:35 UTC). Edition ALREADY PUBLISHED — this is a verification sweep;
fix in-map + fresh proofread round + correction commit follow. No publish in this round.
Core `core-zh-cn` untouched (content files still dated 2026-12-07).

## Sweep (read-only first)

- Verified the 4 brief SHAs on disk before starting — all matched.
- Own sweep script (written fresh, not reused):
  `scratch-kinsoku-zh-cn-ja-dec08/kinsoku_sweep_zhcnja.py` — parses each page
  SVG's `<text>` with ElementTree, groups by 4-column bucket (starts
  88/538/989/1440) + baseline-y clustering (gap ≤ 2.0 px), concatenates
  fragments in x order, flags any visual line starting with closing
  punctuation / small kana / dash or ending with an opening bracket.
- Sweep: **1,223 visual lines** (P1 139, P2 141, P3 126, P4 144, P5 116,
  P6 125, P7 134, P8 298). Raw flags: 15.
- Every flagged site confirmed individually by SVG line dump AND 2× visual
  crops (`v1–v5-*.png`, `c1-p8-dash-frag.png` in scratch).
- A fragment-boundary audit (every non-first fragment's first char, every
  non-last fragment's last char, strict set) found no hidden violations:
  all 96 hits are mid-line font-split segments (—, ：, ・, 、, 。, ）, 』,
  （ continuations) of continuous text.

## Adjudication of the 15 raw flags

- **2 CONFIRMED violations** (fixed below).
- **13 not violations:**
  - P4 y=1304 `–四川，…` — wide-line artifact: the schedule line spans two
    columns; crop shows `广东–四川` continuous, the `–` is mid-line.
  - P6 y=1512 `…教育部（` — wide-line artifact: crop shows
    `教育部（2026年11月13日公布）` continuous mid-line.
  - P7 y=2378.8 `))` — wide-line artifact: crop shows `((6ページ))`
    intact on one visual line.
  - P8 y=343.8 lone `— ` — bucket-split fragment of the B149 question
    line `— 这条新闻说…`, a deliberate dialogue lead-in (crop confirms).
  - P8 y=1259.1 `— 12月16日…` — deliberate dialogue turn marker.
  - P8 `— 第Nページ —` ×8 (y=1397.3, 1598.4, 1655.9, 1715.3, 2145.9,
    2203.7, 2263.1, 2521.7) — deliberate answer-key section headers.

## Violation 1 — P7 B2 para, line starts with small katakana ッ

- Shipped lines (serif 21.5, col 2): `2026年の流行語トップ10は、その年のスナ` /
  `ップショットです。10のうち5つはAIに関` — the word スナップショット
  splits スナ / ップショット, line 2 starts with small ッ.
- Simulation with the renderer's own `wrap()` (`sim_fix.py`; reproduction
  of the shipped 5 lines byte-exact before testing candidates):
  - REJECTED `スナップショット → スナップ`: line 2 still starts with ッ.
  - REJECTED drop `その年の`: line 2 starts with ッ (`ットです。`).
  - REJECTED insert `まさに` alone: 6 lines (spill `た。`).
  - ACCEPTED: insert `まさに` + shorten tail `それとともに` → 5 lines,
    line 2 `のスナップショットです。…`, word whole on line 2.
- Fix (`content7.py:49`):
  - Before: `2026年の流行語トップ10は、その年のスナップショットです。10のうち5つはAIに関係しています——词元、手搓、××友好型、新大众××、一人公司。AIが人々の働き方を変え、言葉もそれとともに変わりました。`
  - After: `2026年の流行語トップ10は、まさにその年のスナップショットです。10のうち5つはAIに関係しています——词元、手搓、××友好型、新大众××、一人公司。AIが人々の働き方を変え、言葉も変わりました。`
  - Rendered lines after: `2026年の流行語トップ10は、まさにその年` /
    `のスナップショットです。10のうち5つは` / `AIに関係しています——词元、手搓、××友好` /
    `型、新大众××、一人公司。AIが人々の働き` / `方を変え、言葉も変わりました。`
    (5 lines, unchanged count; crop `fix-p7-para-after.png` confirms.)

## Violation 2 — P6 gloss, line starts with em dash —

- Shipped lines (sans 20.5, gloss box iw 386.5): `…· guǎi 拐` /
  `— （トレンドが）転じること。` — the headword–definition separator
  `—` strands at the head of line 4. (The renderer's `wrap()` NO_START
  set has no dash/small-kana entries, which is why it slipped through.)
- Simulation (`sim_fix.py`; shipped 4 lines reproduced byte-exact):
  ACCEPTED `志願者数と入学者数の比率 → 志願者数と入学者の比率` — the dash
  moves to the end of line 3, line 4 starts with `（` (explicitly allowed).
  G2/G3/G4/G5 variants also simulated clean; G1 chosen as the minimal
  one-word change with identical meaning.
- Fix (`content56.py:142`):
  - Before: `…· bàolùbǐ 报录比 — 志願者数と入学者数の比率 · fēngzhí 峰值 — ピーク · guǎi 拐 — （トレンドが）転じること。`
  - After: `…· bàolùbǐ 报录比 — 志願者数と入学者の比率 · fēngzhí 峰值 — ピーク · guǎi 拐 — （トレンドが）転じること。`
  - Rendered lines after: `…の比率 · fēngzhí 峰值 — ピーク · guǎi 拐 —` /
    `（トレンドが）転じること。` (4 lines, unchanged count; crop
    `fix-p6-gloss-after.png` confirms.)
- Consequential consistency edit (`content56.py:251`, match_set notes):
  the Q98 key note quotes the gloss definition verbatim, so it follows the
  same one-character change: `报录比 = 志願者数と入学者数の比率、d` →
  `报录比 = 志願者数と入学者の比率、d`. (Not itself a kinsoku violation;
  keeps gloss and key note identical. p8 compare is key-only, unaffected.)

## Map note

- The fan-out `map.json` / `build_map.py` no longer exist on disk (the
  fan-out scratch `scratch-fanout-zh-cn-ja-dec08/` was cleaned under the
  local-storage rule; a workspace-wide search found no surviving copy).
  The fix was therefore applied to the edition sources directly (the
  surviving source of the map output). The two new Japanese strings above
  (+ the Q98 note) ARE the map entries to use if the map is ever
  regenerated; core-zh-cn is untouched, so edition == core + map still
  holds with those entries.

## Build / render record

- Render lock `tools/render.lock.d`: waited through holders
  fix-pt-en-r2-dec08 → fanout-nl-ja-dec08 → fix-ko-es-slim-dec08;
  claimed 01:08:35Z (owner `kinsoku-zh-cn-ja-dec08`, live PID), released
  cleanly after the build (owner still mine).
- `run.py`: clean, 0 warnings (no FLOW OVERFLOW / HEAD TOO WIDE).
  TOTAL 150 (A2 60 / B1 64 / B2 26; by page 10/18/18/18/18/18/12/38;
  writing model 132 chars) — identical to build 4.
- `render.py`: 8 cards + print PDF. `webpdf.py`: 3,443,009 B, 48,259 text bytes.
- SVG SHAs: P1–P5 byte-identical to the before-snapshot; only P6/P7/P8
  changed. Text-level SVG diff old-vs-new: P6 only the gloss fragments,
  P7 only the para fragments, P8 only the Q98 note fragment.
- `.text.md` re-export: the fan-out exporter script is gone with the
  scratch, so the identical string replacements were applied surgically
  to the three verbatim lines (757 gloss, 915 para, 1313 Q98 note).
  Verified: `diff` vs the before-copy is exactly those 3 lines;
  line count still 1,417. No other occurrence of any old string remains
  in sources, SVGs, `.text.md`, or print text.

## Gates re-run on the fixed artifacts

- Fresh kinsoku sweep: **0 real violations** — the 2 fixed sites are gone;
  the 13 remaining raw flags are exactly the 13 adjudicated non-violations
  above (same sites, same text). Total lines still 1,223.
- Freeze diff `--strict-cjk`: rc=1 (expected, same as build 4);
  adjudicated explanation-layer only. Added CJK 4610 (build 4: 4615;
  −5 = exactly this fix: P7 −3, P6 gloss −1, Q98 note −1). Added Latin
  strings 152, unchanged from build 4.
- p8 extract: 150/150. p8 compare: **CLEAN** (missing=[], keydiff=[]).
- Occlusion audit: selftest OK, **0 flags**.
- pdftotext print vs web: 48,259 bytes each, **byte-identical**.
- Fixed strings verified in print text (P7 sentence across the extracted
  line break; P6 gloss + Q98 note); old strings occur 0× in SVGs,
  `.text.md`, and print text.

## New SHAs (before → after)

- text.md `2026-w51-zh-cn-ja.text.md` (49,327 B):
  `d6b74fa90de8bcfce6ecbe90942f00fd4ed37f432f5833a76b2bad3a0ec5e50c` →
  `f9002ea72d32975f3a514d51c6f85e3b52c987dfd233370d38a94d38e6059e21`
- print `Lucerna-VOL8.pdf` (28,965,714 B):
  `a5d7758b03b563401e1e36dc2646a9269f5046d972068583d16b18d87abc1ecd` →
  `ad1846fe1f437c21a3d490776b46dcbe16e642940fb572df780e794cb64424ee`
- web `Lucerna-VOL8.web.pdf` (3,443,009 B):
  `bfdbbb44a893e4720c2c3b6e510fe3d162d80c3d424d15ef9417af5d1eeaad6e` →
  `6eac8a89b6288c7bf010921005c64ecaf590c83849815f7b6fcb63817043da0b`
- ABSTRACT.txt: unchanged
  `eb75b61b84a9666a66abbe7047d0aba6a9a55cf81a6057ff7829dc2b614c640a`

## Next steps (not done here)

- A fresh proofread round follows, then a correction commit. Nothing was
  published, no git operations were run, no index.json was touched.
