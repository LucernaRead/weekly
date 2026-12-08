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


---

# Correction — build 6: solstice 22nd, Hi-Life sale Dec 1, spoonbill 1/4 (2026-12-08)

## Issue

Core-zh-tw build 9 passed independent proofread round 6 FINAL (0 issues)
with three core fixes. This edition's build 5 was already LIVE on the
remote (published before the core fixes) and carried all three defects,
coordinator-verified on disk. All three are core-inherited; fixed here
in-edition only — core sources and published history untouched.

1. **冬至** (content7.py:141, P7 preview): 「冬至12月21日」 — wrong.
   Solstice instant 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time
   (CWA, Taipei Astronomical Museum, Hong Kong Observatory).
2. **Hi-Life 福袋** (content56.py:32 para, :34 gloss, :123 fiche):
   「萊爾富2027羊年福袋12月9日開賣」 — wrong. 福袋 249元 12/1 開賣;
   發財卡 100元 12/9 (applealmond.com table, CTEE 2026-12-03, vocus
   unboxing, Dcard). Registration from Dec 9 is a separate fact and
   stays.
3. **Spoonbill 黑面琵鷺** (6 locations): 「全球約三分之一的黑面琵鷺
   選擇在台南過冬」 — wrong. 2026 census (HKBWS, released Mar 20,
   2026): global 7,746, Taiwan 4,719, Tainan 2,034 → 26.3% ≈ 四分之一.
   The 1/3 figure is the superseded 2025 census.

## What changed (10 exact-string replacements, via apply_fix.py)

- content7.py:141: 「冬至12月21日」 → 「冬至12月22日」. The adjacent
  「平安夜8年最大滿月12月24日」 is correct, unchanged. No Russian
  note carries the solstice date (checked: none in content7.py).
- content56.py:32 para: 「萊爾富2027羊年福袋12月9日開賣」 →
  「萊爾富2027羊年福袋12月1日開賣」.
- content56.py:34 gloss (Russian): 「в продаже с 9 декабря」 →
  「в продаже с 1 декабря」.
- content56.py:123 fiche: 「開賣：12月9日，一袋249元」 →
  「開賣：12月1日，一袋249元」.
- content56.py:147 para: 「全球約三分之一的黑面琵鷺選擇在台南過冬」
  → 「全球約四分之一的黑面琵鷺選擇在台南過冬」.
- content56.py:149 gloss (Russian): 「Около трети всех чернолицых
  колпиц зимуют в Тайнане」 → 「Около четверти всех …」.
- content56.py:190–191 B2 單選: key B→C, note 「Треть чернолицых
  колпиц зимует в Тайнане.」 → 「Четверть …」. Distractor option B
  (三分之一) STAYS.
- content56.py:210 B2 完成句子: key 「三分之一」 → 「四分之一」,
  note 「Треть …」 → 「Четверть …」.
- content56.py:231 fiche: 「黑琵：全球約三分之一在台南過冬」 →
  「黑琵：全球約四分之一在台南過冬」.
- content8.py:49–50 P8 B2 單選: key B→C, note 「Треть …」 →
  「Четверть …」. Distractor option B (三分之一) STAYS.

NOT changed: :33 registration (Dec 9–Feb 17), Feb 19 draw, WTT
12月9日–13日 (content34.py:160, unrelated), build-5 cascade fixes —
Bocchi 11月13日, Leslie/工展會 2027年1月4日, P3 Monet caption AIC
1906 — all verified intact after the fix.

## Verification (source counts, after fix)

- 冬至12月22日 ×1; 冬至12月21日 0×; 平安夜12月24日 intact.
- 12月1日開賣 ×1 (para) + gloss 「с 1 декабря」 ×1 + fiche
  「開賣：12月1日」 ×1; 12月9日開賣 0×; 「9 декабря」 0×;
  registration 12月9日–2027年2月17日 ×1; Feb 19 draw ×1.
- 四分之一: para ×1, 完成句子 key ×1, fiche ×1, MCQ option C ×2
  (P6 + P8); Четверть notes ×3; 三分之一 remains ONLY as distractor
  option B in the two MCQs (×2); Треть 0×.
