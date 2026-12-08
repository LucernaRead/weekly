# Independent proofread — round 6 (fresh, from scratch) — W51 zh-tw-it build 10

- Proofreader: independent subagent `proof-zh-tw-it-b10-r6-dec08` (did not build this edition).
- Date: 2026-12-08. SOP: `hidden_files/w51/SOP-2026-w51.md` §8, full round from scratch.
- Scratch dir: `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-it-b10-r6-dec08/` (all gate logs, extracts and measurements there).
- No commit, push, lint, Discord, or other edition touched.

## 0. Method note (an incident, disclosed, no harm done)

My first `run.py` attempt ran in a scratch copy whose `content*.py` still carried
the hardcoded absolute `OUT = ~/workspace/weekly-git/.../2026-w51-zh-tw-it/svg`.
It rewrote the edition's `p1-front.svg` and `p2-life.svg` before I killed it
(SIGTERM). I then repointed `OUT` to the scratch copy's own `svg/` dir in the
scratch files only and re-ran. Post-incident verification: all 8 edition SVGs
still hash exactly to the build-10 claimed hashes (see §1), and the scratch
re-run reproduced them byte-identically 8/8 — the rewrite was byte-identical
regeneration, not a change. The edition dir was not otherwise written to by
this round (the `recount_keys.py` re-run also regenerated the same SVGs
byte-identically; final SHAs re-verified at the end, §1).

## 1. SHA verification (all verified with `sha256sum` on disk, not copied)

| File | Size | SHA-256 | Claim | Result |
|---|---|---|---|---|
| `Lucerna-VOL8-zh-tw-it.pdf` (print) | 12,097,551 | `66c7fce7f5da78da1ee7d051d26dcecae08d7d4bb4ecf806aa9cdc60f7c44fd8` | same | MATCH |
| `Lucerna-VOL8-zh-tw-it-web.pdf` | 2,205,858 | `45314b7cc70d80c93bf954dc3461942c8883a5eed593bb0ce23731f3415db2ac` | same | MATCH |
| `2026-w51-zh-tw-it.text.md` | 55,833 | `79bab8c840181252bd78779114c3b09eb666ba74476c86134ec1c3ee7d4fca8d` | same | MATCH |
| `ABSTRACT.txt` | 342 | `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638` | same (unchanged) | MATCH |

SVG hashes vs the build-9 baseline preserved in
`scratch-fix-zh-tw-it-10share-dec08/baseline-b9-svg-hashes.txt`:
only `p5-youth.svg` changed (`6d7ca7ff…` → `d9210a53…`);
p1/p2/p3/p4/p6/p7/p8 byte-identical to build 9. Matches the build-10 claim
exactly (full hashes in `svg-sha-build10.txt`, re-verified here).

## 2. Gates (all run by me in this round, scratch copy, tools venv)

- `run.py`: RC=0, TOTAL **150** (A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/
  18/12/38; by type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1);
  zero FLOW OVERFLOW / HEAD TOO WIDE (0 matches). Flow ends identical to the
  build-10 claim, including P5-main 2507 (build 9: 2259); all other flow ends
  unchanged. MODEL chars 140. Log: `run-r6.log`.
