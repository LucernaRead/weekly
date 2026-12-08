# Independent proofread — round 5 (build 6, 2026-12-08)

- Agent: independent proofreader (did not build or fix this edition).
- Scope: full SOP §8 independent proofread round from scratch of build 6
  (cascade of the two core build-9 fixes onto build 5).
- Method: (a) SHA/size verification of all four products + all 8 SVGs vs
  WEEKLY-KIT.md + byte-compare of SVGs vs build 5; (b) fix verification in
  source (`content56.py`, `content8.py`, `content7.py`), `.text.md`,
  flattened SVG text, and BOTH PDF text layers; (c) every gate re-run from
  scratch in my own scratch dir (fresh scripts for the junction scan and
  the P8 baseline measurement); (d) full 916-line read of the print-PDF
  text, all 150 keys vs the registry, all arithmetic, all weekday pairs
  with `date -d` (Asia/Taipei), and fresh web checks of every load-bearing
  fact against 2026-12-08 sources; (e) all 8 rendered cards viewed in full.
- Scratch dir:
  `goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-pt-r5-dec08/`
  (`run_gates_r5.sh`, `gates-r5.log`, `run-r5.log`, `checks-r5.log`,
  `freeze-baseline-r5.log`, `freeze-diff-core-r5.log/.json`,
  `freeze-diff-b5b6-r5.json`, `p8-extract-r5.log/.json`,
  `p8-compare-r5.log/.json`, `occlusion-r5.log/.json`,
  `occlusion-selftest-r5.log`, `boxtitle-r5.log`, `spill-r5.log`,
  `gap_measure_r5.py`, `gap-r5.log`, `p8_baseline_r5.py`,
  `p8-baseline-r5.log`, `keycheck_r5.py`, `keycheck2_r5.py`,
  `registry-r5.json`, `print.txt`, `web.txt`, `textmd-flat.txt`).
- Nothing in the edition was fixed, committed, pushed, linted, or sent to
  Discord by this proofreader.

## 1. SHAs and sizes — all match the task spec exactly

| Product | Bytes | SHA-256 |
|---|---|---|
| print `Lucerna-VOL8-zh-tw-pt.pdf` | 11,689,926 | `4e30508a70b72922ffb449898f72fd7d4f77cdcfbbf100410ff8ee2da55a8877` |
| web `Lucerna-VOL8-zh-tw-pt-web.pdf` | 2,092,315 | `4eef4f29b02dd9c6df450f5e39f7c85ca85f15014a8bf086a4af46ad56eddc4d` |
| text `2026-w51-zh-tw-pt.text.md` | 56,819 | `44e53b68a0ca8ac9329cc2ba18310591cedcb55cc951d288591d2f7555aab111` |
| `ABSTRACT.txt` (unchanged) | 299 | `80f9b41c18422cc0d7062147ac0fc0139bd6cbdc8f7bff09bb1b0273b9de4cc1` |

- 8 SVG hashes match WEEKLY-KIT.md build 6 exactly (p1 `bfbf08a6…`,
  p2 `a84b639c…`, p3 `292dbb89…`, p4 `a756e1eb…`, p5 `6c17c939…`,
  p6 `3d54ef5a…`, p7 `e26fdd8f…`, p8 `2d20dc00…`).
- Blast radius vs build 5 (build-6 `before-fix/svg`): only `p5-youth.svg`,
  `p6-deep.svg`, `p8-test.svg` changed; p1–p4, p7 byte-identical. ✓
- `svglib.py` SHA `af4ba6c13197c6f03023222ec6a0b8e0470ec88fc4c3fad203eb52a43572b7c1`
  — D2 + D3 fixes preserved, unchanged through build 6. ✓

## 2. The two fixes — verified in source + text.md + SVG + both PDF layers

Counts below are identical in the edition sources, the flattened
`.text.md` (`tr -d '\n'`), the flattened SVGs, and the print and web PDF
text layers (print vs web `pdftotext -layout` output byte-identical,
116,001 bytes each).

