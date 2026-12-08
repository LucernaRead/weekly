# FIX-LOG — W51 zh-tw-ru ABSTRACT.txt (2026-12-07)

## Issue
Independent proofread round 1 (proofread-round1-independent.md, §8) found
1 issue: `ABSTRACT.txt` was in English, not Russian — SOP §9 violation
(user instruction 2026-10-22: the abstract must be written in the reader's
native language). This edition was the only outlier among the nine W51
zh-tw siblings; W50 zh-tw-ru is Russian. The edition's own WEEKLY-KIT.md
§1/§3 falsely claimed the abstract was Russian.

## What changed
- `ABSTRACT.txt` rewritten in Russian (single line, no ASCII double
  quotes, practice framing, same substance as the English abstract):
  "Еженедельник Lucerna на традиционном китайском, VOL.8, для
  русскоязычных: 14–20 декабря 2026 года — пик Геминид, «Дюна: часть
  третья» против «Мстителей: Судный день», Тайбэйский марафон,
  подлинники Моне в Тайбэе, концертный сезон в Гонконге и
  рождественский карнавал в Тайчжуне — 150 упражнений от A2 до B2,
  с объяснениями на русском."
  Structure mirrors the W50 zh-tw-ru Russian abstract; topics are the
  W51 topics from the English abstract (Geminids, Dune 3 vs Avengers 5,
  Taipei Marathon, Monet in Taipei, Hong Kong concert season, Taichung
  Christmas carnival). The old English file is preserved at
  `hidden_files/w51/scratch-fix-zh-tw-ru-dec07/ABSTRACT.txt.en-before`.
- New `ABSTRACT.txt`: 587 bytes (was 284 bytes),
  SHA-256 `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4`
  (was `47084a231d7896acb088f287f3005db742d9c1c6442d125e906bd49b81f00b97`).
  Verified after writing: 1 line (trailing newline, as in W50),
  242 Cyrillic characters, 0 ASCII double quotes; Latin tokens are only
  `Lucerna`, `VOL`, `A2`, `B2` (same class as the W50 model).
- `WEEKLY-KIT.md` byte-count mentions updated 284 → 587 bytes in both
  places: §1 (line 16) and §3 (line 66). The "Russian" wording there is
  now true, so no other wording change was needed.

## What was NOT touched
- No re-render: the abstract is not printed in the PDFs and is not in
  `.text.md`. Print PDF unchanged:
  `Lucerna-VOL8-zh-tw-ru.pdf` 12,225,074 B,
  SHA-256 `a9fbf0ec1978205ac7283cdd74bad3f704da2a4d60f6a9b2b7837030553113a5`.
  Web PDF unchanged: `Lucerna-VOL8-zh-tw-ru-web.pdf` 2,334,123 B,
  SHA-256 `2132096f6ee70df062e18c29a75bb98fc984c464fbf1bb5a3950e092a9dc0cf4`.
  `.text.md` unchanged: 65,072 B,
  SHA-256 `f2b1671b73b10685de99cf86936fa99c13c3189115c016e4fdc72c21e877e5af`.
- No SVG, no content*.py, no P5 dates (Bocchi/Leslie/Hi-Life — separate
  core fix + cascade, untouched).

## Why
SOP §9 requires the abstract in the reader's native language; the
abstract feeds the site's list/page description via the md frontmatter
`abstract` field, so Russian readers would otherwise see an English
description for a Russian-explained edition.

