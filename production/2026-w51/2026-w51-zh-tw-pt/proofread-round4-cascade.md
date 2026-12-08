# Self proofread — cascade build 5 (round 4, 2026-12-08)

- Agent: `cascade-zh-tw-pt-dec08` (same agent as the cascade fix; NOT an
  independent proofread — a fresh independent proofreader follows).
- Scope: full 8-page read of the rebuilt issue after the P5-date + Monet
  caption + Portuguese-notes + 冬至 cascade fixes.
- Method: (a) read all 915 lines of `pdftotext -layout` output from the
  rebuilt print PDF, page by page; (b) viewed all 8 rendered cards
  (`cards/p1-front.png` … `p8-test.png`, downscaled copies in the cascade
  scratch dir); (c) verified every weekday stated in the issue with
  `date -d` (Asia/Taipei); (d) spot-checked all 150 P8 keys against their
  stems (keys 1–150 all present, p8 extract 150/150, compare CLEAN).

## Fixes verified in place (rendered text + cards)

- P5 Bocchi: 「《孤獨搖滾！》動畫展11月13日起在啟德雙子匯」 (para) and
  「孤獨搖滾：11月13日起，啟德雙子匯」 (anime file); PT gloss
  "a de Bocchi, a partir de 13 de novembro". Old Dec 4 nowhere.
- P5 Leslie: 「張國榮紀念展『風華70・設計共鳴』展到2027年1月4日」.
  Old Dec 13 nowhere. (No Portuguese string mentions the Leslie end
  date, so no PT change was needed there.)
- P5 Hi-Life: 「萊爾富2027羊年福袋12月9日開賣」 (para) and
  「開賣：12月9日，一袋249元」 (lucky-bag file); PT gloss
  "vendem-se desde 9 de dezembro". Old Dec 1 nowhere for the bag.
- P3 Monet caption (under the image, P3 right column): 「莫內《睡蓮》，
  1906年，美國芝加哥藝術學院藏。圖中這幅並非富邦美術館展出的版本。」
  / "Claude Monet, Water Lilies (1906), Art Institute of Chicago —
  Public domain (Wikimedia Commons)". Year kept at 1906; no "on display
  at Fubon" claim remains in the caption. Caption fits, no overflow.
- P7 VOL.9 preview: 「下週：冬至12月22日、平安夜8年最大滿月12月24日、
  HBL複賽後續，還有你們的來信和第8版最佳作文。下週見！」. The Dec 24
  full-moon item is untouched.
- P8 D3 junctions re-measured on the rebuilt card: key 103
  `muitas vezes 火流星` 6 px, key 56 `defrontam os 領航猿` 6 px,
  key 141 `de dezembro, 小美` 5 px; P5 gloss `A feira 工展會` 8 px.
  Marginal key 79 unchanged at 3 px. Full scan: 484 spaced junctions,
  min 3 px, below-4px count exactly 1 (the marginal).
- P8 last baseline MEASURED: SVG text y=2543.8 (`Kok.` wrap tail;
  key-112 main run y=2542.7); PDF span origin y=1907.9 pt from top
  (page 2025 pt; footer at 1968.0) — keys end ~60 pt above the footer,
  inside the 2560 flow bottom. NOT the flow-cursor 2487.

## Weekdays verified (`date -d`, Asia/Taipei)

Dec 12 Sat, Dec 14 Mon, Dec 15 Tue, Dec 16 Wed, Dec 18 Fri,
Dec 19 Sat, Dec 20 Sun, Dec 31 Thu — all as printed. Dec 22 (冬至)
is a Tuesday; no weekday is stated for it.

## Arithmetic / interval spot-checks (all correct)

- 249+249=498; 10×5=50; 500−400=100; 40+5=45; 32−17=15.
- Dec 14→15 = 1 day; Dec 14→20 = 6 days; Dec 16→20 = 4 days;
  Dec 15→16 = 1 day.

## Carried over, NOT defects

- P2 weather box TO-FILL (Dec 14–20 daily temperatures, pending CWA
  1-week forecast) — the core's only TO-FILL, unchanged.
- Ex. 71 key 周杰倫 (vs MrBeast ambiguity) — unchanged per instruction.
- P8 key 37 note 「《睡蓮》 de Monet está no Museu de Arte Fubon」 —
  true for the exhibited Toledo canvas (core build-7 adjudication);
  only the caption's identification of the *pictured* work was wrong.
- Remaining "12月4日" = DoReMi start (correct); "12月1日" = 健康幣
  redemption start + 大館聖誕樹 start (both correct); "13 de dezembro"
  = WTT final day (correct); "desde 1 de dezembro" in P8 key 27 =
  健康幣 (correct).

## Verdict

**0 findings.** All 8 cards clean: no overflow, overlap, clipping,
footer intrusion, or missing credit. Timeline dots align on P4/P6.
