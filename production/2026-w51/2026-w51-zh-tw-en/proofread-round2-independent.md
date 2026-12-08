# Independent proofread round 2 — W51 zh-tw-en (VOL.8)

- Date: 2026-12-07. Proofreader: independent subagent (did NOT build this
  edition, did NOT do the cascade fix, did NOT do proofread round 1).
- Method: verified both PDFs by SHA before starting; extracted both PDFs
  with pdftotext and read all 8 pages' visible text end-to-end; viewed all
  8 rendered cards (`cards/*.png`) visually; verified ALL 150 printed keys
  against their stems and the article text; re-ran every gate myself
  (run.py in a scratch copy only, never in the edition dir; checks.py,
  freeze baseline + diff, p8 extract + compare, occlusion audit,
  boxtitle, spill sweep); re-checked the two cascaded fixes against FRESH
  web sources (not the cascade agent's notes, not the trend pool) and, for
  Monet, against the image itself at 4x enlargement; re-checked weekdays
  with `date -d`; read the full core-vs-edition source diff of all five
  `content*.py` files line by line. No edition source was edited. No
  commit, no push, no render lock touched.
- Reference: W51 core-zh-tw FINAL (independent proofread round 4, 0
  issues) and W50 zh-tw-en (same fan-out conventions: English explanation
  layer, 「英語講解」 badge/footer, TO-FILL handling).

## PDFs verified (SHA-256, before starting)

- Print `Lucerna-VOL8-zh-tw-en.pdf`: 12,084,559 B, SHA-256
  `58d17dbef3c5f09ca1699a661d95fe40f837326a6482faa1174d5c5454323d24`,
  8 pages, 1462.5×2025 pt — matches the cascade FIX-LOG exactly.
- Web `Lucerna-VOL8-zh-tw-en-web.pdf`: 2,194,162 B, SHA-256
  `7e3ef1042284bf9894df609ae43f10883576db066ebed03d73a516c115e415c9`,
  8 pages, 1462.5×2025 pt — matches the cascade FIX-LOG exactly.
- `.text.md` SHA-256
  `093b3e395135c65c375297b5000fa64b8962c6cbbb97ea2e3d0ccdafecebfb1f`
  (54,859 B, 7,657 lines) — matches the cascade FIX-LOG exactly.
- Print vs web text: pdftotext `-layout` BYTE-IDENTICAL (114,193 bytes
  each). Font minima, both PDFs: [12.0, 11.62, 11.62, 11.62, 11.62,
  12.75, 11.62, 9.75] pt — identical to the core; 0 spans below the
  9.75 pt floor.

## Fix verification (a) — P5 three dates: ALL CONFIRMED against fresh sources

Each date was checked in the rendered P5 (article para + English gloss +
timeline fiche) and against a fresh 2026-12-07 source, not the cascade
agent's word.

### (a1) Bocchi the Rock! start = Nov 13, 2026 — CONFIRMED
- Rendered P5 prints 「《孤獨搖滾！》動畫展11月13日起在啟德雙子匯」
  (article para, `content56.py:28`), gloss "the Bocchi the Rock!
  animation show from Nov 13 at Kai Tak Twin Towers" (`content56.py:30`),
  and Anime-file fiche 「孤獨搖滾：11月13日起，啟德雙子匯」
  (`content56.py:114`). Rendered `cards/p5-youth.png` shows all three.
- Fresh sources: Klook official listing — "Dates: November 13, 2026 to
  December 13, 2026", SOGO Kai Tak Store The Twins – 9/F; The Beat Asia
  — "from Nov. 13 to Dec. 13, 2026, at SOGO Kai Tak Store, The Twins".
  All agree.

### (a2) Leslie Cheung 「風華70・設計共鳴」 end = Jan 4, 2027 — CONFIRMED
- Rendered P5 prints 「張國榮紀念展「風華70・設計共鳴」展到2027年1月4日」
  (article para, `content56.py:29`). Rendered P5 card viewed.
- Fresh source: HKDI official news, 30.10.2026 — "'Leslie・Grace at 70
  Exhibition' Extended Until 4 January 2027"; "12 September 2026 to
  4 January 2027". IFFTI corroborates ("Until 4 January 2027 |
  Leslie・Grace at 70 Exhibition").

### (a3) Hi-Life 2027 lucky bag on-sale = Dec 9, 2026 — CONFIRMED
- Rendered P5 prints 「萊爾富2027羊年福袋12月9日開賣」 (article para,
  `content56.py:32`), gloss "went on sale Dec 9: NT$249 a bag"
  (`content56.py:34`), and Lucky-bag file 「開賣：12月9日，一袋249元」
  (`content56.py:123`). Rendered P5 card viewed.
- Fresh sources: WalkerLand 2026-12-04 — activity period Dec 9, 2026–
  Feb 14, 2027, 「12月9日起走進住家附近的萊爾富就能搶先開搶」 for
  both the 發財卡 and the 福袋; 「販售期間：2026年12月9日至2027年2月
  14日」 for the 福袋 itself; 工商時報 — 「自2026年12月9日起」;
  myhousing corroborates. Dec 9 is the on-sale date for BOTH the card
  and the bag, as the task states.

### Untouched dates still correct — CONFIRMED
- Frieren Nov 24–Jan 3, Mong Kok (para + gloss + fiche); DoReMi Dec 4
  (para + gloss "from Dec 4" + fiche 「小魔女DoReMi：12月4日起，同場地」);
  工展會 Dec 12–Jan 4, 2027 (para + gloss + fiche); 大館 tree Dec 1–
  Jan 3 (para); 序號登錄 Dec 9–Feb 17; Feb 19, 2027 draw (para + gloss
  + fiche); WTT finals Dec 9–13 / final day Dec 13 (P4, correct,
  different event); 健康幣 Dec 1 (P2, correct). All present and
  unchanged in the rendered pages, and all agree with the fresh sources
  above (Klook/Beat for the Dec 13 Bocchi end; WalkerLand for the Feb 14
  activity end).
- No exercise key or stem asserts any of the three old dates: the only
  "12月13日" in the sources is the WTT final day; ex. 16's distractor
  "B. 12月1日" for the 50嵐 question is a wrong option by design (key C,
  Dec 30), not an assertion.

### Old dates: 0 residual in reader-facing content
- Joined-SVG text, print PDF text layer, and `.text.md` (newlines
  collapsed): old strings 0 — no 「孤獨搖滾」+12月4日, no "from Dec 4
  at Kai Tak", no 「展到12月13日」, no 福袋「12月1日開賣」, no
  "on sale Dec 1". New strings present with exact expected counts
  (SVG joined text: 「11月13日起」×2 para+fiche, 「12月9日開賣」×1
  para, 「2027年1月4日」×3 工展會 para+fiche and 張國榮 para;
  `.text.md` collapsed: same counts).
- The old strings appear ONLY in fix-history documentation, framed as
  "old → new": `FIX-LOG.md` (4 hits, the allowed historical references)
  and `WEEKLY-KIT.md:179-181` (the cascade-fix record paragraph:
  "Bocchi 展 12月4日 → 11月13日, 張國榮展 展到12月13日 →
  展到2027年1月4日, 萊爾富福袋 12月1日 → 12月9日開賣"). This is the
  same class as the core's own `FIX-LOG.md` (which records the same old
  strings at lines 117/120/163). No reader ever sees them. See
  Observation 6.

## Fix verification (b) — P3 Monet caption: CONFIRMED against the image itself

- Rendered P3 prints the new caption under the image (both PDFs, the
  SVG, and the rendered `cards/p3-culture.png` viewed):
  「莫內《睡蓮》，1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館
  展出的版本。」 / "Claude Monet, Water Lilies (1906), Art Institute of
  Chicago — Public domain (Wikimedia Commons)" (`content34.py:96-97`).
- **Signature check against the image itself:** I enlarged the
  bottom-right corner of `assets/monet.jpg` (1000×961) 4x
  (`scratch-proof-zh-tw-en-r2-dec07/monet-signature-4x.png`). The
  inscription reads clearly **"Claude Monet 1906"**. The pictured work
  IS the Art Institute of Chicago's 1906 Water Lilies.
- Fresh AIC record (artic.edu/artworks/16568, crawled 2026-12-07):
  *Water Lilies*, 1906, oil on canvas, 89.9 × 94.1 cm, ref 1933.1157,
  Ryerson Collection, "Inscribed lower right: Claude Monet 1906", CC0
  Public Domain, on view Gallery 243. The AIC description — "Clusters
  of water lilies at bottom left and top right frame a watery path" —
  matches the pictured composition exactly.
- Exhibited work is the Toledo c. 1922 canvas: fresh sources
  (anthology-art.org, 工商時報， WalkerLand, travel.taipei) confirm the
  Fubon show 「現代藝術百年：莫內到馬諦斯─托雷多美術館珍藏展Ⅱ」,
  Dec 12, 2026–Apr 13, 2027, 57 works / 53 artists from Toledo, presale
  400 / full 500, and that the exhibited Monet *Water Lilies* is c.
  1922, 200.7 × 213.4 cm, "more than two metres on both sides". The
  caption's distinction (pictured ≠ exhibited) is therefore correct on
  every point.
- Old sentence 「真跡正在富邦美術館展出」: **0 hits** in the whole print
  PDF text layer, 0 hits in the web PDF, 0 hits in the joined SVG text,
  0 hits in `.text.md` (collapsed). It appears only in the fix-history
  docs (`FIX-LOG.md`, allowed; `WEEKLY-KIT.md:181`, same "old → new"
  record class — see Observation 6).
- Ex. 66's note 「Monet's 《睡蓮》 (Water Lilies) is on show at the
  Fubon Art Museum.」 is still present (P5 key-37 note and P8 key-37
  note, `content34.py` ex. 66) and still TRUE: the Toledo *Water
  Lilies* IS exhibited at Fubon — the note refers to the exhibition,
  not the pictured canvas. No conflict with the new caption.
- KIT §6 line 85 research summary is corrected ("Bocchi from Nov 13
  Kai Tak"); KIT §10 describes the image as the AIC 1906 work,
  consistent with the new caption.

## Gates re-run by me (all in scratch copy / read-only against the edition)

- `run.py` (scratch copy `scratch-proof-zh-tw-en-r2-dec07/build-copy`,
  never in the edition dir): RC=0, **TOTAL 150** (A2 44 / B1 74 / B2 32;
  by page 10/18/18/18/18/18/12/38; by type 單選 67 / 完成句子 54 /
  配對 16 / 完形單選 12 / 寫作 1); **0 FLOW OVERFLOW / HEAD TOO WIDE**.
  MODEL chars: 140, inside the 120–180 band; the printed
  "(140 characters)" is exact.
- `checks.py`: RC=0, **PASS** — 8 P7 quotes exactly 2×,
  SIMP_ONLY_HITS [], chart dots exact (P4 `[188.0, 483.88, 1075.62,
  1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`).
- `freeze.py baseline` (correct invocation, `--core-svg` = this
  edition's own svg dir): **8/8 SVGs byte-identical**, hashes identical
  to the cascade build (p1 `868e1afe3fa7d0cc`, p2 `1c910397a8c9cb66`,
  p3 `84bc443eea4fd5fb`, p4 `951b3dcfdd5fa899`, p5 `56991e1407c5d62d`,
  p6 `282aa50d26dff9aa`, p7 `f39528ea6dfe5a04`, p8 `33db951792f9e9d9`).
  Edition SVG hashes re-verified unchanged after all gate work. (My
  first invocation omitted the required `--build`/`--out` args and
  failed with a usage error — my invocation error, not an edition
  defect; the correct run is 8/8.)
- `freeze.py diff --strict-cjk` vs core: rc=1, ADJUDICATED PASS — the
  only added CJK is 英/語, 18 chars total (P1 badge 4 + one per page
  footer 2×8 = P1 4 / P2–P8 2 each). Added Latin strings 380 = the
  English explanation layer (build 4 had 379; the +1 is the new caption
  credit fragment ", Art Institute of Chicago"). I adjudicated this
  independently of the tool: I read the full core-vs-edition source
  diff of all five `content*.py` files (794 lines) — every differing
  line is the OUT path, the 「英語講解」 badge/footer, a byline, a gloss,
  an exercise note, a grey prompt, or a P7 quote gloss translated into
  English; all 150 keys are identical; there is NO target-text
  difference vs the FINAL core. The naive SVG text-node multiset diff
  (1196 lines) shows only re-wrapped fragments of the same strings plus
  the two fixes.
- `p8.py extract`: **150/150**. `p8.py compare` vs core: **CLEAN** —
  missing [] extra_count 0 uncertain [] keydiff [].
- `occlusion_audit.py`: selftest OK (all 6 planted classes fired,
  clean controls silent), **0 flags**; core 0 flags; NEW vs core 0.
- `boxtitle_check.py`: 49 titles, 783 body lines, **0 DEFECT,
  0 OBSERVE**. (782 → 783: the new caption reflows onto one extra body
  line, as the cascade log states.)
- `spill_sweep.py`: 42 boxes, **0 SPILL, 155 OBSERVE** — same
  non-spill proximity class as the core's 154 (English grey paras /
  captions sitting in the gaps between boxes; all candidates ≥33.8px
  from any box boundary; no INSIDE/OVERLAP/CROSS entries; no text
  crosses any box boundary).
- P8 last baseline measured on the rendered card (SVG text layer, NOT
  the flow cursor): last keys baseline y=2543.28 (ex. 74 note,
  "74. 900 — The 工展會 has over 900 stalls."), inside the 2560 line;
  the y=2624 nodes are the standard page footer, identical on all 8
  pages. All 8 pages' last content baselines < 2560 except one P3
  exercise line at y=2571.62 — see Observation 5 (identical in the
  FINAL core, not a defect).

## Target identity — target content identical to the FINAL core

- Freeze diff (adjudicated above) + p8 compare CLEAN + my own
  line-by-line source-diff read: no target-content string was added,
  removed or changed vs the FINAL core; the only additions are the
  English explanation layer and the 「英語講解」 badge/footer allowance.
  All 150 printed keys match the core exactly (keydiff []).
- Ex. 71 key unchanged: `71. 周杰倫 — 周杰倫 (Jay Chou) tops the
  local chart.` (see Observation 1 for the known ambiguity, carried
  from core round 3 — not a defect).

## Explanation layer fully English

- Read end-to-end: 18 Notes boxes, all grey prompts, P7 columns,
  P8 key notes, band heads, box titles, keys header ("Answer keys — in
  page order, with a short note for every item / All notes in English
  ✓ = the writing model"), footers, 講解 badge
  「繁體中文正文　英語講解」 on P1 + footer
  「繁體中文週報 VOL.8　繁體中文正文　英語講解」 on all 8 pages.
- No leftover Chinese furniture; the only Chinese in the explanation
  layer is intentional inline terms (film titles 《沙丘》/《復聯5》,
  names 周杰倫/張杰/劉德華, P7 vocab words, team/place names
  洋基工程/綠川/柳川/工展會, the quote 「變得超窮的啦！」) — the
  W50 pattern, all present in the core.
- Spot-checked the English translations against their Chinese stems
  while reading the source diffs: all accurate (e.g. ex. 1 note "The
  Geminids peak at 22:00 on Dec 14" for 「雙子座流星雨12月14日晚上10點
  到極大」; ex. 52 "The WTT Hong Kong finals run Dec 9–13 at Kai Tak
  Sports Park"; P7 quote gloss "Monet's real works are on show in
  Taipei. (p. 3)" — true of the exhibition).

## All 150 printed keys (read against stems + article text)

- ALL 150 CORRECT. Numbering continuous 1–150, no gaps, no
  duplicates. Verified in full from the rendered print PDF (keys 1–150
  in page order, including the T/F section 113–118, match sets 25–28 /
  43–46 / 61–64 / 79–82, and the reading comprehension 139–149 against
  the P8 passage). T/F 113–118: 113 A （錯，白天到極大）, 114 A （錯，
  231元）, 115 B （錯，IMAX給了《沙丘》), 116 A （對）, 117 A （錯，
  19日開跑）, 118 B （對，57件） — all correct.
- MCQ balance counted from the PRINTED key list: A 27 / B 27 / C 25
  over 79 letter-keyed items — matches the KIT claim; balanced.
- Arithmetic re-verified: ex. 23 (32−17=15), 24 (40+5=45),
  42 (500−400=100), 77 (249+249=498), 78 (10×5=50). Day-gap
  convention (difference, not inclusive) consistent: ex. 41
  (12/15→16 = 1), 60 (12/16→20 = 4), 86/126 (12/14→20 = 6).
- Model essay ex. 150: source string = 140 chars, inside the 120–180
  band; the printed "(140 characters)" is exact.

## Facts re-checked against FRESH sources (not the cascade agent's notes)

- Geminids: CWA / Taipei Astronomical Museum via cited source — peak
  Dec 14 ~22:00, ZHR up to 150, moon sets ~21:33, radiant culminates
  ~02:00 Dec 15, parent asteroid 3200 Phaethon, annual top-3 shower,
  fireballs, naked eye. Moonset 21:33 as printed (weather.com Taipei
  Dec 14 moonset 21:32 — 1-minute rounding difference, and the article
  says "大約"). Correct.
- Dune 3 / Avengers: Wikipedia + ManagerToday + PTT — Dune 3 Taiwan
  Dec 15 (Tue), Avengers: Doomsday Taiwan Dec 16 (Wed), both US
  Dec 18; IMAX screens to Dune; Avengers first in the series not in
  IMAX, Disney-certified "INFINITY VISION"; Villeneuve disappointed.
  Correct.
- Taipei Marathon: official regulations via multiple sources — Sun
  Dec 20, 06:30, City Hall Plaza, full 9,000 / half 19,000,
  ~28,000 total, Gold Label, Dec 19 breakfast run. Correct.
- Monet to Matisse: see Fix verification (b) above. All match.
- Lucky bag: see Fix verification (a3) above. All match (249元，
  10萬袋， 10股300名， 台積電1張2名， 登錄至2027/2/17 23:59,
  draw Feb 19, 2027).
- Warm winter: Kaohsiung Times / 吳德榮 — no first continental cold
  air mass as of Dec 7; 30-year average first arrival Dec 8
  (1996–2025); early-Dec highs 31–32°C; cold air mass = Taipei minimum
  ≤14°C; cooling signal ~Dec 14. Correct.
- 50嵐: 中時新聞網 Dec 4 — north-region stores from Dec 30, most
  items +NT$5; pure tea medium NT$35, pearl black tea medium NT$40,
  boba milk tea medium NT$50. Correct.
- Weekdays re-checked with `date -d` (Asia/Taipei): Dec 14 Mon,
  Dec 15 Tue, Dec 16 Wed, Dec 17 Thu, Dec 18 Fri, Dec 19 Sat,
  Dec 20 Sun; Dec 21 Mon, Dec 24 Thu, Dec 30 Wed, Dec 31 Thu;
  Jan 3 2027 Sun, Jan 4 2027 Mon, Feb 19 2027 Fri — all correct as
  printed, including the P1 本週大事 weekday tags, the P2 LINE deadline
  （週四 Dec 31), the 工展會 （週六 Dec 12), and the P7 next-week box
  (冬至 Dec 21, 平安夜 8-year biggest full moon Dec 24).
- Cross-page consistency: every fact repeated across pages agrees
  (249元福袋 on P5/P7/P8; 57件/53位 on P3/P6/P8; 12月20日馬拉松 on
  P1/P4/P6/P7/P8; 31–32°C / 14°C門檻 / 12月8日 on P2/P6/P8; Dec 9 /
  Feb 19 on P5/P8).

## TO-FILL ×1 (P2 weather box)

- Box headed 「本週天氣 Weather （待補）」 prints only verified
  facts (no cold air mass yet as of Dec 7; cooling signal ~Dec 14)
  plus "12月14日到20日逐日氣溫，待中央氣象署一週預報公布後補上"
  and "Daily temperatures Dec 14-20: TO-FILL after the CWA weekly
  forecast." Verbatim, boxed, unfilled. Grep of the full rendered
  text: the only 待補/TO-FILL hits in the whole print text are the two
  lines inside this box — exactly ×1. No Dec 14–20 temperature is
  stated anywhere in the issue.

## W50 promises — all 4 honoured (re-checked in my own read)

1. German Christmas Market Taoyuan Dec 18–20 — full P3 article
   「德國耶誕市集，桃園壓軸登場」 (Taoyuan Arts Plaza, 中正路1188號，
   73 booths / 15 local, hours, free entry) + P1 「本週大事」 + P6
   timeline. HONOURED.
2. HBL playoffs Hsinchu Dec 14–27 — P4 paragraph + exercises 51/57/64 +
   本週賽程 box. HONOURED.
3. Taichung Christmas Carnival — P3 full article + exercises 34/39 +
   演唱會小檔 line. HONOURED.
4. Readers' letters + best P8 writing — no real letter arrived; P7 prints
   the editor's example letter (clearly labelled 「編輯範例」) plus the
   deferral disclosure, promise carried to VOL.9. No letter invented.
   HONOURED (as a carryover, same as W50).

## Red line / reader-facing rules

- No international politics anywhere (grep for W51/2026-w51/zh-tw-en/
  cover/SOP/proofread in the rendered text: zero hits). No internal
  labels/codes/week numbers/"cover"/language-country kickers in
  reader-facing text. Title (P1 headline 「今晚流星雨，抬頭就能看」)
  is free of the masthead name. ABSTRACT.txt is English
  (reader-native), single line, 326 bytes, practice framing, no news
  framing. 8 pages (multiple of 4).
- P7 quotes: all 8 verbatim from this issue's articles (checks.py
  2× each); glosses translated, quotes untouched.