### Hi-Life 福袋 — 12月1日開賣 restored

- `content56.py:32` (para): 「萊爾富2027羊年福袋12月1日開賣，一袋249元、
  限量10萬袋。」 ✓
- `content56.py:34` (gloss): 「vendem-se desde 1 de dezembro」 ✓
- `content56.py:123` (fiche): 「開賣：12月1日，一袋249元」 ✓
- `12月1日開賣` 1× / `12月9日開賣` 0× everywhere (source, text.md, both
  PDFs). `desde 1 de dezembro` 1× for the 福袋 (+1 unrelated 健康幣
  fiche, `content12.py:176`); `desde 9 de dezembro` 0×.
- Untouched as required: `content56.py:33` registration
  「序號登錄12月9日到2027年2月17日，2027年2月19日開獎」 and
  `content56.py:127` fiche 「開獎：2027年2月19日」; P5 keys 69/70/75/76
  (249元, TSMC 1張, 2月19日) unchanged.
- Fresh source check (2026-12-08): applealmond.com table — 羊年福袋
  249元 12/1開賣, 10萬袋; 發財卡 100元 12/9; 序號登錄 2026/12/9
  00:00–2027/2/17 23:59; 大獎開獎 2027/2/19 15:00; 頭獎台積電1張
  (1,000股) 2名, 10股 300名. CTEE 2026-12-03: 每張市值逾231萬元
  (2,315元/股). All match the edition exactly.

### Spoonbill 黑面琵鷺 — 四分之一 in all 6 locations

- `content56.py:147` (para): 「全球約四分之一的黑面琵鷺選擇在台南過冬。」 ✓
- `content56.py:149` (gloss): 「Cerca de um quarto das
  colhereiras-de-cara-preta do mundo passa o inverno em Tainan…」 ✓
- `content56.py:190` P6 B2 單選 key **B→C** ✓ (options keep
  A. 二分之一 / B. 三分之一 / C. 四分之一 — the 三分之一 distractor
  stays, only the key changed).
- `content56.py:210` P6 B2 完成句子 key **三分之一→四分之一** ✓,
  note 「Um quarto das colhereiras do mundo inverna em Tainan.」
- `content56.py:231` (fiche): 「黑琵：全球約四分之一在台南過冬」 ✓
- `content8.py:49` P8 B2 單選 key **B→C** ✓, same note.
- Counts: `四分之一` 5× (para, P6 opts C, P6 完成句子 key, fiche,
  P8 opts C); `三分之一` exactly 2× — the two MCQ distractor options
  (`content56.py:191`, `content8.py:50`); `Um quarto` 3× (the three ex
  notes); `Um terço` 0×; gloss `um quarto` 1× (`content56.py:149`).
- Fresh source check (2026-12-08): HKBWS 2026 International
  Black-faced Spoonbill Census, released 20 March 2026 — global 7,746
  (+9.4%), Taiwan 4,719 (60.9%, record high), Tainan 2,034.
  2,034 ÷ 7,746 = 26.3% ≈ 四分之一; multiple sources state verbatim
  "roughly one in four winters in Tainan". ✓

### 冬至 and the other build-5 fixes — intact, not regressed

- `content7.py:141`: 「下週：冬至12月22日、平安夜8年最大滿月12月24日、
  HBL複賽後續……」 — `冬至12月22日` 1×, `12月21日` 0× anywhere in the
  edition sources, text.md, or either PDF layer. ✓
- Fresh source check: CWA calendar tables — 2026 solstice
  22 December 04:50 Taiwan time (= 21 Dec 20:50 UTC); Taipei
  Astronomical Museum release: Geminids peak Dec 14, then "the year's
  largest full moon since 2018" on Christmas Eve Dec 24 — the edition's
  「平安夜8年最大滿月」 is exact. ✓
