# FIX-LOG — 2026-w51-zh-tw-nl lepelaar name fix

Edition: `2026-w51-zh-tw-nl` (Chinese target, Dutch reader explanations), Lucerna Weekly VOL.8, week Dec 14–20, 2026.
Fix agent: fix-zh-tw-nl-dec07. Scratch: `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-nl-dec07/`.
Basis: independent proofread round 1 (NOT FINAL), Issue 1 only. Everything else was verified clean in round 1 and re-verified below.

## What changed (3 spots, `content56.py` only)

`zwartmaskerlepelaars` is an invented Dutch compound — a quoted web search for the exact word returns zero hits and it appears in no dictionary. The standard Dutch name for 黑面琵鷺 / *Platalea minor* is **"Kleine Lepelaar"** (plural `kleine lepelaars`), unanimous across Avibase, Wikispecies, GBIF, planetofbirds, Oiseaux.net (per the independent proofreader's evidence).

| Spot | Old | New |
|---|---|---|
| P6 gloss, `content56.py:149` | `... van alle zwartmaskerlepelaars ter wereld ...` | `... van alle kleine lepelaars ter wereld ...` |
| Key 91 note, `content56.py:192` (B2 單選 C) | `Wetlands 七股/學甲: dé plek voor zwarte lepelaars.` | `Wetlands 七股/學甲: dé plek voor kleine lepelaars.` |
| Key 98 note, `content56.py:212` (B2 完成句子 七股) | `Wetlands 七股/學甲: dé plek voor zwarte lepelaars.` | `Wetlands 七股/學甲: dé plek voor kleine lepelaars.` |

Plural/lowercase checked before writing: gloss `alle kleine lepelaars ter wereld` (plural subject, lowercase mid-sentence) and key note `dé plek voor kleine lepelaars` (plural after `voor`) are both correct Dutch. `hoofdlantaarn` (accepted wording fix, `content34.py`, 2 occurrences) was NOT touched.

## What did NOT change

- **P5 dates untouched** (Bocchi start, Leslie end, Hi-Life on-sale): those are core errors for the separate core-fix agent + re-fan-out cascade. Proof: the Bocchi/Leslie lines in `content56.py` hash identically before and after this fix (md5 `2c9f338268052cabba5783aedaf3c682`).
- **Core `core-zh-tw/` untouched.**
- **No commit, no push.**

## Rebuilt outputs (new SHAs)

| File | Before | After |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,701,299 B, SHA-256 `7002e8aa6fb76bea07b07dedda7349cfc7b249a0195201eff2950f0a974d4a10` | **11,701,294 B, SHA-256 `6c5402cfff63e65564cf1ce6315c0abaa10fff4592bed4f61e383100e9fcec65`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,113,353 B, SHA-256 `8372dbf2d7f0de002d29c2d4ceab882d2ab367fc56956358f5faf07d1028f355` | **2,113,350 B, SHA-256 `a2f0baf4846540443f20debf5a0850dbacc59d941f12e704b0208997e2931a14`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,780 B, SHA-256 `7c0754c46f62c4e1c4f614d21bb5dbc0f8054c2c81482c3241b0628b7c55c835` | **55,775 B, SHA-256 `7a70be6a42fc61d0d44a35c0a9fa70c5e09726b7d9c8e28de26fcb8ae00d99fa`** |

Render: `render.py` rc=0, `webpdf.py` rc=0, export rc=0 under the shared render lock (acquired 2026-12-07T17:29:40Z after heavy contention; released 17:35:25Z). `run.py`/`checks.py` were run only in scratch copies, never in the edition dir.

## Gate results (all re-run after the fix)

- **Freeze baseline: 8/8, rc=0.** First rebuild after the edit was 6/8 with ONLY `p6-deep.svg` (gloss reflow) and `p8-test.svg` (keys 91/98) differing; the text diff confirmed the only changes were the lepelaar strings. Rebuilt SVGs were copied into the edition and the baseline re-run is 8/8 byte-identical.
- **P8 extract: 150/150, rc=0. P8 compare: CLEAN** (`missing=[] extra_count=0 uncertain=[] keydiff=[]`), rc=0.
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **checks.py: PASS**, rc=0 (run in a scratch copy: phrases 2× each, SIMP_ONLY_HITS [], p4/p6 chart dots exact).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE**, rc=0 (49 titles; body lines 829 → 828 from the gloss reflow).
- **spill_sweep: 0 SPILL**, rc=0 (168 OBSERVE, was 170).
- **D2 scan (Latin+CJK junctions) v2: CLEAN by the round-1 definition** — print 1,361 / web 1,361 junctions, identical sets; 799 NOSPACE / 562 UNMATCHED; **0 SPACE verdicts**. Exactly one junction changed vs round-1: the old P6 `van七股` (gap 0.89, UNMATCHED) is gone — the gloss reflow now leaves a full ≥2 pt visible space between `van` and `七股` (verified in the SVG: same visual line y=296.2, gap ≥2 pt so the scan no longer flags it). Nothing added.
- **Print/web text: identical after whitespace normalisation.** Raw `pdftotext -layout` output byte-differs on line 7 only — the same masthead spacing artifact as round-1 (`Lucerna   VOL.8` vs `Lucerna  VOL.8`); both files are 109,562 B and whitespace-normalised comparison is identical.
- **Cards viewed:** P6 card — the gloss reads `... alle kleine lepelaars ter wereld overwintert in Tainan; de wetlands van 七股 en 學甲 zijn de plek om ze te zien ...`, fits its box, `van 七股` shows a clear space, nothing else on the page shifted. P8 card — keys 91 and 98 both read `Wetlands 七股/學甲: dé plek voor kleine lepelaars.`, all 150 keys present, layout unchanged.

## CASCADE CARRYOVER — read this before the P5 re-fan-out

The nl translation chain in `hidden_files/w51/scratch-fanout-zh-tw-nl-dec07/` has been updated so the coming P5 cascade re-fan-out inherits `kleine lepelaars` instead of re-introducing the invented name:

- **`apply_nl.py`** (the 228-key Dutch translation table): gloss new value L239 `zwartkopplepelaars` → `kleine lepelaars`; P6 quiz-note new values L251 `zwartkopplepelaars` → `kleine lepelaars`, L252 `zwarte lepelaars` → `kleine lepelaars`; P8 note new value L376 `zwarte lepelaars` → `kleine lepelaars`.
- **`fix_keys1.py`** (key-note shortening, runs after `apply_nl.py`): L52 old `zwartkopplepelaars` → `kleine lepelaars`; L54 old `zwarte lepelaars` → `kleine lepelaars`; L55 new `zwarte lepelaars` → `kleine lepelaars` (the keys 91/98 final note); L70 old `zwarte lepelaars` → `kleine lepelaars`.
- Chain consistency verified: every `fix_keys1.py` OLD string exactly equals the corresponding `apply_nl.py` NEW string, so the scripts' count assertions still hold. No `zwartkopplepelaars` / `zwarte lepelaars` remains in either script.
- Note: the ORIGINAL fan-out table said `zwartkopplepelaars`; round-1 proofreading changed it to `zwartmaskerlepelaars` in the edition only. Either wrong form would have come back on a re-fan-out without this table update.

## Open observation (OUT OF SCOPE — for the proofreader / parent to decide)

The P6 band header still says **"Zwarte lepelaars"** (`content56.py:138`, `apply_nl.py:235`, `.text.md` line ~4654). The proofreader's fix spec covered only the P6 gloss + keys 91/98 (the descriptive use in keys was called "fine as a description"), so this descriptive topic label was deliberately left unchanged. If the next proofread round wants the header to match the corrected name, it should become `Kleine lepelaars` (title case, as a header label) in both `content56.py:138` and `apply_nl.py:235`.

## CASCADE FIX — P5 dates + Monet caption + P6 band header (2026-12-08)

Fix agent: `cascade-zh-tw-nl-dec08`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-nl-dec08/`.
Basis: core `core-zh-tw/` FINAL build 7 + independent proofread round 2
(`proofread-round2-independent.md`, NOT FINAL, 1 issue: the P6 band header above)
+ the three P5 dates round 2 verified as wrong + the core build-7 Monet caption.
**The open observation above is now RESOLVED by this fix** (header →
`Kleine lepelaars`, both spots). No commit, no push. Core untouched.

### What changed (10 edits, 3 files)

Target-language strings copied byte-identical from the core (verified line by
line: `content56.py:28, 29, 32, 113, 114, 115, 123` and `content34.py:96-97`
are now byte-identical to the core). Dutch explanations were NOT rewritten —
only the wrong date tokens inside the two P5 glosses were corrected (see the
Dutch-notes sweep below).

| # | File:line | Before | After |
|---|---|---|---|
| 1 | `content56.py:28` (P5 para) | 《孤獨搖滾！》動畫展**12月4日**起在啟德雙子匯。 | 《孤獨搖滾！》動畫展**11月13日**起在啟德雙子匯。 |
| 2 | `content56.py:29` (P5 para) | 張國榮紀念展「風華70・設計共鳴」展到**12月13日**。 | 張國榮紀念展「風華70・設計共鳴」展到**2027年1月4日**。 |
| 3 | `content56.py:30` (P5 Dutch gloss) | de Bocchi-anime-expo vanaf **4 december** in Kai Tak | de Bocchi-anime-expo vanaf **13 november** in Kai Tak |
| 4 | `content56.py:32` (P5 para) | 萊爾富2027羊年福袋**12月1日**開賣 | 萊爾富2027羊年福袋**12月9日**開賣 |
| 5 | `content56.py:34` (P5 Dutch gloss) | De 2027-gelukszakjes … zijn sinds **1 december** te koop | … zijn sinds **9 december** te koop |
| 6 | `content56.py:114` (Anime file) | 孤獨搖滾：**12月4日**起，啟德雙子匯 | 孤獨搖滾：**11月13日**起，啟德雙子匯 |
| 7 | `content56.py:123` (Lucky-bag file) | 開賣：**12月1日**，一袋249元 | 開賣：**12月9日**，一袋249元 |
| 8 | `content56.py:138` (P6 band header) | Pagina 6　…　**Zwarte lepelaars**　… | Pagina 6　…　**Kleine lepelaars**　… |
| 9 | `content34.py:96-97` (Monet caption) | 莫內《睡蓮》，1906年。真跡正在富邦美術館展出，展到2027年4月13日。 / Claude Monet, Water Lilies (1906) — Public domain (Wikimedia Commons) | 莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。 / Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons) |
| 10 | `apply_nl.py:235` (fan-out scratch `scratch-fanout-zh-tw-nl-dec07/`) | …　**Zwarte lepelaars**　… | …　**Kleine lepelaars**　… |

Notes:
- Dec 4 is the 小魔女DoReMi start, not Bocchi's — the two exhibitions had been
  conflated. DoReMi 「12月4日起」 is correct and untouched (para L28,
  gloss L30, file L113).
- The Monet year stays 1906 — the pictured work IS the Art Institute of
  Chicago 1906 canvas (signature "Claude Monet 1906" verified on the image);
  only the false "on display at Fubon" claim is removed. The Toledo
  *Water Lilies* (c. 1922) is the exhibited work, so the article's
  「莫內《睡蓮》來台北了」, ex. 66 note and key 37 stay true (per core
  build-7 adjudication).
- Gloss + keys 91/98 verified still `kleine lepelaars` (no regression):
  `content56.py:149, 192, 212`; P8 card shows both keys.
- Residual sweep after the fix: zero occurrences of `Zwarte lepelaars` /
  `zwarte lepelaars` / `zwartmaskerlepelaars` / `zwartkopplepelaars`,
  `展到12月13日`, `12月1日開賣`, `孤獨搖滾：12月4日`,
  `真跡正在富邦美術館展出` anywhere in the edition sources or
  `apply_nl.py`. The only remaining "12月13日" in the whole PDF text is the
  WTT final day (correct, P4).

### Dutch-notes sweep (coordinator correction — the zh-tw-fr trap)

Before finishing, every Dutch string in all five content modules was grepped
for the three P5 dates. Only the two P5 glosses above (edits 3 and 5) carried
a stale date, and both were fixed in this cascade (date token only). Findings:
- No Dutch note anywhere mentions the Leslie/Cheung exhibition end date.
- Other Dutch "1 december" / "13 december" / "14 december" strings are
  different, correct facts and were left untouched: 健康幣 exchange from
  Dec 1 (`content12.py:128, 176`); WTT final Dec 9–13 / final day Dec 13
  (`content34.py:161, 212`); Geminiden maximum Dec 14, Taichung carnival
  Dec 14 (`content12.py:43, 81, 85, 98`; `content34.py:56`).
- P7/P8 Dutch notes mention gelukszakjes only by price/count (249 dollar,
  100,000 stuks), no dates. The P5 file-box Dutch summary
  ("Gelukszakjes: NT$249, 100.000 stuks… Trekking 19 februari 2027") has no
  on-sale date.

### Rebuilt outputs (new SHAs)

| File | Before | After |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,701,294 B, SHA-256 `6c5402cfff63e65564cf1ce6315c0abaa10fff4592bed4f61e383100e9fcec65` | **11,703,781 B, SHA-256 `f3c7da12b971f1342d85fd28e126fae2d94ad6419e66b38821c9badf36be5fdd`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,113,350 B, SHA-256 `a2f0baf4846540443f20debf5a0850dbacc59d941f12e704b0208997e2931a14` | **2,116,529 B, SHA-256 `94c1c4b92d56ed654963e365828fae17970b27f479485175c53e959d11b91260`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,775 B, SHA-256 `7a70be6a42fc61d0d44a35c0a9fa70c5e09726b7d9c8e28de26fcb8ae00d99fa` | **55,824 B, SHA-256 `6158447c89312e3a469e13e3c2c20ee118356d1db29a9cf9b9999a9d33481fa7`** |

SVG hashes (first 16): only p3/p5/p6 changed —
p3 `020d8b8bdf0b6c73`, p5 `8531b374e7c40484`, p6 `cfab0d2b4ec60677`;
p1 `9ae9baa07f03149e`, p2 `3c0c13744fdea872`, p4 `067ef868cf69d34d`,
p7 `5fe620df67658835`, p8 `be587f99260ae515` unchanged (byte-identical to the
round-2-verified build). Render: lock claimed 2026-12-08T08:31:31Z (waited
through holders cascade-zh-tw-fr → w51-correct-zh-tw-it → fanout-it-pt →
cascade-zh-tw-ko, none touched), 964 MB available; `render.py` rc=0,
`webpdf.py` rc=0, export rc=0; lock released 08:35:35Z.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150** (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/
  12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1);
  0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main ends y=2357 (core's end),
  P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0** (rebuilt SVGs byte-identical; core SVGs
  verified unchanged by the run).
- **Freeze diff `--strict-cjk` (adjudicated):** only furniture CJK added
  (荷/蘭/語, `荷蘭語講解` footer); 589 added Latin strings = the Dutch
  translation (was 590 — the Monet caption EN now matches the core, one
  fewer differing Latin string). rc=1 is the known strict-CJK furniture
  outcome, same as the pre-fix build.
- **P8 extract: 150/150, rc=0. P8 compare: CLEAN**
  (`missing=[] extra_count=0 uncertain=[] keydiff=[]`), rc=0.
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 828 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 168 OBSERVE, adjudicated non-spill), rc=0.
- **D2 scan v2: print 1,357 / web 1,357 junctions, identical sets;
  797 NOSPACE / 560 UNMATCHED; 0 SPACE verdicts.** The 4-junction delta vs
  1,361 is exactly the removed old date/caption junctions vs the added new
  ones (verified by set diff: 29 removed, 25 added, all belonging to the
  changed strings).
- **Print/web text: identical after whitespace normalisation.** Both
  `pdftotext -layout` outputs 109,645 B; raw byte-diff is the same single
  masthead spacing line as round 1 (`Lucerna   VOL.8` vs `Lucerna  VOL.8`).
  Plain `pdftotext` 51,089 / 51,090 B, identical after blank-line
  normalisation (1,570 lines each). Font minima per page unchanged
  ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt);
  0 spans below 9.75 pt on either PDF.
- **P8 last baseline (measured):** lowest key span origin on the print PDF
  y=1907.0 pt (2542.7 px; key 38/78/117 row); footer baseline y=1968.0 pt
  (2624 px) — 61 pt gap, keys end well above the footer.
- **Fixed strings verified in SVG text, both PDF text layers (reading
  order) and `.text.md`:** all 16 checks pass (Bocchi 11月13日 para/gloss/
  file, Leslie 2027年1月4日, Hi-Life 12月9日 para/gloss/file, Monet caption
  CN+EN, P6 band `Kleine lepelaars`, gloss + keys 91/98 `kleine lepelaars`,
  no stale strings; DoReMi 12月4日 intact).
- **Cards viewed (all 8):** no overflow, overlap, cut-off, or footer
  intrusion. P3 new caption clean under the Monet image; the lone "過。" at
  column-2 top is the pre-existing standard flow orphan round 2 noted
  (identical to the core). P5 all three fixed dates visible in para, gloss
  and file boxes. P6 band header + gloss + timeline clean. P8 keys 91/98
  read `kleine lepelaars`.

### Self-proofread round 3

`proofread-round3.md` (self round by the fix agent): **PASS, 0 issues.**
P3/P5/P6 text read in full from the print PDF; P1/P2/P4/P7/P8 content
byte-identical to the round-2-verified build (SVG hashes unchanged) and
cards re-viewed. A fresh independent proofread still follows per SOP §8
rule 4 before FINAL. Open item unchanged: P2 weather-box TO-FILL (CWA
forecast ~Dec 13), carried by the core's fill round.

## DONGZHI FIX — 冬至12月21日 → 12月22日 (build 8, 2026-12-08)

Fix agent: `fix-zh-tw-nl-dongzhi-dec08`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-fix-zh-tw-nl-dongzhi-dec08/`.
Basis: round-4 independent proofread FINAL of the cascade build + a sibling
edition's proofread finding the same UTC-date error. **Current build is 8**
(cascade build was 7, matching core build 7; this fix increments to 8, matching
the parallel core build 8). No commit, no push. Core untouched.

### What changed (1 edit, 1 file)

| File:line | Before | After |
|---|---|---|
| `content7.py:148` (P7 VOL.9 preview) | 下週：冬至**12月21日**、平安夜8年最大滿月12月24日、… | 下週：冬至**12月22日**、平安夜8年最大滿月12月24日、… |

Note: the task brief cited line 141; the string is actually at line 148.
The solstice instant is 2026-12-21 20:50 UTC = 2026-12-22 04:50 Taiwan time
(CWA: 「2026年臺灣時間12月22日4時50分為「冬至」」; Taipei Astronomical
Museum 2026 almanac likewise Dec 22 04:50). The 21st was the UTC date.
No weekday is stated, so only the date token changes.

### Adjacent string verified, NOT changed

「平安夜8年最大滿月12月24日」 is correct: full moon Dec 24, 09:28 Taiwan
time, ~356,738 km, largest full moon since 2018 (CWA; Taipei Astronomical
Museum: 「自2018年以來的最大滿月」; 2018→2026 = 8 years).

### Sweep + no regression

- Whole-edition grep (sources + SVGs + `.text.md` + both PDF text layers):
  `12月21日` 0×; `冬至` 1× only, now `冬至12月22日`. No other instance existed.
- Target string matches the corrected core (core build 8, same string).
- `Zwarte lepelaars` / `zwarte lepelaars` / `zwartmaskerlepelaars` /
  `zwartkopplepelaars` 0× (only `zwarte thee` ×2, unrelated).
- P6 band header `Kleine lepelaars` present and on the P6 card; gloss +
  keys 91/98 `kleine lepelaars` correct.
- P5 Dutch glosses correct ("vanaf 13 november", "sinds 9 december"); P5 dates
  and Monet caption (1906) intact. Only p7 SVG changed (`d464ce9cf82fa56a`).

### Rebuilt outputs (new SHAs)

| File | Before | After |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,703,781 B, SHA-256 `f3c7da12b971f1342d85fd28e126fae2d94ad6419e66b38821c9badf36be5fdd` | **11,703,781 B, SHA-256 `f2ffc9111090150432f928a5958e34b9b32c3771a0014b5fe3fee32733566a61`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,116,529 B, SHA-256 `94c1c4b92d56ed654963e365828fae17970b27f479485175c53e959d11b91260` | **2,116,525 B, SHA-256 `16a13218f7900663a2f11f9754b82b6093da2ee66cb5d421fe3d10613030c958`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,824 B, SHA-256 `6158447c89312e3a469e13e3c2c20ee118356d1db29a9cf9b9999a9d33481fa7` | **55,824 B, SHA-256 `0b8460167b4328940e44bc91c036013c96faf39593590106652e3bc9a2b274fa`** |

Render: lock claimed 2026-12-08T09:35:36Z (waited through holders
followup-fix-zh-tw-fr and es-ja-w51, both alive, none touched), 799 MB
available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0; lock released
09:40:05Z.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150**; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main
  ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0.**
- **Freeze diff `--strict-cjk` (adjudicated):** only furniture CJK added
  (荷/蘭/語); 589 added Latin strings = the Dutch translation — identical to
  the cascade build.
- **P8 extract: 150/150, rc=0. P8 compare: CLEAN**
  (`missing=[] extra_count=0 uncertain=[] keydiff=[]`), rc=0.
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 828 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 168 OBSERVE, adjudicated non-spill), rc=0.
- **D2 scan v2: print 1,357 / web 1,357 junctions, identical sets;
  797 NOSPACE / 560 UNMATCHED; 0 SPACE verdicts.**
