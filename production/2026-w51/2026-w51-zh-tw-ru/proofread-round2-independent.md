# Proofread round 2 — INDEPENDENT — W51 zh-tw-ru (VOL.8)

- Date: 2026-12-07. Proofreader: fresh independent subagent (did NOT build
  this edition, did NOT do round 1, did NOT apply the ABSTRACT fix).
- Scope of this round: verify the round-1 fix (ABSTRACT.txt rewritten in
  Russian) and re-run a fresh full round over the whole edition. The three
  known P5 date errors are recorded in their own section below and are NOT
  folded into the verdict, per task.
- Method: verified all four artifacts by SHA/size before starting; extracted
  both PDFs with `pdftotext -layout` and read the text end-to-end; viewed
  all 8 rendered cards (`cards/*.png`); re-ran every gate myself on the
  final artifacts (freeze diff --strict-cjk, freeze baseline, p8 extract +
  compare, occlusion audit, checks.py, spill sweep, boxtitle check, head
  check, run.py on a scratch copy, PyMuPDF font minima); compared the
  exercise registry (150 tuples) edition vs core; verified all 150 P8 keys
  present verbatim in the rendered print PDF page 8; ran an independent
  char-level D2 scan on the print PDF; compared all 150 Russian P8 notes
  against the core's Chinese notes with number/date/time normalisation;
  re-checked the headline facts against fresh web sources and weekdays
  with `date -d`.
- Artifacts verified (SHA-256, sizes match the brief exactly):
  print `Lucerna-VOL8-zh-tw-ru.pdf` 12,225,074 B,
  `a9fbf0ec1978205ac7283cdd74bad3f704da2a4d60f6a9b2b7837030553113a5`;
  web `Lucerna-VOL8-zh-tw-ru-web.pdf` 2,334,123 B,
  `2132096f6ee70df062e18c29a75bb98fc984c464fbf1bb5a3950e092a9dc0cf4`;
  `2026-w51-zh-tw-ru.text.md` 65,072 B,
  `f2b1671b73b10685de99cf86936fa99c13c3189115c016e4fdc72c21e877e5af`;
  `ABSTRACT.txt` 587 B,
  `6913a108cc26f9e2f359accafbf9a5bb6a2bbd087cb28af21d21103fe862dbb4`.
  Both PDFs 8 pages. Print vs web `pdftotext -layout` byte-identical
  (116,897 bytes each).
- Gate outputs live in
  `hidden_files/w51/scratch-proof-zh-tw-ru-r2-dec07/` (gates.log,
  freeze-diff.json, p8-extract.json, p8-compare.json, occlusion.json,
  spill.log, boxtitle.log, head.log, run-copy.log, d2_scan.log,
  cjk_stream.log, notes_diff3.log, reg-edition.json, reg-core.json,
  ed-print.txt, ed-web.txt, core-print.txt, ed-p8.txt).
- Core state note: the core on disk (`core-zh-tw`) is ALREADY the build-6
  P5-fixed core (content56.py rebuilt 16:26 UTC, SVGs 16:30–16:32 UTC,
  before this round started 16:44 UTC); the edition still carries the old
  dates. All core-vs-edition comparisons in this round are therefore
  edition-vs-FIXED-core, which is the stricter comparison. I snapshotted
  the core's content*.py + svg/*.svg hashes at gate start and re-verified
  them at the end: 0 files changed during this round, so no gate result
  was affected by a mid-run core edit.

## 1. The ABSTRACT fix — VERIFIED (round-1 issue closed)

- `ABSTRACT.txt` is now Russian, 587 bytes, one line (trailing newline,
  as in W50), 0 ASCII double quotes, 242 Cyrillic characters. The only
  Latin-letter tokens are `Lucerna`, `VOL`, `A2`, `B2` — the same class
  as the W50 Russian abstract. No English sentences remain; the only
  English words found by a Latin-token scan are `Lucerna` and `VOL`.
- Practice framing: "150 упражнений от A2 до B2, с объяснениями на
  русском." Structure mirrors the W50 zh-tw-ru Russian abstract.
- Topics match the edition exactly: пик Геминид, «Дюна: часть третья»
  против «Мстителей: Судный день», Тайбэйский марафон, подлинники Моне
  в Тайбэе, концертный сезон в Гонконге, рождественский карнавал в
  Тайчжуне; dates "14–20 декабря 2026 года" match the issue.