- `checks.py` (this edition HAS one — ran it, real output): **CHECKS PASS** —
  8 P7 quotes exactly 2× each; SIMP_ONLY_HITS []; chart dots exact
  (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0,
  1371.5]`). RC=0. Log: `checks-r6.log`.
- `freeze.py baseline` (edition SVGs as reference, scratch build): RC=0,
  **8/8 SVGs byte-identical**; core integrity OK. Log: `freeze-baseline-r6.log`.
  (First invocation passed core-zh-tw/svg as the reference and returned 0/8 —
  my invocation error, not a defect: the produced hashes were the edition
  hashes; re-run with the correct reference gives 8/8.)
- `freeze.py diff` build 9 → build 10 (`--strict-latin`): **only p5 changed**
  (+28/−8 strings, CJK 1196 → 1240, +46 CJK chars; p1–p4/p6–p8 0/0).
  Added strings are exactly the split fragments (現金獎：, 登錄抽開獎：,
  獎；開卡立即抽台積電股票, and the re-wrapped Italian gloss lines);
  removed strings are the conflated fragments. The 5 added Latin strings
  are the rewritten Italian gloss re-wrap (intended fix); RC=1 is only the
  `--strict-latin` flag tripping on them. Log + JSON: `freeze-diff-b9-b10-r6.*`.
- `p8.py extract`: **150/150** noted. `p8.py compare` vs **core build-10**
  p8 (stronger than build 9 → build 10): **CLEAN, missing=[], extra_count=0,
  keydiff=[]**. RC=0 both. Logs: `p8-extract-r6.log`, `p8-compare-r6.log`.
- `occlusion_audit.py svg`: selftest OK (all 6 planted classes fired),
  **0 flags**. RC=0. Log: `occlusion-r6.log`.
- `boxtitle_check.py .`: **49 titles, 827 body lines, 0 DEFECT, 0 OBSERVE**.
  RC=0. Log: `boxtitle-r6.log`.
- `spill_sweep.py .`: **42 boxes, 162 candidates, 0 SPILL, 162 OBSERVE**
  (build 9: 158; +4 from the longer para/gloss rewrap — all adjudicated
  non-spill text lines of adjacent boxes, same pattern as before). RC=0.
  Log: `spill-r6.log`.
- Print vs web: `pdftotext -layout` **byte-identical** (112,021 bytes each).
- D2 eaten-space scan (same script as build 9/10, on the new PDFs):
  print **1,383** small-gap (<2 pt) Latin–CJK adjacencies (build 9: 1,374;
  +9 from the new P5 text); web 1,383; **0 SPACE verdicts**. The 5 fixed
  junctions re-measured identical to build 9: P5 gloss 3.39 pt; P8 k56 2.34,
  k112 2.41, k114 2.41, k148 2.37 pt; controls k106/k15 2.36/2.36 pt.
  Logs: `d2-scan-r6.log`, `measure5-r6.json`.

## 3. P8 last baseline — MEASURED from PDF span origins / SVG text y

Re-ran `measure_p8baseline.py` (print + web PDFs, edition SVG) myself:

- SVG text y of the `150.` key line: **2328.24 px**.
- PDF span origin y of the `150.` key line: **1746.18 pt** (= 2328.24 × 0.75,
  exact match). All **150** key spans found.
- Lowest key baseline overall: key **116 at 1917.96 pt**, **29.04 pt above**
  the footer rule (1947 pt). No footer intrusion.
- Font minima per page (both PDFs): [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75]; **0 spans below 9.75 pt** in either PDF.
- Identical to the build-9/10 claims. Log + JSON: `measure-p8baseline-r6.*`.

## 4. Full text proofread (read the whole 55,833-byte export, all 8 pages)

All 150 exercises checked against their stems/articles; every answer key
re-verified against the stem (not trusted from the builder). All keys check
out, including: 1.B 2.C 3.A 4.B 5.150 6.法厄同 7.極大期 8.IMAX 9.18 10.2 /
11.A 12.B 13.C 14.A 15.B 16.C 17.短袖 18.14 19.31 20.電話 21.1,000 22.5
23.B 24.A 25.a 26.b 27.c 28.d / 29.A 30.B 31.C 32.A 33.B 34.C 35.15 36.16
37.睡蓮 38.20 39.17 40.500 41.B 42.A 43.a 44.b 45.c 46.d / 47.C 48.A 49.B
50.C 51.B 52.A 53.20 54.6:30 55.9,000 56.領航猿 57.新竹 58.13 59.C 60.B
61.a 62.b 63.c 64.d / 65.A 66.B 67.C 68.B 69.A **70.C** 71.周杰倫 72.窮
73.芙莉蓮 74.900 75.249 **76.2月19日** 77.B 78.C 79.a 80.b 81.c 82.d /
83.A 84.B 85.C 86.A 87.B 88.C 89.A **90.C** 91.C 92.A 93.時間軸 94.31 95.14
96.8 97.四分之一 98.七股 99.18 100.20 / 101.極大期 102.A 103.火流星 104.C
105.漲價 106.B 107.兌換 108.A 109.C 110.封路 111.B 112.金標籤 /
113.A 114.A 115.B 116.A 117.A 118.B 119.A 120.A 121.B 122.C 123.C 124.A
125.C 126.C 127.C **128.C** 129.150 130.法厄同 131.15 132.16 133.四 134.20
135.時間軸 136.14 137.249 138.57 139.C 140.C 141.C 142.A 143.C 144.B 145.A
146.B 147.B 148.A 149.B 150.✓.

Arithmetic spot-checks: 32−17=15 (ex. 23); 40+5=45 (ex. 24); 249+249=498
(ex. 77); 10×5=50 (ex. 78); 9,000+19,000=28,000≈2.8萬 (ex. 49);
500−400=100 (ex. 42); 16→20 = 4 days (ex. 60); 14→20 = 6 days
(ex. 86, 126); 15→16 = 1 day (ex. 41, 84); 劉德華 4+4+4+4+4 = 20場;
P4 six basketball games counted (16/17/19×2/20×2); P6 timeline dots
14/15/16/18/20, none on 17/19; model essay 140 chars total (recounted
independently — `len()` = 140, matching run.py).

Weekdays verified with `date -d` (Asia/Taipei): Dec 14 Mon, 15 Tue, 16 Wed,
17 Thu, 18 Fri, 19 Sat, 20 Sun, 21 Mon, 22 Tue, 24 Thu, 30 Wed, 31 Thu;
Jan 4, 2027 Mon; Feb 19, 2027 Fri; Nov 13, 2026 Fri; Dec 9, 2026 Wed;
Dec 1, 2026 Tue; Dec 12, 2026 Sat; Dec 13, 2026 Sun. Every weekday stated
in the edition matches (e.g. 12月14日週一, 12月15日週二, 12月16日週三,
12月31日週四, 12月30日週三, 12月20日週日, 12月12日週六, 12月18日週五).

P7 quotes: all 8 verified verbatim against this issue's articles
(雙子座流星雨今晚到極大 p.1; 《沙丘》星期二先上，《復聯》星期三接著來
p.3; 臺北馬拉松星期日早上六點半起跑 p.4; 暖冬還沒走，首波冷氣團還沒來
p.2; 劉德華星期五在紅館開唱 p.3; 莫內《睡蓮》來台北了 p.3;
福袋一袋249元，頭獎是台積電股票 p.5; 先看時間軸，再排一週的行程 p.6);
checks.py confirms each exactly 2× (article + P7).

## 5. The build-10 change (Hi-Life 10-share split) — verified in the render

- Para `content56.py:32` is **byte-identical to core build 10** (checked on
  disk): 「登錄序號抽台積電股票1張（2名，約231萬元）及現金1萬元（20名），
  2027年2月19日開獎；開卡立即抽台積電股票10股（300名），當場揭曉。」
  Present in the print PDF text layer and the SVG text runs (no-space join
  across wrapped lines).
- Italian gloss `content56.py:34` carries the split in Italian:
  「Registrando il codice si partecipa all'estrazione di 1 azione TSMC
  (2 vincitori) e di 10.000 dollari in contanti (20 vincitori), estrazione
  il 19 febbraio 2027; aprendo la busta si scopre subito se si sono vinte
  10 azioni TSMC (300 vincitori).」 — verified 1× in the plain PDF text.
- Fiche (lines 123–128) byte-identical to core build 10: 開賣：12月1日，
  一袋249元 / 限量：10萬袋 / 頭獎：台積電股票1張，2名 / **現金獎：1萬元，
  20名** / **二獎：台積電10股，300名，開卡立即抽** /
  **登錄抽開獎：2027年2月19日**. All present in the PDFs (1× each;
  the 二獎 line wraps as 開卡立 / 即抽 on the card, as the builder noted).
- Fiche box measured from the SVG: rect y=1841.6, height **588**
  (bottom 2429.6); fiche baselines 1939.6–2277.8, spacing 61.7; grey para
  last baseline 2414.5 → **bottom padding 15.1**, matching build 9's 14.5.
  Footer baseline 2624.0 — no intrusion.
- Conflation gone: 「及10股」 0×, 「登錄序號可以抽」 0× in both PDFs.
- Unchanged items verified intact: para :33 (序號登錄12月9日到2027年2月17日,
  2027年2月19日開獎) 1×; ex. 70 key C 台積電股票1張; ex. 76 key 2月19日.
- Italian-notes sweep (all `content*.py` + P8 keys, grep for
  azione/estrazione/febbraio/contanti/10.000): only gloss :34 stated the
  mechanism and it is fixed. P7 quote note 「Il primo premio della busta è
  un'azione.」 states no mechanism; P8 key 70 note 「Il primo premio è
  1 azione TSMC.」 correct; P8 key 76 note 「Estrazione delle buste:
  19 febbraio 2027.」 correct (registration draw); grey fiche para
  「Primo premio: 1 azione TSMC (2 vincitori). Estrazione 19 febbraio
  2027.」 names only the top prize + its Feb 19 draw — still true.
  No stale Italian wording remains anywhere.

## 6. Facts re-verified against fresh sources (not trusted from the builder)

- **(a) 10-share split**: WalkerLand 2026-12-04, CTEE 2026-12-03, blocktempo,
  vocus, myhousing all agree — 第一重序號抽獎：台積電股票1張（2名）+
  現金10,000元（20名），登錄至2027年2月17日23:59; 第二重開卡立即抽：
  台積電股票10股（300名），開卡立即揭曉. Draw date confirmed separately:
  applealmond table — 「股票、現金大獎開獎 2027/2/19 15:00」,
  「這兩項大獎都必須在指定期限內完成抽獎序號登錄，並等到 2027 年
  2 月 19 日統一抽出」 (the two registration prizes only; the instant draw
  is at card opening). Edition wording matches exactly.
  Sources: walkerland.com.tw/subject/view/425881,
  ctee.com.tw/news/20261203701918-431401,
  blocktempo.com/hilife-lucky-card-tsmc-stock-lottery-two-winners-tax-odds/,
  applealmond.com/posts/334947.
- **(b) 冬至 Dec 22, 2026, Taiwan**: solstice instant 2026-12-22 04:50
  Taiwan time (20:50 UTC Dec 21), Tuesday — multiple sources
  (uptogo.com.tw, timejones.com seasons pages for Taipei-area cities).
  Edition: 冬至12月22日 1×; 冬至12月21日 0× everywhere.
- **(c) Hi-Life 249元福袋 on sale Dec 1**: applealmond table —
  「249 元羊年福袋已於 12 月 1 日率先開賣，百元發財卡及 3C 福袋的正式活動
  則於 12 月 9 日登場」; 福袋 249元 / 12/1 / 10萬袋; 發財卡 100元 / 12/9.
  Edition: 福袋12月1日開賣 1×; 福袋12月9日開賣 0×.
- **(d) Spoonbill 四分之一**: 2026 census (HKBWS, released Mar 20, 2026):
  global 7,746, Taiwan 4,719, Tainan 2,034 → 2,034 ÷ 7,746 ≈ 26.3% ≈
  one in four. Edition: 四分之一 5× (para, 完成句子 key, fiche, + option C
  in both MCQs); 三分之一 only the 2 distractor options B; `un quarto` 4×,
  `un terzo` 0×. Sources: cms.hkbws.org.hk 2026 census release,
  bird.org.tw/news/5689, tainan.gov.tw.
- **(e) 平安夜滿月 Dec 24**: full moon Dec 24, 2026, 01:28 UTC
  (= 09:28 Taiwan time Dec 24), the biggest/brightest full moon of 2026
  and the closest since January 2018 — Sky at Night, Starwalk, RMG.
  Edition 「平安夜8年最大滿月12月24日」 (8 years ≈ since Jan 2018) 1×.
- **Build-9 corrections not reintroduced**: Bocchi 11月13日起 2× (para +
  fiche), 12月4日起 0× for Bocchi (the 2× 12月4日起 are the DoReMi
  exhibition, a different exhibition, correctly kept); Klook official —
  「Dates: November 13, 2026 to December 13, 2026」, SOGO Kai Tak.
  The same source table corroborates 芙莉蓮 11/24–1/3, DoReMi 12/4–1/3,
  工展會 12/12–1/4, 大館聖誕樹 12/1–1/3. Monet caption
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館
  展出的版本。」 1×; AIC Water Lilies 1906, accession 1933.1157, confirmed
  (AIC catalogue Cat. 44; the Fubon-exhibited version is the Toledo canvas,
  c. 1922 — correctly not the pictured one).

## 7. KIT §5 MCQ key balance — recounted from the live registry

Ran `recount_keys.py` (same runpy loop as `run.py`): 79 MCQs
(單選 67 + 完形單選 12), balance **A 27 / B 25 / C 27** — matches the
builder's claim exactly. Ex. 90 = C, ex. 128 = C, ex. 70 = C,
ex. 76 = 2月19日. The build-9 B→C moves (spoonbill :190 / P8 :49) are
reflected. Log: `recount-r6.log`.

## 8. Visual check — all 8 cards viewed by me

- P1: clean; masthead, lead, sidebars, quiz all in place; no overflow.
- P2: clean; 健康幣 article ends at the bottom of column 1 (no widow
  「了。」); weather box TO-FILL present (see §9, known open item).
- P3: Monet caption correct under the image (2 lines); no overflow/overlap.
- P4: timeline dots 16/17/19/20, no dot on 18; no overflow.
- P5: split para, Italian gloss and fiche all read correctly, including the
  現金獎 line, the 二獎 wrap (開卡立 / 即抽), the 登錄抽開獎 line, and
  the Italian grey para inside the taller box with clean bottom padding;
  ex. 70 stem + options intact, ex. 76 intact; no footer intrusion.
- P6: spoonbill 四分之一 + ex. 90/97 correct; timeline dots 14/15/16/18/20.
- P7: 8 quotes with page refs; B1 expl one line (no lone ".");
  下期預告 冬至12月22日 / 平安夜12月24日 correct; readers'-corner
  disclosure present.
- P8: all 150 keys present, last key well above the footer; model essay
  printed above the keys.

## 9. Adjudications and known opens (NOT issues)

- **`.text.md` export header** (week slug, "production source manuscript
  (build-dir sources)", build source file names, "from the exercise
  registry", "## Page P1" headings): settled — it is the SHARED
  `export_text.py` template, byte-identical in shape in every sibling
  (confirmed: zh-tw-fr header has the same shape), already in all published
  editions. A systemic template observation, NOT a defect for this edition.
  Not rewritten, not blocking.
- **Ex. 71 key 周杰倫**: settled (round-3 ruling, core-inherited) — the
  article says 周杰倫和MrBeast分別稱霸本地榜單; the fill-in key is 周杰倫.
  Not re-litigated.
- **P2 weather box TO-FILL** (Dec 14–20 daily temperatures): known open item
  carried over from builds 6–10; the CWA 1-week forecast is not out until
  ~Dec 13. Present and correctly marked （待補）/ TO-FILL in SVG and text.md.
  Not a defect of this build.
- Spill sweep 162 OBSERVE and freeze-diff 5 added Latin strings are the
  adjudicated non-spill / intended-gloss-rewrap items (§2), not defects.

## 10. Files

- Report (this file): `proofread-round6-independent.md` in the edition dir.
- Scratch evidence:
  `/home/hatch/workspace/goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-it-b10-r6-dec08/`
  (`run-r6.log`, `checks-r6.log`, `freeze-baseline-r6.log`,
  `freeze-diff-b9-b10-r6.log/.json`, `p8-extract-r6.log/.json`,
  `p8-compare-r6.log/.json`, `occlusion-r6.log`, `boxtitle-r6.log`,
  `spill-r6.log`, `d2-scan-r6.log`, `measure5-r6.json`,
  `measure-p8baseline-r6.log/.json`, `recount-r6.log`,
  `print10-r6.txt`, `web10-r6.txt`, `print10-plain-r6.txt`, `src/`).

**Verdict: FINAL — 0 issues.**