- **Print/web text: identical after whitespace normalisation.** Both
  `pdftotext -layout` outputs 109,645 B; raw byte-diff is the same single
  masthead spacing line as round 1. Plain `pdftotext` 51,089 / 51,090 B,
  identical after blank-line normalisation. Font minima per page unchanged
  ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt);
  0 spans below 9.75 pt on either PDF.
- **P8 last baseline (measured):** lowest key span origin on the print PDF
  y=1907.0 pt (2542.7 px); footer baseline y=1968.0 pt — 61 pt gap.
- **Fixed string verified in SVG text, both PDF text layers (reading order)
  and `.text.md`:** `冬至12月22日` ×1 in each; `冬至12月21日` 0× everywhere.
- **Cards viewed (P5/P6/P7):** no overflow, overlap, cut-off, or footer
  intrusion. P5 dates, P6 band header + gloss, P7 teaser all correct.

### Self-proofread round 5

`proofread-round5.md` (self round by the fix agent): **PASS, 0 issues.**
P7 read in full from the print PDF; P1/P2/P3/P4/P5/P6/P8 content byte-identical
to the round-4-FINAL build (SVG hashes unchanged) and P5/P6/P7 cards viewed.
A fresh independent proofread still follows per SOP §8 rule 4 before FINAL.
Open item unchanged: P2 weather-box TO-FILL (CWA forecast ~Dec 13), carried by
the core's fill round.