- Bocchi `content56.py:28` 11月13日起 ✓ (GNN: 《孤獨搖滾！》動畫展
  11/13 香港啟德 SOGO/雙子匯開幕); Leslie `content56.py:29`
  展到2027年1月4日 ✓ (HKDI official: 'Leslie・Grace at 70 Exhibition'
  extended until 4 January 2027); DoReMi 12月4日起 untouched (correct —
  different exhibition); P3 Monet caption `content34.py:96-97`
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館
  展出的版本。」 / "Claude Monet, Water Lilies (1906), Art Institute of
  Chicago" ✓ — visible on the rendered P3 card with the painting.
- P8 key 37 note 「《睡蓮》 de Monet está no Museu de Arte Fubon」
  unchanged per the core build-7 adjudication (the exhibited Toledo
  canvas IS at Fubon; only the pictured work's identification was wrong)
  — carried over, not a defect.

## 3. Gates — all re-run from scratch, all green

- `run.py` (scratch copy): rc=0, **TOTAL 150** (A2 44 / B1 74 / B2 32),
  by page {1:10, 2:18, 3:18, 4:18, 5:18, 6:18, 7:12, 8:38},
  by type {單選 67, 完成句子 54, 配對 16, 完形單選 12, 寫作 1},
  0 FLOW OVERFLOW / HEAD TOO WIDE.
- `checks.py`: **PASS** — 8 quotes exactly 2×, SIMP_ONLY_HITS [],
  P4 dots `[188.0, 483.88, 1075.62, 1371.5]`,
  P6 dots `[188.0, 385.25, 582.5, 977.0, 1371.5]` (both as expected).
- `freeze.py baseline`: **8/8 SVGs byte-identical**, rc=0 (Pillow 13.0.0 /
  FreeType 2.14.3; shipped SVGs unchanged by the run).
- `freeze.py diff` core-vs-edition `--strict-cjk`: rc=1, exactly as in
  all prior rounds — only Portuguese furniture CJK added (29 total:
  葡/萄/牙/語; per-page counts identical to build 5: P5 just 牙/語).
  Adjudicated, same as W50.
- `freeze.py diff` build 5 → build 6 `--strict-latin`: rc=1 only because
  the corrected PT notes are new Latin strings (expected for a content
  fix, adjudicated). Per-page: p1–p4, p7 **+0/−0**; p5 **+3/−3**,
  p6 **+3/−3**, p8 **+5/−4**. Added/removed strings are exactly the
  fixed items (p5: digit runs `1`×2 for `9`×2 + gloss
  "vendem-se desde 1 de dezembro: 249"; p6: "Cerca de um quarto das" /
  "全球約四分之一的黑面琵鷺選擇在台南" / "黑琵：全球約四分之一在台南過冬";
  p8: keys 90 and 128 "B — Um terço…" → "C — Um quarto…", key 97 note
  re-wrapped into two lines, 完成句子 key "三分之一" → "四分之一").
  No other string changed.
- `p8.py extract`: **150/150**, rc=0.
- `p8.py compare` core-vs-edition: **CLEAN**, missing=[] extra_count=0
  keydiff=[], rc=0.
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired),
  **0 flags**.
- `boxtitle_check.py`: **0 DEFECT** (49 titles, 810 body lines).
- `spill_sweep.py`: **0 SPILL** (42 boxes, 171 candidates, 171 OBSERVE —
  same tool noise as build 4/5).
- Print vs web PDF: `pdftotext -layout` output **byte-identical**
  (116,001 bytes each).
- D2/D3 junction scan (my own fresh script, `gap_measure_r5.py`,
  all 8 cards): **484 spaced junctions, min 3 px, below-4px: exactly 1**
  — the known marginal key 79 (`de dezembro; ` → `周杰倫`, y=1514.0,
  3 px, unchanged since round 2). Targets: P5 gloss
  `A feira ` → `工展會` y=400.6 **8 px**; key 103
  `muitas vezes ` → `火流星` y=2285.7 **7 px** (was 6 px — the line
  moved after the key-97 re-wrap); key 56 `defrontam os ` → `領航猿`
  y=1986.1 **6 px**; key 141 `de dezembro, ` → `小美` y=2214.0 **5 px**.
  No regression.
