# WEEKLY-KIT — 2026-w51-ja-zh-tw (Japanese target, Traditional Chinese readers)

Edition dir: `production/2026-w51/2026-w51-ja-zh-tw/` (target=ja, reader=zh-tw,
VOL.8, issue week Dec 14–20, 2026). Fan-out of `core-ja` (round-3
independent proofread FINAL, 0 issues). Target-language content
(Japanese articles, headlines, exercises) is byte-identical to the
core except the two W50-precedent labels (FIX-LOG.md fix 0). The
explanation layer (glosses, exercise instructions, P8 answer notes,
F-MAIL) is written in TRADITIONAL CHINESE, fresh (never converted
from the zh-cn edition). Simplified and Traditional Chinese are
independent editions.

Build code: `content12.py` (P1+P2), `content34.py` (P3+P4),
`content56.py` (P5+P6), `content7.py` (P7), `content8.py` (P8),
`bslib4.py`, `svglib.py`, `run.py`, `render.py`,
`ja-core-checks.py`, `ja-core-bandscan.py`. Images in `assets/`
(copied from the core; see core KIT §6 for credits).

## §1 Specification

- 8 pages, 1950×2700 px, 4 columns (CW 422.5, GUT 28, RIGHT 1862).
- Masthead VOL.8, week 2026年12月14日（月）〜12月20日（日）.
- Footer (this edition): `Lucerna　日語週報 VOL.8　正文日語　講解繁體中文`;
  page line `第 {n} 版 / 共 {total} 版`; gloss label `譯註｜`.
- 150 exercises, unified numbering, registry-generated answers.
- TO-FILL bridges (5 slots, core KIT §10) print visibly by design —
  filled by later fix rounds after the events, never invented.

## §2 Contents (same as core-ja; see core KIT §2 for full detail)

- **P1 (10 ex):** 『VIVANT』 lead (Dec 4 release, 443 cinemas, 3-day
  ¥5.8B record) + Geminids mini-feature (peak ~23:00 Mon Dec 14) +
  briefs + quiz. Word of the week: 興行収入.
