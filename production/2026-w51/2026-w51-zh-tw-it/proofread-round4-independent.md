# Independent Proofread — Round 4 — 2026-w51-zh-tw-it, build 9

- **Edition:** `2026-w51-zh-tw-it` (Traditional Chinese readers, Italian target)
- **Build:** 9 — build 8 + the Hi-Life + spoonbill cascade fixes. Build 8 fixed the 5 D2
  junctions and 冬至 (12月22日). Published build 6 is DIRTY (wrong Bocchi/Monet dates,
  pre-core-fix render); build 9 is the correction candidate.
- **Date:** 2026-12-08
- **Proofreader:** independent (did not build or fix this edition). Every check below was
  re-run from scratch in this session; nothing is taken on the builder's word. The builder's
  own round-4 self-proofread is `proofread-round4.md`; this report is the independent round.
- **Method notes:** PDF text (`pdftotext`) is authoritative over the `.text.md` export,
  which wraps CJK dates across lines — date greps on the text.md use `tr -d '\n'`.
  SVG text is split into runs, so SVG greps strip tags first. Nothing in the edition was
  modified; no commit / push / lint / Discord.

## 1. Identity — SHAs and sizes

Edition dir: `production/2026-w51/2026-w51-zh-tw-it/`

| File | Size (B) | SHA-256 | Match |
|---|---|---|---|
| `Lucerna-VOL8-zh-tw-it.pdf` (print) | 12,095,896 | `902f258737f3cd27cf89fd02fa5f2c153316759e8fd1594fe719f9f1f24af469` | ✓ brief |
| `Lucerna-VOL8-zh-tw-it-web.pdf` (web) | 2,202,496 | `fc8313bacd17b5a49e1e0e1f9cb12fb7bc6eaca579b95ea7c62cfd35a745ae91` | ✓ brief |
| `2026-w51-zh-tw-it.text.md` | 55,549 | `5f0b9e1e2db2fb722e1cdc6335483e4eb651f27c50fc4d6e9d1c46ff1e3dc50c` | ✓ brief |
| `ABSTRACT.txt` | 342 | `052d3699844296b4c2891dd284c2ca5f38ac52c4db269d6feb7dd1ce2e125638` | ✓ unchanged |

SVG hashes (this session, `sha256sum svg/*.svg`):

| Page | Build 9 SHA-256 | vs build 8 |
|---|---|---|
| p1-front | `9a4e9693353b68504c0e401387cad9357803739ade91540311cdb26afeb897ab` | byte-identical |
| p2-life | `4186470e2dc8448091a8b2eedc478eeb95ab96162f0b7ffe86b5e06e49c977a0` | byte-identical |
| p3-culture | `38cb273062016118e22898ad61df0a5c42312262f5870a8593e355db93238eb2` | byte-identical |
| p4-sport | `d729ad3316b4a28c3c67b35d6c663fcdc5c8a84f15840517a4be3210bd509ea8` | byte-identical |
| p5-youth | `6d7ca7ff7cf9e571c8736ee5e9d7d2654c01ddc14d68c80176893bb2b324c4d1` | changed (build 8 `b0359270…`) |
| p6-deep | `18e769885e9fbf1f4d1f7eb13fd6964154bd6c92a93152debf608bce8ec2db80` | changed (build 8 `00b633d5…`) |
| p7-lang | `83b5512dd7319642935ad9ffc3da7437f086156928005777b13020ebb14cf2ea` | byte-identical |
| p8-test | `3836f2f20513371a00df261ba7874f3e90fda848675944a6edf8b8d1af73c619` | changed (build 8 `5afbfd87…`) |

