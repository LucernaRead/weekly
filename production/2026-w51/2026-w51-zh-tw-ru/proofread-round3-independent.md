# Proofread round 3 — INDEPENDENT — W51 zh-tw-ru (VOL.8)

- Date: 2026-12-07 ~19:36–20:05 UTC. Proofreader: fresh independent subagent (did NOT build this edition, did NOT do rounds 1–2, did NOT apply the ABSTRACT fix or the cascade).
- Scope: full fresh re-proof of the cascaded edition (core build 7: P5 dates + P3 Monet caption), plus a full SOP §8 round over the whole edition. Nothing taken on the cascade agent's word: both fixes re-verified against fresh sources and, for Monet, against the image itself.
- Method: verified all four artifacts by SHA/size before starting; extracted both PDFs with `pdftotext -layout` and read all 8 pages' visible text end-to-end; viewed all 8 rendered cards (`cards/*.png`); re-ran every gate myself in a scratch copy (`run.py` never run in the edition dir); enlarged `assets/monet.jpg` bottom-right corner and read the signature; re-checked the three P5 dates and the Monet facts against fresh web sources; re-checked weekdays with `date -d` (Asia/Taipei); compared the exercise registry (150 tuples) edition vs core; verified all 150 printed P8 keys against their stems and the article text; measured the P8 last baseline on the rendered card (NOT the flow cursor); compared the abstract against the W50 zh-tw-ru model.
- Artifacts verified (SHA-256, sizes match FIX-LOG.md / WEEKLY-KIT.md §3 exactly):
  print `Lucerna-VOL8-zh-tw-ru.pdf` 12,227,960 B,
  `0fde7e4c2dc8cd5c8f7ba995acbd57cb39a07ddccd40373b0bd2c81d7c8846a8`;
  web `Lucerna-VOL8-zh-tw-ru-web.pdf` 2,337,668 B,
  `fb59d59ce695042d523aa22827d1113b0b033fd4967e46bfcc10b0b719b2162b`;
  `2026-w51-zh-tw-ru.text.md` 65,119 B,
  `212b24658889acd3f950b5299ec8f68ebac851ae5b3a5a55e26a3ded62e46f01`;
  `ABSTRACT.txt` 587 B,
  `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4`.
  Both PDFs 8 pages. Print vs web `pdftotext -layout` byte-identical (116,963 bytes each).
  SVG hashes match KIT §3 on all 8 pages (p1 `fd9bd5dfec8c`, p2 `6023b3c2d055`, p3 `6b0717123c65`, p4 `4cad787bfca9`, p5 `ea2ed7e56f79`, p6 `0dc0939a7537`, p7 `5298862576f3`, p8 `dbc1c7b15f6c`).
- Gate outputs live in
  `hidden_files/w51/scratch-proof-zh-tw-ru-r3-dec07/` (run-r3.log, checks-r3.log, freeze-baseline-r3.log, freeze-diff-r3.json, p8-extract-r3.log, p8-compare-r3.log, occlusion-r3.log, boxtitle-r3.log, spill-r3.log, head-r3.log, reg-edition.json, reg-core.json, ed-print.txt, ed-web.txt, monet-signature-br.png, monet-signature-strip.png).

## 1. Fix verification 1 — P5 three dates: ALL CONFIRMED against fresh sources

Each date was checked in the rendered P5 (article + Russian gloss + 小檔) and against a fresh 2026-12-07 source, not the cascade agent's word.

### (a) Bocchi the Rock! start = Nov 13, 2026 — CONFIRMED
- Rendered P5 prints 「《孤獨搖滾！》動畫展11月13日起在啟德雙子匯」 (article para `content56.py:28`, Russian gloss `content56.py:30` 「выставка «Одинокий рок!» — с 13 ноября」, 動漫展小檔 `content56.py:114` 「孤獨搖滾：11月13日起，啟德雙子匯」); visible on `cards/p5-youth.png`.
- Fresh sources, searched by me today: Klook official listing — "Dates: November 13, 2026 to December 13, 2026", SOGO Kai Tak Store, The Twins (klook.com/en-HK/activity/243263); The Beat Asia — "taking over SOGO Kai Tak Store, The Twins from Nov. 13 to Dec. 13, 2026". Agree.