- **P2 (18 ex, A2):** 年末のお金と宝くじ (year-end money + lottery).
- **P3 (18 ex, A2→B1):** 今年の漢字と紅白 (Kanji of the Year + Kōhaku).
- **P4 (18 ex, B1):** 高校駅伝とJ1と卓球 (ekiden + J1 + table tennis).
- **P5 (18 ex, B1):** M-1決勝と若者のことば (M-1 final).
- **P6 (18 ex, B2):** 日銀と映画の記録 (BOJ + box-office chart).
- **P7 (12 ex, A2/B1/B2):** ことば — 流星群 / 流行語 / 利上げ;
  error clinic (4 items); frame 「〜を見に行きます」; reader corner
  (editor's example letter + disclosure); kanji box; 8 golden phrases;
  next-issue preview VOL.9.
- **P8 (38 ex):** テストと答え — A chronology cloze, B MCQ, C reading,
  D sentence-building, E 翻譯 (4), F match, G dialogue cloze, H 作文
  「私の今年の漢字」 (model text 166 chars).

**Exercise totals (registry, verified on build):** TOTAL 150 — P1 10,
P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38. By level: A2 48 /
B1 75 / B2 27. By type (this edition's reader-language names):
完成句子 50, 單選 51, 詞彙配對 12, 造句 8, 判斷對錯 11,
完形單選 13, 翻譯 4, 寫作 1.
**MCQ key balance:** 51 three-option A17/B17/C17; 13 two-option A7/B6
(same as the core — keys byte-identical except the 4 翻譯 items,
whose keys are the Chinese translations, Traditional in this edition).

## §3 Sources

All facts are the core's (core KIT §3): 興行通信社 (VIVANT records),
国立天文台 (Geminids), 共同通信 Dec 6 (BOJ policy), 日本漢字能力検定協会
(Kanji of the Year), 日本気象株式会社 Nov 4 (Kyoto maple), NHK (Kōhaku),
ABC/TV Asahi (M-1), 全国高校駅伝, Jリーグ, ITTF. Round-1 re-check
(2026-12-07, fresh web sources): VIVANT 443館/IMAX 65/初日118万人・
19億円/3日間358万人・58億円 confirmed (Real Sound, マイナビ, 映画.com,
natalie, all Dec 7); BOJ 17–18日会合/1.25%→1.5%方針・政府に伝達/
1995年以来約31年ぶり/今年3回目・37年ぶり confirmed (共同通信 Dec 6).
All dates verified with `TZ='Asia/Tokyo' date -d`: Dec 1 Tue, Dec 4 Fri,
Dec 9 Wed, Dec 12 Sat, Dec 13 Sun, Dec 14 Mon, Dec 16 Wed, Dec 17 Thu,
Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 23 Wed, Dec 24 Thu, Dec 25 Fri,
Dec 31 Thu; Mar 19 2027 Fri (MASHLE film).

## §4 Fan-out method

Literal map (`map.json` in the scratch dir, 212 entries): whole-literal
replacements, longest-first, counts simulated in application order and
re-verified by the applier (aborts without writing on any mismatch).
Position rules decide convert-vs-keep per literal (AST walk of the core
sources). Conversion = OpenCC s2t + Taiwan post-corrections
(裡 not 裏, 為 not 爲, 眾 not 衆, 劃 not 划, 日圓 not 日元, 巨 not 鉅,
群 not 羣) + W50 ja-zh-tw precedent overrides. Verification: reverse
application of the map to the edition reproduces the core byte-for-byte
except the repointing/manual entries; a Simplified-leak scan over all
core literals returns 0. Build: `run_build.py --steps run` in a scratch
copy → copy only the 8 SVGs into the edition dir → `render.py` in the
edition dir under the render lock → `jpeg_passthrough.py` +
`font_dedup.py` (wired slim path, <1 MB target) → `webpdf.py`.

## §5 Golden phrases (quoted form, each count 1 in the SVG text)

Per core KIT §5/§9: the article carries the bare sentence; P7 reprints
it quoted (`ja-core-checks.py` PHRASE counts, all 1):

1. 「『VIVANT』は、公開3日で58億円を超えました。」 (P1)
2. 「ふたご座流星群は、14日（月よう日）の夜に極大になります。」 (P1)
3. 「電気とガスの値引きは、12月から始まります。」 (P2)
4. 「今年の漢字は、12月14日に発表されます。」 (P3)
5. 「高校駅伝は、12月20日に京都で行われます。」 (P4)
6. 「M-1の決勝は、12月20日です。」 (P5)
7. 「日銀は、12月17日と18日に会合を開きます。」 (P7 B2)
8. 「流星は、ふたご座の方から流れてきます。」 (P7 A2)

## §6 Images

Same as the core (core KIT §6): cinema-opera.jpg (P1), kiyomizu-red-house.jpg
(P3), microphone-blue.jpg (P5), tokyo-tower-illumination.jpg (P8) — all
PD/CC0, credits in `assets/CREDITS.md`. No Geminid photo (no verifiable
PD/CC0 image); Geminids covered in text only.

## §7 Proofread record

**Fan-out round 1 (2026-12-07, self-proofread, `proofread-round1.md` in
this dir):** all 8 rendered cards read visually, all 150 keys checked,
all dates verified with `date -d`, headline facts re-checked against
fresh web sources (see §3). 4 findings, all fixed and re-verified
(FIX-LOG.md fixes 1–4: P7 A2 bridge gloss + 3 error-clinic notes stayed
Simplified). Final state: clean — see the verdict line in
`proofread-round1.md`.

## §8 Gates (all green — re-run 2026-12-07 after the round-1 fix)

- `run.py` registry: TOTAL 150 (P1 10 / P2 18 / P3 18 / P4 18 / P5 18 /
  P6 18 / P7 12 / P8 38), levels A2 48 / B1 75 / B2 27; 0 FLOW OVERFLOW /
  0 HEAD TOO WIDE / 0 OPTION TOO WIDE / 0 MATCH RIGHT WRAPS.
- `checks.py` (scratch): **PASS** — 8 golden phrases 1× each, footer
  `Lucerna　日語週報 VOL.8　正文日語　講解繁體中文` 8×, masthead
  `每週一期` 1×, no `2026-w51`/`W51`/`TODO` in SVG text, TO-FILL 5 =
  core 5, page lines `第 {n} 版 / 共 8 版` 1× each.
- `ja-core-checks.py`: 8 golden phrases each count 1; kinsoku
  visual-line-start hits []; P6 chart rects verified.
- `ja-core-bandscan.py`: P1 top strip collisions ok ok; chart labels
  『VIVANT』 ink end 221 < bar 338, 『鬼滅の刃』無限城編 ink end 308 < bar 338.
- `freeze.py baseline`: **8/8 SVGs byte-identical**; core integrity:
  shipped core SVGs unchanged by the run.
- `freeze.py diff` (edition vs core): added Latin strings 0; added CJK
  872, all adjudicated — 0 unexplained added/removed strings, 0 added
  CJK chars outside the translation map (explanation layer only;
  Japanese target text untouched).
- `p8.py extract`: **150/150 noted**. `p8.py compare` (core P8 vs
  edition P8): **CLEAN**, missing=[] extra=0 uncertain=[]
  keydiff=[137, 138, 139, 140] — exactly the 4 翻譯 items, whose keys
  are the Chinese translations (Simplified in the core, Traditional
  here); all other 146 keys byte-identical.
- `occlusion_audit.py --selftest`: OK (all 6 planted classes fired,
  clean controls silent). Audit on the edition svg dir: **0 flags**;
  NEW vs core: 0.
- `spill_sweep.py`: **0 SPILL** (35 boxes, 106 candidates, 106 OBSERVE).
- `webpdf.py`: wrote `Lucerna-VOL8-ja-zh-tw.web.pdf`, 2,747,852 bytes, 8 pages,
  49,854 text bytes (real text layer). `pdftotext` print vs web: **plain
  byte-identical** (49,854 bytes each) and **layout byte-identical** (86,392
  bytes each).
- D2 scan (`d2_scan.py` in scratch, on the re-rendered cards): 2,012 junctions
  measured; **swallowed spaces 0**; minimum measured ink gap 0px at p1 y=524
  (`3`|`日`) — adjudicated: all 137 zero-gap readings sit at UNSPACED junctions
  (no space in the source; space-check 1,391 normal / 621 unknown / 0 swallowed /
  0 ambiguous), i.e. normal contiguous CJK typesetting, not eaten spaces.
  Visually verified on crops (p1 y=524, y=568, y=1782): glyphs clearly separated,
  no touching/overlap; the 0px readings are a full-line-height-band measurement
  artifact (rule lines and tall glyphs close the column gap). The 2 CJK-CJK
  zero-gap cases are both on p1 and both visually clean. Minimum ink gap at
  SPACED junctions: n/a — spaces live inside runs and render normally (visible
  in the crops); the swallowed-space check (the real detector) is 0.
- P8 last-baseline y (measured from the rendered P8 SVG, card 1950×2700,
  scale 1.0): last key #150 baseline **y=2381.3**; deepest key baseline overall
  2514.9 (key 38, col 1); both inside the 2560 guide (45.1 px margin on the
  deepest). Flow cursor y=2397 is NOT the metric. Re-measured 2026-12-08
  after Fix 5 from the P8 SVG `<text y>` (true baseline, NOT PyMuPDF
  line-bbox bottom): identical — #150 y=2381.3, deepest y=2514.9
  (keys 38 and 115, same row).

## §8b Gates re-run after Fix 5 (2026-12-08, `gates_fix_zh_tw.py`, 17/17 PASS)

- `run.py` registry: TOTAL 150 (P1 10 / P2 18 / P3 18 / P4 18 / P5 18 /
  P6 18 / P7 12 / P8 38), levels A2 48 / B1 75 / B2 27; 0 HEAD / 0 FLOW /
  0 BOXTITLE.
- `p8.py extract`: 150/150 noted. `p8.py compare` vs core: CLEAN,
  keydiff=[137, 138, 139, 140] — exactly the 4 翻譯 items (Chinese keys,
  Traditional here). Key distribution 64 single-letter A24/B23/C17.
- Freeze repro: 8/8 SVGs byte-identical. Freeze diff vs core: Latin added
  0 (unexpected 0); added CJK is the Traditional explanation layer only
  (same adjudication as §8); `客席` 0× in the diff.
- Print/web text: 8/8 pages, position-diff 0, multiset-diff 0.
  `pdftotext` print vs web byte-identical, 49,854 B each. P8 answer-zone
  min font 9.98 pt. P8 chips = core (A2 9 / B1 24 / B2 2).
- §1.1 SVG audit: off-palette {}, stroked rects 0, VOL.8 10 (= core),
  footer dot 0. `spill_sweep.py`: 0 SPILL. Occlusion audit: 0 flags,
  0 new vs core. `boxtitle_check.py`: 0 DEFECT. `ja-core-checks.py` rc=0
  (kinsoku []). `ja-core-bandscan.py` rc=0 (top strip ok ok).
- D2 (`d2_scan_all.py`, rendered-PNG ink gaps + swallowed-space check):
  2,012 junctions, **swallowed spaces 0**, log byte-identical to the
  builder's baseline (`d2-all.log`) — the fix changed no junction.
- D3 (two-model predicted-gap scan, `junction_scan_fix.py`): 2,367
  junctions; 804 AT-RISK + 42 TOUCHING raw model flags, 0 COLLAPSED-risk
  — the same pessimistic family as ja-pt's 613 flags (top line P7 y=1292.5
  mid=-10.2 identical); the only fix-related line is the P1 y=2252 caption
  junction, now reading `映画館の外観。『` → `VIVANT` (raqm 1.0 / mid 1.0,
  same as the ja-pt prediction).
- Visual (2× crops in the fix scratch): P1 caption reads
  「映画館の外観。『VIVANT』は、全国443館で公開されました。（1面）」
  under the facade photo; P3 photo full-frame + bottom strip show no
  watermark text (pre-fix asset strip kept as control: "REDMI NOTE 13 PRO"
  + "2026.06.18 06:49" clearly legible there).

## §9 Deliverables

- Print PDF `Lucerna-VOL8-ja-zh-tw.pdf`: **988,564 bytes**,
  SHA-256 `b7cc5827748aa6992c1c590eec4f295fb6767e0fd936b3e9cbc805281d358118`
  (slim path: JPEG passthrough + A4×150 q80 + font dedup; <1 MB target met).
  Rebuilt 2026-12-08 after Fix 5 (was 990,249 bytes,
  `3d8ee3b405d93c26736dcd8b02ea03f2c04128c6b7144161be0f7ef135c466bb`).
- Web PDF `Lucerna-VOL8-ja-zh-tw.web.pdf`: **2,735,065 bytes**,
  SHA-256 `22d240f56c34dc6284217fc23904651d341c0cc1910c672d5a75d61b1ec5512c`
  (via `tools/webpdf.py`, real text layer; pdftotext plain/layout identical
  to the print PDF). Rebuilt 2026-12-08 after Fix 5 (was 2,747,852 bytes,
  `d2026481e45d179900a6c7e17e2e6986d43f589c95da857d6fe587185b45af4f`).
- `2026-w51-ja-zh-tw.text.md`: 52,063 bytes,
  SHA-256 `fe7251a6a6fded3d657e7145029aec5cbacefef81501ab9c3250ce7d89550922`
  (exported from the build sources in reading order; 150 exercises;
  registry counts match). Re-exported 2026-12-08 after Fix 5 — diff vs
  the shipped file is exactly one line, the P1 caption (was
  `ee10ac8f1bd406ff9f60d0494e9fdf25f5e6801e95cd503b3093b42578d761f9`).
- `ABSTRACT.txt`: 299 bytes,
  SHA-256 `2d0fe44233d1e66fa65c6afb5bf8ed8e20cba701611bd5de1884f984275c29dd`
  (single line, Traditional Chinese, practice framing).

## §10 TO-FILL slots (fill after the dated events — NEVER invent)

Same 5 as the core (core KIT §10): P3 今年の漢字 winning kanji;
P3 紅白曲目; P4 高校駅伝 winners; P5 M-1 winner; P6 日銀 decision
result. All stay boxed and unfilled in this edition.

## §11 Fix record

See `FIX-LOG.md` in this dir (fix 0: W50-precedent labels; fixes 1–4:
round-1 Simplified leaks in P7, fixed + gates re-run green; fix 5:
round-2 defects — P1 caption cascade + Kiyomizu watermark crop, fixed
2026-12-08 + full gates re-run green, ready for fresh independent
round-3 proofread).