- MCQ key balance (registry): A 27 / B 25 / C 27 (build 5 was
  A 27 / B 27 / C 25 — exactly the two B→C flips).

## Gates (all green, build 6)

- run.py TOTAL 150 (A2 44 / B1 74 / B2 32; same distribution); zero
  FLOW OVERFLOW / HEAD TOO WIDE.
- checks.py PASS (SIMP_ONLY_HITS [], chart dots exact).
- freeze.py baseline 8/8 SVGs byte-identical; freeze.py diff vs core
  --strict-cjk: added CJK 0.
- SVG diff build 5 → build 6 (positional token diff): p1–p4
  byte-identical; p5 exactly 3 changed tokens (para digit 9→1,
  gloss 9→1, fiche digit 9→1); p6 exactly 3 (gloss, para, fiche);
  p7 exactly 1 (21→22); p8 exactly 4 (key 90 B→C, key 128 B→C,
  key-note Треть→Четверть, 完成句子 key 三分之一→四分之一).
  Same token counts and positions — no reflow anywhere.
- p8.py extract 150/150; compare vs core CLEAN (missing=[],
  extra_count=0, keydiff=[]).
- occlusion_audit.py 0 flags; boxtitle_check.py 49 titles, 762 body
  lines, 0 DEFECT, 0 OBSERVE; spill_sweep.py 42 boxes, 168 candidates,
  0 SPILL (168 OBSERVE, same count as builds 4/5).
- D2 scan (sibling zh-tw-ja r3 script, adapted): 792 intended-space
  pairs, 22 flags, ALL adjudicated non-defects — the scan's A-window
  ends at int(space-x)−1 while its B-window starts at int(space-x),
  so a glyph ink column straddling the boundary is counted as the next
  token's ink and yields gap 0. Re-measured true ink gaps are 3–6 px
  at every flag (e.g. p8 y=780: ？-ink ends 786, A-ink starts 790,
  gap 3 px; p5 y=1476.5: gap 5 px; p8 y=1336 legend: gap 6 px).
  No flag sits on any changed line (changed P8 tokens are at
  y=1728/1757/1957; flags at y=780/1019/1336/1856/2028/2214/2357 are
  all on lines byte-identical to build 5). P8 legend direct
  measurement: check-ink to '=' gap 4 px (thr 120) / 3 px (150) /
  2 px (180/200) — pre-existing legend layout, unchanged.
- print/web pdftotext -layout byte-identical (116,978 bytes each;
  build 5 was 116,963 — +15 bytes from the longer Russian notes).
- P8 last key baseline measured on the rendered card (NOT flow
  cursor): 2557.28 (SVG) / lowest ink row 2559 (card PNG) — inside
  the 2560 guide, footer rule at 2596; unchanged from build 5.
- All 8 cards visually checked; p5/p6/p7/p8 fixes verified on the
  rendered cards: P5 para/gloss/fiche all read 12月1日 with
  registration 12月9日–2月17日 and Feb 19 draw intact, Bocchi
  11月13日 and 工展會 2027年1月4日 intact; P6 para/gloss/fiche all
  read 四分之一, MCQ B (三分之一) still a distractor; P7 preview
  reads 冬至12月22日、平安夜12月24日; P8 keys 90/128 read C with
  Четверть notes, key 97 reads 四分之一.
- Render lock 11:39:02Z–11:40:56Z (5 s tight polling; sleeper pid
  61880 as owner, released by trap; memory 1649 MB available at
  claim, ≥500 MB); render.py RC=0, webpdf.py RC=0 (WROTE 2,337,630
  bytes, 60,488 text bytes), export RC=0.

## New SHAs

- Print PDF `Lucerna-VOL8-zh-tw-ru.pdf`: 12,227,921 bytes (was
  12,227,960),
  SHA-256 `cd9043cd851b831f74f7d5ebf59e882dba0d95fd45e16921274262ec98df34e0`
  (was `0fde7e4c2dc8cd5c8f7ba995acbd57cb39a07ddccd40373b0bd2c81d7c8846a8`).
