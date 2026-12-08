# FIX-LOG — 2026-w51-ru-zh-tw (Russian target, Traditional Chinese explanations)

Builder self-proofread round 1. All fixes are in the explanation layer only;
Russian body text, numbers, facts and answer keys are byte-identical to the
FINAL core-ru (verified by token-level diff, BAD 0).

## Fix 1 (self-proofread round 1, 2026-12-07)
- Ex. 146 note: `до 10 января` was first rendered as `1 月 10 日之前`
  ("before 10 January"). `до` here means "until / up to", and the festival
  runs through 10 January ("с 11 декабря по 10 января"). Fixed to
  `到 1 月 10 日` ("until 10 January"), matching the German sibling's
  "bis zum 10. Januar" and ex. 120's `1 月 10 日` for the same date.
- Changed in: `fresh.json`, `map.json`, `content8.py:90` (registry note only).
  Rebuilt P8 only (run.py in scratch copy; only `p8-test.svg` changed,
  other 7 SVGs byte-identical); `.text.md` re-exported; P8 extract/compare
  re-run CLEAN 150/150; checks.py, freeze diff + adjudication, text-node
  diff and occlusion audit all re-run green after the fix.

## Fix 2 (self-proofread round 1, 2026-12-07 — orphan wrap)
- P3 gloss note `постановка：戲劇如何搬上舞臺 · смотреть по телевизору：
  在家看電視。` wrapped so the final `。` sat alone on its own line (a
  true line-start orphan, found by `check_core.py` + a corrected
  line-start scan). Fixed by shortening the gloss `在家看電視` →
  `在家收看` ("watch at home"; 收看 already carries the TV sense, and
  the Russian headword says `по телевизору`). Exact width check:
  line 371.6 px → 351.1 px against the 386.5 px gloss inner width, so
  the `。` now fits with 14.9 px spare. Changed in `fresh.json`,
  `map.json`, `content34.py:25`. Rebuilt P3 only (run.py in scratch
  copy; only `p3-kultura.svg` changed, other 7 SVGs byte-identical);
  `.text.md` re-exported (only line 214 changed, 65,854 → 65,851 B);
  freeze diff + adjudication, text-node diff, P8 extract/compare,
  checks.py, occlusion, boxtitle, spill and check_core all re-run green
  after the fix (see WEEKLY-KIT.md §Gates).

## Non-blocking observations (not defects)
- `check_core.py` orphan line-starts: 59 flagged, of which only **3 are
  true line-starts** (the tool flags every `<text>` node starting with
  closing CJK punctuation, including mid-line run fragments). The 3 true
  ones are `：`-at-line-start wraps in `譯注｜` gloss notes, where a
  `headword：gloss` pair breaks before the colon:
  P2 `заранее：出行之前。`, P3 `телеверсия：電視電影。`, P5
  `пустыня：沒有水、只有沙的地方。`. Exact-width measurement shows no
  reasonable shortening pulls any of them up (P2 needs 122 px ≈ 6 chars
  saved; P5 needs 243 px; P3 `電視電影` → `電視版` still misses by
  21 px); the lines read fine (the colon visibly belongs to the
  headword above). Same class as the zh-cn sibling's documented
  orphans (non-blocking, FINAL). Not fixed: rewording would gut the
  glosses for no readability gain. The 4th true orphan (P3 lone `。`)
  WAS fixed above (Fix 2).
- P8 Morozko image IS drawn in this edition (keys end y=2175, room below
  them), while the core skips it (keys end y=2359.91, no room). Same
  conditional code (`content8.py:131-140`), same asset — a layout
  consequence of the shorter Chinese answer notes, not a content change.
  Caption in Russian, as in core. Image ends y=2516.49.
- P5 flow cursor y=2594 (bottom 2580) — cursor, not ink (identical in
  ru-en/ru-es/ru-de; occlusion 0 flags); last baseline measured on the
  rendered card after render.

## Inherited core geometry (observed, NOT fixed — W50 precedent)
- P5 box title `«ПРОСТОКВАШИНО»: КТО ЕСТЬ КТО` (24 pt, byte-identical to
  core, `content56.py:51`): ink ends +40.3 px past its cream box edge.
  Core measured independently at +40.3 px too — exact match.
- P1 `2026 ` (masthead week line): ink ends +16.7 px past its box edge.
  Core measured independently at +16.7 px too — exact match.
- Both are Russian body/furniture text frozen from the core; a builder must
  not unilaterally change target content. (The sibling ru-fr builder's
  unilateral P5 title shrink 24→21 pt has been ruled a revert; not repeated.)

## Palladium paragraph (core fix already landed)
- Core `content56.py:130` carries the corrected wording:
  `О работе сообщили 2 декабря: она вышла в журнале Nature Communications
  11 сентября.` Verified present in this edition's copy. No builder change
  was needed; no "Known core error" section applies.