## Status
Fix applied. Per SOP §8 a fresh full re-proof round is required before
FINAL. No commit, no push (insert/publish is the coordinator's step).

---

# Cascade — core build 7: P5 dates + P3 Monet caption (2026-12-07)

Core zh-tw FINAL again (round-4 independent proofread, 0 issues). This
edition ports exactly the core's two fixes; nothing else changed.

## Diff vs core (verified before editing)

`diff core-zh-tw/content56.py` / `content34.py` vs this edition's: apart
from the expected translation layer (Russian glosses/headers/bylines, box
second lines, exercise keys notes), the only content differences were the
two fixes below. No other diff — nothing else touched; `svglib.py`
untouched (this edition's `_D5_READER = "ru"` kept, core is `"latin"`).

## What changed

### (a) P5 three dates — `content56.py`

| Item | Old | New |
|---|---|---|
| Bocchi 展《孤獨搖滾！》動畫展 | 12月4日起 | 11月13日起 |
| 張國榮展「風華70・設計共鳴」 | 展到12月13日 | 展到2027年1月4日 |
| 萊爾富福袋開賣 | 12月1日開賣 | 12月9日開賣 |

Each date appears in three places, all fixed (7 source edits + caption
below = 8 total):
- Bocchi: P5 para (line 28), Russian gloss (line 30:
  `выставка «Одинокий рок!» — с 4 декабря` →
  `— с 13 ноября`), 動漫展小檔 (line 114: `孤獨搖滾：12月4日起` →
  `11月13日起`).
- 張國榮: P5 para (line 29: `展到12月13日` → `展到2027年1月4日`).
  No Russian gloss mentions this date (core gloss doesn't either).
- 福袋: P5 para (line 32), Russian gloss (line 34:
  `в продаже с 1 декабря` → `с 9 декабря`), 福袋小檔 (line 123:
  `開賣：12月1日` → `開賣：12月9日`).

Kept, verified correct: DoReMi 展 12月4日 (para + 小檔 + Russian gloss
`с 4 декабря там же`); 工展會 12月12日; 大館聖誕樹 12月1日到2027年1月3日;
序號登錄 12月9日到2027年2月17日; 2027年2月19日開獎.
Post-fix grep over the whole edition: old dates 0 residual
(`12月13日` 0× in content56.py; `真跡正在富邦` 0× edition-wide).

### (b) P3 Monet caption — `content34.py:96-97`

Old:
> 莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。
> `Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons)`

New (core build-7 wording, verbatim):
> 莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。
> `Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)`

Kept: ex. 66 note `«Кувшинки» Моне — в музее Фубон.` (still true — the
Toledo Water Lilies is exhibited at Fubon; only the pictured AIC 1906
work is not the exhibited version). P3 「你呢？」 box
(`莫內《睡蓮》真跡，你想去看嗎？`) and 莫內展小檔 also untouched.

## Exercise-dependency check (before editing)

No exercise key/stem depends on any of the three dates or the caption
year: the P5 fill-in `福袋2027年___開獎` keys on `2月19日` (unchanged);
the P5 match_set right-side descriptions carry none of the three dates;
ex. 66 keys on `睡蓮` (unchanged); no exercise uses 1906. Registry
unchanged: TOTAL 150, A2 44 / B1 74 / B2 32, MCQ balance A 27 / B 27 /
C 25 — identical to core and to build 4.

## Render procedure

- `run.py` ran only in the scratch copy
  (`hidden_files/w51/scratch-cascade-zh-tw-ru-dec07/edition`, OUT
  repointed to the scratch svg dir in the scratch files only); the
  edition's own `content*.py` were edited in place with the same 8
  changes (verified identical modulo the OUT line). Only `p3-culture.svg`
  and `p5-youth.svg` changed (text-node diff verified: exactly the two
  fixes); the other 6 SVGs byte-identical. Only the two changed SVGs
  were copied back into the edition's `svg/`; then `render.py` in the
  edition dir. All Python via `tools/venv/bin/python` (Pillow 13.0.0).
- Render lock: claimed 19:26:50Z, released 19:35:03Z (clean, by rmdir;
  120 s polling missed 4 rotations, then 5 s foreground tight polling
  per the 2026-11-17 ruling; memory 1618 MB available at claim).
  `render.py` RC=0, `webpdf.py` RC=0, `export_zhtw_textmd.py` RC=0
  (3-arg form with the original H1; the bare KIT §11 form raises
  IndexError — known doc bug, unchanged).

## Gates (all green)

- run.py: TOTAL 150; zero FLOW OVERFLOW / HEAD TOO WIDE (flow ends
  identical to build 4: P5-main 2259/2560, P3-main 2357/2560).
- checks.py: PASS (8 phrases ×2, SIMP_ONLY_HITS [], chart dots exact).
- freeze.py baseline: 8/8 SVGs byte-identical (rebuilt from the edited
  edition sources; core SVGs re-hashed unchanged).
- p8.py extract: 150/150. p8.py compare vs core: CLEAN (missing=[],
  extra_count=0, keydiff=[]).
- occlusion_audit.py: selftest OK, 0 flags.
- boxtitle_check.py: 49 titles, 762 body lines, 0 DEFECT, 0 OBSERVE.
- spill_sweep.py: 42 boxes, 168 candidates, 0 SPILL (168 OBSERVE, same
  count as build 4).
- Print/web pdftotext `-layout`: byte-identical (116,963 bytes each).
  Raw-mode extraction differs only by P1 masthead reading order + 2
  blank lines (extraction-order artifact; line multiset identical).
- P8 last key baseline measured on the rendered card (NOT flow cursor):
  2557.28 (SVG) / lowest ink row 2559 (card PNG) — inside the 2560
  guide, footer rule at 2596. Tight (1 px ink margin) but unchanged
  from build 4: `p8-test.svg` is byte-identical to build 4, so this is
  the pre-existing value, not a regression.
- All 8 cards visually checked: P3 new caption fits under the Monet
  image, 雙片小檔 box intact; P5 all three new dates + both Russian
  glosses + both 小檔 entries correct, DoReMi/工展會/開獎 dates intact;
  P1/P2/P4/P6/P7/P8 clean, no overflow/overlap/footer intrusion.
  (P2 weather-box TO-FILL is pre-existing, not this cascade.)

## New SHAs

- Print PDF `Lucerna-VOL8-zh-tw-ru.pdf`: 12,227,960 bytes (was
  12,225,074),
  SHA-256 `0fde7e4c2dc8cd5c8f7ba995acbd57cb39a07ddccd40373b0bd2c81d7c8846a8`
  (was `a9fbf0ec1978205ac7283cdd74bad3f704da2a4d60f6a9b2b7837030553113a5`).
- Web PDF `Lucerna-VOL8-zh-tw-ru-web.pdf`: 2,337,668 bytes (was
  2,334,123),
  SHA-256 `fb59d59ce695042d523aa22827d1113b0b033fd4967e46bfcc10b0b719b2162b`
  (was `2132096f6ee70df062e18c29a75bb98fc984c464fbf1bb5a3950e092a9dc0cf4`).
- Text export `2026-w51-zh-tw-ru.text.md`: 65,119 bytes (was 65,072),
  SHA-256 `212b24658889acd3f950b5299ec8f68ebac851ae5b3a5a55e26a3ded62e46f01`
  (was `f2b1671b73b10685de99cf86936fa99c13c3189115c016e4fdc72c21e877e5af`).
  Diff vs the old export is exactly the two fixes.
- SVG hashes: p3 `6b0717123c653ba8` (was `9508491c371781c8`),
  p5 `ea2ed7e56f797c68` (was `f1f26564013b4958`); p1/p2/p4/p6/p7/p8
  unchanged.
- `WEEKLY-KIT.md` §3 refreshed to the new SHAs/sizes (and §4 gates
  with the cascade run). ABSTRACT.txt unchanged (587 bytes, Russian).

## Status

Cascade applied. No commit, no push (insert/publish is the
coordinator's step). Per SOP §8 a fresh full re-proof round is required
before FINAL.