## CASCADE FIX — Hi-Life 12月1日開賣 + spoonbill 四分之一 (build 9, 2026-12-08)

Fix agent: `cascade-zh-tw-nl-dec08`. Scratch:
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-cascade-zh-tw-nl-dec08/`.
Basis: core-zh-tw build 9 (independent proofread round 6 FINAL, 0 issues).
**Current build is 9.** No commit, no push. Core untouched.

### What changed (9 edits, 2 files)

**Defect 1 — Hi-Life 福袋 on-sale date (`content56.py`, 3 spots):** 2027 羊年福袋
went on sale Dec 1, not Dec 9 (applealmond.com table: 福袋 249元 12/1 開賣;
發財卡 100元 12/9; CTEE 2026-12-03). Para `:32` 12月9日開賣 → 12月1日開賣;
Dutch gloss `:34` "sinds 9 december te koop" → "sinds 1 december te koop";
fiche `:123` "開賣：12月9日" → "開賣：12月1日". Registration
(`:33`, Dec 9–Feb 17) and Feb 19 draw unchanged.

**Defect 2 — spoonbill 黑面琵鷺 share (6 spots):** 2026 census (HKBWS, released
Mar 20, 2026): global 7,746, Taiwan 4,719, Tainan 2,034 → 26.3% ≈ 四分之一;
the 1/3 figure is the superseded 2025 census. Para `:147`, Dutch gloss `:149`
("een derde" → "een kwart"), P6 B2 單選 key `:190` B→C, P6 B2 完成句子 key
`:210` 三分之一→四分之一, fiche `:231`, P8 B2 單選 key (`content8.py:49`)
B→C — Dutch notes updated to "Een kwart overwintert in Tainan." in all three
key spots. Distractor option B (三分之一) stays in both MCQs
(`content56.py:191`, `content8.py:50`). `Kleine lepelaars` wording kept.

### What did NOT change

- **冬至 stays fixed:** `冬至12月22日` ×1, `冬至12月21日` 0× (build-8 fix
  intact); `平安夜8年最大滿月12月24日` correct, untouched.
- **WTT `content34.py:160` 12月9日到13日** — a different correct fact.
- **Core `core-zh-tw/` untouched. No commit, no push.**

### Rebuilt outputs (new SHAs)

| File | Before (build 8) | After (build 9) |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,703,781 B, SHA-256 `f2ffc9111090150432f928a5958e34b9b32c3771a0014b5fe3fee32733566a61` | **11,703,776 B, SHA-256 `989c37d68b719db4c37cea9d2cf0d537ec16811bfba1cb589061a7f18b0a6e46`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,116,525 B, SHA-256 `16a13218f7900663a2f11f9754b82b6093da2ee66cb5d421fe3d10613030c958` | **2,116,525 B, SHA-256 `54b49e3cb1f78c76aad80f77af501c60fa3550dc2a5c9929ef55734fc9915c49`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,824 B, SHA-256 `0b8460167b4328940e44bc91c036013c96faf39593590106652e3bc9a2b274fa` | **55,824 B, SHA-256 `be5d3813781275b6252d82338a27a832c7471dacfaef3ed39a7606e99f7e3bfe`** |

Render: lock claimed 2026-12-08T11:31:13Z (waited through holders
fix-es-pt-stranger-dec08, cascade-zh-tw-it-dec08, es-zh-tw-stranger-fix-dec08 —
all alive, none touched), 1,670 MB available; `render.py` rc=0, `webpdf.py`
rc=0, export rc=0; lock released 11:33Z.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150**; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main
  ends y=2357, P5-main 2259, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0.**
- **Freeze diff (vs build-8 SVGs):** exactly the changed items — p5 +3/−3,
  p6 +3/−3, p8 +4/−4; p1–p4/p7 +0/−0. Only p5/p6/p8 SVGs changed.
- **P8 extract: 150/150, rc=0. P8 compare (vs core build-9 P8): CLEAN.**
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 828 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 168 OBSERVE — same 168 as build 8), rc=0.
- **D2 scan v2: print 1,357 / web 1,357 junctions, identical sets;
  797 NOSPACE / 560 UNMATCHED; 0 SPACE verdicts** — identical to build 8.
- **Print/web text: identical after whitespace normalisation** (both
  `pdftotext -layout` 109,645 B; same single masthead spacing line as round 1).
  Plain `pdftotext` 51,089 / 51,090 B, identical after blank-line normalisation.
  Font minima per page unchanged ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75] pt); 0 spans below 9.75 pt on either PDF.
- **P8 last baseline (measured from PDF span origins):** lowest key span
  origin y=1907.0 pt; footer baseline y=1968.0 pt — 61 pt gap (unchanged).
- **Whole-edition sweep (sources + SVGs + `.text.md` + both PDF text layers):**
  `12月1日開賣` ×1, `12月9日開賣` 0×; `四分之一` ×5, `三分之一` ×2
  (distractors only); `een derde` 0×, `Een kwart` ×3; `冬至12月22日` ×1,
  `冬至12月21日` 0×.
- **Cards viewed (P5/P6/P8):** no overflow, overlap, cut-off, or footer
  intrusion.

## Build 10 — Hi-Life 10-share mechanism split (2026-12-08, fix agent fix-zh-tw-nl-10share-dec08)

Basis: core-zh-tw build 10 (independent proofread round 8 FINAL, 0 issues).
Re-verified from the source before editing: applealmond.com/posts/334947
(crawled 2026-12-08 12:45 UTC) — TWO separate mechanisms. 第一重 登錄序號抽 =
台積電股票1張 (2名) + 現金1萬元 (20名), registration Dec 9–Feb 17, 2027, drawn
Feb 19, 2027 15:00. 第二重 開卡立即抽 = 台積電股票10股 (300名), revealed at card
opening, NO registration, unrelated to Feb 19 ("與登錄序號抽出的整張台積電股票是
不同獎項", L76). The edition said the serial-number registration draw covers both
prizes — that was the error (build 9 dropped from FINAL counts only because of it).

### What changed (content56.py only, mirrors core build 10)

- Para :32 → core verbatim: 登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元
  （20名），2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。
- Gloss :34 (Dutch) → split: serienummer draw = 1 aandeel TSMC (2 winnaars) +
  10.000 dollar contant (20 winnaars), trekking 19 februari 2027; card opening =
  meteen kans op 10 aandelen TSMC (300 winnaars).
- Fiche :126–128 → core lines verbatim: 現金獎：1萬元，20名 (added);
  二獎：台積電10股，300名，開卡立即抽; 登錄抽開獎：2027年2月19日.
  Fiche box 470 → 570 (same as core; measured: box y=1841.6 bottom=2411.6,
  Dutch grey para ends y=2388.5, 23.1 px inside).
- Untouched: para :33 (registration para), ex. 70 (key C), ex. 76 (key 2月19日).
  Dutch grey para under the fiche kept (mirrors core's untouched English line).
  No key changed (p8 compare keydiff=[]).
- Dutch-layer sweep (P5 cascade lesson): only stale Dutch wording was gloss :34.
  `een derde` 0×; 冬至12月22日 / 平安夜滿月12月24日 intact.
- Earlier fixes verified intact: 冬至12月22日 ×1 (0× Dec 21); Hi-Life 12月1日開賣 ×1
  (0× Dec 9); spoonbill 四分之一 ×5, 三分之一 ×2 (distractors only).

### Rebuilt outputs (new SHAs)

| File | Before (build 9) | After (build 10) |
|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-nl.pdf` | 11,703,776 B, SHA-256 `989c37d68b719db4c37cea9d2cf0d537ec16811bfba1cb589061a7f18b0a6e46` | **11,705,431 B, SHA-256 `48fcdb52c3822a84df53bc60935bdc03a090c61879422f8e9b29e975eefa1e08`** |
| Web PDF `Lucerna-VOL8-zh-tw-nl-web.pdf` | 2,116,525 B, SHA-256 `54b49e3cb1f78c76aad80f77af501c60fa3550dc2a5c9929ef55734fc9915c49` | **2,119,785 B, SHA-256 `ec963ca2c69a6e95d4a01bf1c2f03d173faa4b0e42dc07490833183021d46362`** |
| Text `2026-w51-zh-tw-nl.text.md` | 55,824 B, SHA-256 `be5d3813781275b6252d82338a27a832c7471dacfaef3ed39a7606e99f7e3bfe` | **56,099 B, SHA-256 `f00fb73526d9acb8d997ceaff90776248758f7a2c692295dc51fc5f78988ed14`** |