- Web PDF `Lucerna-VOL8-zh-tw-ru-web.pdf`: 2,337,630 bytes (was
  2,337,668),
  SHA-256 `0789b5151d68c8b0a0258f36ac2ed3d7133e86046159a0f1ee39b1f77c4f00aa`
  (was `fb59d59ce695042d523aa22827d1113b0b033fd4967e46bfcc10b0b719b2162b`).
- Text export `2026-w51-zh-tw-ru.text.md`: 65,143 bytes (was 65,119),
  SHA-256 `e41cc8504b0f0dd6681c2120018298c582085074b30793c691a2e04ae87492cf`
  (was `212b24658889acd3f950b5299ec8f68ebac851ae5b3a5a55e26a3ded62e46f01`).
  The .text.md export is character-tokenized (shared export template —
  systemic, NOT a defect); the fixed strings are present in it.
- SVG hashes: p1 `fd9bd5dfec8c2a23`, p2 `6023b3c2d055febc`,
  p3 `6b0717123c653ba8`, p4 `4cad787bfca952fc`, p5 `31b5be2634639085`
  (was `ea2ed7e56f797c68`), p6 `2a9a06a3ec3d88c4` (was `0dc0939a75378ac1`),
  p7 `02c3bb7c810140c7` (was `5298862576f32501`), p8 `6e11e32e6fcddb2c`
  (was `dbc1c7b15f6c1151`).
- `WEEKLY-KIT.md` §3 refreshed to the new SHAs/sizes (and §4 gates
  with the correction run). ABSTRACT.txt unchanged (587 bytes, Russian,
  SHA-256 `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4`).

## Status

Correction applied. No commit, no push (insert/publish is the
coordinator's step). Per SOP §8 a fresh full re-proof round is required
before FINAL.


---

# Correction — build 7: Hi-Life 10-share mechanism split + cash prize (2026-12-08)

## Issue

Core-zh-tw build 10 passed independent proofread round 8 FINAL (0 issues)
with the Hi-Life 10-share fix. This edition's build 6 (round-4 FINAL,
dropped from FINAL counts only because of this error) carried the defect:
the edition said the serial-number registration draw covers both prizes —
para :32 「登錄序號可以抽台積電股票1張（2名，約231萬元）及10股（300名）」,
gloss :34 likewise with 「2027年2月19日開獎」 attached to both, fiche
「二獎：台積電10股，300名」 / 「開獎：2027年2月19日」. All inherited
from the core; fixed here in-edition only — core sources untouched.

Truth, re-verified from sources by this agent (not from the brief alone):
WalkerLand (walkerland.com.tw/subject/view/425881), CTEE 2026-12-03,
blocktempo, vocus — all agree. TWO separate mechanisms. 第一重 登錄序號抽 =
台積電股票1張 (2名) + 現金1萬元 (20名), registration Dec 9–Feb 17, 2027,
drawn Feb 19, 2027 15:00. 第二重 開卡立即抽 = 台積電股票10股 (300名),
revealed at card opening, NO registration, unrelated to Feb 19.

## What changed (5 exact-string replacements, via apply_fix.py)

- content56.py:32 para → core build 10 verbatim: 「登錄序號抽台積電股票
  1張（2名，約231萬元）及現金1萬元（20名），2027年2月19日開獎；開卡立即抽
  台積電股票10股（300名），當場揭曉。」 Byte-identical to core :32.
- content56.py:34 gloss (Russian) → same split: registration draw = 1 акция
  TSMC (2 победителя) + 10 000 тайваньских долларов (20 победителей),
  розыгрыш — 19 февраля 2027 года; instant = при открытии пакета — сразу
  10 акций (300 победителей).
- content56.py:126 fiche: new line 「現金獎：1萬元，20名」 between 頭獎
  and 二獎 (core verbatim).
- content56.py:127 fiche: 「二獎：台積電10股，300名」 → 「二獎：台積電
  10股，300名，開卡立即抽」 (core verbatim; wraps over two lines on the
  card, wording verbatim).
- content56.py:128 fiche: 「開獎：2027年2月19日」 → 「登錄抽開獎：
  2027年2月19日」 (core verbatim).
