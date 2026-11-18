# WEEKLY-KIT — 2026-W48 ja-ru (Russian explanations)

## 1. Identity

- Slug: `2026-w48-ja-ru` — Japanese target text, Russian explanation layer.
- Issue: 2026-11-23..2026-11-29, VOL.5, 8 pages, 150 exercises.
- Levels: A2 48 / B1 73 / B2 29. Pages: 10/18/18/18/18/18/12/38.
- Types: fill-in 50, multiple choice 51, matching 12, sentence building 8,
  true/false 11, cloze 13, translation 4, writing 1. Model text 172 chars.
- Source: `production/2026-w48/core-ja/` (proofread-final, second independent
  round zero findings). Target-language text frozen; only the explanation
  layer rewritten in Russian. Core PDFs verified by SHA before starting
  (print `0b70bd49…`, web `bd44f1cf…`, manuscript `66b7bd89…`).

## 2. Build

- Mechanism: `scratch-fanout-ja/classify48.py` + `apply48.py` + `map-ru.json`
  (222 keys: 87 reused from W47 map-ru, 135 fresh incl. 3 overrides) +
  `gates_ja.py` (11 gates).
- `run.py` exit 0, zero FLOW OVERFLOW / HEAD TOO WIDE, TOTAL 150.
- Render: `render.py` (print PDF) + `tools/webpdf.py` (web PDF), under the
  W48 render lock; lock released immediately after. Available memory at
  render start: 707 MB.
- Fix render (2026-11-17, proof D1, §4): 2nd render under the lock
  (grabbed 00:36:33Z, 991 MB available; ru pre-render 1176 MB),
  render.py + webpdf.py rc=0; lock released 00:41Z after all four
  editions rendered.
- Reproduction: copy `core-ja` whole, run `apply48.py ru`, run `run.py`,
  render under the lock, export `export_textmd48.py`.
- NOTE: re-running `apply48.py` re-copies core-ja over the edition dir and
  deletes `WEEKLY-KIT.md` — rewrite the KIT after the final apply.
- Cyrillic note: text.md is 6022 lines (vs ~3600 for Latin readers) and
  P8 spans 808 (vs ~270) — Cyrillic is emitted as per-word <text> runs in
  Noto Sans. This is the W47 ja-ru pattern, not a defect.

## 3. Contents (same as core-ja)

- P1 lead: Labour Thanksgiving Day + Black Friday; sumo 4 at 8–1 after day 9;
  leaves moving to Tokyo. P2 Labour Thanksgiving + long weekend. P3 Black
  Friday + harvest. P4 sumo through day 9. P5 30 buzzwords + autumn leaves.
  P6 deep read: leaf season moves to Tokyo (chart 4/6/7/13/21 days).
  P7 language focus (3 levels, 3 themes) + error clinic + readers' corner
  (editor's sample + merged Russian disclosure, VOL.6 promise, NO added
  invitation sentence — W47 map-ru disclosure had one, not carried to W48).
  P8 test + answers, writing topic 『私の11月の3連休』.
- Trend sources, images, captions: unchanged from core-ja (see core KIT §3, §6).

## 4. Findings fixed during this build (self-check)