- `WEEKLY-KIT.md` byte counts are correct: both mentions now read 587
  (§1 line 16, §3 line 66); no stale "284" remains anywhere in the KIT.
  The KIT's "Russian" wording is now true.
- No re-render was needed and none happened: print PDF, web PDF and
  `.text.md` SHAs/sizes are unchanged from the brief (verified above),
  and the abstract is not printed in the PDFs and not in `.text.md`.

## 2. Target identity — VERIFIED (vs the FIXED core)

- `freeze.py diff --strict-cjk` core vs edition: rc=0, **0 added CJK
  characters on all 8 pages** (per-page: p1 0, p2 0, p3 0, p4 0, p5 0,
  p6 0, p7 0, p8 0). Added Latin strings 134 total (Russian furniture,
  as expected; P8 alone 106).
- Independent CJK-stream diff (SVG text, per page, core vs edition):
  added CJK chars 0 on every page. Removed CJK chars are the Chinese
  explanation layer only (p1 185, p2 239, p3 223, p4 201, p5 249,
  p6 167, p7 421, p8 1593). No article, stem, headline or key text was
  removed or altered except the three P5 date strings (§9).
- Captions stay in Chinese per the W50 precedent: all 6 image captions
  + credits (Monet Water Lilies, rain, basketball, harbour, books,
  notes) are Chinese as in the core, confirmed by the CJK-stream check
  (insert 0) and by visual check of the cards.
- Registry: my own dump of `bslib4.REG` from the edition build and from
  the (fixed) core build — **150/150 tuples (n, page, level, type, key)
  identical, 0 diffs**. Ex. 71 key unchanged (`周杰倫`, P5 stem + P8
  key 71). Ex. 114 key A and ex. 134 key 20 (core round-2 fixes)
  confirmed in print.
- Model answer ex. 150: `MODELO` byte-identical in edition and core
  `content8.py`; NCHARS = **140** (recomputed from source); printed
  `150. ✓ Открытое задание — образец выше (140 иероглифов)` matches.

## 3. Explanation layer fully Russian — VERIFIED (in print)

- Bands, heads, box titles, keys header, footers, badge
  (`繁體中文正文　Объяснения на русском`), `Страница N из 8` — all
  Russian. No leftover English furniture beyond intentional keeps
  (brand/named entities, option letters, masthead furniture inherited
  from the core, the verbatim English TO-FILL paragraph).
- All 150 Russian P8 notes compared against the core's Chinese notes
  with normalisation (24-hour clock, 萬 → thousands, month words vs
  numbers, comma/thin-space thousands separators, day ranges):
  **0 factual discrepancies** after normalisation. My first crude pass
  flagged 22 keys; each was adjudicated by hand and all are format
  artifacts: "10" is the hour in 晚上10點 (times agree 22:00),
  "11/59" and "9/33" are time components (times agree 23:59 / 21:33),
  "1,000"/"9,000" comma-vs-space thousands (same values), range
  endpoints split across the day/month split in "С 15 по 16 декабря"
  (values agree), "в декабре" vs "12月" (both December), and the key
  text "2 月 19 日" retained inside the Russian note for key 76 (same
  date). No P5-date note mismatch exists: the P5 dates do not appear in
  any P8 key note.

## 4. D2 scan (eaten spaces at Latin/Cyrillic+CJK junctions) — NO DEFECT

- Independent char-level scan (PyMuPDF `rawdict`) of the print PDF:
  **89 Cyrillic/Latin↔CJK abutments with no space glyph** (same count
  as round 1).
- The 10 Cyrillic↔CJK junctions (the D2-relevant class) ALL render
  with a normal word space: gaps **2.48–4.04 pt**
  (`50嵐 на севере`, `周杰倫 воз…`, `工展會 бол…`, `萊爾富 сто…`,
  `兌換 и`, on P2/P5/P7/P8). Control: 10 space-glyph Cyrillic/Latin _
  CJK junctions also present. None eaten.
- All sub-1.0 pt gaps are Latin↔CJK only (`IMAX廳`, `LINE刪帳號`,
  `WTT香港總決賽`, `HBL男子組`, `ETtoday全站`, `MrBeast稱霸`,
  `TPBL本週`, `Facebook、`, `INFINITY VISION」`, `Wrapped哪天`…):
  Chinese-text conventions with no space in the source, inherited
  byte-identically from the core. Negative gaps are normal Latin-glyph
  side-bearing overlap against CJK, not eaten spaces.