- content56.py:119 fiche box 470 → 570 (core build 10 value; spill_sweep
  confirms 0 SPILL, fiche box files zero candidates).

NOT changed: para :33 (registration Dec 9–Feb 17, Feb 19 draw — correct);
ex. 70 (registry, key C 台積電股票1張 — 頭獎 is still 1張; distractors
A 10股台積電 / B 10萬元 stay valid); ex. 76 (registry, key 2月19日 —
registration draw date, correct). The fiche Russian gloss 「Фукубукуро —
249, 100 000 пакетов. Розыгрыш — 19 февраля 2027 года.」 is kept verbatim,
mirroring core build 10 keeping its English fiche line untouched: it names
only the draw date and sits directly under 登錄抽開獎. No other instant
prizes added (iPhone 18 Pro, 北海道機票, 黃金, 商品卡): minimal split per
core build 10.

## P5 cascade lesson — Russian-notes sweep (Cyrillic grep)

- 「10 акций」 1× — only the new gloss, correctly on the instant side.
- 「розыгрыш」/「Розыгрыш」 3× — new gloss (registration side, with cash),
  ex. 76 note (registration draw date, correct), fiche gloss (under
  登錄抽開獎). None attributes the 10-share prize to Feb 19.
- No other Russian note mentions the draw, the cash, or the 10 shares
  (content7.py:46/47, content8.py:20/39/68 are price/limit notes only).
  No stale Cyrillic wording remains.

## Earlier core fixes verified intact

- 冬至12月22日 ×1; 冬至12月21日 0×; 平安夜12月24日 intact (P7 preview).
- 12月1日開賣 ×1 (para) + gloss 「с 1 декабря」 ×1 + fiche 「開賣：12月1日」
  ×1; 12月9日開賣 0×; registration 12月9日–2027年2月17日 ×1; Feb 19 draw ×1.
- 四分之一 ×5 (para, ex. 90 option C, ex. 97 key, ex. 128 option C,
  fiche); 三分之一 only the 2 MCQ distractor options; Треть 0×.
- MCQ key balance recounted from source (AST over all five content files,
  79 MCQs): A 27 / B 25 / C 27 — KIT §3 was already correct, no fix
  needed (reference updated core build 9 → build 10).

## Verification (source + print-text counts, after fix)

- Build-6 SHAs verified BEFORE any change (all matched the brief, no
  mismatch): print `cd9043cd…` 12,227,921 B; web `0789b515…`; text
  `e41cc850…`; ABSTRACT `6913a108…` 587 B. Build-6 SVGs/text.md/PDFs
  preserved in the scratch dir (`build6/`).
- Para :32 + fiche lines byte-identical to core (diff clean).
- Print text: 及10股 0×; 登錄序號可以抽 0×; 現金獎 1×; 登錄抽開獎 1×;
  開卡立即抽 1× (para; fiche wraps 立/即抽 over two lines, so the
  -layout grep counts 1 line — wording confirmed on the P5 card).
- .text.md diff build 6 → build 7 is exactly the fix fragments (para
  split, gloss split, 現金獎 line, 二獎/登錄抽開獎 lines).

## Gates (all green, build 7)

- run.py TOTAL 150 (A2 44 / B1 74 / B2 32; same distribution); zero
  FLOW OVERFLOW / HEAD TOO WIDE. P5-main ended 2507/2560 (was 2259);
  all other flows identical to build 6.
- checks.py PASS (SIMP_ONLY_HITS [], chart dots exact).
- freeze.py baseline 8/8 SVGs byte-identical; freeze.py diff vs core
  --strict-cjk: added CJK 0. Only p5 SVG changed vs build 6.
- p8.py extract 150/150; compare vs core CLEAN (missing=[],
  extra_count=0, keydiff=[]).
- occlusion_audit.py selftest OK, 0 flags; boxtitle_check.py 49 titles,
  770 body lines, 0 DEFECT, 0 OBSERVE; spill_sweep.py 42 boxes,
  173 candidates, 0 SPILL (173 OBSERVE, pure P5 reflow — every new
  OBSERVE is the same text shifted down as P5-main reflows; same classes
  as build 6; the fiche box files zero candidates). Verified by
  re-running spill_sweep on the saved build-6 SVGs (168 candidates) and
  diffing the candidate sets.