ABSTRACT.txt unchanged (SHA `084c0e87b0305708a253895835fcaa331ae24e49ac65cb321619bbf261e7ef3f`).

Render: lock claimed 2026-12-08T13:01:01Z (waited through holders
fix-zh-tw-ru-10share-dec08, cascade-fix-zh-tw-ko-10share-dec08,
cascade-zh-tw-pt-b7-dec08, fix-zh-tw-es-10share-dec08 — all alive, none touched),
1,218 MB available; `render.py` rc=0, `webpdf.py` rc=0, export rc=0;
lock released 13:01:56Z, owner matched.

### Gate results (all re-run after the fix)

- **run.py: rc=0, TOTAL 150**; 0 `FLOW OVERFLOW` / `HEAD TOO WIDE`; P3-main ends
  y=2357, P5-main 2507, P7-b1 1543 (≤1560), P8-keys 2301 (≤2560).
- **MCQ key balance (registry, 79 MCQs): A 27 / B 25 / C 27** — matches core build
  9/10 KIT; build-8 B→C moves at ex. 90 and ex. 128 reflected. KIT balance line added.
- **checks.py: PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [], chart dots exact).
- **Freeze baseline: 8/8, rc=0.**
- **Freeze diff (vs build-9 SVGs):** ONLY p5 changed (+28/−8 strings, +46 CJK,
  +5 Latin); p1–p4/p6–p8 +0/−0.
