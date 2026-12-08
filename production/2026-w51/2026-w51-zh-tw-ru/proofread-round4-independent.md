# Independent proofread — round 4 (build 6, correction of published build 5)

- Edition: `2026-w51-zh-tw-ru`, build 6 (three core fixes: 冬至 + Hi-Life + spoonbill).
- Role: independent proofreader (did not build or fix this edition). Full SOP §8
  round from scratch: re-verified every SHA, re-ran every gate myself in a
  scratch copy (`run.py` never run in the edition dir), read all 8 pages'
  visible text end-to-end (PDF `-layout` text + all 8 rendered cards viewed
  in full), re-checked all 150 keys against the registry and the printed P8
  keys, re-checked weekdays with `date -d` (Asia/Taipei), re-measured the
  D2 flags and the P8 last baseline myself, and fresh-checked the facts
  against 2026-12-08 sources.
- Scratch: `hidden_files/w51/scratch-proof-zh-tw-ru-r4-dec08/` (run-r4.log,
  checks-r4.log, freeze-baseline-r4.log, freeze-diff-r4.log/.json,
  p8-extract-r4.json, p8-compare-r4.json/.log, occlusion-r4.log,
  boxtitle-r4.log, spill-r4.log, edge-r4.log, d2-scan-r4.log,
  d2-adjudicate-r4.log, reg-edition-r4.json, reg-core-r4.json,
  print-r4.txt, web-r4.txt, raw-r4.txt).
- Prior rounds: round1.md, round1-independent.md, round2-independent.md,
  round3-independent.md (round 3 was FINAL on build 5). This report is new;
  no existing file was overwritten.

## 1. SHAs / sizes — all match the task's stated values

| Artifact | Bytes | SHA-256 | Verdict |
|---|---|---|---|
| Print PDF `Lucerna-VOL8-zh-tw-ru.pdf` | 12,227,921 | `cd9043cd851b831f74f7d5ebf59e882dba0d95fd45e16921274262ec98df34e0` | ✓ |
| Web PDF `Lucerna-VOL8-zh-tw-ru-web.pdf` | 2,337,630 | `0789b5151d68c8b0a0258f36ac2ed3d7133e86046159a0f1ee39b1f77c4f00aa` | ✓ |
| Text export `2026-w51-zh-tw-ru.text.md` | 65,143 | `e41cc8504b0f0dd6681c2120018298c582085074b30793c691a2e04ae87492cf` | ✓ |
| `ABSTRACT.txt` (Russian, single line) | 587 | `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4` | ✓ unchanged |

- SVG hashes vs `WEEKLY-KIT.md` §3 (full hashes verified, prefixes shown):
  p1 `fd9bd5dfec8c2a23`, p2 `6023b3c2d055febc`, p3 `6b0717123c653ba8`,
  p4 `4cad787bfca952fc`, p5 `31b5be2634639085`, p6 `2a9a06a3ec3d88c4`,
  p7 `02c3bb7c810140c7`, p8 `6e11e32e6fcddb2c` — all match.