- P8 reflow from the key-97 note wrap: the note is now two lines
  (SVG y=2071.2 「— Um quarto das colhereiras do mundo inverna em」 /
  y=2085.8 「Tainan.」), pushing column-2 keys 98–112 down one line.
  Verified on the rendered P8 card: no overlap, uniform shift, all key
  texts unchanged.
- P8 last baseline MEASURED from PDF span origins (my own fresh script,
  never the flow cursor): SVG max body `<text>` y=**2557.3** (key-112
  line: `112. ` / `金標籤` / `— A Maratona de Taipé é uma prova com
  selo de ouro.`), inside the 2560 flow bottom; PDF max body span
  origin y=**1918.0 pt** (page 2025 pt; footer baseline 1968.0) —
  **50.0 pt clear** of the footer. The next spans are the footer itself
  at y=1968.0. ✓

## 4. Full end-to-end read

- **All 150 keys vs registry**: registry dumped from a fresh `run.py`
  (`registry-r5.json`, 150 entries). P8 extract keys match the registry
  for all 150 items except key 150, which is the open writing item:
  registry key `(開放題，範文如下)` vs extract `✓` — this is the
  extract tool's parse of the writing item, as in all prior rounds.
  The P8 card shows `150. ✓ Tarefa aberta — o modelo está acima,
  140 caracteres` and the model answer is printed above the keys; I
  counted it: exactly **140 characters** including punctuation. Not a
  defect.
- **All 150 notes present** in the P8 SVG (space-insensitive match; my
  first whitespace-sensitive pass flagged 13 notes that turned out to be
  run-boundary spacing artifacts — e.g. `32 °C` split across runs —
  all 13 confirmed present on re-check).
- **Spoonbill keys**: 90 → C, 97 → 四分之一, 128 → C, all with note
  「Um quarto das colhereiras do mundo inverna em Tainan.」 ✓
- **Arithmetic, all correct**: 32−17=15 (key 23), 40+5=45 (24),
  249+249=498 (77), 10×5=50 (78), 500−400=100 (42), 9,000+19,000≈28,000
  (49/61), Dec 14→15 = 1 day (41/84), Dec 14→20 = 6 days (86/126),
  Dec 16→20 = 4 days (60), Dec 15→16 = 1 day (41); 劉德華 20場 =
  4+4+4+4+4 (Dec 18–21, 23–26, 28–31, Jan 2–5, 7–10) ✓.
- **Weekday pairs** (`date -d`, Asia/Taipei), all as printed:
  Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 17 Thu,
  Dec 18 Fri, Dec 19 Sat, Dec 20 Sun, Dec 22 Tue (no weekday stated),
  Dec 24 Thu (no weekday stated), Dec 30 Wed, Dec 31 Thu,
  Jan 3 2027 Sun, Jan 4 2027 Mon, Nov 13 Fri, Nov 24 Tue, Dec 1 Tue,
  Dec 2 Wed, Dec 3 Thu, Dec 9 Wed, Feb 17 2027 Wed, Feb 19 2027 Fri.
  Stated pairs checked: 12月14日（週一）, 12月15日（週二）,
  12月16日（週三）, 12月18日（週五）, 12月19日（週六）,
  12月20日（週日）, 12月30日（週三）, 12月31日（週四） — all correct.