None in the final build — first build clean: run.py zero warnings
(P8-keys ends y=2457), 11/11 gates on first render, all 8 cards clean,
full self-read zero findings. Pre-shortening worked (measured with
`svglib.wrap` before applying): E key 139 pre-shortened via OVERRIDE_RU
(`Номинации: 5 ноября.`); 3 P8 notes shortened before the build
(match notes 43/142 → `распродажа после Дня благодарения`;
#99 → `Настоящие данные от 4 ноября, не учебные`;
#31 → `Распродажи Чёрной пятницы — с ок. 2016 года`); P1 word-box gloss
and P2 strip glosses written short from the start and measured 1 line
each (`День благодарности за труд = 23 ноября.`,
`распродажа после Дня благодарения`). Two W47 reuse values were fixed
via OVERRIDE_RU (registry-only keys, never rendered, but wrong Russian):
`写作` `письмо` → `письменная работа`,
`（开放题，范文如下）` `образовый текст ниже` → `образцовый текст ниже`.
The 提名 key (`ノミネート номинация`) came via W47 reuse — the shared
defect found during pt is already fixed in the mechanism
(`build_map.py` MISSES), so ru never shipped it untranslated.
- P5 'あなたは？' box bottom was suspected of touching the exercises
  rule; measured: box ends 1564.45 (run log), rule at 1568, pixel probe
  shows cream fill ends 1563, white paper 1564–1566, olive rule 1567 —
  a clean gap, no defect, no fix.

## 4b. Post-proof fix (independent proofread, 2026-11-16/17)

- D1 (PROOF-REPORT.md §2): one manga name, two Russian transliterations
  in the same issue — P7 B1 word list `ちいかわ Тикава` (correct, kept)
  vs P8 answers `Чикава` in three places: #68 (content56.py:80),
  #106 (content7.py:39), #128 (content8.py:47). Fixed by changing the
  three answer-note strings to `Тикава` (the word-list form, also the
  Поливанов transliteration ち→ти). Answer keys (A/B/C) untouched.
  Re-rendered, re-gated 11/11, re-viewed 8/8: P8 answers now read
  `68. A — Тикава — популярная манга`,
  `106. ちいかわ — Популярная манга называется Тикава`,
  `128. A — Тикава — популярная манга`. Cross-edition check after the
  fix: `Тикава` ×4 in ru text.md (word list + 3 answers), `Чикава` 0;
  every other edition keeps a single spelling of the name
  (Chiikawa ×4 in the 7 Latin-script editions, 吉伊卡哇 ×4 in zh-tw,
  no Latin/Cyrillic variant in ko); ru other proper names single-spelling
  too (ao-kippu ×4, rikuryuu ×3).
- NOTE: `scratch-fanout-ja/map-ru.json` still holds the old value
  `Чикава — популярная манга` (2 keys) — re-running apply48.py would
  revert this fix; the map must be updated (or apply48 re-run forbidden)
  before any rebuild. Recorded in
  `scratch-fanout-ja-fix/FIX-LOG.md` §0.
- Observation (NOT a fix, out of D scope, pre-existing): ru P7 B1
  exercise 108 stem `ノミネートは __ 語です。` baseline y=1173.6,
  sumo image top y=1180 — a 6.4px gap, glyphs complete, occlusion 0
  flags, layout untouched by this fix (P7 B1 column unchanged), passed
  by the first independent proofread. Left as is for the second-round
  proofer to judge.

## 5. Gates (final run, fix-gates-final-ru.log, 2026-11-17) — ALL OK

- occlusion 0 flags, selftest True.
- p8 extract 150/150; p8 compare CLEAN, keydiff exactly [137, 138, 139, 140].
- freeze repro 8/8 (direct sha256); freeze diff CJK added 11
  (6× U+3000 footer-separator artifact + ノミネート quoted in a note),
  unexplained 0.
- ja checks: golden phrases BARE 2× each (8/8), kinsoku 0, chart rects
  1544/160, 1594/240, 1644/280, 1694/520, 1744/840.
- text layers print/web: 8/8 pages, 3611/3611 words, multiset-diff 0.
- P8 answer-zone min font 9.975pt (spans 808 — Cyrillic per-word runs).
- P8 chips core = edition {A2 9, B1 22, B2 4}.
- §1.1 audit: paper #fbfaf6 8×, VOL.5, no old gold/brick, no `·` in footer;
  VOL.4 occurs once, only as the frozen P4 body reference 前号（VOL.4）.
- leftover_zh: 0 marker chars in build sources + text.md; `grep -c 提名`
  on final text.md = 0.
- Visual: all 8 cards re-viewed from the NEW print PDF after the fix;
  P7 word list `ちいかわ Тикава`, P8 answers #68/#106/#128 all Тикава;
  no new overflow/overlap/truncation/orphan on any page. Zero findings.
- Self-read: full `2026-w48-ja-ru.text.md` (6022 lines) re-exported after
  the fix; zero remaining findings. All 150 answers present, keys 113–150
  re-verified via p8 compare CLEAN.

## 6. Artifacts

- Print PDF `Lucerna-VOL5-JA-RU.pdf`: 22,002,772 bytes,
  SHA-256 `7a560b4d58b5761cb06e2044882c7db19d5e513dbc8d973da42b59e4079acd4a`.
- Web PDF `Lucerna-VOL5-JA-RU-web.pdf`: 3,285,033 bytes,
  SHA-256 `3f5beb0ea5995b7d525cdcae396d0a1f96ca5df23e93a3e78b204e844e10d578`.
- Text `2026-w48-ja-ru.text.md`: 59,395 bytes,
  SHA-256 `19fa7dc823a63959c8b52c85f54d46262aef59ab759b1cdc8caa151b8216feeb`.
- ABSTRACT.txt (Russian, one line): see file in edition dir.

## 7. Proofread record

- Core-ja: second independent round, zero findings (PROOF-NOTES.md).
- This edition: builder self-check zero findings, no fixes needed in the
  first build; one post-proof fix (§4b) after the first independent
  proofread.
- Independent proofread (PROOF-REPORT.md, 2026-11-16): 1 D — Chiikawa
  double transliteration, fixed 2026-11-17 (see §4b), re-gated 11/11,
  re-viewed 8/8, zero remaining findings.
- Independent proofread, second round: pending coordinator assignment.