- **D2 verdict: this edition has no eaten space.**

## 5. Facts / dates / numbers — RE-CHECKED against fresh sources

- Weekdays re-checked with `date -d` (Asia/Taipei): Dec 14 Mon,
  Dec 15 Tue, Dec 16 Wed, Dec 20 Sun, Dec 21 Mon, Dec 24 Thu,
  Dec 30 Wed, Dec 31 Thu — all correct as printed. Also: Nov 13 2026
  Fri, Dec 9 2026 Wed, Dec 12 2026 Sat, Dec 18 2026 Fri, Dec 11 2026
  Fri, Dec 19 2026 Sat, Dec 27 2026 Sun, Jan 4 2027 Mon.
- Geminids: IMO 2026 calendar peak **Dec 14 14:00 UT = 22:00 Taipei**,
  ZHR **150**, parent **3200 Phaethon**, active Dec 4–20 — confirmed by
  fresh search (IMO cal2026.pdf, timeanddate, starwalk, skyatnight).
- Dune 3 **Dec 15** Taiwan / Avengers **Dec 16** Taiwan / both US
  Dec 18 — confirmed by fresh search (Reelax Taiwan showtimes list
  Dune screenings Dec 15 and Avengers Dec 16; yasuee: "Taiwan openings
  on December 15 and 16, respectively"; US Dec 18 widely confirmed).
- Taipei Marathon **Sun Dec 20 06:30**, full 9,000 / half 19,000 /
  ~28,000 total, Gold Label — confirmed by fresh search (official
  regulations via taiwanwhatson / asiaruncalendar / fatmarathoner).
- All other counts/prices/dates in glosses and keys agree with the
  (FINAL, round 3 + build-6) core: Monet Dec 12–2027-04-13 / 57 works /
  53 artists / 400 / 500; Andy Lau 20 shows from Dec 18; MIRROR 14
  shows Dec 11–26; Taichung carnival Dec 14–Jan 3 / 17 m tree; Braves
  4–0; lucky bag 249 / 100,000 / draw Feb 19 2027; cold-front
  definition Taipei ≤14 °C / 30-yr average Dec 8; LINE deadline
  Dec 31 23:59; 健康幣 1,000 coins; German Christmas Market Taoyuan
  Dec 18–20 / 73 booths / 15 local vendors / 中正路1188號.

## 6. TO-FILL ×1 / F-MAIL / red line / reader-facing rules

- **TO-FILL: exactly 1** — P2 weather box
  (`本週天氣　Погода（待補）`): verified facts only + the English
  paragraph carried over verbatim ("No cold air mass yet as of Dec 7.
  A cooling signal is expected around Dec 14. Daily temperatures
  Dec 14-20: TO-FILL after the CWA weekly forecast."). `TO-FILL`
  occurs 1× in the whole print text. No Dec 14–20 temperature is
  stated anywhere in the issue. Boxed and unfilled, confirmed on the
  P2 card.
- **F-MAIL:** P7 readers' corner prints the editor's example letter
  (labelled 「編輯範例」) + the deferral disclosure (VOL.7 promised
  real letters; none arrived; example repeated; promise rolls to
  VOL.9), with the Russian grey note "Пример редакции, а не
  настоящее письмо. Обещание переносится на VOL.9." No reader letter
  invented. ✓
- **Red line:** no international politics; no Chinese domestic
  politics. Content is meteors / films / exhibition / concerts /
  marathon / sports / year-in-review / weather / LINE / lucky bag. ✓
- **Reader-facing rules:** no internal labels, codes, week numbers
  (only issue number VOL.8 + page furniture 第N版／共8版）, no
  "cover", no language-country kickers beyond the masthead furniture
  inherited from the core; title
  「今晚流星雨，抬頭就能看」 free of the masthead name; 8 pages
  (multiple of 4). P7 quotes: all 8 verbatim from this issue's
  articles with Russian glosses + page refs (с. N) — spot-verified
  against their source pages. ✓

## 7. Gates re-run by me (final artifacts)

| Gate | Result |
|---|---|
| `freeze.py diff --strict-cjk` (fixed core vs edition) | **rc=0, 0 added CJK** on all 8 pages |
| `freeze.py baseline` (fixed core rebuild) | **8/8** SVGs byte-identical; core SVGs unchanged by the run |
| `run.py` on a scratch copy of the edition | **TOTAL 150**, zero warnings; all 8 regenerated SVGs **byte-identical** to the shipped ones |
| `p8.py extract` (edition P8) | **150/150** |
| `p8.py compare` (fixed core vs edition P8) | **CLEAN**, missing=[], extra_count=0, keydiff=[] |
| Registry dump edition vs core | **150/150 identical tuples**, 0 diffs |
| P8 keys verbatim in rendered print PDF p.8 | **149/150 verbatim**; #150 is the open task — its "key" is the model-answer pointer, and the model text is printed on P8 (140 chars, verified); numbered markers 1–150 all present |
| `occlusion_audit.py` (edition svg) | selftest OK, **0 flags** (incl. fine-line-through-text classes) |
| `checks.py` (edition) | **PASS** — 8 quotes exactly 2×; SIMP_ONLY_HITS []; chart dots exact (P4 `[188.0, 483.88, 1075.62, 1371.5]`, P6 `[188.0, 385.25, 582.5, 977.0, 1371.5]`) |
| `spill_sweep.py` | **0 SPILL**, 168 OBSERVE |
| `boxtitle_check.py` | **0 DEFECT / 0 OBSERVE**, 49 titles, 762 body lines |
| `head_check.py` (build log) | **PASS, 0 defects** |
| PyMuPDF font minima, both PDFs | **min 9.75 pt, 0 spans below 9.75 pt** (both PDFs, 8 pages each) |
| Print vs web `pdftotext -layout` | **byte-identical** (116,897 bytes each) |

## 8. Visual check — all 8 cards viewed

- **P1:** masthead + badge, lead + 2 gloss boxes, rail
  (Метеоры / На этой неделе / Слово недели), quiz
  (Быстрый тест / Слова заголовков), footer "Страница 1 из 8". Clean.
- **P2:** band 生活 Жизнь; weather TO-FILL box; 你呢？ grey para
  2 lines inside its box; Факты недели; rain photo + Chinese caption.
  Clean.
- **P3:** German Christmas Market article present; match_set 43–46
  fits; Monet image + Chinese caption; 4 glosses in-box; rail
  (Фильмы / А ты? / Моне / Концерты). Clean.
- **P4:** Russian chart title + caption clear of the 本週賽程 box;
  詞卡 in place; byline 1 line; HBL para flows across columns with
  the one-line continuation at the top of column 3 (same as the core).
  Clean.
- **P5:** 福袋小檔 grey para 2 lines inside its box; ex. 71 present
  (stem + key 周杰倫）; match 79–82; harbour photo + Chinese caption.
  Clean apart from the known P5 dates (§9), which are legible and
  correctly laid out — wrong, not broken.
- **P6:** timeline chart title + caption in Russian, no overlap with
  數字一覽 box; heads По шкале времени / Тест по чтению fit. Clean.
- **P7:** three columns (Метеоры / Цены / Слова о забеге), all heads
  fit; error clinic (3 items, Russian notes); sentence frame;
  readers' corner + disclosure; 8 quotes with Russian glosses +
  page refs; VOL.9 preview; books image clear of the quotes hline.
  Clean.
- **P8:** sections A–F with Russian heads; writing strip + 140-char
  model answer; keys header in Russian; all 150 keys with Russian
  notes, page separators — Страница N —; last key (150) well above
  the footer; notes photo + caption. Clean.

## 9. P5 dates (known, cascade pending) — verified against fresh sources

The edition (printed page 5) still carries all three wrong dates; the
fixed core already has the corrections. Locations in the printed
edition, all on p. 5:

- (1) Bocchi the Rock! exhibition start — edition says
  "《孤獨搖滾！》動畫展12月4日起在啟德雙子匯" (article, gloss,
  timeline item "孤獨搖滾：12月4日起，啟德雙子匯" — "12月4日起"
  ×4 on the page). **Wrong. Correct: Nov 13, 2026.** Fresh sources
  agree: UHK 港生活 December-exhibition table ("《孤獨搖滾！》動畫展
  香港 | 2026年11月13日至12月13日 | 啟德…雙子匯1期SOGO啟德店9/F"),
  The Beat Hong Kong ("taking over SOGO Kai Tak Store, The Twins
  from Nov. 13 to Dec. 13, 2026"), Klook ("Dates: November 13, 2026
  to December 13, 2026"), GNN ("11/13 香港啟德 SOGO 開幕"). The
  "Dec 4" date belongs to the DoReMi 25th-anniversary exhibition at
  the same venue group (INCUBASE Arena, Dec 4) — the two exhibitions
  were evidently conflated. The fixed core says "11月13日起".
- (2) Leslie Cheung 「風華70・設計共鳴」 end — edition says
  "張國榮紀念展「風華70・設計共鳴」展到12月13日" (article, ×1).
  **Wrong. Correct: Jan 4, 2027.** Fresh sources agree: HKDI official
  news ("'Leslie・Grace at 70 Exhibition' Extended Until 4 January
  2027", "12 September 2026 to 4 January 2027"), HKDI booking form
  ("展覽開放日期 12.9.2026 – 4.1.2027"), iplayhk/jetsotoday
  ("展期延長至2027年1月4日"). The exhibition's ORIGINAL end was
  Nov 15, 2026; it was then extended to Jan 4, 2027. "Dec 13" matches
  nothing in the record except that the HKDI booking form lists
  Dec 13 as one of three closed Sundays (6/13/20 Dec) — plausibly the
  origin of the error. The fixed core says "展到2027年1月4日".
- (3) Hi-Life 2027 lucky bag on-sale — edition says
  "萊爾富2027羊年福袋12月1日開賣" (article) and "開賣：12月1日"
  (福袋小檔), and the Russian gloss repeats it ("в продаже с
  1 декабря"). **Disputed — my fresh check supports Dec 9 as the
  official on-sale date, not Dec 1.** Evidence for Dec 9: WalkerLand
  (press-release based, "於2026年12月9日起在全台門市開賣「羊年發財卡」…
  12月9日起走進住家附近的萊爾富就能搶先開搶"; "活動期間：2026年12月9日
  至2027年2月14日"), 工商時報 ("自2026年12月9日起至2027年2月14日於全台
  門市限量販售"; "萊爾富2027羊年福袋即開賣" in the same article),
  住展雜誌 ("2026年12月9日至2027年2月14日在全台門市販售"), and the
  official Hi-Life event page (hilife.com.tw, eventid=27redpacket)
  for the 2027 福袋發財卡 series. Evidence for Dec 1: I found NO
  source stating Dec 1 as the on-sale date — no press release, no
  official page, no news report. The only counter-evidence is
  anecdotal: a vocus unboxing dated Dec 3 and a Dcard post (~Dec 7)
  each claiming to have bought a bag before Dec 9, which at most
  suggests some stores stocked early; neither states Dec 1 as the
  launch date. The "Dec 9 is the registration/card start" reading
  does not hold up either: the Dec 9 date covers the whole series
  (發財卡 + 福袋 + 3C福袋) per the press release, and serial-number
  registration runs Dec 9–Feb 17 with the draw Feb 19, 2027 (the
  edition's own registration/draw dates are correct). The fixed
  core's "12月9日開賣" is the better-supported reading; the cascade
  should keep it. If the coordinator has a source for Dec 1 that I
  could not find, it should be cited in the cascade log — I found
  none.
- Impact in this edition: the three dates appear in the P5 article,
  glosses, timeline/match stems and the Russian glosses, but in NO P8
  key note and in no answer key — the keys are unaffected. The
  re-fan-out cascade will re-render this edition from the fixed core.

## 10. Observations (not defects, no fix)

- P5 gloss for the lucky bag drops the "約231萬元" (approx. NT$2.31M
  prize value) detail present in the core's gloss; the fact remains in
  the P5 article and in P8 key 114's note. Gloss shortening for fit.
- P3 glosses drop the clauses the builder lists in §5 (US comparison,
  Water-Lilies mention, AsiaWorld-Expo, carnival theme name); all
  facts remain in the issue's articles and exercises.
- Ex. 71 ambiguity noted in core round-3 observation 6 (MrBeast as a
  defensible alternative answer to 周杰倫） carries over unchanged
  from the FINAL core — not a defect of this edition.
- The P5 Russian gloss renders the exhibition venue as «Твин Тауэрс»
  (Кайтак); the fixed core's Chinese text is unchanged on the venue
  name, so this carries over as-is in the cascade.

**Verdict: FINAL — 0 issues.**