- **P8 extract: 150/150, rc=0. P8 compare (vs core build-10 P8): CLEAN.**
- **Geometric occlusion audit: 0 flags**, rc=0 (selftest OK).
- **boxtitle_check: 0 DEFECT, 0 OBSERVE** (49 titles, 837 body lines), rc=0.
- **spill_sweep: 0 SPILL** (42 boxes, 172 OBSERVE — +4 vs build 9 are reflow
  re-appearances of the same adjudicated edge-proximity classes), rc=0.
- **D2 scan v2: print 1,366 / web 1,366 junctions, identical sets;
  798 NOSPACE / 568 UNMATCHED; 0 SPACE verdicts** — delta vs build 9 is exactly
  the new split wording (28 added / 19 removed junctions, all p5).
- **Print/web text: identical after whitespace normalisation** (both
  `pdftotext -layout` 110,131 B; same single masthead spacing line as round 1).
  Plain `pdftotext` 51,335 / 51,336 B. Font minima per page unchanged
  ([12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt);
  0 spans below 9.75 pt on either PDF. All 150 key markers in both PDFs.
- **P8 last baseline (measured from PDF span origins):** lowest key span origin
  y=1907.0 pt (key 38); footer baseline y=1968.0 pt — 61.0 pt gap (identical to
  build 9; P8 SVG byte-identical).
- **Fixed strings in both PDF text layers (PyMuPDF reading order): 17/17 PASS**
  in print AND web. NOTE: the first `pdftotext -layout` + whitespace-strip run
  failed 5 long-string checks — a check-method artifact (`-layout` interleaves
  the three P5 columns), not a content defect; reading-order extraction passes
  all 17. Long-string verification must use reading-order extraction.
- **Cards viewed (all 8):** no overflow, overlap, cut-off, or footer intrusion.
- **Self-proofread: `proofread-round7-self.md` (NEW filename) — PASS, 0 open findings.**