- D2 scan v2 (sibling script, adapted): print 1344 / web 1344
  (build 6: 1335/1335; core-print 2192 unchanged). Net +9 are all on
  page 5, all on the changed lines, all gap 0.0–0.07 pt at junctions
  where the source has NO space (台積電10股, 1萬元, 2027年2月) —
  verdicts NOSPACE or UNMATCHED (same class as the 1309 pre-existing
  entries); zero SPACE verdicts. No eaten space introduced.
- Print/web pdftotext -layout byte-identical (117,568 bytes each;
  build 6 was 116,978).
- P8 last key baseline MEASURED from PDF span origins (PyMuPDF) + SVG
  text y: last content baseline 1917.96 pt = 2557.3 SVG units
  (key 115.B; SVG text y 2557.28); footer baseline 1968.0 pt = 2624.0;
  gap 50.04 pt — inside the 2560 guide, identical to build 6 (p8 SVG
  byte-identical, no regression).
- Font minima per page (PyMuPDF): [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt; 0 spans below 9.75 pt — unchanged from build 6.
- All 8 cards visually checked; P5 split para/gloss/fiche + ex. 70/76,
  P6 spoonbill 四分之一, P7 冬至12月22日/平安夜12月24日, P8 keys 70. C /
  76. 2月19日 / 90. C / 97. 四分之一 / 128. C all verified on the
  rendered cards.
- Render lock claimed 12:52:25Z as `fix-zh-tw-ru-10share-dec08`
  (sleeper pid 36796 as owner, memory 1296 MB available at claim,
  ≥500 MB); render.py RC=0, webpdf.py RC=0 (WROTE 2,341,029 bytes,
  60,768 text bytes), export RC=0. Release incident: the first release
  used bare `rmdir` on the non-empty lock dir and failed; the sleeper
  was then killed before re-releasing, so the zh-tw-ko cascade agent
  legitimately took the lock at 12:56:08Z after verifying the pid dead.
  All lock-gated work had finished by 12:55, before the takeover; no
  file was touched by either side afterwards. LESSON: remove owner.txt
  first, then rmdir; never kill the sleeper before the lock is fully
  released.

## New SHAs

- Print PDF `Lucerna-VOL8-zh-tw-ru.pdf`: 12,229,581 bytes (was
  12,227,921),
  SHA-256 `2d25150724e7f29b145c981f62b372dbb4bdbea42b0cff5da32377cd840c20f6`
  (was `cd9043cd851b831f74f7d5ebf59e882dba0d95fd45e16921274262ec98df34e0`).
- Web PDF `Lucerna-VOL8-zh-tw-ru-web.pdf`: 2,341,029 bytes (was
  2,337,630),
  SHA-256 `5b3771318ab07a3628a6486a27566ae3e76bc4e2ee64ca61db460de9757a3c12`
  (was `0789b5151d68c8b0a0258f36ac2ed3d7133e86046159a0f1ee39b1f77c4f00aa`).
- Text export `2026-w51-zh-tw-ru.text.md`: 65,452 bytes (was 65,143),
  SHA-256 `e11669f6cb814271e4ab241298d2f7ea9c65cb6754f978a366d4584f3af231d5`
  (was `e41cc8504b0f0dd6681c2120018298c582085074b30793c691a2e04ae87492cf`).
- SVG hashes: p5 `77e9a3396964b493` (was `31b5be2634639085`); p1/p2/p3/p4/
  p6/p7/p8 unchanged.
- `WEEKLY-KIT.md` §1/§3/§4 refreshed to the new SHAs/sizes (and §4 gates
  with this run). ABSTRACT.txt unchanged (587 bytes, Russian,
  SHA-256 `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4`).

## Status

Correction applied. Self-proofread round 5 (`proofread-round5-self.md`):
**0 open findings**. No commit, no push (insert/publish is the
coordinator's step). Per SOP §8 a fresh independent full proofread round
is required before FINAL.