### (b) Leslie Cheung 「風華70・設計共鳴」 end = Jan 4, 2027 — CONFIRMED
- Rendered P5 prints 「張國榮紀念展「風華70・設計共鳴」展到2027年1月4日」 (article para `content56.py:29`). No Russian gloss mentions this date (core gloss doesn't either — verified). Visible on `cards/p5-youth.png`.
- Fresh source, searched by me today: HKDI official news, 30.10.2026 — "'Leslie・Grace at 70 Exhibition' Extended Until 4 January 2027", "extended until 4 January 2027", opening hours "12 September 2026 to 4 January 2027" (hkdi.edu.hk, news_id=913).

### (c) Hi-Life 2027 lucky bag on-sale = Dec 9, 2026 — CONFIRMED
- Rendered P5 prints 「萊爾富2027羊年福袋12月9日開賣」 (article para `content56.py:32`, Russian gloss `content56.py:34` 「в продаже с 9 декабря」) and 福袋小檔 `content56.py:123` 「開賣：12月9日，一袋249元」. Visible on `cards/p5-youth.png`.
- Fresh sources, searched by me today (multi-party, agreeing): WalkerLand 2026-12-04 — 「12月9日起走進住家附近的萊爾富就能搶先開搶」, activity period 2026/12/09–2027/02/14, 249元福袋 / 100元發財卡; 工商時報 — 「自2026年12月9日起」; marketersgo and myhousing corroborate Dec 9. Dec 9 is the on-sale date for both the 發財卡 and the 福袋.
- Draw date Feb 19, 2027 unchanged: still printed in all four places — para `content56.py:33` 「2027年2月19日開獎」, gloss `content56.py:34` 「розыгрыш — 19 февраля 2027 года」, 福袋小檔 `content56.py:127` 「開獎：2027年2月19日」, ex. 76 stem + P8 key 76 「2月19日」. Evidence chain for the date itself: the official Hi-Life event page (hilife.com.tw, eventid=27redpacket, opened by me today) confirms the activity window 2026/12/09–2027/02/14 and serial-number login until 2027/02/17 23:59, consistent with a Feb 19 draw; `date -d` confirms Feb 19, 2027 is a Friday, matching the official notes image's 「抽獎日 2027/02/19（五）」 as read in the core round-4 report. (Note: the draw date itself lives only inside the official page's images; `browser.open` on the note image returns no extractable text, so I could not re-read that image's pixels this round — the date is unchanged content from the FINAL core, not a changed date, and every consistency check around it passes.)

### Old dates: 0 residual; correct dates kept, not misreported
- `12月13日` in `content56.py`: 0 occurrences. The only `12月13日` in the edition is the WTT final day (`content34.py:160`, correct, different event).
- `12月1日開賣` / `в продаже с 1 декабря`: 0 occurrences. The remaining `12月1日` occurrences are all correct: 健康幣 Dec 1 (`content12.py:126`, match-set description, P8 key 27 note), ex. 16 distractor B (wrong option by design, key C Dec 30), 大館聖誕樹 Dec 1 (`content56.py:29`).
- `12月4日起` in `content56.py`: only DoReMi (`content56.py:28` para + `:113` 小檔), correct and correctly kept distinct from Bocchi's Nov 13.
- 工展會 Dec 12 (`content56.py:29`, `:115`) and 大館 Dec 1–Jan 3 (`content56.py:29`) intact.
- No exercise key or stem asserts any of the three old dates: P5 fill-in ex. 76 keys on `2月19日` (unchanged); the P5 match_set (ex. 79–82) right-side descriptions carry none of the three dates.
- Weekdays re-checked with `date -d` (Asia/Taipei): Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 19 Sat, Dec 20 Sun, Dec 24 Thu, Dec 31 Thu, Nov 13 Fri, Dec 9 Wed, Dec 12 Sat, Dec 4 Fri, Jan 4 2027 Mon, Feb 19 2027 Fri — all as printed.

## 2. Fix verification 2 — Monet caption: CONFIRMED against the image itself

- Rendered P3 prints the new caption under the image (both PDFs and `cards/p3-culture.png` viewed):
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago — Public domain (Wikimedia Commons)"
  (`content34.py:96-97`). Fits under the Monet image; 雙片小檔 box intact.
- **Signature check against the image itself:** I enlarged the bottom-right corner of `assets/monet.jpg` (1000×961) 4× (`monet-signature-br.png`, `monet-signature-strip.png`). The inscription reads clearly **"Claude Monet 1906"**. The pictured work IS the Art Institute of Chicago's 1906 Water Lilies.
- Fresh AIC record (artic.edu/artworks/16568, searched by me today): *Water Lilies*, 1906, oil on canvas, **89.9 × 94.1 cm**, ref **1933.1157**, "Inscribed lower right: Claude Monet 1906", CC0, on view Gallery 243.
- Exhibited work is the Toledo c. 1922 canvas: fresh Toledo eMuseum record (emuseum.toledomuseum.org/objects/54776, searched by me today) — *Water Lilies*, about 1922, **200.7 × 213.4 cm**, object **1981.54**, on loan; anthology-art.org confirms the Fubon show Dec 12, 2026–Apr 13, 2027, 57 works / 53 artists, "Monet's Water Lilies of about 1922, 200.7 cm high and 213.4 cm wide". The caption's distinction (pictured ≠ exhibited) is correct on every point.
- Old string 「真跡正在富邦美術館展出」: **0 hits** in the print PDF text layer, 0 in the web PDF, 0 in `.text.md` (newline-stripped check), 0 in `svg/`. The only occurrences in the edition directory are in `FIX-LOG.md`, quoting the old caption as the documented before-state of the fix — a fix log, not reader-facing content. Not counted as residual.
- Ex. 66 note 「«Кувшинки» Моне — в музее Фубон.」 (`content34.py:66`, P3 key 37 note and P8 key 37 note) is still present and still TRUE: the Toledo *Water Lilies* IS exhibited at Fubon — the note refers to the exhibition, not the pictured canvas. No conflict with the new caption. The P3 「你呢？」 box (「莫內《睡蓮》真跡，你想去看嗎？」) and the Monet 小檔 are untouched and consistent.

## 3. Gates — all re-run by me, all green

| Gate | Result (this round, my own run) |
|---|---|
| `run.py` (scratch copy) | TOTAL 150 (A2 44 / B1 74 / B2 32; P1 10, P2 18, P3 18, P4 18, P5 18, P6 18, P7 12, P8 38; 單選 67 / 完成句子 54 / 配對 16 / 完形單選 12 / 寫作 1); 0 FLOW OVERFLOW / HEAD TOO WIDE; flow ends identical to KIT §3 (P5-main 2259/2560, P3-main 2357/2560, P8-keys 2372/2560, MODEL 140 chars) |
| `checks.py` | PASS — SIMP_ONLY_HITS [], chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `freeze.py baseline` | 8/8 SVGs byte-identical (scratch rebuild = shipped edition SVGs; core SVGs re-hashed unchanged) |
| `freeze.py diff --strict-cjk` vs core build 7 | rc=0, added CJK 0 on all 8 pages. Added Latin strings 136 total (vs 134 in round 2): the +2 are the new Monet credit line, which wraps to 2 lines in the ru edition ("…Art Institute of" / "Chicago — Public domain…") but 1 line in the latin core — same text, a wrapping artifact, not a content difference. All other added Latin strings are Russian-furniture lines containing brand names (IMAX, LINE, Facebook, TPBL, HBL, WTT, ETtoday, Spotify, MrBeast, TSMC) |
| `p8.py extract` | 150/150 |
| `p8.py compare` vs core | CLEAN (missing=[], extra_count=0, keydiff=[]) |
| `occlusion_audit.py` | selftest OK, 0 flags |
| `boxtitle_check.py` | 49 titles, 762 body lines, 0 DEFECT, 0 OBSERVE |
| `spill_sweep.py` | 42 boxes, 168 candidates, 0 SPILL (168 OBSERVE, same count as build 4) |
| `head_check.py` on run log | PASS, 0 defects |
| Print/web `pdftotext -layout` | byte-identical, 116,963 bytes each |
| Registry edition vs core | 150/150 tuples (n, page, level, type, key) identical, 0 diffs; MCQ balance A 27 / B 27 / C 25; ex. 71 key 周杰倫, ex. 114 key A, ex. 134 key 20 |
| Font minima (PyMuPDF, print PDF) | per-page [12.0, 11.62, 11.62, 11.62, 11.62, 12.75, 11.62, 9.75] pt — exactly KIT §3; 0 spans below 9.75 pt |

Method note: dumping the registry by importing the content modules re-saves the SVGs deterministically in place (edition SVGs at 19:42 UTC, core SVGs at 19:43 UTC). I re-verified hashes afterwards: edition SVGs still match KIT §3 exactly, core SVGs still match core KIT build-7 hashes exactly — byte-identical, mtime-only change, no content touched. No `.py` build source edited, no render lock touched, no commit/push.

## 4. Full text read + all 150 keys re-verified

Read the whole print text end-to-end (all 8 pages) and checked every printed P8 key against its stem and the article. All 150 keys correct; arithmetic re-checked by hand:

- P1: ex. 1 B (22:00), 2 C (150), 3 A (Dec 15), 4 B (Dec 16), 5 150, 6 法厄同, 7 極大期, 8 IMAX, 9 18, 10 2 (02:00). ✓
- P2: ex. 11 A (31–32°C), 12 B (14°C), 13 C (Dec 31), 14 A, 15 B (1,000), 16 C (Dec 30), 17 短袖, 18 14, 19 31, 20 電話, 21 1,000, 22 5, 23 B (32−17=15), 24 A (40+5=45), 25–28 a/b/c/d. ✓
- P3: ex. 29 A, 30 B, 31 C, 32 A (57), 33 B (20), 34 C (Dec 14), 35 15, 36 16, 37 睡蓮, 38 20, 39 17, 40 500, 41 B (Dec 15→16 = 1 day), 42 A (500−400=100), 43–46 a/b/c/d. ✓
- P4: ex. 47 C (Dec 20), 48 A (06:30), 49 B (2.8萬 = 9,000+19,000), 50 C (4勝0敗), 51 B (新竹), 52 A (啟德體藝館), 53 20, 54 6:30, 55 9,000, 56 領航猿, 57 新竹, 58 13, 59 C (Dec 19: 2 matches + breakfast run = 3), 60 B (Dec 16→20 = 4 days), 61–64 a/b/c/d. ✓
- P5: ex. 65 A (Dec 2–3), 66 B (60,000+), 67 C (Frieren at CTMA Centre), 68 B (10元), 69 A (249), 70 C (TSMC 1張), 71 周杰倫, 72 窮, 73 芙莉蓮, 74 900, 75 249, 76 2月19日, 77 B (249+249=498), 78 C (10×5=50), 79–82 a/b/c/d. ✓
- P6: ex. 83 A (Dec 14 earliest), 84 B (1 day), 85 C (marathon latest), 86 A (6 days), 87 B (31–32), 88 C (14°C), 89 A (Dec 8), 90 B (三分之一), 91 C (七股、學甲), 92 A (先看時間軸), 93 時間軸, 94 31, 95 14, 96 8, 97 三分之一, 98 七股, 99 18, 100 20. ✓
- P7: ex. 101 極大期, 102 A (3200法厄同), 103 火流星, 104 C (肉眼), 105 漲價, 106 B (249), 107 兌換, 108 A (Dec 31), 109 C (06:30), 110 封路, 111 B (9,000), 112 金標籤. Error clinic's three corrections are all true (peak at 22:00 not daytime; 50嵐 north only; marathon Dec 20 not 19). The 8 quotes of the week are verbatim from the articles (checked each against its page: P1 meteor peak, P3 Dune/Avengers + Andy Lau + Monet, P4 marathon, P5 lucky bag, P2 warm winter, P6 timeline). Readers' corner prints the editor's example letter (labelled 編輯範例) + the deferral disclosure, with the Russian note "Пример редакции, а не настоящее письмо. Обещание переносится на VOL.9." ✓
- P8: A 113 A / 114 A / 115 B / 116 A / 117 A / 118 B; B 119 A / 120 A / 121 B / 122 C / 123 C / 124 A / 125 C / 126 C / 127 C / 128 B; C 129–138 as listed in §3 keys; D 139 C / 140 C / 141 C / 142 A / 143 C; E 144 B / 145 A / 146 B / 147 B / 148 A / 149 B; F 150 model 140 chars (recomputed by run.py). ✓
- No internal labels on reader-facing pages: only the sanctioned P2 weather-box TO-FILL (see §6) and its （待補） title. No "SOP"/"proofread"/"cover"/week-code text in the print layer.

## 5. P8 last baseline — measured on the rendered card, NOT the flow cursor

- SVG: last key-text baseline is key 115 at y=2557.28 (the lowest keys-block baseline; key 150 sits at 2356.8 in its column). Matches the cascade's 2557.28 exactly.
- Rendered card `cards/p8-test.png` (1950×2700): lowest ink row in the 2300–2580 zone is **2559**; **no ink at all in rows 2561–2596** (clear gap to the footer rule at 2596; footer ink starts at 2610). Inside the 2560 guide, tight (1 px ink margin) but pre-existing and unchanged: `p8-test.svg` is byte-identical to build 4, so this is not a regression from the cascade.

## 6. Cards — all 8 viewed

- P1: masthead, badge, headline, rail boxes, quiz — clean, no overflow/overlap.
- P2: weather TO-FILL box present as-is (Chinese title 「本週天氣　Погода（待補）」 + English paragraph "No cold air mass yet as of Dec 7… TO-FILL after the CWA weekly forecast."); rain photo + caption; 你呢？ box; 事實框 — clean. (The article's last line "珍珠紅茶中" continues at the top of the next column — normal cross-column flow, text layer complete.)
- P3: new Monet caption + credit fit under the image; 雙片小檔 / 莫內展小檔 / 演唱會小檔 boxes intact; match_set fit — clean.
- P4: timeline chart clear of the 本週賽程 box; 馬拉松詞卡; basketball photo + caption — clean.
- P5: all three new dates + both Russian glosses + both 小檔 entries correct (動漫展小檔: 孤獨搖滾 11月13日起; 福袋小檔: 開賣 12月9日, 開獎 2027年2月19日); DoReMi / 工展會 / 開獎 dates intact; harbour photo — clean.
- P6: timeline caption + 數字一覽 + 看流星雨三問 boxes — clean.
- P7: three columns + error clinic + readers' corner + quotes + VOL.9 preview — clean.
- P8: sections A–F + writing strip + all 150 keys, footer clear — clean.

## 7. Identity, abstract, TO-FILL

- Target identity: `freeze.py diff --strict-cjk` added CJK 0; captions stay in Chinese per the W50 precedent; explanation layer fully Russian (bands, heads, box titles, keys header, footers, badge 「繁體中文正文　Объяснения на русском」, `Страница N из 8`).
- `ABSTRACT.txt` is Russian, 587 bytes, one line, 0 ASCII double quotes, practice framing ("150 упражнений от A2 до B2, с объяснениями на русском"), topics match the edition (Geminids, Dune 3 vs Avengers 5, Taipei Marathon, Monet in Taipei, Hong Kong concert season, Taichung Christmas carnival), dates "14–20 декабря 2026 года" match the issue. Structure mirrors the W50 zh-tw-ru Russian abstract (compared side by side).
- TO-FILL ×1 (P2 weather box) retained exactly as in the core — no invented temperatures.
- No commit, no push, no edition file edited (this report file itself is the only file I wrote into the edition dir, per task).

**Verdict: FINAL — 0 issues.**