Exactly as required: only p5, p6, p8 changed vs build 8; p1–p4, p7 byte-identical
(build-8 recorded hashes in the builder's cascade scratch `build8-hashes.txt`).

## 2. The two build-9 fixes

### 2.1 Hi-Life 福袋 — 12月1日開賣 (was 12月9日)

Source (`content56.py`):

- `:32` article para: "萊爾富2027羊年福袋12月1日開賣"
- `:34` Italian gloss: "sono in vendita dal 1° dicembre"
- `:123` 福袋小檔 fiche: "開賣：12月1日，一袋249元"
- `:33` registration untouched: "序號登錄12月9日到2027年2月17日，2027年2月19日開獎"

Counts (joined text.md, both PDF text layers, tag-stripped SVGs):

- "12月1日開賣" 1×; "12月9日開賣" 0× in text.md and both PDFs.
- Tag-stripped p5 SVG: "12月1日開賣" 1×, "開賣：12月1日" 1×.
- The only two remaining "12月9日" in the PDFs are different, correct facts:
  registration (above) and the WTT Hong Kong finals Dec 9–13 (`content34.py:160`).

Fresh-checked 2026-12-08 (CTEE 2026-12-03; applealmond.com): 福袋 249元,
12月1日開賣，限量10萬袋；發財卡 100元 12月9日；登錄 12月9日 00:00–2027年2月17日
23:59；開獎 2027年2月19日 15:00；頭獎 TSMC 1張 (1,000股) 2名 — "以台積電3日股價
2,315元計算，每張市值逾231萬元", so the edition's "約231萬元" is exact; 10股 300名.
The edition's split (sale Dec 1 / registration Dec 9 / draw Feb 19) matches the source.

### 2.2 Spoonbill 黑面琵鷺 — 四分之一 (was 三分之一), all 6 locations

Source:

| # | Location | File:line | Content |
|---|---|---|---|
| 1 | article para | `content56.py:147` | 全球約四分之一 |
| 2 | Italian gloss | `content56.py:149` | "Circa un quarto…" |
| 3 | P6 B2 單選 key B→C (ex. 90) | `content56.py:190` | key C, options A.二分之一 / B.三分之一 / C.四分之一 |
| 4 | P6 B2 完成句子 key | `content56.py:210` | 四分之一 |
| 5 | fiche | `content56.py:231` | "黑琵：全球約四分之一在台南過冬" |
| 6 | P8 B2 單選 key B→C (ex. 128) | `content8.py:49` | key C |

Counts (joined text.md, both PDF text layers, tag-stripped SVGs):

- "四分之一" 5× (para, p6 MCQ option C, fiche, p8 stem option C, p8 key 97).
- "三分之一" exactly 2× — the two MCQ distractor option Bs (p6 + p8), correct as distractors.
- "un quarto" 4× (p6 gloss + 3 p8 notes); "un terzo" 0×.
- Tag-stripped SVGs: p6 四分之一 3× / 三分之一 1× / un quarto 1×;
  p8 四分之一 2× / 三分之一 1× / un quarto 3×.

Fresh-checked 2026-12-08 (Hong Kong Bird Watching Society census, released
2026-03-20): global 7,746, Taiwan 4,719 (60.9%, record), Tainan 2,034;
2,034 ÷ 7,746 ≈ 26.3% ≈ 四分之一. The 1/3 figure was the superseded 2025 census
(7,081 global). The fix is correct.

### 2.3 冬至 intact; build-6 dirty items gone

- 冬至12月22日 1×, 12月21日 0×, 平安夜12月24日 1× (`content7.py:141`;
  tag-stripped p7 SVG: 冬至12月22日 1×). Fresh-checked: CWA — 冬至 2026-12-22
  04:50 Taiwan time; 滿月 12/24 09:28, 地月距離 356,738 km, "2018年以來最大滿月"
  (CNA via travel.taipei, 2026-12-03) — the edition's "平安夜8年最大滿月" is verbatim
  correct. (One immigration-news item says "12月21日為冬至" — that is the UTC date;
  CWA is explicit for Taiwan time, Dec 22.)
- Bocchi 11月13日 2× (para + fiche), DoReMi 12月4日起 2× — correct per core
  build 9. Monet caption reads "莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。
  圖中這幅並非富邦美術館展出的版本。" — correct: the Fubon-exhibited Water Lilies
  is the c. 1922 Toledo canvas (~2 m); the pictured canvas is the Art Institute of
  Chicago 1906. Exhibition "現代藝術百年：莫內到馬諦斯—托雷多美術館珍藏展 II",
  Fubon Art Museum, 2026-12-12–2027-04-13, 57 works, 53 artists, Toledo Museum of
  Art; 預售400 / 全票500; Van Gogh 《麥田與收割者》, Picasso 《戴黑帽的女子》 present.

### 2.4 D2 junctions — build-8 fixes still hold (true ink gaps re-measured)

Re-measured with fitz from the PDF span origins (my `ind-measure5.json`,
byte-identical to the builder's `measure5-build9.json`):

| Junction | Gap |
|---|---|
| P5 gloss La Fiera \| gong | **3.39 pt** |
| P8 k56 | **2.34 pt** |
| P8 k112 | **2.41 pt** |
| P8 k114 | **2.41 pt** |
| P8 k148 | **2.37 pt** |
| controls k106 / k15 | 2.36 / 2.36 pt |

Whole-edition D2 scan (my `d2v2-print.json` / `d2v2-web.json`, byte-identical to the
builder's): print AND web **1,374 adjacencies, 814 NOSPACE, 560 UNMATCHED, 0 SPACE**.
UNMATCHED non-letter max gap 0.07 pt. The 19 UNMATCHED letter-junctions are the same
NOSPACE-intended brand names as build 8: 不在IMAX放映， 台灣IMAX廳， LINE倒數／帳號／
App裡， Threads上／發文， PTT電影板， 和YouTube, MrBeast分別， ETtoday全站／熱門，
小魔女DoReMi ×2, LINE刪帳號.

## 3. Gates — all re-run from scratch, all green

- **`run.py`**: RC=0, **TOTAL 150**, zero warnings; log byte-identical to the builder's
  `build9-run.log`. Flow ends identical to build 8 (P1-lead 1640, P1-quiz 2130,
  P2-main 1763, P3-main 2357, P4-main 915, P4-ex 1919, P5-main 2259, P6-main 431,
  P6-ex 1966, P7-a2 1411, P7-b1 1517, P7-b2 1520, P8-ex 856, P8-keys 2344; MODEL
  chars 140). Levels A2 44 / B1 74 / B2 32; by page 10/18/18/18/18/18/12/38; by
  type 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1. Re-running run.py
  reproduced the SVGs byte-identical (`svg-sha-after-run.txt` diffs clean).
- **`checks.py`**: RC=0, **PASS** (8 quotes exactly 2×, SIMP_ONLY_HITS [],
  chart dots P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5,
  977.0, 1371.5]`).
- **`freeze.py` baseline**: **8/8 SVGs byte-identical** on re-run
  (`ind-freeze-baseline.log`). (Note: a first attempt passing the core-zh-tw SVGs
  as `--core-svg` gave 0/8 — expected, the edition is a fan-out, not the core; the
  correct invocation `--build <edition> --core-svg <edition>/svg` gives 8/8. Not a
  failure.)
- **`freeze.py` diff vs core build 9** (`--strict-cjk`): RC=1 as adjudicated;
  TOTAL added CJK 32; per-page +/− strings p1 +38/−65, p2 +60/−104, p3 +83/−112,
  p4 +68/−102, p5 +80/−125, p6 +38/−49, p7 +180/−125, p8 +277/−758 —
  byte-identical to builds 6/7/8 (same adjudicated set: 義／利／語／勇／士 + 大 net
  artefact). No new CJK character.
- **`freeze.py` diff build-8 → build-9** (build-8 SVGs reconstructed as core-svg):
  p1/p2/p3/p4/p7 0 changed strings; p5 +3/−3, p6 +4/−4, p8 +4/−4 (multiset level).
  p5 shows the two digit swaps ('1'×2 added / '9'×2 removed) + gloss line; p6/p8
  match the builder's string list (keys 90 + 128 B→C with "Circa un terzo"→
  "Circa un quarto", same two notes in the keys list, 完成句子 key 三分之一→四分之一).
  (Do NOT diff against `freeze-baseline-b8/svg` in the build-8 scratch — it is a
  CORE build-7 reproduction, not edition build 8.)
- **`p8.py` extract**: 150/150 noted. **`p8.py` compare vs core build 9 p8:
  CLEAN, missing=[], extra_count=0, keydiff=[]**, RC=0.
- **`occlusion_audit.py svg`**: selftest OK, **0 flags**.
- **`boxtitle_check.py`**: 49 titles, 818 body lines, **0 DEFECT, 0 OBSERVE**.
- **`spill_sweep.py`**: **0 SPILL, 158 OBSERVE** (same adjudicated set as build 8).
- **Print vs web** `pdftotext -layout`: byte-identical, 111,660 bytes each (`cmp`
  identical). Font minima both PDFs [12.0, 11.62, 11.62, 11.62, 11.62, 12.75,
  11.62, 9.75]; 0 spans below 9.75 pt.
- **P8 last baseline MEASURED** from PDF span origins (my
  `ind-measure-p8baseline.json`, identical to the builder's): SVG text y = 2328.24 px
  (key 150 line), PDF span origin 1746.18 pt (exact ×0.75), all 150 key spans found;
  lowest key baseline key 116 at **1917.96 pt, 29.04 pt above footer rule (1947 pt)**.

## 4. Full end-to-end read

### 4.1 150 keys vs registry

Registry extracted in source order: 133 `ex()` calls + 16 配對 items via
`match_set()` + 1 寫作 item via `reg_ex` at `content8.py:118` = 150. Printed keys
from `p8.py extract` match the registry for 149/150; the only difference is #150,
the open writing item: registry key "(開放題，範文如下)" vs printed "✓" — by design
("150. ✓ Tema aperto: il modello è stampato sopra, 140 caratteri."; model text
printed above on P8). Level/type counters match run.py exactly.

All 150 keys were checked against their article facts during the read (stems,
options, notes): all correct. One adjudicated ambiguity is recorded in §5, not
counted as an issue.

### 4.2 Arithmetic — all verified

32−17=15; 40+5=45; 500−400=100; 249+249=498; 10×5=50; 9,000+19,000=28,000 (≈2.8萬);
12/15→16 = 1 day; 12/14→15 = 1; 12/14→20 = 6; 12/16→20 = 4; 劉德華 4+4+4+4+4 = 20場;
12/19 activities = 3 (勇士–領航猿， 國王–海神， 耶誕早餐跑）.

### 4.3 Weekday pairs — verified with `date -d`, TZ=Asia/Taipei

12/14 Mon, 12/15 Tue, 12/16 Wed, 12/17 Thu, 12/18 Fri, 12/19 Sat, 12/20 Sun,
12/12 Sat, 12/30 Wed, 12/31 Thu — all match the edition. Bare weekday claims also
consistent: 沙丘星期二 12/15, 復聯星期三 12/16, 劉德華星期五 12/18, 馬拉松星期日
12/20, 台中耶誕星期一 12/14.

### 4.4 Facts fresh-checked against 2026-12-08 sources

- **Geminids** (Taipei Astronomical Museum; CWA): peak 12/14 (Mon) ~22:00, ZHR 150,
  moon ~21:30 west-set, radiant near zenith ~02:00 Dec 15, parent 3200 Phaethon,
  medium speed, bright fireballs, one of the three major annual showers. CWA peak
  12/14 13:44 UTC = 21:44 Taipei. ✓
- **Dune / Avengers**: both open North America Fri 2026-12-18; Taiwan Dune 12/15,
  Avengers 12/16; Villeneuve "deeply disappointed"; Dune US IMAX exclusivity,
  Avengers Disney "INFINITY VISION", first Avengers film not in IMAX; Taiwan title
  《復仇者聯盟：末日崛起》. ✓
- **Taipei Marathon**: Sun 2026-12-20, 06:30, City Hall Plaza → Taipei Stadium
  (half: Nanjing E. Rd), caps 9,000 full / 19,000 half, ~28,000 total, World
  Athletics Gold Label since 2024; bib pickup Dec 17–19 at Flower Expo (花博爭艷館）. ✓
- **LINE** (LINE Taiwan official blog via BusinessNext 2026-12-04 / Manager Today /
  Wealth): "LINE台灣官方9月4日公告" — exact; Facebook-only accounts without a
  phone number must bind by 2026-12-31 23:59 Taiwan time or be deleted; stickers,
  tokens, purchases, chat history unrecoverable; one phone per account; bind inside
  the LINE App only, "設定電話號碼不需要透過任何外部網頁認證" — the edition's
  "不要點外部連結" and "一組電話只能綁一個帳號" are exact. ✓
- **50嵐 / 健康幣** (CTEE 2026-12-04; MOHW 2026-12-01): 50嵐北區 12/30起漲價，
  多數品項漲5元； current prices 純茶中杯35元 / 珍珠紅茶中杯40元 / 波霸奶茶中杯50元.
  健康幣： 12/1起兌換， 滿1,000幣， 截至11/27 約96萬人參加 / 約29.9萬人達門檻，
  超過1.5萬處合作通路. ✓
- **Tea-shop price hikes** (ETtoday via PTT; marketersgo; The Taiwan Table
  2026-11-09): 得正 "今年9月起也調整價格，11款飲品調漲"; 春水堂 11月1日起，
  超過8成品項， 平均約12%, 珍珠奶茶中杯200元， 御品牛肉麵315元； 茶湯會 11月1日
  起， 冬季薑汁系列最高調漲15元. The edition's "得正9月、茶湯會11月、春水堂11月
  都已經漲過了" is exact. ✓
- **HK exhibitions** (U Lifestyle Dec guide; GNN): 芙莉蓮 11/24–2027-01-03
  旺角創興廣場 5大展區； DoReMi 25週年 12/4–2027-01-03 same venue; Bocchi 11/13
  啟德雙子匯 (SOGO); 工展會 12/12–2027-01-04 維園， 逾900攤， 門票10元； 大館 12米
  聖誕樹 12/1–2027-01-03. 張國榮「風華70・設計共鳴」: HKDI, extended to
  2027-01-04 (opened 2026-09-12). ✓
- **WTT Finals 2026**: Dec 9–13, Kai Tak Arena, season-ending; finals day Dec 13. ✓
- **劉德華 About Life**: Hong Kong Coliseum, 2026-12-18–2027-01-10, 20場
  (18–21, 23–26, 28–31 Dec; 2–5, 7–10 Jan), starts Dec 18 (Friday). ✓
- **張杰 / 陳奕迅 / MIRROR** (gigista; U Lifestyle): 張杰 Dec 20 Kai Tak Stadium.
  陳奕迅《Recording Sessions with Mr. Eason Chan》 26場， 2026-12-12–2027-02-20,
  香港演藝學院歌劇院， 每晚8時. MIRROR《12 AS 1》LIVE 2026, 14場，
  12/11–13, 15–21, 23–26, AsiaWorld-Arena, 20:15 (Dec 24 21:30), MIRO專場 12/18
  + 12/23. ✓
- **Spotify Wrapped / YouTube Recap** (droidfeats; hot.bigpocket.tw 2026-12-03):
  YouTube Recap Dec 1, Spotify Wrapped Dec 2, "12月2日至3日陸續全面上線"; 周杰倫
  most popular singer, MrBeast top Taiwan creator. ✓
- **台中耶誕嘉年華** (imreadygo; picnicstory; 486word): 2026/12/14–2027/01/03,
  舊台中火車站／綠川／柳川， 17公尺主燈「童話奇想曲」, 每天 17:30–22:00. ✓
- **德國耶誕市集桃園** (German Trade Office Taipei, taiwan.ahk.de; CTEE):
  12/18–20, 桃園藝文廣場 中正路1188號， 73攤位 including 15桃園在地，
  Fri/Sat 11:00–20:00, Sun 11:00–19:00. ✓
- **HBL** (高中體總 via basketball.biji.co; kikinote): 男子組複賽 12/14–20,
  女子組預賽第二階段 12/19–27, both at 新竹縣立體育館. ✓
- **Basketball schedule** (Sportradar; TSNA 2026-12-02): 勇士–領航猿 Dec 19 17:00
  (1:00 AM PST = 17:00 Taiwan) and 勇士–獵鷹 (TSG Ghosthawks) Dec 20 17:00 — exact;
  勇士開季4連勝 (93–75 vs 領航猿， Dec 2); 國王–攻城獅 (Lioneers) listed Dec 19
  22:30 PST = Dec 20 14:30 Taiwan, matching the edition's 12/20 國王–攻城獅.
  12/16 勇士–洋基工程 19:00 (和平籃球館） and 12/17 特攻–戰神（新莊） are the
  week's EASL/TPBL fixtures per the same schedule set. ✓
- **藍莓實測文** (cava.tw; 4gtv/CTWANT; ETtoday as source): Threads user ate a fistful
  of blueberries every morning for a month, conclusion "變得超窮的啦！", "貼文吸引
  超過6萬人按讚" — the edition's "超過6萬讚" is exact. (See §5 on the "ETtoday熱門
  第1名" wording.)

### 4.5 Rendered cards — all 8 viewed in full

`cards/p1-front.png` … `cards/p8-test.png`: clean, no overflow / overlap / widow.
P2 "了。" ends in column 1 (build-6 fix holds); P7 B1 explanation one line (no lone
"."); P5 Hi-Life 12月1日 visible in article + 福袋小檔， gloss "sono in vendita
dal 1° dicembre" wraps correctly; P6 spoonbill 四分之一 in article / fiche /
數字一覽， ex. 90 shows A.二分之一 / B.三分之一 / C.四分之一； P7 下期預告 冬至
12月22日； P8 keys 1–150 all visible, key 128 "C — Circa un quarto…", key 90 C,
key 97 四分之一， 150 ✓.

## 5. Observations recorded — NOT defects

1. **`.text.md` export header** (week slug, "production source manuscript",
   "## Page P1" headings) is the SHARED export template, byte-identical in every
   sibling — a systemic observation, not a defect. The core build-9 H1 double-hash
   fix was NOT applied to this edition's text.md header — per brief (template),
   not a defect. Does not block the verdict.
2. **Ex. 71 key 周杰倫**: the article names both 周杰倫 and MrBeast; per KIT this
   ambiguity was adjudicated NOT a defect by a prior round-3 proofreader (changing
   it would break the core-vs-edition p8 compare). Recorded, not counted.
3. **P2 weather box TO-FILL**: exactly 1 TO-FILL in the edition
   (`2026-w51-zh-tw-it.text.md:1442`, "dicembre: TO-FILL dopo le previsioni" —
   Dec 14–20 daily temperatures). Pre-existing, owned by the fill-number round,
   out of scope for this proofread. Not a defect.
4. **藍莓 "ETtoday熱門第1名"**: the >60k likes and the ETtoday sourcing are verified
   (§4.4); the "#1" slot is the edition's characterisation of that ETtoday piece's
   prominence on a transient hot list and is not re-verifiable post-hoc from search.
   The underlying facts are correct; not a defect.

## 6. Scratch evidence

Independent re-runs and extracts are in
`goals/lucernaread-social-media-operations/hidden_files/w51/scratch-proof-zh-tw-it-r4-dec08/`:
`svg-sha-ind.txt`, `svg-sha-after-run.txt`, `print9.txt`, `web9.txt`, `ind-run.log`,
`ind-checks.log`, `ind-freeze-baseline.log`, `ind-freeze-diff-core.log` + `.json`,
`ind-freeze-diff-b8.log` + `.json`, `ind-p8-extract.log` + `.json`,
`ind-p8-compare.log` + `.json`, `ind-occlusion.log`, `ind-boxtitle.log`,
`ind-spill.log`, `ind-measure5.log` + `.json`, `ind-measure-p8baseline.log` + `.json`,
`ind-d2-scan.log`, `d2v2-print.json`, `d2v2-web.json`, `ind-registry-full.txt`.

**Verdict: FINAL — 0 issues.**
