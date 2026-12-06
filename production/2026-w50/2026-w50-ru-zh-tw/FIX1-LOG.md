# FIX1-LOG — 2026-w50-ru-zh-tw: P7 quote pairing («…」 → «…»)

- Date: 2026-12-05 (fix + re-render 21:22–21:29 UTC; checks 21:30–21:35 UTC)
- Agent: fix1 agent (not the build agent, not the round-1 proofreader).
- Work dir: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w50/scratch-ru-zh-fix1/`
- Edition dir: `/home/hatch/workspace/weekly-git/production/2026-w50/2026-w50-ru-zh-tw/`
- Scope: P7 quote-pairing defect ONLY (same defect in ru-zh-cn, fixed in the
  same pass). No other source, content, or data touched. Not changed: TO-FILL
  8 + M4 tense switch (fill on 2026-12-07); `「第一個」` pairs; anything else.
- Background: the same defect that revoked ru-zh-cn's round-1 FINAL was found
  in this edition before its round 1 was finalized. This fix1 round repairs
  it here too.

## What was wrong (verified on disk before editing)

`content7.py` used the Chinese closing quote `」` to close Russian guillemets
`«…»` in three places (both zh editions byte-identical here):

| Line | Before | After |
|---|---|---|
| 48 (bridge) | `«найди」「забронируй»` | `«найди» «забронируй»` |
| 70 (clinic 2) | `«на каток」是去哪兒？«на катке」是在哪兒？` | `«на каток»是去哪兒？«на катке»是在哪兒？` |
| 71 (clinic 3) | `是 «по двум серебрам」，不是 «по два серебра»。` | `是 «по двум серебрам»，不是 «по два серебра»。` |

- Pre-fix audit: `grep '」'` over both editions' `content7.py` listed 5 lines
  each; the other two (`:85`, `:91` — `премьера … 意為「第一個」。`) are
  legitimate `「…」` pairs and were left untouched.
- Post-fix audit: `grep '«[^»]*」'` over both `content7.py` files and both
  tables files returns nothing; remaining `」` occurrences are only the
  legitimate `「第一個」` pairs.
- Root cause (shared C tables, fixed in the same pass so a rebuild cannot
  reintroduce it): `scratch-ru-fanout-C/tables_zh_tw.py:59,283,284` and
  `tables_zh_cn.py:59,283,284` carried the same three strings; same
  `」`→`»` / `「`→`«` change, nothing else (the `:273` `「第一個」` pairs
  untouched there too).

## Re-render (under the shared render lock)

- Lock: `hidden_files/w50/render.lock.d`, 1 s foreground polling, token
  `ru-de-fix1-99268` (token prefix inherited from the copied de-fix1 lock
  script; the token string itself is just a label). At take time the lock
  was held by `zh-tw-fanout-d-ko-20261205T211824Z-pid-95089`; **acquired
  attempt 104 at 21:24:08 UTC**; memory at take: free 382 MB, **available
  1269 MB** (≥500 MB gate, per the established available-memory convention).
  Both zh editions rendered sequentially under this one hold; lock released
  by the script trap (`LOCK RELEASED: ru-de-fix1-99268`).
- `run.py`: **150 exercises**, 0 FLOW OVERFLOW / HEAD TOO WIDE. All flow ends
  identical to the build round (P1-headline 1849, P1-snow 2161, P1-quiz 2491,
  P7-a2 1124 / P7-b1 1222 / P7-b2 1157, P8-keys 2160).
- `gates.py` (inside render): **17/17 PASS, FAILURES: none**.
- `render.py` + `tools/webpdf.py`: print PDF + web PDF rebuilt.
  Driver `render_both_zh.sh`, DRIVER-EXIT=0; full log
  `render-2026-w50-ru-zh-tw.log` (this scratch dir).

## Products: before → after (re-measured on disk)

| Product | Before (build + round 1) | After (fix1) |
|---|---|---|
| print `Lucerna-VOL7-ru-zh-tw.pdf` | 22,135,331 B, `97d64c8262c58dd0c9c7d3e93f6b0cad819cc586a944a08a3fa7109a35725064` | **22,135,342 B, `570cb3bf9f83e224d557bcf46299cd59065937d0d50b8cfe16bb9e97f2ad8c41`** |
| web `Lucerna-VOL7-ru-zh-tw-web.pdf` | 3,158,865 B, `fc013060eded82a67e129c717cc4f3ec664cf37c50eb40a953e2960d6980e34f` | **3,158,873 B, `81c2ece40538061ee65a32b2d5dc8aeab6971d55af960b86be1cc97a5c006de4`** |
| text `2026-w50-ru-zh-tw.text.md` | 64,070 B, `59844eadcb85947e578e43a919ca9d1b4a4256fce59b9088aea9a20b32b30639` | **64,066 B, `11937e08871d6788a17d3ea5f7fff0dfa218fd75b6ac50b3853920ddd8f8f798`** |
| cards P1–P8 PNG | 8,953,326 B total | **8,956,015 B total** |
| ABSTRACT.txt | 273 B, `1063fb79233f3bc21eb8cc991f2ca6cf5d6d8dcc27bd5c9a041b9343cf21f04d` | unchanged |

## Gates re-run after fix (`check_edition_ru_B.sh`, log `check-2026-w50-ru-zh-tw.log`)

- `grep -c '^FAIL:'` = **0**, CHECK-EXIT=0.
- §1 text.md: 64,066 B, 8 pages, 284 blocks, answers 1–150; Фото 0=0, Картина
  0=0, match label 連線配對 5=5, Страница N 8=8. Fixed lines present in the
  export (lines 576/595/601); 0 remaining `«…」` mismatches in text.md.
- §2 freeze baseline: **8/8 SVGs byte-identical**, shipped core SVGs unchanged.
- §3 freeze diff core vs edition: removed=582 added=421 (was 422);
  bad_removed=0 bad_added=0; added CJK 1923 (was 1928).
- §4 p8 compare: **CLEAN 150/150**, missing=[] extra=0 keydiff=[].
- §5 occlusion audit: selftest OK (6 planted classes fired);
  **0 flags**.
- §6 boxtitle: **0 DEFECT, 1 OBSERVE** — P1 [BODY] over +16.7px (right),
  inherited from core (`2026 `); 66 titles, 791 body lines (was 788).
- §7 text layer: print=web=**57,594 B byte-identical** (plain + layout),
  TO-FILL 8 (was 57,599 B).
- §8 P8 min font: **9.75 pt** (spans 1267, max 34.5 pt); max text y 1971.7 pt
  all 8 pages.
- §9 pdf edge scan: **0 TOUCH, 0 NEAR**; min distances ≥ 44.6 pt.
- §10 spill sweep (re-run in fix1): **0 SPILL**, 197 OBSERVE (unchanged).
- §11 hashes: as in the table above.
- `gates.py` re-run inside render: **17/17 PASS** (see render log).

## Text-layer diff vs the old PDFs (character-level, whitespace-insensitive)

Old text layers were captured before re-render (`old-print-*.txt`,
`old-web-*.txt` in this scratch dir). Comparing old vs new, print and web
alike: same length (26,582 chars), **exactly 5 differing character
positions, all quote characters, nothing else**:

1. `」` → `»` (bridge: `«найди」`)
2. `「` → `«` (bridge: `「забронируй»` → `«забронируй»`)
3. `」` → `»` (clinic 2: `«на каток」`)
4. `」` → `»` (clinic 2: `«на катке」`)
5. `」` → `»` (clinic 3: `«по двум серебрам」`)

No `«…」` mismatch remains in the new text (regex check: []). The byte
delta −5 B = 5 × (3-byte `」`/`「` → 2-byte `»`/`«`). The `.text.md` delta
is −4 B because its export inserts a space between the two bridge quotes
(`«найди» «забронируй»`); the old text.md reexport
(`scratch-ru-zh-tw-round1/2026-w50-ru-zh-tw.text.md.reexport`, sha matches
the build-round BUILD-LOG) diffs against the new export in exactly the same
3 lines. Plain `diff` shows the same 3 hunks plus pdftotext line-reflow on
the two wrapped lines (no content change).

## P7 manual quote check (gates.py P7-quotes does NOT cover the clinic triples)

`gates.py` extracts the 8-entry `quotes` list (ФРАЗЫ НЕДЕЛИ) by AST — it
never sees the clinic triples, so its PASS cannot be trusted for this
defect. Manual check on the new P7 (print PDF page 7 text + viewed
`cards/p7-yazyk.png`):

- Fixed lines, as rendered: `命令式：命令或請求，如 «найди» «забронируй»。` /
  `«на каток»是去哪兒？«на катке»是在哪兒？` /
  `是 «по двум серебрам»，不是 «по два серебра»。` — all correctly paired.
- The 8 ФРАЗЫ НЕДЕЛИ quotes, all present with page tags: 1. `«Зенит» —
  первый после 16 туров` (Страница 1); 2. `10 декабря — день трёх премьер`
  (Страница 1); 3. `Самый длинный каток — в Коломенском` (Страница 2);
  4. `«Ёлки 13» — тринадцатая часть главного новогоднего фильма страны`
  (Страница 3); 5. `Глушенков забил два гола` (Страница 4); 6. `Играть
  можно только на PS5 и Xbox` (Страница 5); 7. `GigaChat 4 сам планирует
  работу` (Страница 6); 8. `12 декабря — обычный рабочий день`
  (Страница 2).
- Every other `«…»` on P7 is paired (whole-text regex: 0 mismatches);
  P7 layout clean, no overlaps visible on the card.

## WEEKLY-KIT.md updates

- Deliverables fingerprints replaced with the new measured values (old values
  kept in parentheses); Production history + Status gained the fix1 entry;
  Gates lines updated (text layer 57594 B, freeze added 421 / CJK 1923,
  boxtitle 791 body lines; P7-quotes line corrected — the old KIT claim of
  "0 quotes matched" was stale, the round-1 gates log already showed 8).

## Status

- P7 quote defect fixed, re-rendered, all mechanical gates green, text-layer
  diff exactly the 5 fixed characters, P7 card visually confirmed.
- Per SOP §8 rule 4 a full proofread round is still required before delivery
  (round 1 not yet finalized for this edition) — to be dispatched separately,
  not by this agent.
- No commit, no push, no lint, no ledger/run-log touch, no stash, no push-loop
  touch, no other edition touched, no file deleted.