- Images: all PD/CC0 with captions + credits on the page — Monet Water
  Lilies PD (P3, AIC 1906, CC0), rain CC0 CorraleH (P2), basketball PD
  Bain News Service (P4), harbour PD unknown author (P5), books CC0
  (P7), notes CC0 Unsplash (P8). No CC BY-SA image used.
- Text export `2026-w51-zh-tw-en.text.md`: complete (all 8 pages,
  7,657 lines); with newlines collapsed it contains all three fixed P5
  dates, the new Monet caption, and no old caption string. Naming
  matches the W50 convention (`2026-w50-zh-tw-en.text.md`, with `-en`)
  — do not rename.

## Visual 8-card check (all cards viewed)

- P1: clean — headline, meteor file, this-week box, word of the
  week, quick quiz all fit; footer intact.
- P2: clean — headline reads "12月還穿短袖，冬天去哪了" with nothing
  after it; the last column-1 paragraph ends complete
  ("…都已經漲過了。") at the column foot; both shortened Notes boxes
  fit inside their boxes; the 2-line 「你呢？」 para and the weather box
  （待補） are intact; 「填一填」 still starts in column 3.
- P3: clean — new caption sits cleanly under the Monet image (2 lines
  Chinese + 2 lines credit); Film file / Over to you / Monet file /
  Concert file boxes unmoved; glosses fit, chart caption clear of the
  「本週賽程」 box; col-2-top "出。" is the tail of "演出。" from the
  劉德華 article (reads in order; see Observation 2).