- Build 5 → build 6 SVG diff (against the build-5 snapshot in
  `hidden_files/w51/scratch-cascade-zh-tw-ru-dec07/edition/svg`, whose p5
  hash `ea2ed7e56f797c68` matches the FIX-LOG's build-5 value):
  p1–p4 **byte-identical**; only p5/p6/p7/p8 changed. Text-node diff, node
  counts unchanged (p5 516, p6 382, p7 640, p8 799):
  - p5: exactly 3 nodes — `'9' → '1'` (para digit, node 167),
    `'в продаже с 9 декабря: 249' → 'в продаже с 1 декабря: 249'` (node 211),
    `'9' → '1'` (fiche digit, node 483).
  - p6: exactly 3 nodes — para `三分之一 → 四分之一` (node 64),
    gloss `Около трети всех → Около четверти всех` (node 73),
    fiche `黑琵：全球約三分之一在台南過冬 → …四分之一…` (node 344).
  - p7: exactly 1 node — `'21' → '22'` (node 621).
  - p8: exactly 4 nodes — `90. B — Треть… → 90. C — Четверть…` (node 678),
    `三分之一 → 四分之一` (node 689, key 97),
    `— Треть… → — Четверть…` (node 691, key 97 note),
    `128. B — Треть… → 128. C — Четверть…` (node 757).
  No reflow anywhere: same node counts, same positions.

## 2. The three fixes — verified in source + text.md + SVG + BOTH PDF layers

Counts below are from `tr -d '\n'` flattened text (the `.text.md` wraps CJK
dates across lines; PDF text is authoritative). Print and web PDF
`-layout` outputs are byte-identical (116,978 bytes each).

### (a) 冬至 — `content7.py:141`
- P7 preview reads `下週：冬至12月22日、平安夜8年最大滿月12月24日、HBL複賽後續…`
  (also visible on `cards/p7-lang.png`).
- `冬至12月22日` ×1; `冬至12月21日` 0× (whole-edition sweep of `*.py`,
  `*.svg`, `*.md`, `*.txt` excluding proofread reports/FIX-LOG: 0 hits);
  `平安夜8年最大滿月12月24日` ×1 in both PDFs.
- No Russian note carries the solstice date: `22 декабря` 0× in
  `content*.py` and `svg/*.svg`; `冬至` occurs only at `content7.py:141`.
- Fresh check: 2026 solstice is Tuesday 2026-12-22, 04:50 Taiwan time
  (20:50 UTC Dec 21) — Taipei Astronomical Museum via travel.taipei /
  uptogo.com.tw; timejones.com Taipei: "Tue 22 Dec, 04:50, 20:50 UTC".
  Dec 21 is Monday, not the solstice. ✓
- Adjacent preview claim also fresh-checked: Dec 24 full moon is the
  largest since 2018 ("自2018年以來的最大滿月", moon 09:28 at "望",
  356,738 km) — travel.taipei / Youth Daily News, 2026-12-03. The
  edition's "8年最大滿月" matches (2018 → 2026). ✓

### (b) Hi-Life 福袋 — `content56.py:32, :34, :123`
- Para (`content56.py:32`): `萊爾富2027羊年福袋12月1日開賣，一袋249元、限量10萬袋。`
- Russian gloss (`content56.py:34`): `…в продаже с 1 декабря: 249…`
- Fiche (`content56.py:123`): `開賣：12月1日，一袋249元`.
- Counts: `12月1日開賣` ×1 in text.md and in each PDF; `12月9日開賣` 0×;
  `с 9 декабря` 0×. `с 1 декабря` is 3× in text.md/PDFs, all accounted
  for: Hi-Life gloss ×1 + 健康幣 gloss (`content12.py`, "можно обменивать
  с 1 декабря") ×1 + P8 key-27 note ×1.
- Untouched and intact: registration `序號登錄12月9日到2027年2月17日，
  2027年2月19日開獎` (`content56.py:33`); fiche `開獎：2027年2月19日`;
  ex. 76 key `2月19日`. No exercise key depends on the sale date.
- Fresh check: applealmond.com table (2027 萊爾富福袋):
  "249 元羊年福袋已於 12 月 1 日率先開賣…百元發財卡及 3C 福袋的正式
  活動則於 12 月 9 日登場"; table: 福袋 249元 12/1 10萬袋 / 發財卡
  100元 12/9 100萬張; 官方活動期間 2026/12/9–2027/2/14, 序號最後登錄
  2027/2/17. CTEE 2026-12-03 and WalkerLand agree: 發財卡 100元 12/9,
  福袋 249元 10萬袋. The Dec 9 date belongs to the 發財卡, not the 福袋. ✓
- Also visible on `cards/p5-youth.png`: para, gloss, and fiche all read
  12月1日; registration and Feb 19 draw intact.

### (c) Spoonbill 黑面琵鷺 — all 6 locations
- Para (`content56.py:147`): `全球約四分之一的黑面琵鷺選擇在台南過冬。`
- Russian gloss (`content56.py:149`): `Около четверти всех чернолицых
  колпиц зимуют в Тайнане…`
- P6 B2 單選 ex. 90 (`content56.py:190-191`): key B→C, options
  `A. 二分之一 · B. 三分之一 · C. 四分之一` (B stays a distractor),
  note `Четверть чернолицых колпиц зимует в Тайнане.`
- P6 B2 完成句子 ex. 97 (`content56.py:210`): key `四分之一`, note `Четверть…`
- Fiche (`content56.py:231`): `黑琵：全球約四分之一在台南過冬`.
- P8 B2 單選 ex. 128 (`content8.py:49-50`): key B→C, same options,
  note `Четверть…`
- Counts (text.md and both PDFs): `四分之一` 5× (para, ex. 97 key,
  fiche, MCQ option C ×2); `三分之一` exactly 2× (the two MCQ
  distractors, `content56.py:191` and `content8.py:50`); `Четверть` 3×
  (P8 key notes 90/97/128); `Треть` 0×; `Около четверти` ×1.
  Registry keys: ex. 90 C, ex. 97 四分之一, ex. 128 C (see §4).
- Fresh check: 2026 International Black-faced Spoonbill Census (HKBWS,
  released 2026-03-20): global 7,746, Taiwan 4,719, Tainan 2,034.
  2,034 ÷ 7,746 = 26.3% ≈ 四分之一; "Roughly one in four winters in
  Tainan" (TWBF bird.org.tw; 3doorhotel.com.tw guide). The 1/3 figure is
  the superseded 2025 census. ✓
- All six locations visible on the rendered cards (`cards/p6-deep.png`:
  para, gloss, fiche, ex. 90 options; `cards/p8-test.png`: ex. 128
  options, keys 90/97/128 in the answer block).

### Build-5 cascade fixes — intact
- Bocchi: `11月13日` ×2 in both PDFs (para `content56.py:28` +
  動漫展小檔 `content56.py:114` `孤獨搖滾：11月13日起，啟德雙子匯`).
- Leslie / 工展會: `2027年1月4日` ×3 in both PDFs (工展會 para + fiche
  `content56.py:29,115` + 張國榮 `展到2027年1月4日`).
- P3 Monet caption (`content34.py:96-97`): `莫內《睡蓮》，1906年，美國
  芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。` +
  `Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public
  domain (Wikimedia Commons)`; `芝加哥藝術學院` ×1 in both PDFs.
  Fresh check: Fubon exhibition 2026-12-12–2027-04-13, Toledo, 57 works,
  53 artists, presale 400 / full 500 (travel.taipei, La Vie, CTEE); the
  exhibited Monet Water Lilies is c. 1922 (anthology-art.org), so the
  pictured AIC 1906 work is indeed not the exhibited version. ✓

## 3. Gates — all re-run myself from scratch

| Gate | Result |
|---|---|
| `run.py` (scratch copy) | TOTAL 150 (A2 44 / B1 74 / B2 32; P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); 0 FLOW OVERFLOW / HEAD TOO WIDE; flow ends identical to KIT §3 (P5-main 2259/2560, P3-main 2357/2560, P8-keys 2372/2560, MODEL 140 chars) |
| `checks.py` | PASS — 8 phrases ×2, SIMP_ONLY_HITS [], chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (scratch rebuild = shipped edition SVGs; core SVGs re-hashed unchanged) |
| `freeze.py diff --strict-cjk` vs core build 9 | rc=0, added CJK 0 on all 8 pages. Added Latin strings 136 total (identical to round 3): the Monet credit line wraps to 2 lines in the ru edition vs 1 in the latin core — same text, a wrapping artifact. All other added Latin strings are Russian-furniture lines containing brand names (IMAX, LINE, Facebook, TPBL, HBL, WTT, ETtoday, Spotify, MrBeast, TSMC) |
| `p8.py extract` | 150/150 noted |
| `p8.py compare` vs core build 9 | CLEAN (missing=[], extra_count=0, keydiff=[]) |
| `occlusion_audit.py` | selftest OK, 0 flags |
| `boxtitle_check.py` | 49 titles, 762 body lines, 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 42 boxes, 168 candidates, 0 SPILL (168 OBSERVE, same count as builds 4/5) |
| `pdf_edge_scan.py` (print PDF) | 8 pages, 0 TOUCH, 0 NEAR (min edge distance 53.6 pt) |
| D2 junction scan (adapted `d2_scan_r3.py`) | 792 intended-space pairs, 22 flags — ALL adjudicated non-defects (see §5) |
| P8 legend direct measurement | check-ink to '=' gap 4 px (thr 120) / 3 px (150) / 2 px (180, 200) — pre-existing layout, unchanged (legend line byte-identical to build 5) |
| P8 last baseline (measured from PDF span origins, NOT the flow cursor) | last key span origin 1917.96 pt = 2557.28 SVG; lowest key ink row 2559 on `cards/p8-test.png`; footer rule at 2596 SVG — inside the 2560 guide, unchanged from build 5 |
| Font minima (PyMuPDF, print PDF) | per-page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt — exactly the KIT §3 values; 0 spans below 9.75 pt |

## 4. Registry vs printed keys — 150/150

- Registry dumped from the scratch run and diffed against the core build 9
  registry (`reg-edition-r4.json` vs `reg-core-r4.json`): **0 diffs**.
  MCQ balance A 27 / B 25 / C 27 in both (build 5 was A 27 / B 27 / C 25 —
  exactly the two spoonbill B→C flips).
- Printed P8 keys (`p8-extract-r4.json`) vs registry keys: **0 mismatches**
  across all 150 (ex. 150 is the writing model, excluded from key
  comparison). Keys 90 C / 97 四分之一 / 128 C confirmed in registry,
  in the printed P8 answer block, and on the rendered card.
- Ex. 150 model text independently counted: 140 characters, inside the
  120–180 requirement (`content8.py:105-110`).

## 5. D2 scan — all 22 flags adjudicated with true ink-gap measurements

Method: for each flag, located the two elements on that baseline in the SVG
and measured the true ink gap on the rendered card PNG in the band
[y−0.88fs, y+0.30fs] at thr 180, reading ink columns directly off the PNG
(no window-boundary attribution). The scan's gap-0 is a boundary artifact:
its A-window ends at int(space-x)−1 while its B-window starts at
int(space-x), so a glyph ink column straddling the boundary is counted as
the next token's ink. My adjudication reads the ink runs themselves
(run-based check for the two pairs the script could not match by text).

| Flag | True gap |
|---|---|
| p5 y=1476.5 工展會 → для | 5 px (ink ends 866, starts 872) |
| p7 y=273 Пришёл → метеорный | 6 px |
| p7 y=273 Приближается → марафон | 6 px |
| p7 y=518 когда → много | 5 px |
| p7 y=551.5 обменять → баллы | 6 px |
| p7 y=585 метеоров → больше | 7 px |
| p7 y=585 удалить → аккаунт | 6 px |
| p7 y=618.5 откуда → метеоры | 6 px |
| p7 y=685 только → с | 6 px |
| p7 y=718.5 телефон → до | 6 px |
| p7 y=718.5 марафона → — 9 000 | 7 px |
| p7 y=1009 значит → « | 6 px |
| p7 y=1039.5 Составьте → своё | 3 px |
| p8 y=780 ？ → A. (run-based) | 3 px (？-ink ends 786, A-ink starts 790) |
| p8 y=1019.5 去逛市集 → · C. | 4 px |
| p8 y=1336 Все объяснения на русском → ✓ (run-based) | 18 px (ink ends 1507, ✓ starts 1526) |
| p8 y=1336 ✓ → = образец… | 6 px (✓ ends 1538, '=' starts 1545) |
| p8 y=1856.5 嵐 → на севере… | 4 px |
| p8 y=2028 嵐 → — на 5. | 4 px |
| p8 y=2214 嵐 → — на севере… | 4 px |
| p8 y=2357 ✓ → Открытое задание… | 4 px |
| p8 y=2457.5 工展會 → больше 900… | 4 px |

22/22 non-defects; true gaps 3–18 px. No flag sits on any changed line
(changed P8 tokens are at y≈1728/1757/1957; flags at y=780/1019/1336/
1856/2028/2214/2357 are all on lines byte-identical to build 5).

## 6. End-to-end read — all 8 pages

Read the full `-layout` text of both PDFs (908 lines) and viewed all 8
cards in full. Spot findings, all verified:

- Weekdays: every weekday/date pair checked with `date -d` (Asia/Taipei):
  12/12 Sat ✓ (Monet opening, 工展會), 12/14 Mon ✓, 12/15 Tue ✓,
  12/16 Wed ✓, 12/17 Thu ✓, 12/18 Fri ✓, 12/19 Sat ✓, 12/20 Sun ✓,
  12/30 Wed ✓ (50嵐), 12/31 Thu ✓ (LINE deadline), 12/22 Tue / 12/24 Thu
  (no weekday claimed), 2027-01-04 Mon, 2027-02-19 Fri, 2027-04-13 Tue
  (no weekday claimed).
- Arithmetic: 32−17=15 ✓ (ex. 23 B), 40+5=45 ✓ (ex. 24 A),
  249+249=498 ✓ (ex. 77 B), 10×5=50 ✓ (ex. 78 C), 500−400=100 ✓
  (ex. 42 A), Dec 15→16 = 1 day ✓ (ex. 41 B), Dec 14→20 = 6 days ✓
  (ex. 86 A / 126 C), Dec 16→20 = 4 days ✓ (ex. 60 B), Dec 14→15 = 1 day
  ✓ (ex. 84 B); 9,000+19,000 ≈ 28,000 ✓; 劉德華 4+4+4+4+4 = 20 shows ✓;
  Dec 19 timeline = 3 events (2 matches + breakfast run) ✓ (ex. 59 C).
- Facts fresh-checked (2026-12-08 sources): Geminids peak Dec 14 Mon
  ~22:00, ZHR ~150, moonset ~21:30, radiant culmination ~02:00 Dec 15,
  parent 3200 Phaethon (Taipei Astronomical Museum, tam.gov.taipei) ✓;
  Dune 3 Taiwan Dec 15 / Avengers Dec 16 / both North America Dec 18
  (Wikipedia, Warner Taiwan) ✓; Taipei Marathon Sun Dec 20 06:30, City
  Hall Plaza → Taipei Stadium, full 9,000 / half 19,000, ~28,000,
  World Athletics Gold Label since 2024 (official regulations via
  taiwanwhatson.com; fatmarathoner.com) ✓; 劉德華 About Life Hong Kong
  station Dec 18–21 / 23–26 / 28–31 / Jan 2–5 / 7–10, 20 shows, 紅館
  (Wikipedia, MoneyHero) ✓; Monet Toledo exhibition (see §2) ✓.
- All 150 keys verified against their stems and the article text in the
  read (registry + P8 comparison in §4 is the mechanical proof; the read
  found no key/stem mismatch, including ex. 59, 70, 76, 90, 97, 113–118,
  128, 139–149).
- Cards: no overflow, overlap, or footer intrusion on any page. P3 new
  caption fits under the Monet image; P5 all three Hi-Life dates + both
  Russian glosses + both 小檔 entries correct; P6 para/gloss/fiche all
  四分之一 with B (三分之一) still a distractor; P7 preview reads
  冬至12月22日、平安夜12月24日; P8 keys 90/128 read C with Четверть
  notes, key 97 reads 四分之一; P8 keys block ends 1 px inside the 2560
  guide with the footer rule clear at 2596.
- `pdftotext -layout` shows a few `��` glyphs (e.g. ex. 70 option C
  "台積��股票1張", ex. 79a "上���", key 99 "Энди ��ау", key 38
  "Колиз��е"): these are **layout-extraction artifacts, not defects**.
  Raw-mode extraction has 0 U+FFFD; "台積電股票1張" 3×, "上線" 3×,
  "Энди Лау" 8×, "Колизее" 5× all clean in raw text; the SVG sources
  contain 0 U+FFFD in all 8 files; the rendered cards show the glyphs
  correctly (verified visually on p5/p8).

## 7. Observations (not issues)

1. **P2 weather box is still TO-FILL** (`cards/p2-life.png`, "本週天氣
   Погода（待補）… TO-FILL after the CWA weekly forecast"). Pre-existing
   since build 5, byte-identical to build 5 (p2 SVG unchanged), and already
   adjudicated non-blocking in rounds 1–3. It is a transparently labelled
   placeholder, not a build-6 regression, and this correction publish does
   not touch P2. Carried forward as a known item, not counted as an issue.
2. **`.text.md` export header is the shared template.** First lines
   `# VOL.8 · Traditional Chinese text · Russian explanations` /
   `## Page 1 — Front` / `VOL.8` — diffed against the zh-tw-ja sibling:
   the only difference is the reader-language word (Russian vs Japanese).
   Systemic template, identical in every sibling; NOT a defect, does not
   block the verdict.
3. **ABSTRACT.txt** is Russian, single line, 587 B, SHA-verified (§1);
   it matches the W50 zh-tw-ru model in structure and covers the W51
   topics (Geminids, Dune 3 vs Avengers 5, Taipei Marathon, Monet,
   Hong Kong concert season, Taichung carnival; 150 exercises A2–B2).

## 8. What was NOT done

Nothing was fixed in the edition; no commit, push, lint, or Discord.
`run.py`/`checks.py` ran only in the scratch copy; the edition's own
sources, SVGs, cards, and PDFs were not modified by this round (the only
new file in the edition dir is this report).

**Verdict: FINAL — 0 issues.**
