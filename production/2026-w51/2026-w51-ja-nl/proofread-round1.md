# Proofread round 1 — 2026-w51-ja-nl (Dutch fan-out of core-ja)

Self-proofread, skeptical fresh eyes, on the rendered product (8 cards +
print/web PDFs + `.text.md`). Proofreader: fan-out builder, 2026-12-07.
Source core: `production/2026-w51/core-ja/`, round-3 independent proofread
FINAL, 0 issues. This round checks the FAN-OUT (Dutch layer + build) and
re-verifies the rendered product end to end; frozen Japanese content is
reported, not changed.

## Method

- All 8 cards (`cards/*.png`, 1950×2700) visually inspected full-page.
- Zoom crops: P4 band `高校駅伝とJ1` (0.00px junction) and P8 answers
  bottom (keys 145–150, the overflow-fix area).
- All 150 keys checked against the P8 answers list (`p8.py extract`
  150/150, `p8.py compare` CLEAN; E-section keys 137–140 verified word for
  word against the P7 quote translations).
- Facts re-checked against fresh sources (web search, 2026-12-07):
  VIVANT box office, Geminiden peak, M-1 final. All weekdays verified
  with `date -d` (Asia/Tokyo).
- Reader-facing text swept for internal labels/codes/week numbers
  (`.text.md`: 0 hits for `W51`, `2026-w51`, `ja-nl`).
- 5 TO-FILL slots confirmed boxed and unfilled in the rendered pages.

## Checks that passed

- **VIVANT (P1 lead):** 12月4日公開, 全国443館 (IMAX 65館), 初日動員118万人・
  興収19億円, 3日間動員358万人・興収58億円, 日本公開映画史上歴代最高記録
  — confirmed by 8 fresh sources (Real Sound, Mynavi, eiga.com, The TV,
  Infoseek, NEWSjp, Natalie, Oricon, all 2026-12-07). 鬼滅の刃 55.2億円
  (2025, 3日間) confirmed; chart bars 58 vs 55.2 correctly proportioned,
  labels clear of bars.
- **Geminiden (P1/P7):** 極大 12月14日23時頃, 月は21時頃までに沈む
  (月明かりなし), 21時頃35–40個/時, 0–2時60個/時 — confirmed by NAOJ
  (国立天文台 ほしぞら情報2026年12月) and Weathernews/tenki.jp. 14日 is
  Monday (verified with `date -d`).
- **M-1 (P5):** 決勝 12月20日（日）18:30〜22:10, ABCテレビ・テレビ朝日系
  生放送; 敗者復活戦 同日15:00〜18:30, EX THEATER ROPPONGI; 史上最多
  1万2663組エントリー; 準決勝12月3日; 決勝進出9組 (真空ジェシカ、
  ヤーレンズ、豪快キャプテン、しんみ、ダンビラムーチョ、ミキ、
  ジョックロック、空前メテオ、アインシュタイン); 優勝賞金1000万円;
  しんみ結成約4カ月, 初決勝 — confirmed by multiple fresh sources
  (jife.com, MediaDogs, Mynavi, note.com).
- **Dates:** every weekday in the edition matches the calendar
  (`date -d`, Asia/Tokyo): Dec 1 Tue, 3 Thu, 4 Fri, 6 Sun, 7 Mon, 9 Wed,
  10 Thu, 11 Fri, 12 Sat, 13 Sun, 14 Mon, 16 Wed, 17 Thu, 18 Fri, 19 Sat,
  20 Sun, 23 Wed, 24 Thu, 25 Fri, 27 Sun, 31 Thu; 2027-01-09 Sat,
  2027-03-19 Fri; Nov 4 Wed, Nov 24 Tue, Nov 30 Mon; Jul 24 Fri.
- **P8 answers:** last baseline y of key 150 = 2472.3 (guide 2560,
  margin +87.7); keys 145–150 on separate lines, no pile-up (zoom-verified);
  all 150 key starts present; the 14 shortened Dutch notes all read
  correctly and sit on one line each (Q21, 22, 23, 30, 59, 60, 63, 95, 98,
  104, 106, 110, 120, 125, 128). Pattern-hint wraps (Q40/41/42/133/135/136)
  and E-section `— Zie pagina N` wraps are by design and legible.
- **P4 band:** `高校駅伝とJ1` renders cleanly at full resolution; the
  0.00px measured gap is a touch, not an overlap (identical construction
  in the FINAL core).
- **Dutch layer:** spot-read on every page — `Hoofdnieuws`, `De week in
  cijfers`, `Oefen nu`, `In dit nummer`, `Woord van de week`, `Kort nieuws`,
  `Snelle quiz`, `Jouw beurt`, `Foutenkliniek`, `Structuur`,
  `Brieven van lezers`, `Zinnen van de week (letterlijk uit dit nummer)`,
  `Toets en antwoorden`, `Antwoorden — per pagina gegroepeerd; zoek je
  nummer` — all correct Dutch; glosses match the Japanese they explain
  (e.g. Q87 `dure olie en een zwakke yen` = 原油高・円安; Q90 `2,8 miljard
  yen meer` = 58 − 55.2 ✓).
- **Photos/captions:** Kiyomizu-dera (P3), blue microphone (P5), Tokyo
  Tower illumination (P8) all match their captions — except the P1 photo,
  see Issue 1.
- **TO-FILL (5), all boxed and unfilled:** P3 kanji of the year; P3 紅白
  song list; P4 ekiden winners (men + women); P5 M-1 winner; P6 日銀
  decision result. Nothing invented.
- **No internal labels on reader-facing pages:** no `W51`, `2026-w51`,
  `ja-nl`, language codes, or week numbers in `.text.md`. `VOL.9` appears
  3× as legitimate content (P7 letter note + `Volgende week (VOL.9)`
  teaser, frozen Japanese). The 5 `TO-FILL` markers are deliberate
  production placeholders required by the brief, not leaked internals.

## Issues

### Issue 1 — P1 photo caption does not match the photo (core-inherited, frozen)

- **What:** P1 caption reads `映画館の客席。『VIVANT』は、全国443館で
  公開されました。（1面）` — "cinema auditorium seats". The photo
  (`assets/cinema-opera.jpg`) is the ornate exterior **facade** of the
  Opéra cinema in Reims, France (arched windows, sky, street canopy —
  verified by viewing the asset at full resolution). No seats are visible.
- **Scope:** frozen Japanese from `core-ja/content12.py:122`, byte-identical
  in the edition. The fan-out may not change it. `assets/CREDITS.md`
  repeats the error ("Cinema auditorium, Reims, France") — the file
  identity (Reims Opéra cinema, Renhour48, CC0, Wikimedia Commons) is
  correct, only the description of what it shows is wrong.
- **Fix required (core side):** change the caption to describe the facade
  (e.g. `映画館の外観。`) and correct `CREDITS.md`, then re-fanout. Not
  fixable inside this edition without violating the frozen-content rule.

## Verdict

**Verdict: NOT FINAL — 1 issue.**

The one issue is inherited from the FINAL core and is outside fan-out
scope; everything the fan-out itself produced (Dutch layer, layout, build,
all gates) is clean. No other findings.