- P4: clean — timeline dots/caption clear, HBL paragraph flows
  col 2→3 with the one-line continuation "到27日也在新竹。"
  (standard flow break, as in core round 3).
- P5: clean — all three fixes visible in para + gloss + both fiche
  boxes, DoReMi Dec 4 / 大館 Dec 1 / 工展會 Dec 12 / Feb 19 draw
  intact; the mid-phrase column split ("福袋一袋" / "袋249元")
  reads in order (see Observation 3).
- P6: clean — timeline, deep-read quiz, by-the-numbers box all fit;
  col-2-top "達到冷氣團標準。…" is a mid-sentence continuation
  in reading order (see Observation 2).
- P7: clean — three language columns, error clinic, sentence frame,
  readers' corner, quotes, next-week box all fit; no footer
  intrusion.
- P8: clean — test flow, writing strip with photo, and the full
  150-key list fit; key list ends at y=2543.28 (bottom 2560), 16.7px
  margin, inside the page.

## Observations (not defects, no fix)

1. Ex. 71 fill-in 「年度回顧本地榜單，___稱霸。」 keys 周杰倫；
   the article also names MrBeast as topping a local chart
   ("周杰倫和MrBeast分別稱霸本地榜單"). The keyed answer is the
   first-named, Taiwan-local artist and the natural reading; a
   learner answering MrBeast would have a defensible case. Carried
   from core round 3, observation 6 — noted, not counted.