- **Facts fresh-checked** (2026-12-08 sources): Hi-Life (above);
  spoonbill (above); 冬至 (above); Geminids — Taipei Astronomical
  Museum (tam.gov.taipei): peak Dec 14 (Mon) ~22:00, ZHR ~150, moon
  sets ~21:30 (edition: 21:33 per the CWA moonset table), radiant near
  zenith ~02:00 Dec 15, parent 3200 Phaethon, fireballs, medium speed —
  all match; Bocchi/Leslie (above); Taipei Marathon — official
  regulations: Sun Dec 20, 2026, 06:30, City Hall Plaza → Taipei
  Stadium, caps 9,000 / 19,000 (~28,000), Gold Label, bib collection
  Dec 17–19 at Flower Expo — all match; LINE — Sep 4 announcement,
  FB-only + no phone number, deadline Dec 31 23:59 Taiwan time,
  stickers/tokens/chats unrecoverable, in-app only, one phone per
  account — all match; 健康幣 — MOHW official: launched Oct 1, 960k
  participants as of Nov 27, redemption from Dec 1 10:00, 1,000 coins,
  15k+ locations, 299k reached threshold — all match; 50嵐 — CTEE:
  north stores from Dec 30, mostly +5元, 純茶中杯35元, 珍珠紅茶中杯40元,
  波霸奶茶中杯50元 — all match; 得正9月 / 春水堂11月 / 茶湯會11月
  price rises — confirmed (ETtoday/PTT: 得正 9月 11款調漲; 春水堂 11月
  逾8成調漲平均約12%; 茶湯會 11月1日起調漲); films — Taiwan
  Dune Dec 15 / Avengers Dec 16, North America both Dec 18,
  Villeneuve "deeply disappointed", Dune IMAX exclusivity with
  Avengers out of IMAX — all match.
- **All 8 rendered cards viewed in full** (`cards/p1-front.png` …
  `p8-test.png`): no overflow, overlap, clipping, footer intrusion, or
  missing credit on any page. P5: Hi-Life 12月1日 in para and fiche,
  gloss "desde 1 de dezembro", Bocchi 11月13日, Leslie 2027年1月4日,
  P5 gloss `A feira 工展會` with a clear space. P6: spoonbill
  四分之一 in para/gloss/fiche, Q90 options A/B/C with 三分之一 as
  distractor only, timeline dots on 12/14, 12/15, 12/16, 12/18, 12/20
  aligned. P3: Monet caption as fixed, with the painting. P7: VOL.9
  preview 「冬至12月22日、平安夜8年最大滿月12月24日」. P8: key-97
  two-line note, keys 98–112 shifted down cleanly, last line well above
  the footer; model answer and all 150 keys legible.
- **Carried over, NOT defects**: P2 weather box TO-FILL (Dec 14–20
  daily temperatures, pending CWA 1-week forecast — the core's only
  TO-FILL, count 1 = 1); Ex. 71 key 周杰倫 (unchanged per instruction);
  P8 key 37 Monet/Fubon note (core build-7 adjudication); the
  `.text.md` export header (week slug + `## Page P1` headings) is the
  SHARED export template, byte-identical in structure across sibling
  editions (verified against `2026-w51-zh-tw-fr` and
  `2026-w51-zh-tw-it`) — a systemic observation, NOT a defect.

## Observations (non-blocking; not counted in the verdict)

1. **WEEKLY-KIT.md "Promises" line is stale** (internal doc only, not
   reader-facing): it still reads "Next week (VOL.9, P7 preview):
   冬至 Dec 21, 平安夜 8-year largest full moon Dec 24, …" while the
   edition's P7 preview correctly says 冬至12月22日. The KIT line was
   copied from the core before the build-5 冬至 fix and never updated.
   Recommend correcting that one KIT line; it does not affect the
   edition, the site, or readers, and does not block FINAL.
2. **pdftotext artifact, not a defect**: `pdftotext -layout` renders
   Q106's stem as "萊爾富福袋一袋幾元�". The SVG
   (`svg/p7-lang.svg`) and the PDF text layer via PyMuPDF both show
   「萊爾富福袋一袋幾元？」 correctly, with no U+FFFD anywhere in any
   SVG or PDF page. No action needed.
3. **春水堂調價月份 — sources conflict, edition's version supported**:
   marketersgo/ETtoday put the 春水堂+茶湯會 adjustment at Nov 1,
   while one BigGo description says Dec 1 for 春水堂. The edition's
   「春水堂11月」 has direct support; not a finding.

## Verdict

**Verdict: FINAL — 0 issues.**