2. Column-top mid-sentence continuations (P3 "出。" completing
   "演出。", P6 "達到冷氣團標準。…") read in order and are
   standard multi-column flow breaks, as in the core.
3. P5 lucky-bag article splits mid-phrase across columns 1→2
   ("福袋一袋" / "袋249元") — standard flow break, readable
   (core round 3, observation 2).
4. English key gloss "Taipei's low below 14°C" vs the Chinese stem
   "台北最低溫14度以下" — in Chinese 以下 is inclusive (≤14°C,
   the CWA definition); the gloss is a 1-degree-boundary
   simplification in the explanation layer only. Immaterial for a
   learner key; the Chinese stem is correct.
5. P3 exercise line "C. 12 … 件" sits at baseline y=2571.62, 11.62px
   below the nominal 2560 flow bottom — but it is byte-identical in
   the FINAL core (same y, same text), its glyph top is ≈2554 (above
   2560), and it clears the footer (y=2624) by 52px; occlusion audit
   0 flags and the P3 card shows it clean. Not a defect; the 2560
   requirement in my task is scoped to the P8 key list, which ends
   at y=2543.28.
6. Old strings survive ONLY in fix-history documentation: `FIX-LOG.md`
   (allowed historical references) and the `WEEKLY-KIT.md:179-181`
   cascade-fix record paragraph, both explicitly framed as "old →
   new". The core's own `FIX-LOG.md` does the same for its build 6/7
   fixes. No reader-facing content carries them (SVG/PDF/text.md all
   0). Not a defect.
7. Spill OBSERVE 155 vs the core's 154 — same non-spill proximity
   class, no text crossing any box boundary. The +1 is the caption
   reflow's extra body line.
8. P8 key list ends at y=2543.28 (16.7px margin, tighter than the
   core's 2272). It fits; any future note change must re-check this.

## Gate outputs

- `hidden_files/w51/scratch-proof-zh-tw-en-r2-dec07/`: run.log,
  checks.log, freeze-baseline.log/json (8/8),
  freeze-diff.log/json (adjudicated), svg_text_diff.py/log,
  srcdiff-content{12,34,56,7,8}.py.txt (full source diffs, read),
  p8-extract.log/json, p8-compare.log/json (CLEAN),
  occlusion.log/json, occlusion-selftest.log,
  boxtitle.log, spill.log, print.txt, web.txt, textmd-collapsed.txt,
  monet-signature-4x.png, monet-full.png, p3-culture.joined.txt,
  p5-youth.joined.txt, adjudicate_diff.py.

**Verdict: FINAL — 0 issues.**
